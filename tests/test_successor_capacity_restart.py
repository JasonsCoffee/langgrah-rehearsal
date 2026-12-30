"""Publication, stale writers and process races using disposable state."""
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing

import pytest

from test_ai_models import config, response
from test_successor_capacity import book, commit, held, history, preview
from unity_coder.core import execution_ledger as ledger
from unity_coder.core.ai_models import ModelClient, load_ai_config
from unity_coder.core.model_calls import ModelCalls


def reopen(root):
    b = book(root)
    with held(b) as lease:
        b.recover(lease)
    return b.report()["resources"]["calls"]["spendable"]


def race(root, barrier, plan):
    barrier.wait(timeout=45)
    try:
        if plan:
            commit(book(root), plan)
        else:
            book(root, "first").reserve("race", "A", 2, 1, role="coder")
    except ValueError:
        return False
    return True


def test_race(tmp_path):
    plan = preview(history(tmp_path))
    ctx = multiprocessing.get_context("spawn")
    with ctx.Manager() as manager, ProcessPoolExecutor(2, mp_context=ctx) as pool:
        gate = manager.Barrier(2)
        results = [pool.submit(race, tmp_path, gate, option) for option in (plan, None)]
        assert sum(r.result() for r in results) == 1


@pytest.mark.parametrize("cut", ["before", "mirror", "after"])
def test_restart(tmp_path, monkeypatch, cut):
    b = history(tmp_path)
    plan = preview(b)
    write = ledger.atomic_write
    def interrupt(root, path, raw):
        if path == ledger.PATH:
            pending = "pending" in json.loads(raw)["data"]
            if (pending and cut == "before") or (not pending and cut == "after"):
                raise OSError("cut")
        elif path == b.path and cut == "mirror":
            raise OSError("cut")
        write(root, path, raw)
    with monkeypatch.context() as patch:
        patch.setattr(ledger, "atomic_write", interrupt)
        with pytest.raises(OSError, match="cut"):
            commit(b, plan)
    for _ in range(2):
        with ProcessPoolExecutor(1, mp_context=multiprocessing.get_context("spawn")) as pool:
            assert pool.submit(reopen, tmp_path).result() == (1 if cut == "before" else 6)
    commit(b, plan)
    snap = (tmp_path / ledger.PATH).read_bytes()
    commit(b, plan)
    with pytest.raises(ValueError):
        commit(b, dict(plan, judge=9))
    assert (tmp_path / ledger.PATH).read_bytes() == snap
    assert json.loads(snap)["version"] != 1
    assert len(b.report()["handoffs"]) == 1


def test_old_process(tmp_path):
    b = history(tmp_path)
    src = book(tmp_path, "first")
    sent = []
    client = ModelClient(load_ai_config(config(tmp_path)).coder,
                         transport=lambda *_: sent.append(1) or response())
    model = ModelCalls(client, src, "first")
    commit(b, preview(b))
    with pytest.raises(ValueError):
        model.generate("old", "A", "prompt", max_output_tokens=64)
    with pytest.raises(ValueError):
        src.reserve("again", "A", 1, 1, role="coder")
    with pytest.raises(ValueError):
        src.dispatch("0")
    with held(src) as lease, pytest.raises(ValueError):
        src.recover(lease)
    assert not sent


def test_missing_projection(tmp_path):
    b = history(tmp_path)
    plan = preview(b)
    (tmp_path / book(tmp_path, "second").path).unlink()
    with pytest.raises(ValueError):
        commit(b, plan)
