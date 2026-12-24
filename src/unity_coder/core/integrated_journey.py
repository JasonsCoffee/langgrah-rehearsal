"""Check complete input traces and independently measured timing windows."""
from math import ceil
from .integrated_comparison import number


def journeys(profile: dict, candidate: str, builds: dict, rows: list[dict]) -> list[str]:
    spec = profile["journey"]
    failures = []
    used = set()
    expected = [(h, l) for h in profile["hosts"] for l in profile["locales"]]
    if len(rows) != len(expected)*len(spec["steps"]):
        failures.append("missing or extra steps")
    for host, locale in expected:
        key = host+locale
        launch = profile["launches"][key]
        trace = [row for row in rows if row.get("host") == host and row.get("locale") == locale]
        ids = [*launch["sessions"], *launch["events"]]
        if (len(trace) != len(spec["steps"]) or len(set(launch["sessions"])) != 2
                or len(set(launch["events"])) != len(spec["steps"])
                or used.intersection(ids) or any(not v for v in ids)):
            failures.append(key+" missing or reused input")
            continue
        used.update(ids)
        first = trace[0].get("pid")
        for i, (step, row) in enumerate(zip(spec["steps"], trace, strict=True)):
            restart = step == "restart"
            required = dict(build=builds[host], candidate=candidate, step=step, method="pointer",
                            initial=spec["initial"], session=launch["sessions"][int(restart)],
                            store=launch["store"], run=launch["run"], event=launch["events"][i],
                            **{k: spec[k][i] for k in ("pending", "confirmed", "display")})
            if (row.get("delivered") is not True or type(row.get("pid")) is not int or row["pid"] <= 0
                    or (row["pid"] == first) == restart
                    or any(k not in row or row[k] != v for k, v in required.items())):
                failures.append(f"{key} {i} {step}")
    return failures


def performance(policy: dict, host: str, runs: list[list[float]]) -> dict:
    limit = policy["ceiling"][host]
    if len(runs) != policy["repeats"]:
        raise ValueError("Wrong run count")
    values = []
    for run in runs:
        if len(run) != policy["frames"] or any(not number(t) or t <= 0 for t in run):
            raise ValueError("Invalid timing window")
        values.append(sorted(run)[ceil(len(run)*policy["percentile"]/100)-1])
    return dict(p95=values, passed=max(values) <= limit, limit=limit, units=policy["units"],
                samples=policy["frames"], device=policy["device"], workload=policy["workload"])


def measured(policy: dict, expected: dict, actual: dict) -> dict:
    if (expected.get("capture") is not False or any(expected.get(k) != v for k, v in policy.items())
            or any(not expected.get(k) for k in ("build", "candidate", "session", "trial", "host"))
            or {k:v for k,v in actual.items() if k != "samples"} != expected):
        raise ValueError("Foreign workload")
    return performance(policy, expected["host"], actual["samples"])
