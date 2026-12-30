"""Read-only cross-run assessment. Host resolves evidence and authority."""
from collections.abc import Callable
from graphlib import TopologicalSorter
from hashlib import sha256
import re

from .execution_ledger import RESOURCES, digest, encode


def require(ok: bool, reason: str) -> None:
    if not ok:
        raise ValueError(reason)


def inventory(matrix: str) -> dict[str, dict]:
    """Check forward and inverse relations before evaluating dependencies."""
    rows = {}
    forward = {}
    for line in matrix.splitlines():
        if not line.startswith("| ["):
            continue
        cells = [part.strip() for part in line.split("|")[1:-1]]
        key = cells[0].split("]")[0][1:].split()[0]
        require(key not in rows, f"Duplicate {key}")
        if "-" in key:
            require(len(cells) == 7 and cells[-1] in ("Offline", "Live", "Review"), key)
            forward[key] = cells[1].split(", ") + cells[2].split(", ")
            method, links = cells[-1], cells[3]
        else:
            method, links = "Assessment", cells[-1]
        needs = re.findall(r"\[([A-Z]+-\d{3})\]", links)
        require(len(needs) == len(set(needs)) and (bool(needs) or links == "—"), key)
        rows[key] = dict(method=method, needs=needs)
    owners = {f"Q{i}" for i in range(1, 13)}
    owners.update(f"{letter}{i}" for letter, n in zip("ABCDEFGHIJ", (4,4,4,4,5,6,4,3,3,4))
                  for i in range(1, n+1))
    require(len(forward) == 69 and rows.keys() - forward.keys() == owners, "Incomplete inventory")
    for key, ids in forward.items():
        require(set(ids) <= owners and len(ids) == len(set(ids)), key)
    for key, row in rows.items():
        require(set(row["needs"]) <= forward.keys(), key)
        if key in owners:
            require({k for k, links in forward.items() if key in links} == set(row["needs"]),
                    f"Inverse mismatch {key}")
    order = TopologicalSorter({k: v["needs"] for k, v in rows.items()})
    return {key: rows[key] for key in order.static_order()}


def coverage(rows: dict, records: dict, candidate: str, resolve: Callable[[str], bytes | None],
             excluded: Callable[[str], bool]) -> dict[str, str]:
    require(records.keys() <= rows.keys() and bool(candidate), "Wrong assessment scope")
    results = {}
    for key, row in rows.items():
        item = records.get(key, {})
        status = item.get("status")
        valid = (item.get("candidate") == candidate and item.get("method") == row["method"]
                 and all(item.get(k) for k in ("locator", "command", "observed", "expected",
                                               "policy", "inputs", "environment"))
                 and "cost" in item)
        try:
            data = resolve(item["locator"]) if valid else None
        except (OSError, ValueError, KeyError):
            data = None
        if (not isinstance(data, bytes) or not data or sha256(data).hexdigest() != item.get("digest")
                or status not in ("PASS", "FAIL", "BLOCKED", "INCONCLUSIVE", "NOT_APPLICABLE")
                or (status == "NOT_APPLICABLE" and not excluded(key))
                or (status == "PASS" and any(results[k] not in ("PASS", "NOT_APPLICABLE")
                                             for k in row["needs"]))):
            status = "BLOCKED"
        results[key] = status
    return results


def compare(reference: dict, measured: dict, protocol: dict) -> dict:
    """The frozen compatibility experiment permits runtime substitution only."""
    expected = protocol["expected"]
    require(set(expected) == {"clean", "repair", "oversized", "interrupted", "visual"},
            "Incomplete experiment")
    for side, report in (("reference", reference), ("candidate", measured)):
        require(report.get("missing") == [] and "provider_receipts" in report
                and report["provider_receipts"] is None, f"{side} evidence gap")
        cases = report.get("simulated", {})
        require(cases.keys() == expected.keys(), f"{side} workload mismatch")
        for key, outcome in expected.items():
            require(encode(cases[key]) == encode(outcome), f"{side} drift in {key}")
    return dict(pairs={k: [reference["simulated"][k], measured["simulated"][k]] for k in expected},
                samples_per_case=1, variation=None, units="simulated bytes and reservation units",
                limitations="Single pair per case. Does not measure provider usage or live approval.")


