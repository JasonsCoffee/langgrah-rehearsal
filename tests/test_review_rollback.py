"""Observed integration bytes and durable review decisions on disposable Git branches."""
from dataclasses import replace
from types import SimpleNamespace

import pytest

from test_contracts import bundle
from test_workspaces import workspace, git
from test_local_executor import local, WorkerPatch
from test_production_effect_recovery import Crash, reopen
from test_authority_review import READER
from unity_coder.core.authority import Denied
from unity_coder.core.evidence import TestResult as Results
from unity_coder.core.local_executor import _verification
from unity_coder.core.verification import VerificationResult
from unity_coder.core.workspaces import WorkspaceCandidate

A, B = "U1-state", "U2-system"


def passing(request, *_):
    names = request.test_selection
    return VerificationResult(request, "tests", "passed", test_result=Results(names, names, names, ()),
                              behavioral=True, full_suite_verified=request.full_suite)


def judge(workers):
    original = workers.final_review
    issues, calls = [], []

    def review(evidence, files, operation):
        calls.append(operation)
        receipt = original(evidence, files, operation)
        receipt["verdict"]["findings"] = [
            dict(unit_id=u, defect_class="implementation", reason=text) for u, text in issues]
        return receipt

    workers.final_review = review
    return issues, calls


def read(s, uid):
    path = s.integration.path / s.tdd.units[uid].owns[0]
    return path.read_bytes() if path.exists() else None


def decision(s, reasons, kind="implementation"):
    req = _verification(s.state["verification"]).request
    s.review.decide("credential", req, kind, findings=tuple(reasons))
    return req


@pytest.mark.parametrize("source", ["final", "human"])
def test_full_repair_cycle(local, source):
    ex, s, workers, *_ = local
    issues, calls = judge(workers)
    for stage in ("prepare", "red"):
        ex.advance(stage)
    s.verifier = passing
    before_dossier = []
    emit = s._contract_rework

    def inspect(*args):
        before_dossier.append(read(s, A))
        return emit(*args)

    s._contract_rework = inspect
    for i in range(3):
        def code(unit, stage, *_):
            if stage == "refactor" and source == "human":
                return WorkerPatch({}, "already simple")
            return WorkerPatch({unit.owns[0]: f"{stage}-{i}".encode()}, "revision")

        workers.code = code
        reasons = ["a", "b", "c"][:i+1]
        if source == "final":
            issues[:] = [(A, x) for x in reasons]
        for stage in ("code", "verify", "refactor"):
            ex.advance(stage)
        observed = read(s, A)
        if not i:
            baseline = observed
        else:
            assert observed != baseline
        report = ex.advance("final_verify")
        if source == "human":
            ex.advance("review")
            req = decision(s, reasons)
            ex.resume_review()
            report = ex.advance("repair")
            with pytest.raises(ValueError):
                s.review.decide("credential", req, "accept", findings=())
        assert read(s, A) == baseline
        assert read(s, B) == (baseline if source == "human" else observed)
        s.tdd.assert_frozen()
        if i < 2:
            assert report.next_stage == "code"
            assert all(s.tdd.state(u).stage == "green_coding" for u in (A, B))
        else:
            assert report.result["outcome"] == "rework" and before_dossier == [baseline]
            assert s.retry.state(A).regressions == 2 and len(calls) == 3


@pytest.fixture
def case(local):
    ex, s, workers, *_ = local
    ex.advance("prepare")
    ex.advance("red")
    s.verifier = passing
    issues, calls = judge(workers)
    s.state["group"] = [A, B]

    def finish(service, operation, pairs=()):
        # Isolate review from the worker loop. Use a real verified Git revision.
        for uid in (A, B):
            service.tdd._states[uid] = replace(service.tdd.state(uid), stage="complete")
        issues[:] = pairs
        return service.step("final_verify", operation)

    def human(service, operation, reasons, kind="implementation"):
        assert finish(service, operation).next_stage == "review"
        service.step("review", "offer-"+operation)
        decision(service, reasons, kind)

    def change(uid, data):
        head = git(s.integration.path, "rev-parse", "HEAD")
        patch = {s.tdd.units[uid].owns[0]: data}
        s.manager.integrate(s.integration, WorkspaceCandidate(uid, s.contract.sha256, head, {}, patch), {})

    return SimpleNamespace(ex=ex, s=s, calls=calls, finish=finish, human=human, change=change)


def test_nested_human_and_judge_baselines(case):
    s = case.s
    s.retry.max_attempts = 4  # Human, two Judge decisions, then human rework.
    case.change(A, None)
    case.human(s, "first", ["one"])
    s.step("repair", "repair1")
    case.change(A, b"intermediate")
    case.finish(s, "nested", [(A, "judge")])
    case.change(A, b"regressed")
    third = case.finish(s, "nested2", [(A, "judge"), (A, "extra")])
    assert third.next_stage == "code"
    assert read(s, A) == b"intermediate"
    case.change(A, b"revised")
    case.human(s, "second", ["one", "two"], "contract")
    result = s.step("rework", "repair2")
    assert read(s, A) is None and result.result["outcome"] == "rework"
    assert s.retry.state(A).regressions == 2


