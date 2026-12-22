"""Host admission for bounded, assignment-specific clarification calls."""
from collections.abc import Callable
from dataclasses import asdict, dataclass

from .authority import Denied, Request
from .knowledge_index import fingerprint
from .production_snapshot import Snapshot
from .worker_handoff import Assignment, Exchange, Handoff


@dataclass(frozen=True)
class Outcome:
    status: str
    attempts: int
    summary: str


class Discussion:
    """One durable allowance per question, independent of the model session."""

    def __init__(self, handoff: Handoff, assignment: Assignment, question: str,
                 limit: int, escalate_to: str) -> None:
        if type(limit) is not int or limit < 1 or not question or not escalate_to.strip():
            raise ValueError("An escalation authority and a positive limit are required")
        self.handoff, self.assignment = handoff, assignment
        self.question, self.limit, self.escalate_to = question, limit, escalate_to
        key = fingerprint([assignment.key(), question])
        self.store = Snapshot(handoff.root, "discussions", key)

    def _question(self) -> tuple[Exchange, bool]:
        saved, events = self.handoff.restore(*self.assignment.key())
        question = next((e for e in events if e.id == self.question and e.kind == "question"), None)
        if saved != self.assignment or question is None:
            raise Denied("Question detached from assignment")
        resolved = any(e.reply_to == question.id and e.status == "resolved" for e in events)
        return question, resolved

    def _policy(self, question: Exchange) -> str:
        return fingerprint([asdict(self.assignment), asdict(question), self.limit, self.escalate_to])

    def _allow(self, action: str, policy: str, operation: str) -> None:
        a = self.assignment
        resource = fingerprint([policy, operation])
        if self.handoff.permit(Request(a.role, a.unit, action, resource, a.destination)) is not True:
            raise Denied("Discussion authority unavailable")

    def initialize(self) -> None:
        with self.store.guard():
            question, resolved = self._question()
            if resolved:
                raise ValueError("Question already resolved")
            policy = self._policy(question)
            self._allow("open-discussion", policy, "")
            self.store.initialize(dict(policy=policy, pending=None, replies=[]))

    def _outcome(self, question: Exchange, replies: list[dict], resolved: bool) -> Outcome:
        attempts = len(replies)
        last = replies[-1]["answer"] if replies else ""
        if resolved or (replies and replies[-1]["resolved"]):
            return Outcome("resolved", attempts, "Resolved by recorded response" if resolved else last)
        if attempts >= self.limit:
            summary = (f"{question.sender} and {question.recipient} disagree on {question.pin}. "
                       f"Question {question.id} — {question.text} "
                       f"Latest response — {last} Escalate to {self.escalate_to}.")
            return Outcome("escalated", attempts, summary)
        return Outcome("open", attempts, last)

    def turn(self, operation: str, ask: Callable[[], tuple[bool, str]]) -> Outcome:
        if not operation.strip():
            raise ValueError("Missing discussion operation")
        with self.store.guard():
            state = self.store.read()
            question, resolved = self._question()
            policy = self._policy(question)
            if state["policy"] != policy:
                raise Denied("Discussion policy changed")
            self._allow("read-discussion", policy, operation)
            if state["pending"] is not None:
                raise Denied("Uncertain discussion attempt requires reconciliation")
            replies = state["replies"]
            current = self._outcome(question, replies, resolved)
            if current.status != "open" or any(r["id"] == operation for r in replies):
                return current
            self._allow("discuss", policy, operation)
            state["pending"] = operation
            self.store.write(state)

        # Do not hold a file lock over a model call. The durable pending marker
        # prevents concurrent dispatch and survives an exception or process exit.
        self._allow("discuss", policy, operation)
        done, answer = ask()
        if type(done) is not bool or not isinstance(answer, str) or not answer.strip():
            raise ValueError("Invalid discussion response requires reconciliation")
        with self.store.guard():
            if self.store.read() != state:
                raise Denied("Discussion changed during attempt")
            latest, resolved = self._question()
            if self._policy(latest) != policy:
                raise Denied("Question changed during attempt")
            self._allow("record-discussion", policy, operation)
            replies.append(dict(id=operation, resolved=done, answer=answer))
            state["pending"] = None
            outcome = self._outcome(question, replies, resolved)
            state["outcome"] = asdict(outcome)
            self.store.write(state)
            return outcome