def reconcile(reports: list[dict], accepted: set[str]) -> dict:
    """Expect a complete feature snapshot per ledger. Never sum overlapping snapshots."""
    features = {}
    entries = {}
    states = ("actual", "active", "unknown")
    totals = {resource: dict.fromkeys(states, 0) for resource in RESOURCES}
    metrics = {k: 0 for k in ("cache", "reasoning", "repeated_context", "media", "compute",
                               "charges", "elapsed", "interventions", "first_pass", "revisions",
                               "escaped_defects")}
    for report in reports:
        keys = {entry.get("feature") for entry in report["entries"]}
        require(len(keys) == 1 and all(keys), "Expected a single feature ledger")
        feature = keys.pop()
        if feature in features:
            require(features[feature] == digest(report), "Conflicting feature snapshots")
            continue
        features[feature] = digest(report)
        counts = {resource: dict.fromkeys(states, 0) for resource in RESOURCES}
        for entry in report["entries"]:
            require(all(entry.get(k) for k in ("run", "operation", "contract", "feature",
                                                "stage", "attempt", "role", "outcome"))
                    and "unit" in entry and entry.get("status") in states, "Missing attribution")
            key = (entry["run"], entry["operation"])
            if key in entries:
                require(encode(entries[key]) == encode(entry), "Conflicting request")
                continue
            entries[key] = entry
            for resource in RESOURCES:
                n = entry["amounts"][resource]
                require(type(n) is int and n >= 0, "Invalid resource quantity")
                counts[resource][entry["status"]] += n
        for resource, amounts in counts.items():
            for state, n in amounts.items():
                require(report["resources"][resource][state] == n, "Ledger mismatch")
                totals[resource][state] += n
        for field, prior in metrics.items():
            value = report["metrics"].get(field)
            metrics[field] = None if prior is None or value is None else prior + value
    require(bool(features) and accepted <= features.keys(), "Unknown acceptance")
    review = [e for e in entries.values() if e["role"] == "judge" and e["status"] == "actual"]
    metrics["review_share"] = {
        r: sum(e["amounts"][r] for e in review) / t["actual"] if t["actual"] else None
        for r, t in totals.items()}
    settled = not any(t["active"] or t["unknown"] for t in totals.values())
    cost = {r: t["actual"]/len(accepted) for r, t in totals.items()} if accepted and settled else None
    return dict(resources=totals, entries=list(entries.values()), metrics=metrics,
                accepted_features=len(accepted), cost_per_feature=cost)


def assessment_feature(record: dict) -> str:
    """Resolve an accounting criterion only through the verified contract's task links."""
    proof = record["proof"]
    default = "feature/" + proof["change"]
    links = record.get("lineage")
    binding = record.get("feature_binding")
    if not links or links[0].get("feature") == default:
        require(binding is None, "Unexpected lineage binding")
        return default

    reason = "Invalid lineage feature binding"
    feature = links[0].get("feature")
    require(isinstance(feature, str) and feature.startswith("feature/")
            and isinstance(binding, dict) and binding.get("contract") == proof["contract"]
            and isinstance(binding.get("trace"), dict), reason)
    criterion = feature.removeprefix("feature/")
    trace = binding["trace"].get(criterion)
    require(criterion and isinstance(trace, dict) and trace.get("anchor") == criterion, reason)
    require(isinstance(proof.get("links"), list) and isinstance(proof.get("tasks"), dict)
            and all(isinstance(row, dict) and isinstance(row.get("criteria"), list)
                    for row in proof["links"]), reason)
    matches = [row for row in proof["links"] if criterion in row["criteria"]]
    require(len(matches) == 1 and matches[0]["criteria"].count(criterion) == 1, reason)
    task = matches[0].get("task_ref")
    require(isinstance(task, str) and task in proof["tasks"] and task.startswith(proof["change"] + ":")
            and trace.get("task") == task and trace.get("units")
            and trace["units"] == matches[0].get("unit_ids"), reason)
    return feature


