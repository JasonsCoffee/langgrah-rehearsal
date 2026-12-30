"""Preview pinned OpenSpec on a copy. Publish only the reviewed byte changes."""
from pathlib import Path
import json
import os
import re
import subprocess
from tempfile import TemporaryDirectory

from .core.production_retention import encode, identity, check_digest
from .core.storage import atomic_write
from .delivery_planning import Session, check, digest
from .production_retention import Store, location, read, require, verified


def tree(root: Path) -> dict[str, bytes]:
    result = {}
    pending = [root]
    while pending:
        for path in pending.pop().iterdir():
            check(not path.is_symlink() and not path.is_junction(), "Linked archive input")
            if path.is_dir():
                pending.append(path)
            else:
                check(path.is_file() and path.stat().st_nlink == 1, "Unsafe archive input")
                result[path.relative_to(root).as_posix()] = read(path)
    return result


def hashes(files: dict[str, bytes]) -> dict[str, str]:
    return {name:digest(data) for name, data in files.items()}


def cli(root: Path, *args: str) -> str:
    from .delegated_apply import PACKAGE
    return subprocess.run(["node", str(PACKAGE/"bin/openspec.js"), *args], cwd=root,
                          env={**os.environ, "OPENSPEC_TELEMETRY":"0"}, timeout=60,
                          capture_output=True, check=True, encoding="utf8").stdout


def policy(s: Session) -> dict[str, bytes]:
    from .delegated_apply import _files
    records = {}
    for path, expected in _files(s.root).items():
        name = path.relative_to(s.root).as_posix()
        data = read(location(s.root, name))
        check(data.replace(b"\r\n", b"\n") == expected.replace(b"\r\n", b"\n"), "Policy changed")
        records[name] = data
    for suffix in ("yaml", "yml"):
        name = "openspec/config." + suffix
        path = location(s.root, name)
        if path.exists():
            records[name] = read(path)
    return records


def original_tasks(proof: dict, active: dict[str, bytes]) -> dict[str, bytes]:
    result = {}
    for name, lines in proof["edits"].items():
        content = active[name].splitlines(keepends=True)
        for line in lines:
            content[line-1] = re.sub(rb"^(\s*[-*+] )\[[xX]\]", rb"\1[ ]", content[line-1])
        data = b"".join(content)
        check(digest(data) == proof["sources"][name], "Original task bytes unavailable")
        result["original/" + name] = data
    return result


def plan(s: Session, *, sync: bool) -> dict:
    check(type(sync) is bool, "Explicit sync choice required")
    proof = s.planning("verify")
    status = json.loads(cli(s.root, "status", "--change", s.change, "--json"))
    source = "openspec/changes/" + s.change
    folder = location(s.root, source)
    check(Path(status["changeRoot"]) == folder and status["schemaName"] == proof["schema"]
          and status["isComplete"] is True, "Unexpected planning route")
    active = tree(folder)
    live = {source+"/"+k:v for k,v in active.items()}
    check(all(digest(live[k]) == seal for k,seal in proof["reconciled"].items()),
          "Planning artifacts changed")
    settings = policy(s)
    deltas = status["artifactPaths"].get("specs", {}).get("existingOutputPaths", [])
    names = ["openspec/" + Path(p).relative_to(folder).as_posix() for p in deltas]
    check(all(n.startswith("openspec/specs/") and n.endswith("/spec.md") for n in names)
          and len({s.rules.normalise_path(n) for n in names}) == len(names), "Ambiguous spec mapping")
    before = {}
    for name in names:
        check(name.removeprefix("openspec/") in active, "Missing selected delta")
        path = location(s.root, name)
        if path.exists():
            before[name] = read(path)
    # The pinned CLI handles delta semantics and schema-specific archive naming.
    with TemporaryDirectory(prefix="dv-") as temp:
        sandbox = Path(temp).resolve()
        for name, data in {**settings, **live, **before}.items():
            atomic_write(sandbox, name, data)
        cli(sandbox, "validate", s.change, "--strict")
        cli(sandbox, "archive", s.change, "-y", *(() if sync else ("--skip-specs",)))
        archives = list((sandbox/"openspec/changes/archive").iterdir())
        check(len(archives) == 1 and tree(archives[0]) == active, "Archive changed original files")
        destination = archives[0].relative_to(sandbox).as_posix()
        specs = sandbox/"openspec/specs"
        after = {"openspec/specs/"+k:v for k,v in tree(specs).items()} if specs.exists() else {}
        check(set(before) <= set(after) <= set(names) and (sync or before == after),
              "Spec retirement or unexpected side effect requires separate review")
        if after:
            cli(sandbox, "validate", "--specs", "--strict")
    check(not location(s.root, destination).exists(), "Archive collision")
    inputs = s.evidence()[2]
    check(hashes(inputs) == proof["inputs"], "Evidence changed during preview")
    retained = {**inputs, **original_tasks(proof, live), **live, **settings,
                "verify.json":encode(proof)}
    for group, files in (("before", before), ("after", after)):
        retained.update({group+"/"+k:v for k,v in files.items()})
    record = dict(format_version=1, proof=proof, source=source, destination=destination,
                  sync=sync, actor=s.actor, before=hashes(before), after=hashes(after),
                  settings=hashes(settings), active=hashes(active), files=hashes(retained))
    pin = identity(record)
    require(s.permit, "inspect", s.change)
    s.check_revision(proof)
    for name, data in retained.items():
        key = "objects/" + record["files"][name]
        if not location(s.folder, key).exists():
            atomic_write(s.folder, key, data)
        verified(location(s.folder, key), record["files"][name])
    s.check_revision(proof)
    s.once("plan.json", record)
    changes = {k:dict(before=before[k].decode() if k in before else None, after=v.decode())
               for k,v in after.items() if before.get(k) != v}
    return dict(pin=pin, completion=proof["completion"], destination=destination,
                sync=sync, changes=changes, inventory=record["files"])


