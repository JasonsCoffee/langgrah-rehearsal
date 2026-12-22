import json
import pytest
from test_contracts import bundle
from test_antigravity import backend, events
from worker_context_probe import F, EXPECTED, RAW, digest, measure, workers, repair, job


def test_matched_repair(bundle):
    samples = [(measure(bundle, False), measure(bundle, True)) for _ in range(F["runs"])]
    print(json.dumps(samples[0]))
    assert len(samples) == 3 and all(pair == samples[0] for pair in samples)
    for broad, local in samples:
        assert broad["marker"] and not local["marker"]
        assert local["input"] < broad["input"] == 3713
        assert local["output"] < broad["output"] == 1751
        for row in (broad,local):
            assert row["version"] == 1 and row["original"] == digest(RAW)
            assert row["result"] == digest(EXPECTED)


def test_unsupported_and_ceiling(bundle):
    for enabled,target in [(False,500),(True,50001),(True,4001)]:
        w,u,c = workers(bundle,True)
        c.client.compact = enabled
        w.scope_for = lambda *args: job(bundle,target=target)
        with pytest.raises(ValueError):
            repair(w,u)
        assert not c.prompts


def test_advisory_accounting(tmp_path,monkeypatch):
    from unity_coder.core.worker_context import cache_savings
    assert cache_savings(None) is None and cache_savings({"cache_read_tokens":20}) is None
    client,calls,ledger,seen = backend(tmp_path,monkeypatch)
    assert client.reserve_input("test") >= 16384
    with pytest.raises(ValueError):
        calls.generate("large","A","x"*120000,max_output_tokens=50)
    assert not any("--json-schema" in args for args,_ in seen)
    client,calls,ledger,seen = backend(tmp_path/"second",monkeypatch)
    with pytest.raises(ValueError):
        calls.generate("small","A","test",max_output_tokens=50)
    assert ledger.totals() == (11000,90)
    with pytest.raises(ValueError):
        calls.generate("small","A","test",max_output_tokens=50)
    assert len(seen) == 3


@pytest.mark.parametrize("compact",[False,True])
def test_equal_blocking_gates(bundle,compact):
    from dataclasses import replace
    from test_verification import verification
    from unity_coder.core.verification import VerificationLadder
    from fakes import FakeAdapter, FakeTransport
    from worker_context_probe import PATH, UnityAdapter
    contract, req, _, root = verification.__wrapped__(bundle)
    w,u,c = workers(bundle,compact)
    patch = repair(w,u)
    assert not UnityAdapter().parse_check(patch.files)
    assert not UnityAdapter().check_interfaces(patch.files,u.interfaces)
    adapter, transport = FakeAdapter(), FakeTransport()
    for full in (False,True):
        result = VerificationLadder(adapter,transport).verify(
            replace(req,full_suite=full,candidate_revision=digest(patch.files[PATH])),
            contract,root,{u.id:patch.files},{PATH:patch.files[PATH].decode()})
        assert result.status == "passed" and result.full_suite_verified == full
    assert transport.calls == ["compile","tests"]*2
    w.judge_calls.reply = json.dumps(dict(summary="checked", findings=[],
        tasks={link.task_ref:"covered" for link in contract.task_links}))
    assert not w.final_review(result,{PATH:EXPECTED.decode()},"review")["verdict"]["findings"]
    assert len(w.judge_calls.prompts)==1

