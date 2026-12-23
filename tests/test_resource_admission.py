from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest

from scheduling_fixture import HEAVY, LIMITS, RESPONSE_LIMIT, WORK, Host


@pytest.mark.parametrize("dimension", LIMITS)
def test_capacity_bound(tmp_path, dimension):
    from unity_coder.core.resource_admission import Deferred, Pool

    host = Host(tmp_path)
    demand = {dimension: LIMITS[dimension] + 1}
    with pytest.raises(Deferred, match=dimension):
        host.pool.acquire("import", demand)
    assert host.pool.used() == {}


def test_headroom_resume_and_interactivity(tmp_path):
    from unity_coder.core.resource_admission import Deferred, Pool

    host = Host(tmp_path)
    claim = host.pool.acquire("import", HEAVY)
    with pytest.raises(Deferred, match="memory"):
        host.peer.acquire("render", HEAVY)
    assert host.interactive() <= RESPONSE_LIMIT
    host.pool.release(claim)
    host.free["memory"] = 6
    with pytest.raises(Deferred, match="memory"):
        host.peer.acquire("render", HEAVY)
    host.free["memory"] = 10
    host.peer.release(host.peer.acquire("render", HEAVY))
    assert not host.pool.used()


def test_one_winner_and_crash(tmp_path):
    from unity_coder.core.resource_admission import Deferred, Pool

    host = Host(tmp_path)
    host.free["slots"] = 1
    start = Barrier(2)

    def contend(pair):
        pool, key = pair
        start.wait(timeout=5)
        try:
            return pool.acquire(key, WORK)
        except Deferred:
            return None

    with ThreadPoolExecutor(2) as workers:
        results = list(workers.map(contend, [(host.pool, "a"), (host.peer, "b")]))
    winner, = [x for x in results if x is not None]
    restarted = Pool(tmp_path, lambda: host.free.copy(), dict(memory=2))
    assert restarted.used()["slots"] == 1
    with pytest.raises(Deferred):
        restarted.acquire(winner.key, WORK)
    with pytest.raises(Deferred):
        restarted.reconcile(winner.key, lambda claim: False)
    assert restarted.used()["quota"] == 1
    restarted.reconcile(winner.key, lambda claim: claim == winner)
    new = restarted.acquire(winner.key, WORK)
    with pytest.raises(Deferred):
        restarted.release(winner)
    restarted.release(new)
    assert not host.models and not restarted.used()


def test_recheck_quota_and_authority_before_invocation(tmp_path):
    from unity_coder.core.resource_admission import Deferred, Pool

    host = Host(tmp_path)
    scheduler = host.schedule()
    for change in ("quota", "owner"):
        host.free.update(LIMITS)
        with pytest.raises(Deferred, match=change):
            with scheduler.reserve(("A",), "green", "rev", "op") as check:
                if change == "quota":
                    host.free["quota"] = 0
                else:
                    host.denials["A"] = "owner"
                check()
                host.models.append("A")
        assert host.models == [] and not host.pool.used()
