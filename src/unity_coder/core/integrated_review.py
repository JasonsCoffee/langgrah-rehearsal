"""Read-only quality ranking, observation windows and scoped decision checks."""
from math import isfinite


def assess(rubric: dict, scores: dict, failures: list[str]) -> dict:
    weights = rubric["weights"]
    if (scores.keys() != weights.keys() or any(type(v) not in (float, int) or not isfinite(v)
            or not rubric["minimum"] <= v <= rubric["maximum"] for v in scores.values())):
        raise ValueError("Incomplete or invalid assessment")
    return dict(score=sum(weights[k]*v for k, v in scores.items()), eligible=not failures,
                blocking=list(failures))


def admit(info: dict, contributors: list[tuple[str, str, str]], evidence: str) -> bool:
    if (not contributors or info.get("authorized") is not True or info.get("read_only") is not True
            or not evidence or info.get("evidence") != evidence):
        return False
    return all(info.get(k, "").strip() and all(info[k].strip().casefold() != c[i].strip().casefold()
               for c in contributors) for i, k in enumerate(("reviewer", "session", "model")))


def metrics(findings: list[dict], attempts: list[dict], *, window: str = "",
            escaped: int | None = None, known: int | None = None) -> dict:
    unique = {}
    for item in findings:
        key = tuple(item[k] for k in ("requirement", "revision", "unit", "evidence"))
        if unique.setdefault(key, item) != item:
            raise ValueError("Reconcile conflicting dispositions")
    items = list(unique.values())
    count = {k: sum(item["disposition"] == k for item in items)
             for k in ("pending", "advisory", "upheld", "disputed")}
    decided = count["upheld"]+count["disputed"]
    assessed = [item for item in items if type(item["actionable"]) is bool]
    result = dict(calls=len(attempts), failed=sum(a["outcome"] == "failed" for a in attempts),
                  escaped=None, window=window or None, pending=count["pending"], advisory=count["advisory"])
    for key in ("upheld", "disputed"):
        result[key] = [count[key], decided] if decided else None
    result["duplicates"] = [len(findings)-len(items), len(findings)] if findings else None
    result["actionable"] = [sum(i["actionable"] for i in assessed), len(assessed)] if assessed else None
    if window and known is not None and escaped is not None:
        if not 0 <= escaped <= known:
            raise ValueError("Invalid follow-up counts")
        if known:
            result["escaped"] = [escaped, known]
    for key in ("tokens", "elapsed", "cost"):
        values = [row.get(key) for row in attempts]
        result[key] = sum(values) if values and None not in values else None
    return result


def accepted(scope: dict, votes: dict, effect: str) -> bool:
    """The trusted host supplies the current authorized owner, grant and evidence."""
    if (effect != "complete" or scope.get("eligible") is not True
            or any(not scope.get(k) for k in ("owner", "grant", "candidate", "evidence", "rubric"))
            or set(votes) != {"behavior", "visual"}):
        return False
    return (len({v.get("id") for v in votes.values()}) == 2
            and all(v.get("id") and v.get("approved") is True and v.get("kind") == k
                    and all(v.get(key) == value for key, value in scope.items())
                    for k, v in votes.items()))
