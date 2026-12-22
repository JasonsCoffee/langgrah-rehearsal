import json
import pytest
from test_contracts import bundle
from test_executor_graph import executor


def test_compatibility(executor):
    from unity_coder.core.resume import inspect_checkpoint
    worker, services, _ = executor
    worker.advance("prepare")
    path = worker.root / worker.path
    raw = path.read_bytes()
    for payload, status in [(raw,"current"), (b"{","corrupt"),
                            (b'{"format_version":900}',"unsupported"),
                            (b'{"format_version":0}',"archival")]:
        copy = worker.root / "copy.json"
        copy.write_bytes(payload)
        assert inspect_checkpoint(copy, worker.run_id, worker.contract) == status
        assert copy.read_bytes() == payload and path.read_bytes() == raw
    assert inspect_checkpoint(path,"other",worker.contract) == "mismatch"
    assert len(services.calls) == 1


def test_stale_approval_and_corrupt_records(executor):
    from unity_coder.core.resume import run_worker
    worker, services, _ = executor
    worker.advance("prepare")
    path = worker.root / worker.path
    doc = json.loads(path.read_bytes())
    for field,value in [("contract_sha256","other"),("format_version",9),("stage","finalize")]:
        raw = json.dumps(dict(doc, **{field:value})).encode()
        path.write_bytes(raw)
        assert run_worker(worker,authorize=lambda _:True)["state"] == "waiting"
        assert path.read_bytes() == raw and len(services.calls)==1