def _lineage(record: dict, origin: str, proof: dict) -> None:
    links = record.get("lineage", [])
    if origin == proof["run_id"]:
        require(links == [], "Unexpected lineage for a single run")
        return

    feature = assessment_feature(record)
    version = proof.get("contract_version")
    require(isinstance(links, list) and links and type(version) is int
            and len(links) < version, "Missing or excessive lineage")
    seen = {origin}
    parent = origin
    previous = None
    for index, link in enumerate(links):
        reason = f"Invalid lineage at transition {index + 1}"
        require(isinstance(link, dict), reason)
        revision = link.get("revision")
        target = link.get("target")
        require(isinstance(target, str) and target and target not in seen
                and link.get("source") == parent
                and type(link.get("version")) is int
                and link["version"] == version - len(links) + index + 1
                and link.get("project") and link["project"] == links[0]["project"]
                and link.get("feature") == feature
                and all(isinstance(link.get(k), str) and re.fullmatch("[0-9a-f]{64}", link[k])
                        for k in ("previous", "contract", "snapshot", "seed", "handoff", "owner"))
                and link["previous"] != link["contract"]
                and isinstance(revision, dict)
                and all(revision.get(k) for k in ("parent", "candidate", "request", "invalidated"))
                and revision["parent"] != revision["candidate"], reason)
        if previous:
            require(previous["contract"] == link["previous"]
                    and previous["revision"]["candidate"] == revision["parent"], reason)
        seen.add(target)
        parent, previous = target, link
    require(parent == proof["run_id"] and links[-1]["contract"] == proof["contract"]
            and links[-1]["revision"] == record["revision"], "Wrong lineage tip")


def journey(record: dict) -> str:
    """Check normalized observations from a trusted checkpoint and reopened host."""
    before, resumed = record["before"], record["resumed"]
    proof, revision = record["proof"], record["revision"]
    require(before["checkpoint"] and isinstance(before["settled"], list)
            and before["settled"] and all(isinstance(op, str) and op for op in before["settled"])
            and before["holds"] == []
            and len(set(before["settled"])) == len(before["settled"])
            and encode(before) == encode(resumed) and before["run"],
            "Unreconciled restart")
    _lineage(record, before["run"], proof)
    scope = proof["playable"]["scope"]
    require(revision["request"] and revision["invalidated"] and revision["parent"]
            and revision["parent"] != revision["candidate"] and scope["run"] == proof["run_id"]
            and revision["candidate"] == proof["approved_parent"] == scope["candidate"]
            and scope["build"] and scope["evidence"], "Review lineage mismatch")
    head = proof["completion"]
    require(head and head != scope["candidate"] and record["observed"] == [head, head]
            and len(record["transfers"]) == 1, "Unproven feature transfer")
    transfer = record["transfers"][0]
    require(transfer["completion"] == head and transfer["proof"] == proof["pin"]
            and transfer["run"] == proof["run_id"] and transfer["archive"] == record["archive"]
            and transfer["contract"] == proof["contract"] and transfer["action"] == "transfer"
            and transfer["witness"] == "refs/rehearsal/delivery/" + transfer["operation"],
            "Wrong transfer receipt")
    return head


def accepted_report(report: dict, decision: Callable[[str], bool]) -> bool:
    """Final gate for an already reconciled assessment. Never issues a mandate."""
    return bool(report["candidate"] and report["rows"]
                and all(state in ("PASS", "NOT_APPLICABLE") for state in report["rows"].values())
                and decision(digest(report)) is True)
