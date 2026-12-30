"""Run-wide pre-dispatch reservations with conservative uncertain accounting."""
from collections.abc import Callable, Mapping
import json
import re
from pathlib import Path
from .journal import run_prefix
from .lifecycle import RunLease
from . import execution_ledger as ledger
from .ownership import confined_path

class BudgetExhausted(ValueError):
    def __init__(self, input_tokens: int, output_tokens: int) -> None:
        super().__init__('Run token budget exhausted')
        self.input_tokens, self.output_tokens = input_tokens, output_tokens

def _amounts(input_tokens: int, output_tokens: int) -> None:
    if any(type(n) is not int or n < 0 for n in (input_tokens,output_tokens)):
        raise ValueError('Token amounts must be nonnegative integers')

class ReviewCapacity(BudgetExhausted):
    """A competing operation would consume mandatory review capacity."""


class BudgetLedger:
    def __init__(self, root: Path, run_id: str, *, input_limit: int, output_limit: int,
                 max_cycles: int, max_added_units: int,
                 settled_review: Callable[[str], dict] | None = None) -> None:
        self.settled_review = settled_review
        values=(input_limit,output_limit,max_cycles,max_added_units)
        if any(type(n) is not int or n < 1 for n in values):
            raise ValueError('Budget limits must be positive integers')
        self.root=root
        self.run = run_id
        self._book: dict | None = None
        prefix=run_prefix(run_id)
        self.path=prefix+'/budget.json'
        self.guard=prefix+'/budget.guard'
        self.limits=list(values)

    def _read(self) -> dict:
        path=confined_path(self.root,self.path)
        if not path.exists():
            return {'limits':self.limits,'cycles':{},'calls':{}}
        state=json.loads(path.read_bytes())
        if state['limits']!=self.limits:
            raise ValueError('Run budget limits cannot change on resume')
        return state

    def _save(self,state: dict) -> None:
        ledger.publish(self, state)

    def enroll(self, path: list[str], limits: Mapping[str, dict], *,
               ceilings: Mapping[str, dict] | None = None) -> None:
        ledger.enroll(self, path, limits, ceilings or {})

    @staticmethod
    def _totals(state: dict, units: tuple[str,...] | None = None) -> tuple[int,int]:
        calls=[c for c in state['calls'].values() if units is None or c['unit'] in units]
        return (sum(c.get('actual',c['reserved'])[0] for c in calls),
                sum(c.get('actual',c['reserved'])[1] for c in calls))

    def totals(self) -> tuple[int,int]:
        with ledger.locked(self):
            return self._totals(self._read())

    def unit_totals(self,unit_id: str) -> tuple[int,int]:
        with ledger.locked(self):
            state=self._read()
            latest=state['cycles'][str(len(state['cycles']))]
            if unit_id not in latest['lineages']:
                raise ValueError('Unknown budget lineage')
            return self._totals(state,tuple(latest['lineages'][unit_id]))

    def begin_cycle(self,contract_version: int,contract_sha256: str,
                    lineages: Mapping[str,tuple[str,...]]) -> None:
        if type(contract_version) is not int or not contract_sha256 or not lineages:
            raise ValueError('Cycle identity and unit lineage required')
        normalized={u:list(history) for u,history in lineages.items()}
        if any(not u or not history or history[-1]!=u or len(history)!=len(set(history))
               or any(not member for member in history) for u,history in normalized.items()):
            raise ValueError('Invalid lineage')
        with ledger.locked(self):
            state=self._read();cycles=state['cycles']
            value={'sha256':contract_sha256,'lineages':normalized}
            key=str(contract_version)
            if key in cycles:
                if cycles[key]!=value:
                    raise ValueError('Cycle identity was changed')
                return
            if state.get('stopped'):
                raise ValueError('Stopped run cannot begin another cycle')
            if contract_version!=len(cycles)+1 or contract_version>self.limits[2]:
                raise ValueError('Cycle budget exceeded or version skipped')
            prior=cycles[str(len(cycles))]['lineages'] if cycles else {}
            if prior and (not prior.keys()<=normalized.keys() or len(normalized.keys()-prior.keys())>self.limits[3]):
                raise ValueError('Unit history removed or growth exceeded')
            if any(normalized[u]!=history for u,history in prior.items()):
                raise ValueError('Existing lineage cannot reset')
            for u,history in normalized.items():
                if any(member not in normalized for member in history):
                    raise ValueError('Unknown predecessor')
                for member in history[:-1]:
                    if not set(normalized[member])<=set(history):
                        raise ValueError('Transitive lineage missing')
            cycles[key]=value;self._save(state)

    def preview_successor(self, *, key: str, actor: str, expires: int, sources: list[str],
                          coder: int, judge: int, input_tokens: int, output_tokens: int) -> dict:
        return ledger.preview(self, key=key, actor=actor, expires=expires, sources=sources,
                              coder=coder, judge=judge, input_tokens=input_tokens,
                              output_tokens=output_tokens)

    def reconcile_successor(self, plan: dict, lease: RunLease, *, authorize: ledger.Approval) -> None:
        ledger.reconcile_successor(self, plan, lease, authorize)

    def require_current(self) -> None:
        with ledger.locked(self) as book:
            ledger.require_current(book, self.run)

    def protect_final(self, input_tokens: int, output_tokens: int, *, judge_calls: int) -> None:
        """Pin total authorized Judge calls and the remaining final request envelope."""
        if any(type(n) is not int or n < 1 for n in (input_tokens,output_tokens,judge_calls)):
            raise ValueError("Positive final review limits required")
        limits = dict(input=input_tokens, output=output_tokens, calls=judge_calls)
        with ledger.locked(self):
            state = self._read()
            if "final_capacity" in state:
                if state["final_capacity"] != limits:
                    raise ValueError("Final capacity cannot change on resume")
                return
            if state["calls"] or state.get("stopped"):
                raise ValueError("Existing usage requires explicit capacity reconciliation")
            if input_tokens > self.limits[0] or output_tokens > self.limits[1]:
                raise ReviewCapacity(input_tokens,output_tokens)
            state["final_capacity"] = limits
            if "shared" in state:
                ledger.check_capacity(self._book, self.run, state)
            self._save(state)

    def require_final(self, output_tokens: int) -> None:
        with ledger.locked(self):
            policy = self._read().get("final_capacity")
            if not policy or policy["output"] < output_tokens:
                raise ValueError("Host must protect final Judge capacity before dispatch")

    def reserve(self,call_id: str,unit_id: str | None,input_tokens: int,output_tokens: int,
                *, role: str | None = None, binding: str = "", stage: str = "request",
                attempt: int | None = 1, authority: str = "") -> None:
        _amounts(input_tokens,output_tokens)
        if not call_id:
            raise ValueError('Call identity required')
        with ledger.locked(self) as book:
            ledger.require_current(book, self.run)
            state=self._read();version=len(state['cycles'])
            if state.get('stopped'):
                raise ValueError('Run budget is stopped; reconcile existing usage only')
            # Contract-wide review contributes to run totals without inventing a lineage.
            if unit_id is None:
                if not version or not re.fullmatch(
                        rf'final-review-v{version}-step[1-9][0-9]*-final_verify', call_id):
                    raise ValueError('Expected a final review operation for the current cycle')
            elif not version or unit_id not in state['cycles'][str(version)]['lineages']:
                raise ValueError('Unknown unit/cycle')
            value={'unit':unit_id,'version':version,'reserved':[input_tokens,output_tokens]}
            policy = state.get("final_capacity")
            if policy:
                if role not in ("coder", "judge") or (unit_id is None and role != "judge"):
                    raise ValueError("Protected ledger needs a valid role")
                value["role"] = role
            if "shared" in state:
                if attempt is None:
                    existing = state["calls"].get(call_id)
                    attempt = existing["attempt"] if existing else 1 + sum(
                        c["unit"] == unit_id and c["stage"] == stage and c["role"] == role
                        and c["version"] == version for c in state["calls"].values())
                if (role not in ("coder", "judge") or (unit_id is None and role != "judge")
                        or type(attempt) is not int or attempt < 1 or not stage):
                    raise ValueError("Invalid accounting identity")
                value.update(role=role, stage=stage, attempt=attempt, authority=authority)
                value["binding"] = ledger.admission_binding(self.run, state, call_id, value, binding)
            if call_id in state['calls']:
                prior=state['calls'][call_id]
                if any(k not in prior or prior[k] != v for k, v in value.items()):
                    raise ValueError('Call identity reused')
                return
            if "shared" in state and ledger.requires_review(state):
                raise ValueError("Explicit reconciliation required before new dispatch")
            if book.get("handoffs") and state.get("final_converted"):
                raise ValueError("Final review already reserved")
            used=self._totals(state)
            if used[0]+input_tokens>self.limits[0] or used[1]+output_tokens>self.limits[1]:
                raise BudgetExhausted(input_tokens,output_tokens)
            if policy:
                final = unit_id is None
                judges = sum(c["role"] == "judge" and c.get("outcome") != "not_sent"
                             for c in state["calls"].values())
                if (judges + int(role == "judge") + int(not final) > policy["calls"]
                        or (not final and (used[0]+input_tokens+policy["input"] > self.limits[0]
                                          or used[1]+output_tokens+policy["output"] > self.limits[1]))):
                    raise ReviewCapacity(input_tokens,output_tokens)
            state["calls"][call_id] = value
            if "shared" in state:
                if policy:
                    state["final_converted"] = unit_id is None
                ledger.check_capacity(self._book, self.run, state, value)
            self._save(state)

    def request_binding(self, call_id: str) -> str:
        """Retrieve the original shared admission identity for trusted owner review."""
        with ledger.locked(self):
            state = self._read()
            if "shared" not in state or call_id not in state["calls"]:
                raise ValueError("No enrolled reservation for binding lookup")
            binding = ledger.stored_binding(state["calls"][call_id])
            if binding is None:
                raise ValueError("Missing request binding requires historical evidence review")
            return binding

    def dispatch(self, call_id: str) -> None:
        """Record dispatch intent before crossing the transport boundary."""
        with ledger.locked(self) as book:
            ledger.require_current(book, self.run)
            state = self._read()
            call = state["calls"].get(call_id)
            if not call or "actual" in call or call.get("unknown") or call.get("dispatched"):
                raise ValueError("No fresh reservation")
            if state.get("blocked") or state.get("stopped"):
                raise ValueError("Blocked dispatch")
            if "shared" in state:
                if ledger.requires_review(state):
                    raise ValueError("Owner reconciliation required")
                if call["version"] != len(state["cycles"]):
                    raise ValueError("Stale reservation")
                ledger.check_capacity(self._book, self.run, state, call)
                if any(n > limit for n, limit in zip(self._totals(state), self.limits)):
                    raise ValueError("Run budget exceeded after reservation")
                call["dispatched"] = True
                self._save(state)

    def uncertain(self, call_id: str) -> None:
        with ledger.locked(self):
            state = self._read()
            call = state["calls"].get(call_id)
            if not call or "actual" in call:
                raise ValueError("Missing open reservation")
            if "shared" in state and not call.get("unknown"):
                call["unknown"] = True
                self._save(state)

    def settle(self, call_id: str, *, binding: str, proof: str, actor: str, outcome: str,
               input_tokens: int, output_tokens: int, authorize: ledger.Approval) -> None:
        """Trusted host verifies proof and authority against the original request."""
        _amounts(input_tokens, output_tokens)
        if (not all(isinstance(x,str) and x.strip() for x in (actor,proof,binding))
                or outcome not in ("accepted","rejected","not_sent","retry","replacement")
                or (outcome == "not_sent" and (input_tokens or output_tokens))):
            raise ValueError("Incomplete settlement evidence")
        receipt = dict(run=self.run, operation=call_id, binding=binding, proof=proof, actor=actor,
                       outcome=outcome, input=input_tokens, output=output_tokens)
        if authorize(dict(receipt)) is not True:
            raise ValueError("Settlement requires authenticated evidence")
        with ledger.locked(self):
            state = self._read()
            call = state["calls"].get(call_id)
            if "shared" not in state or not call:
                raise ValueError("No enrolled reservation")
            if ledger.stored_binding(call) is None:
                raise ValueError("Missing request binding requires historical evidence review")
            stamp = ledger.digest(receipt)
            if call.get("receipt") == stamp:
                return
            if call["binding"] != binding or "actual" in call:
                state["blocked"] = dict(operation=call_id, conflict=stamp)
                self._save(state)
                raise ValueError("Conflicting settlement evidence")
            call.update(actual=[input_tokens,output_tokens], receipt=stamp, outcome=outcome,
                        actor=actor, proof=proof)
            if outcome == "not_sent" and call["unit"] is None:
                state["final_converted"] = False
            call.pop("unknown", None)
            self._save(state)

    def recover(self, lease: "RunLease") -> None:
        if lease.root.resolve() != self.root.resolve() or lease.run_id != self.run:
            raise ValueError("Mismatched recovery lease")
        lease.assert_held()
        with ledger.locked(self, recovering=True):
            state = self._read()
            changed = False
            for operation, call in state["calls"].items():
                if "shared" in state and "actual" not in call and not call.get("unknown"):
                    if not ledger.recover_receipt(self, operation, call):
                        call["unknown"] = True
                    changed = True
            if changed:
                self._save(state)

    def extend(self, key: str, resource: str, old: int, new: int, *,
               actor: str, authorize: ledger.Approval) -> None:
        _amounts(old, new)
        if new <= old:
            raise ValueError("Expected a positive increment")
        ledger.amend(self, key, resource, actor, authorize, old=old, new=new)

    def transfer(self, key: str, to_run: str, resource: str, amount: int, *,
                 actor: str, authorize: ledger.Approval) -> None:
        if type(amount) is not int or amount <= 0 or not isinstance(to_run, str):
            raise ValueError("Invalid transfer")
        ledger.amend(self, key, resource, actor, authorize, to=to_run, amount=amount)

    def report(self, **options) -> dict:
        from .ledger_report import report
        with ledger.locked(self) as book:
            return report(book, self.run, **options)

    def reject_output(self, operation: str, output_digest: str) -> None:
        """Preserve the transport receipt when structured output validation fails."""
        with ledger.locked(self):
            state = self._read()
            if "shared" not in state:
                return
            call = state["calls"][operation]
            if "actual" not in call or call.get("rejection", output_digest) != output_digest:
                raise ValueError("Unverified output rejection")
            if "rejection" not in call:
                call["rejection"] = output_digest
                self._save(state)

    def reconcile(self,call_id: str,input_tokens: int,output_tokens: int, *,
                  outcome: str = "accepted") -> None:
        _amounts(input_tokens,output_tokens)
        with ledger.locked(self):
            state=self._read()
            if call_id not in state['calls']:
                raise ValueError('No pre-dispatch reservation')
            call=state['calls'][call_id];actual=[input_tokens,output_tokens]
            if "shared" in state:
                if call.get("unknown") or ledger.stored_binding(call) is None:
                    raise ValueError("Uncertain usage requires authenticated settlement")
                if outcome not in ("accepted","rejected","not_sent") or (
                        outcome=="not_sent" and (any(actual) or call.get("dispatched"))):
                    raise ValueError("Invalid dispatch outcome")
                if "actual" in call and (call["actual"] != actual or call["outcome"] != outcome):
                    state["blocked"] = dict(operation=call_id, conflict=ledger.digest([actual,outcome]))
                    self._save(state)
                    raise ValueError("Conflicting usage reconciliation")
                if outcome == "not_sent" and call["unit"] is None:
                    state["final_converted"] = False
                call["outcome"] = outcome
            if 'actual' in call:
                if call['actual']!=actual:
                    raise ValueError('Conflicting usage reconciliation')
                return
            # Charge overruns truthfully; all later reservations see exhaustion.
            call['actual']=actual;self._save(state)

    def stop_for_budget(self, *, input_tokens: int = 0, output_tokens: int = 0,
                        cycle_exhausted: bool = False) -> tuple[int, int]:
        """Atomically stop further dispatch and retain the exhaustion snapshot."""
        _amounts(input_tokens,output_tokens)
        with ledger.locked(self):
            state=self._read()
            if state.get('stopped'):
                return tuple(state['stopped']['used'])
            used=self._totals(state)
            if cycle_exhausted and len(state['cycles']) < self.limits[2]:
                raise ValueError('Cycle allowance remains')
            if (not cycle_exhausted and used[0]<self.limits[0] and used[1]<self.limits[1]
                and used[0]+input_tokens<=self.limits[0] and used[1]+output_tokens<=self.limits[1]):
                raise ValueError('Available allowance cannot be reported as exhaustion')
            state['stopped']={'reason':'budget','used':list(used)}
            self._save(state)
            return used
