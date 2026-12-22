"""Opt-in subscription coder with explicit dispatch accounting."""
from collections.abc import Callable
from hashlib import sha256
import json
from pathlib import Path

from .ai_models import ModelClient, ModelConfig, ModelError, ModelReply
from .antigravity_cli import MODEL, SETTINGS, SCHEMA, COMPACT_SCHEMA, exchange, executable_path, quota_report
from .journal import run_prefix
from .model_workers import _object, compact_response
from .ownership import confined_path
from .storage import atomic_write, file_guard


def _digest(text: str) -> str:
    return sha256(text.encode()).hexdigest()


def _usage(result: dict) -> dict[str, int]:
    fields = ("input_tokens", "output_tokens", "thinking_tokens", "cache_read_tokens", "total_tokens")
    counts = {k: result["usage"][k] for k in fields}
    if (any(type(n) is not int or n < 0 for n in counts.values())
            or counts["input_tokens"] + counts["output_tokens"] != counts["total_tokens"]
            or counts["thinking_tokens"] > counts["output_tokens"]
            or counts["cache_read_tokens"] > counts["input_tokens"]
            or not counts["total_tokens"]):
        raise ModelError("Unverified Antigravity usage")
    return counts


def _answer(events: list[dict], result: dict, compact: bool = False) -> str:
    first = events[0]
    conversation = first["conversation_id"]
    if (first["event"] != "init" or first["init"]["model"] != MODEL
            or first["init"]["permission_mode"] != "request-review"
            or not isinstance(conversation, str) or not conversation
            or result["conversation_id"] != conversation
            or result["status"] != "SUCCESS" or type(result["num_turns"]) is not int
            or result["num_turns"] not in (1, 2)):
        raise ModelError("Unexpected Antigravity session, model or result")
    for index, event in enumerate(events[1:-1], start=1):
        step = event["step_update"]
        if (event["event"] != "step_update" or step["conversation_id"] != conversation
                or step["step_type"] not in ("user_input", "agent_response", "checkpoint", "finish")
                or (step["step_type"] == "finish" and index != len(events) - 2)
                or step.get("tool_name") or step.get("tool_info")):
            raise ModelError("Unexpected worker activity")
    keys = {"format","edits","reason"} if compact else {"files","reason"}
    patch = (result["structured_output"] if "structured_output" in result
             else _object(result["response"], keys))
    if compact:
        compact_response(json.dumps(patch))
    elif (not isinstance(patch, dict) or set(patch) != {"files", "reason"}
            or not isinstance(patch["files"], dict)
            or not all(isinstance(text, str) for text in patch["files"].values())
            or not isinstance(patch["reason"], str) or not patch["reason"].strip()):
        raise ModelError("Invalid Antigravity patch")
    if result["num_turns"] == 2:
        # CLI 1.5.30 can serialize the same patch again for schema enforcement.
        # Accept only the observed echo, never a second independent answer.
        finished = [e["step_update"]["step_type"] for e in events[1:-1]
                    if e["step_update"].get("state") == "DONE"]
        if ("structured_output" not in result or events[-2]["step_update"]["step_type"] != "finish"
                or finished != ["user_input", "agent_response", "user_input", "agent_response", "finish"]):
            raise ModelError("Unexpected additional Antigravity turn")
        decoder = json.JSONDecoder()
        response = result["response"].strip()
        _, end = decoder.raw_decode(response)
        for copy in (response[:end], response[end:].strip()):
            if _object(copy, keys) != patch:
                raise ModelError("Conflicting Antigravity schema echo")
    return json.dumps(patch)


