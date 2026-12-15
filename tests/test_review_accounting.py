"""Exercise contract-wide Judge usage through actual paid-call accounting."""
import json

import pytest

from test_ai_models import config, response
from test_contracts import bundle
from test_final_review import result
from test_local_executor import local, run
from test_model_coding_workers import Calls
from test_workspaces import workspace
from unity_coder.core.ai_models import ModelClient, ModelError, load_ai_config
from unity_coder.core.budget import BudgetExhausted, BudgetLedger
from unity_coder.core.coding_workers import ModelCodingWorkers
from unity_coder.core.model_calls import ModelCalls


def test_final_judge_uses_real_graph_and_shared_ledger(local, tmp_path):
    executor, services, _, _, _, review = local
    seen = []

    def send(*args):
        seen.append(args)
        reply = response()
        reply["choices"][0]["message"]["content"] = result()
        return reply

    judge = ModelClient(load_ai_config(config(tmp_path)).judge, transport=send)
    ledger = executor.budget
    calls = ModelCalls(judge, ledger, executor.run_id)
    workers = ModelCodingWorkers(services.contract, Calls("coder", "worker", ""), calls,
                                 max_output_tokens=512)
    services.workers.final_review = workers.final_review
    assert run(executor)["outcome"] == "awaiting_human_review"
    assert review.state()["decision"] == "pending"
    assert len(seen) == 1 and ledger.totals() == (8, 2)
    assert all(ledger.unit_totals(u.id) == (0, 0) for u in services.contract.units)


def test_review_scope_replay_cycle_and_limits(tmp_path):
    seen = []
    client = ModelClient(load_ai_config(config(tmp_path)).judge,
                         transport=lambda *args: seen.append(1) or response())
    ledger = BudgetLedger(tmp_path, "check", input_limit=10000, output_limit=100,
                          max_cycles=2, max_added_units=1)
    units = {"final-review": ("final-review",)}
    ledger.begin_cycle(1, "first", units)
    calls = ModelCalls(client, ledger, "check")
    op = "final-review-v1-step6-final_verify"
    for _ in range(2):
        calls.generate(op, None, "Review", max_output_tokens=64)
    assert len(seen) == 1 and ledger.totals() == (8, 2)
    assert ledger.unit_totals("final-review") == (0, 0)
    assert json.loads((tmp_path / ledger.path).read_bytes())["calls"][op]["unit"] is None
    with pytest.raises(ModelError):
        calls.generate(op, None, "Different", max_output_tokens=64)
    ledger.begin_cycle(2, "second", units)
    with pytest.raises(ValueError):
        calls.generate("final-review-v1-step7-final_verify", None, "Review", max_output_tokens=64)
    ledger.reserve("coding", "final-review", 10, 35)
    with pytest.raises(BudgetExhausted):
        calls.generate("final-review-v2-step7-final_verify", None, "Review", max_output_tokens=64)
    assert len(seen) == 1 and ledger.totals() == (18, 37)


@pytest.mark.parametrize("role,unit,op", [
    ("coder", None, "final-review-v1-step6-final_verify"),
    ("judge", None, "unrelated"),
    ("judge", "unknown", "final-review-v1-step6-final_verify"),
])
def test_invalid_review_scope_cannot_dispatch(tmp_path, role, unit, op):
    ledger = BudgetLedger(tmp_path, "check", input_limit=10000, output_limit=100,
                          max_cycles=1, max_added_units=1)
    ledger.begin_cycle(1, "first", {"A": ("A",)})
    settings = load_ai_config(config(tmp_path))
    client = ModelClient(getattr(settings, role), transport=lambda *args: pytest.fail("dispatched"))
    with pytest.raises(ValueError):
        ModelCalls(client, ledger, "check").generate(op, unit, "Review", max_output_tokens=64)
    assert ledger.totals() == (0, 0)