def checked(s: Session, pin: str) -> dict:
    check_digest(pin)
    record = s.record("plan.json")
    proof = record["proof"]
    check(identity(record) == pin and proof["change"] == s.change and proof["run_id"] == s.run_id
          and record["actor"] == s.actor, "Wrong archive plan")
    if "snapshot_format" in proof:
        check(proof["snapshot_format"] == 1 and
              all(record["files"].get(k) == v for k, v in proof["inputs"].items()) and
              all(f"manifests/v{i}.json" in proof["inputs"]
                  for i in range(1, proof["contract_version"] + 1)),
              "Incomplete historical snapshots")
    for seal in set(record["files"].values()):
        check_digest(seal)
        verified(location(s.folder, "objects/"+seal), seal)
    return record


def summary(record: dict) -> dict:
    return dict(format_version=1, pin=identity(record), sync=record["sync"],
                destination=record["destination"], completion=record["proof"]["completion"])


def history(s: Session, *, pin: str) -> dict:
    record = checked(s, pin)
    check(s.record("archive.json") == summary(record) and
          hashes(tree(location(s.root, record["destination"]))) == record["active"],
          "Historical record unavailable")
    require(s.permit, "inspect", s.change)
    return dict(summary(record), proof=record["proof"], inventory=record["files"])


def archive(s: Session, *, plan: str) -> dict:
    record = checked(s, plan)
    if location(s.folder, "archive.json").exists():
        history(s, pin=plan)
        return summary(record)
    choice = "sync" if record["sync"] else "skip"
    source = location(s.root, record["source"])
    destination = location(s.root, record["destination"])
    intent = dict(format_version=1, actor=s.actor, pin=plan, choice=choice)

    def authorize() -> None:
        require(s.permit, choice, plan)
        require(s.permit, "archive", plan)
        check(hashes(policy(s)) == record["settings"], "Stale archive policy")
        s.check_revision(record["proof"])

    authorize()
    if source.exists():
        check(not destination.exists() and hashes(tree(source)) == record["active"],
              "Archive source or destination changed")
        check(s.planning("verify") == record["proof"], "Renew formal Verify")
        paths = {k:location(s.root, k) for k in record["after"]}
        for name, path in paths.items():
            old = record["before"].get(name)
            now = digest(read(path)) if path.exists() else None
            if now != old:
                check(now == record["after"][name] and s.record("sync.json") == intent,
                      "Unexpected specification edit")
        authorize()
        s.once("sync.json", intent)
        initial = hashes(tree(source))
        check(initial == record["active"], "Stale change before sync")
        for name, path in paths.items():
            seal = record["after"][name]
            if path.exists() and digest(read(path)) == seal:
                continue
            authorize()
            check(hashes(tree(source)) == initial, "Stale change during sync")
            old = record["before"].get(name)
            check((digest(read(path)) if path.exists() else None) == old, "Concurrent specification edit")
            atomic_write(s.root, name, verified(location(s.folder, "objects/"+seal), seal))
        s.checkpoint("after_sync")
        if paths:
            cli(s.root, "validate", "--specs", "--strict")
        check(checked(s, plan) == record and s.planning("verify") == record["proof"],
              "Stale proof before archive")
        authorize()
        objects = {"objects/"+v:v for v in record["files"].values()}
        store = Store(s.folder, s.change, s.run_id, s.rules,
                      lambda action, subject: action == "register" and subject == plan
                      and s.permit("archive", plan), lambda _: True, actor=s.actor)
        store.register(plan, {k:"baseline" for k in objects}, "formal-verify", expected=objects)
        for name, path in paths.items():
            verified(path, record["after"][name])
        authorize()
        s.once("move.json", intent)
        destination.parent.mkdir(parents=True, exist_ok=True)
        authorize()
        check(not destination.exists() and hashes(tree(source)) == record["active"],
              "Changed archive inputs")
        check(checked(s, plan) == record and hashes(s.evidence()[2]) == record["proof"]["inputs"],
              "Dependencies changed before move")
        source.rename(destination)
    check(s.record("move.json") == intent and not source.exists()
          and hashes(tree(destination)) == record["active"], "Unproven archive outcome")
    for name, seal in record["after"].items():
        verified(location(s.root, name), seal)
    authorize()
    return s.once("archive.json", summary(record))