@pytest.mark.parametrize("mode", ["progress", "stall", "exhaustion", "mixed"])
def test_action_selection(case, mode):
    s = case.s
    initial = [(A, "one"), (A, "two")]
    if mode == "mixed":
        initial.append((B, "peer"))
    if mode == "exhaustion":
        s.retry.max_attempts = 2
    case.finish(s, "first", initial)
    case.change(A, b"second")
    case.change(B, b"peer change")
    issues = initial[:1] if mode == "progress" else initial[:]
    if mode in ("exhaustion", "mixed"):
        issues.append((A, "new"))
    report = case.finish(s, "second", issues)
    assert read(s, A) == (b"baseline" if mode in ("mixed","exhaustion") else b"second")
    assert read(s, B) == b"peer change"
    if mode == "progress":
        assert report.next_stage == "code"
    else:
        assert report.result["outcome"] == "rework"


class Gate:
    reviewer = replace(READER, model="offline-reviewer", contributor_models=("offline-implementer",))

    def __init__(self):
        self.revoked = False
        self.grants = {}

    def status(self, unit):
        return "active"

    def require(self, request, **kw):
        if request.operation == "integrate":
            assert request.resource == "restore" and request.role == "engine"
            if self.revoked:
                raise Denied("revoked")
            assert kw["consume"] and kw["durable"]
            key = kw["operation_id"]
            assert self.grants.setdefault(key, kw["identity"]) == kw["identity"]


@pytest.mark.parametrize("source,cut", [
    ("final","before"), ("human","commit"), ("final","between"), ("human","receipt")])
def test_reconcile_restore(case, monkeypatch, source, cut):
    import unity_coder.core.local_executor as module
    s = case.s
    first = [(A,"a"), (B,"b")]
    if source == "final":
        case.finish(s, "first", first)
    else:
        case.human(s, "first", ["a"])
        s.step("repair", "repair1")
    for uid in (A,B):
        case.change(uid, b"damage")
    if source == "human":
        case.human(s, "next", ["a","c"])
    gate = Gate()
    s.authority = gate
    stage = "repair" if source == "human" else "final_verify"
    applied = []
    integrate = s.manager.integrate
    write = module.atomic_write
    totals = s.budget.totals()

    def disrupt(*args):
        if cut == "before" or (cut == "between" and applied):
            raise Crash()
        after = integrate(*args)
        applied.append(after)
        if cut == "commit":
            raise Crash()
        return after

    def interrupt(root, path, data):
        if cut == "receipt" and path.endswith("/receipts/retry.json"):
            raise Crash()
        return write(root, path, data)

    with monkeypatch.context() as mp:
        mp.setattr(s.manager, "integrate", disrupt)
        mp.setattr(module, "atomic_write", interrupt)
        with pytest.raises(Crash):
            if source == "human":
                s.step(stage, "retry")
            else:
                case.finish(s, "retry", first + [(A,"c"), (B,"d")])
    calls = list(case.calls)
    recovered = reopen(case.ex, s)
    recovered.authority = gate
    assert recovered.reconcile(stage, "retry").next_stage == "code"
    head = git(s.integration.path,"rev-parse","HEAD")
    assert recovered.reconcile(stage, "retry").next_stage == "code"
    assert git(s.integration.path,"rev-parse","HEAD") == head
    assert len(gate.grants) == 2 and case.calls == calls and s.budget.totals() == totals
    for uid in (A,B):
        assert read(recovered, uid) == b"baseline"
        assert recovered.retry.state(uid).failed_attempts == 2
        assert recovered.retry.state(uid).regressions == 1


@pytest.mark.parametrize("problem", ["legacy", "corrupt", "revoked", "ownership", "conflict"])
def test_unproven_restore_stops(case, problem, monkeypatch):
    s = case.s
    case.finish(s, "first", [(A,"one")])
    case.change(A, b"damaged")
    if problem == "legacy":
        s.state.pop("review_bases", None)
    if problem == "corrupt":
        s.state["review_bases"] = {"final_review": {A: {"revision": "invalid"}}}
    if problem == "revoked":
        s.authority = Gate()
        s.authority.revoked = True
    if problem == "ownership":
        monkeypatch.setattr(type(s.contract), "owner_of", lambda *_: B)
    if problem == "conflict":
        original = s.workers.final_review

        def drift(*args):
            result = original(*args)
            case.change(A, b"foreign")
            return result

        s.workers.final_review = drift
    with pytest.raises(ValueError):
        case.finish(s, "second", [(A,"one"),(A,"two")])
    assert read(s,A) == (b"foreign" if problem == "conflict" else b"damaged")
    assert read(s,B) == b"baseline"

