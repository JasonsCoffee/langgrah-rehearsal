"""Keep historical timings immutable while applying the revised Asus limit."""
import pytest

from test_framework_test_execution import runner


def trial(number: int, elapsed: int) -> dict:
    return dict(attempt=number, run=str(number), elapsed_ns=elapsed, passed=True,
                pin="source", config="fixed", policy="asus-20m-v2")


@pytest.mark.parametrize("n", [1, 2])
def test_inclusive_boundary(runner, n):
    pair = [trial(1, 1), trial(2, 1)]
    pair[n - 1]["elapsed_ns"] = 1_200_000_000_000
    runner.check_pair(*pair)
    pair[n - 1]["elapsed_ns"] += 1
    with pytest.raises(ValueError):
        runner.check_pair(*pair)


def test_revised_policy_only_for_matching_new_trials(runner):
    a = trial(1, 1)
    b = trial(2, 1)
    for changed in (dict(policy="unknown"), dict(policy=None), dict(elapsed_ns=True),
                    dict(elapsed_ns=0), dict(passed=False)):
        with pytest.raises(ValueError):
            runner.check_pair(a, {**b, **changed})
    with pytest.raises(ValueError):
        runner.check_pair({**a, "policy": "unknown"}, {**b, "policy": "unknown"})
    b.pop("policy")
    with pytest.raises(ValueError):
        runner.check_pair(a, b)
    a.pop("policy")
    runner.check_pair(a, b)
    with pytest.raises(ValueError):
        runner.check_pair(a, {**b, "elapsed_ns": 900_000_000_000})

