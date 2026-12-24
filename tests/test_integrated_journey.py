"""Independent full journey and target measurement controls."""
import pytest

from test_integrated_comparison import profile


def trace(host, locale):
    p = profile()["journey"]
    run = host + locale
    base = 31 + 10 * ["liveen", "livede", "playeren", "playerde"].index(run)
    return [dict(host=host, locale=locale, step=step, pid=base + int(i == 4),
                 run=run, store=run, initial="rest", event=run+str(i),
                 session=run+str(int(i == 4)), delivered=True,
                 pending=p["pending"][i], confirmed=p["confirmed"][i], display=p["display"][i],
                 candidate="fixed", build=host+"-build", method="pointer")
            for i, step in enumerate(p["steps"])]


@pytest.mark.parametrize("index,field,bad", [
    (0, "pending", None), (1, "confirmed", "rest"), (2, "delivered", False),
    (3, "display", "rest"), (4, "confirmed", "rest"), (4, "pid", 31),
    (4, "session", "liveen0"), (0, "initial", "wave"), (2, "store", "livede"),
    (2, "event", "liveen1"), (0, "run", "prior"), (2, "method", "handler"), (3, "build", "other"),
    (1, "candidate", "prior"), (0, "locale", "foreign")])
def test_require_complete_input_and_state(index, field, bad):
    from unity_coder.core.integrated_journey import journeys
    p = profile()
    rows = [row for host in p["hosts"] for lang in p["locales"] for row in trace(host, lang)]
    builds = {host: host+"-build" for host in p["hosts"]}
    p["launches"] = {h+l: dict(run=h+l, store=h+l, sessions=[h+l+"0", h+l+"1"],
                                 events=[h+l+str(i) for i in range(5)])
                     for h in p["hosts"] for l in p["locales"]}
    assert journeys(p, "fixed", builds, rows) == []
    assert journeys(p, "fixed", builds, rows[1:])
    assert journeys(p, "fixed", builds, [rows[0], *rows])
    assert journeys(p, "fixed", builds, rows[:10])
    rows[index][field] = bad
    assert journeys(p, "fixed", builds, rows)


def test_performance_uses_nearest_rank_and_all_runs():
    from unity_coder.core.integrated_journey import performance
    p = profile()["performance"]
    count = p["frames"]
    clean = [16.] * count
    for host in ("player", "live"):
        result = performance(p, host, [clean, clean])
        assert result["passed"] and result["p95"] == [16., 16.]
        limit = p["ceiling"][host]
        noisy = [limit] * (count-9) + [100.] * 9
        assert performance(p, host, [clean, noisy])["passed"]
        noisy[0] = 100.
        assert not performance(p, host, [noisy, clean])["passed"]
        for bad in ([clean], [clean, clean[:-1]], [clean, [float("inf")]*count],
                    [clean, [0]*count], [clean, [True]*count]):
            with pytest.raises(ValueError):
                performance(p, host, bad)


def test_timing_identity():
    from unity_coder.core.integrated_journey import measured
    p = profile()["performance"]
    expected = dict(p, host="live", build="build", candidate="rev", session="run",
                    trial="normal", capture=False)
    actual = dict(expected, samples=[[16]*180, [16]*180])
    assert measured(p, expected, actual)["passed"]
    for key in ("device", "build", "workload", "session", "trial", "warmup", "capture"):
        with pytest.raises(ValueError):
            measured(p, expected, actual | {key: "other"})
