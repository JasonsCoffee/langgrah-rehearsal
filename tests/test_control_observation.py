import json

from control_fixture import (CHANGE, FIRST, SECOND, ask, bundle, cli_request, expansion,
                             inventory, local, project, rig, workspace)


def test_reads_leave_worker_and_files_unchanged(rig):
    exe = rig.executor
    exe.budget.protect_final(500, 100, judge_calls=1)
    exe.budget.reserve("held", FIRST, 1000, 100, role="coder", stage="green")
    exe.progress.publish("code", units={FIRST: "working"})
    rig.active = True
    before = inventory(exe.root)
    for op in ("status", "usage", "contract"):
        response = ask(rig, op)
        assert response == cli_request(rig, op)
        assert response["state"] == "running" and response["next_action"] == "observe"
        assert response["revision"] == exe.contract.sha256
        assert "do-not-disclose" not in json.dumps(response)
    assert response["contract"]["units"] and response["contract"]["version"] == 1
    usage = ask(rig, "usage")["usage"]
    assert usage["resources"]["input"]["active"] == 1000
    assert usage["resources"]["input"]["spendable"] == 98500
    assert usage["provider_quota"] is None
    exe.lease.assert_held()
    assert before == inventory(exe.root) and not rig.effects and not rig.workers.calls


def test_missing_or_inconsistent_usage(rig):
    from unity_coder.core.execution_ledger import PATH
    path = rig.executor.root / PATH
    path.write_bytes(b"bad")
    result = ask(rig, "usage")
    assert result["state"] == "blocked" and result["remedy"]
    assert path.read_bytes() == b"bad" and not rig.effects


def test_stale_heartbeat_is_not_completion(rig):
    exe = rig.executor
    exe.progress.publish("code", units={})
    path = exe.root / exe.prefix / "progress.jsonl"
    row = json.loads(path.read_bytes())
    row["heartbeat_utc"] = "2001-01-01T00:00:00+00:00"
    path.write_text(json.dumps(row) + "\n")
    rig.active = True
    response = ask(rig, "status")
    assert response["state"] == "waiting" and response["next_action"] == "reconcile"
    assert not rig.effects