class AntigravityCoder(ModelClient):
    def __init__(self, state: Path, run_id: str, *, max_calls: int,
                 authorize: Callable[[str], bool], executable: str | None = None,
                 session_timeout: int = 300, compact: bool = False) -> None:
        super().__init__(ModelConfig("coder", "antigravity", MODEL, "",
                                     "stdio://agy", "medium", "provider"))
        if (type(max_calls) is not int or max_calls < 1 or type(session_timeout) is not int
                or not 1 <= session_timeout <= 600):
            raise ValueError("Positive claim limit and session deadline up to 600s required")
        self.state = state
        self.prefix = run_prefix(run_id) + "/antigravity"
        self.executable = executable or executable_path()
        self._permissions = json.loads(json.dumps(SETTINGS["permissions"]))
        self.max_calls = max_calls
        self.authorize = authorize
        self.session_timeout = session_timeout
        if type(compact) is not bool:
            raise ValueError("Explicit response format required")
        self._compact = compact
        self._run_id = run_id
        self.policy_sha256 = self._policy()

    def _policy(self) -> str:
        return _digest(json.dumps({
            "model": MODEL, "run": self._run_id, "max_calls": self.max_calls, "timeout": self.session_timeout,
            "settings": SETTINGS, "schema": COMPACT_SCHEMA if self.compact else SCHEMA, "executable": _digest(self.executable),
            "budget": "dispatch_accounting", "framing_tokens": 16384,
        }, sort_keys=True))

    @property
    def compact(self) -> bool:
        return self._compact

    def request_identity(self) -> dict[str, object]:
        if self._policy() != self.policy_sha256:
            raise ModelError("Changed Antigravity policy")
        return {"worker_backend": "antigravity_cli", "backend_policy_sha256": self.policy_sha256,
                "budget_enforcement": "dispatch_accounting"}

    def reserve_input(self, prompt: str) -> int:
        if self.compact:
            frame = json.dumps({"event":"user","message":{"content":prompt}})
            return len(frame.encode()) + len(json.dumps(COMPACT_SCHEMA).encode()) + 16384
        return len(prompt.encode()) + 16384

    def validate_output_limit(self, max_output_tokens: int) -> None:
        super().validate_output_limit(max_output_tokens)
        if self.compact and max_output_tokens > 50000:
            raise ModelError("Compact target exceeds Coder ceiling")
        if self.authorize(self.policy_sha256) is not True or self._policy() != self.policy_sha256:
            raise ModelError("Explicit Antigravity dispatch-accounting authorization required")

    def validate_run(self, root: Path, run_id: str) -> None:
        if self.state.resolve() != root.resolve() or self.prefix != run_prefix(run_id) + "/antigravity":
            raise ModelError("Antigravity claims must belong to the ledger run")

    def destination(self) -> str:
        from .authority import Denied
        if (self.config.model != MODEL or self.config.base_url != "stdio://agy"
                or SETTINGS.get("useG1Credits") is not False
                or SETTINGS.get("permissions") != self._permissions):
            raise Denied("Unverified subscription context")
        return self.config.base_url

    def before_dispatch(self) -> None:
        quota = quota_report(self.executable)
        if any(quota[w]["remaining_percent"] <= 0 for w in ("5h", "weekly")):
            raise ModelError("Gemini quota exhausted; wait for reset")

    def generate(self, prompt: str, *, max_output_tokens: int) -> ModelReply:
        raise ModelError("Antigravity requires durable ModelCalls")

    def _claim(self, operation: str) -> None:
        prefix = self.prefix + "/claims"
        path = prefix + "/" + _digest(operation) + ".json"
        with file_guard(self.state, prefix + "/claims.guard"):
            if confined_path(self.state, path).exists():
                raise ModelError("Existing Antigravity claim requires reconciliation")
            if sum(1 for _ in (self.state / prefix).glob("*.json")) >= self.max_calls:
                raise ModelError("Antigravity claim limit reached",
                                 diagnostics={"input_tokens": 0, "output_tokens": 0})
            atomic_write(self.state, path, json.dumps(self.request_identity()).encode())

    def _report_path(self, operation: str) -> str:
        return self.prefix + "/usage/" + _digest(operation) + ".json"

    def usage_report(self, operation: str) -> dict:
        return json.loads(confined_path(self.state, self._report_path(operation)).read_bytes())

    def generate_operation(self, operation_id: str, prompt: str, *, max_output_tokens: int) -> ModelReply:
        self.validate_output_limit(max_output_tokens)
        self._claim(operation_id)
        counts = None
        try:
            options = {"compact":True} if self.compact else {}
            events = exchange(self.executable, prompt, self.session_timeout, **options)
            if not events or events[-1]["event"] != "result":
                raise ModelError("Missing Antigravity result")
            result = events[-1]["result"]
            if (events[0]["conversation_id"] != result["conversation_id"]
                    or not result["conversation_id"]
                    or sum(e.get("event") == "result" for e in events) != 1):
                raise ModelError("Unattributable Antigravity usage")
            counts = _usage(result)
            text = _answer(events, result, self.compact)
            if (counts["input_tokens"] > self.reserve_input(prompt)
                    or counts["output_tokens"] > max_output_tokens):
                raise ModelError("Antigravity usage exceeded dispatch allocation",
                                 diagnostics={**counts, "failure_kind": "allocation_overrun"})
            return ModelReply(text, counts["input_tokens"], counts["output_tokens"],
                              result["conversation_id"], MODEL)
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            if isinstance(exc, ModelError) and exc.diagnostics.get("failure_kind") == "allocation_overrun":
                raise
            raise ModelError("Antigravity response rejected; reconcile before retry",
                             diagnostics=counts) from None
        finally:
            try:
                quota = quota_report(self.executable)
            except ModelError:
                quota = None
            report = {"operation_id": operation_id, "model": MODEL, "usage": counts, "quota": quota}
            atomic_write(self.state, self._report_path(operation_id), json.dumps(report).encode())
