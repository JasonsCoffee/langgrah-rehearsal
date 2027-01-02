"""Read-only source handoff inventory. See docs/release-baseline.md."""
import argparse
from collections.abc import Iterator
from contextlib import AbstractContextManager, contextmanager, nullcontext
from contextvars import ContextVar
from datetime import datetime, timezone
from hashlib import sha256
import hashlib
import io
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import tempfile
import time

STUDY = "codex/rehearse-end-to-end-production"
HANDOFF = "codex/post-m10-readiness"
AUDIT = "docs/post-m10-readiness-audit.md"
LOCKS = ("uv.lock", "pnpm-lock.yaml", "pyproject.toml", "package.json", ".python-version")
FIELDS = set("origin default tips parent reference report assessment measured committed count inventory owners".split())
EXCLUSIONS = {
    "pending": "Separate custody only. Never part of the committed inputs.",
    "ignored": "Local caches and ignored outputs are outside Git source coverage.",
    "private": "Operator records, credentials and target assets are forbidden inputs.",
}


class Blocked(Exception):
    """Messages must be safe to release."""


def require(condition: object, reason: str) -> None:
    if not condition:
        raise Blocked(reason)


def sha(raw: bytes) -> str:
    return sha256(raw).hexdigest()


def encode(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, allow_nan=False).encode()


def unique(pairs: list) -> dict:
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate-field")
    return result


def parse(raw: bytes) -> dict:
    value = json.loads(raw, object_pairs_hook=unique)
    require(isinstance(value, dict), "invalid-record")
    return value


ERRORS = (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError,
          subprocess.SubprocessError)


def category(exc: Exception, command: bool) -> str:
    if isinstance(exc, subprocess.TimeoutExpired):
        return "timeout"
    if isinstance(exc, subprocess.CalledProcessError):
        return "exit"
    if isinstance(exc, PermissionError):
        return "access"
    if isinstance(exc, OSError):
        return "launch" if command else "access"
    if isinstance(exc, Blocked):
        return "blocked"
    return "invalid"


class JournalError(Exception):
    """Keep recording failures distinct from checkout inspection errors."""


class Journal:
    def __init__(self) -> None:
        self.fd: int | None = None
        self.origin = time.monotonic()
        self.sequence = 0
        self.failure: tuple[Exception, str] | None = None

    def open(self, args: argparse.Namespace, trees: list[dict]) -> None:
        if args.diagnostics is None:
            return
        path = args.diagnostics.absolute()
        try:
            require(not path.is_reserved() and ":" not in path.name
                    and not path.name.endswith((" ", ".")), "unsafe-name")
            external(path, trees)
            require(Path(path.name) != Path(".git"), "checkout-marker")
            if os.name == "nt":
                # Win32 can silently normalize trailing dots and spaces.
                for candidate in (path, args.policy, args.out):
                    require(all(not part.endswith((" ", ".")) and ":" not in part
                                for part in candidate.absolute().parts[1:]), "alias")
            require(path not in (args.policy.resolve(), args.out.resolve()), "alias")
            parent = path.parent.stat()
            self.fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL
                              | getattr(os, "O_BINARY", 0), 0o600)
            # Refuse to write through a parent redirected during exclusive creation.
            if (not os.path.samestat(parent, path.parent.stat())
                    or not os.path.samestat(os.fstat(self.fd), path.lstat())):
                raise JournalError("diagnostics-location")
            external(path, trees)
        except (Blocked, OSError, ValueError, RuntimeError) as exc:
            raise JournalError("diagnostics-location") from exc

    def emit(self, row: dict) -> None:
        if self.fd is None:
            return
        data = encode(row) + b"\n"
        try:
            if os.write(self.fd, data) != len(data):
                raise JournalError("diagnostics-write")
        except OSError as exc:
            raise JournalError("diagnostics-write") from exc

    def close(self) -> None:
        if self.fd is not None:
            fd, self.fd = self.fd, None
            try:
                os.close(fd)
            except OSError as exc:
                raise JournalError("diagnostics-write") from exc

    @contextmanager
    def operation(self, stage: str, tool: str | None = None,
                  timeout: int | None = None) -> Iterator[dict]:
        self.sequence += 1
        row = dict(version=1, seq=self.sequence, stage=stage)
        if tool:
            row.update(tool=tool, timeout=timeout)
        start = time.monotonic()
        self.emit(dict(row, event="start", offset=start - self.origin))
        end = dict(row, event="end", outcome="ok")
        try:
            yield end
        except (Blocked, *ERRORS) as exc:
            kind = category(exc, tool is not None)
            end["outcome"] = kind
            for cls in (subprocess.TimeoutExpired, subprocess.CalledProcessError,
                        PermissionError, FileNotFoundError, OSError, UnicodeError,
                        ValueError, TypeError, KeyError, AttributeError, RuntimeError, Blocked):
                if isinstance(exc, cls):
                    end["error"] = cls.__name__
                    break
            for field in ("returncode", "errno", "winerror"):
                value = getattr(exc, field, None)
                if type(value) is int:
                    end[field] = value
            # Keep the innermost attribution without intercepting more specific
            # ref and checkout handlers that require the original exception.
            if self.failure is None or self.failure[0] is not exc:
                label = f"version-{tool}" if stage == "version" else stage
                self.failure = exc, f"{label}-{kind}"
            self.emit(dict(end, elapsed=time.monotonic() - start))
            raise
        self.emit(dict(end, elapsed=time.monotonic() - start))


_current: ContextVar[Journal | None] = ContextVar("baseline_journal", default=None)


def operation(stage: str, tool: str | None = None,
              timeout: int | None = None) -> AbstractContextManager[dict]:
    journal = _current.get()
    return journal.operation(stage, tool, timeout) if journal else nullcontext({})


def git(root: Path, *args: str, data: bytes = b"") -> bytes:
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1",
               GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
        env.pop(key, None)
    # The version probe supplies its own more specific operation.
    with nullcontext() if args == ("--version",) else operation("git", "git", 90):
        return subprocess.run(
            ["git", "-c", "safe.directory="+root.as_posix(), "-c", "core.fsmonitor=false",
             "-C", str(root), *args], input=data, capture_output=True, check=True,
            env=env, timeout=90).stdout


def validate(policy: dict) -> None:
    require(policy.keys() == FIELDS, "policy-fields")
    tips = policy["tips"]
    require(isinstance(tips, dict) and "reference" not in tips, "required-refs")
    require(set(tips) == {"main", STUDY, HANDOFF, policy["default"]}, "required-refs")
    for oid in [*tips.values(), policy["parent"], policy["reference"]]:
        require(re.fullmatch("[0-9a-f]{40}", oid), "commit-pin")
    for key in ("inventory", "assessment", "measured", "committed"):
        require(re.fullmatch("[0-9a-f]{64}", policy[key]), "evidence-pin")
    require(type(policy["count"]) is int and policy["count"] > 0, "measurement-count")
    require(isinstance(policy["owners"], dict) and policy["owners"], "missing-owners")


def branch_roles(policy: dict) -> dict[str, str]:
    # Fixed labels only. A named branch keeps its role when it is also HEAD's target.
    default = policy["default"]
    roles = {"main": "main"}
    if default not in ("main", STUDY, HANDOFF):
        roles[default] = "default"
    return {**roles, STUDY: "m10", HANDOFF: "audit"}


def ref_failure(policy: dict, rows: list[list[str]]) -> str:
    reason = "remote-ref-drift"
    default = policy["default"]
    keys = {"HEAD", *("refs/heads/"+name for name in policy["tips"])}
    if not rows or any(len(row) != 2 or row[1] not in keys for row in rows):
        return reason
    heads = [value for value, key in rows if key == "HEAD"]
    pointers = [v for v in heads if v.startswith("ref: ")]
    commits = [v for v in heads if not v.startswith("ref: ")]
    if pointers != ["ref: refs/heads/"+default] or len(commits) != 1:
        return reason+"-head"
    observed = {name: [v for v, key in rows if key == "refs/heads/"+name]
                for name in policy["tips"]}
    if commits != [policy["tips"][default]] and commits != observed[default]:
        return reason+"-head"
    for name, role in branch_roles(policy).items():
        if observed[name] != [policy["tips"][name]]:
            return reason+"-"+role
    return reason


def observe(root: Path, policy: dict) -> dict:
    origin = policy["origin"]
    require(git(root, "remote", "get-url", "--all", "origin").decode().splitlines()
            == [origin], "origin-mismatch")
    require(Path(origin).is_absolute() or re.fullmatch(r"https://[\w.-]+/[\w./-]+", origin),
            "unsupported-origin")
    names = {"refs/heads/"+name: name for name in policy["tips"]}
    raw = git(root, "ls-remote", "--symref", "origin", "HEAD", *names)
    pairs = [line.split("\t") for line in raw.decode().splitlines()]
    expected = [("ref: refs/heads/"+policy["default"], "HEAD"),
                (policy["tips"][policy["default"]], "HEAD")]
    expected.extend((policy["tips"][name], ref) for ref, name in names.items())
    if sorted(map(tuple, pairs)) != sorted(expected):
        raise Blocked(ref_failure(policy, pairs))
    return dict(default=policy["default"], tips=policy["tips"], origin=sha(origin.encode()))


def require_ancestor(root: Path, commit: str, tip: str, reason: str) -> None:
    try:
        base = git(root, "merge-base", commit, tip)
    except subprocess.CalledProcessError as exc:
        if exc.returncode == 1:  # No common ancestor.
            raise Blocked(reason) from exc
        raise
    require(base.decode().strip() == commit, reason)


def lineage(root: Path, policy: dict) -> dict:
    tips = policy["tips"]
    tip, study = tips[HANDOFF], tips[STUDY]
    for head, parent, role in ((tip, study, "audit"), (study, policy["parent"], "m10")):
        try:
            parents = git(root, "rev-list", "--parents", "-1", head).decode().split()
        except subprocess.SubprocessError as exc:
            raise Blocked("inspect-ref-"+role) from exc
        require(parents == [head, parent], "wrong-parent-"+role)
    require(git(root, "diff", "--no-ext-diff", "--name-status", "-z", study, tip)
            == b"A\0"+AUDIT.encode()+b"\0", "unexpected-audit-delta")
    deltas = {}
    for name, role in {**branch_roles(policy), "reference": "reference"}.items():
        commit = policy["reference"] if name == "reference" else tips[name]
        try:
            if name == "reference":
                require_ancestor(root, commit, policy["parent"], "wrong-reference")
            require_ancestor(root, commit, tip, "divergent-ref-"+role)
            deltas[name] = dict(
                commits=git(root, "rev-list", "--topo-order", commit+".."+tip).decode().split(),
                paths=git(root, "diff", "--no-ext-diff", "--no-renames", "--name-status",
                          "-z", commit, tip).decode().split("\0")[:-1])
        except subprocess.SubprocessError as exc:
            raise Blocked("inspect-ref-"+role) from exc
    return dict(deltas=deltas, rollback=dict(study=study, reference=policy["reference"]),
                tree=git(root, "rev-parse", tip+"^{tree}").decode().strip())


def source(root: Path, policy: dict) -> dict:
    raw = git(root, "ls-tree", "-rz", policy["tips"][HANDOFF])
    require(sha(raw) == policy["inventory"], "tree-inventory")
    entries = {}
    for row in raw.split(b"\0")[:-1]:
        info, path = row.decode().split("\t", 1)
        mode, kind, oid = info.split()
        require(kind == "blob" and mode in ("100644", "100755") and path not in entries,
                "unsupported-entry")
        require(not re.search(r"(?i)(^|/)(private|\.agent|credentials|\.env|secrets?|receipts?)(/|$)|"
                              r"(?i:\.(pem|key|prefab|unity|fbx)$|/(execution-ledger|receipt)\.json$)", path),
                "private-input")
        entries[path] = dict(path=path, mode=mode, oid=oid)
    request = "".join(e["oid"]+"\n" for e in entries.values()).encode()
    stream = io.BytesIO(git(root, "cat-file", "--batch", data=request))
    evidence = {}
    for path, entry in entries.items():
        oid, kind, size = stream.readline().decode().split()
        blob = stream.read(int(size))
        require(oid == entry["oid"] and kind == "blob" and len(blob) == int(size)
                and stream.read(1) == b"\n", "incomplete-blob")
        entry["sha256"] = sha(blob)
        if path in (AUDIT, policy["report"]):
            evidence[path] = blob
    require(all(name in entries for name in LOCKS), "missing-lock")
    subset = {path: e["sha256"] for path, e in entries.items()
              if path.startswith(("src/", "scripts/", "tests/"))
              or path in ("conftest.py", "pyproject.toml", "uv.lock", "pnpm-lock.yaml")}
    require(len(subset) == policy["count"], "measurement-set")
    history = {key: policy[key] for key in ("measured", "committed", "parent", "assessment", "count")}
    for key, commit in (("measured", policy["parent"]), ("committed", policy["tips"][STUDY])):
        require(sha(encode([commit+"\n", subset])) == history[key]
                and history[key].encode() in evidence[AUDIT], "measurement-mismatch")
    report = policy["report"]
    require(report in evidence and report != AUDIT and
            all(history[k].encode() in evidence[report] for k in ("measured", "assessment")),
            "evidence-reference")
    history["documents"] = {p: sha(b) for p, b in evidence.items()}
    return dict(entries=list(entries.values()), history=history,
                locks={p: entries[p]["sha256"] for p in LOCKS}, exclusions=EXCLUSIONS,
                inventory=policy["inventory"])


def checkout_id(name: str) -> str:
    return sha(name.encode())[:16]


def checkout_suffix(names: set[str], affected: set[str]) -> str:
    if not affected or len({checkout_id(p) for p in names}) != len(names):
        return ""
    return "-"+min(map(checkout_id, affected))


def checkout_failure(reason: str, before: list[dict], after: list[dict]) -> str:
    # Called only after comparison has failed. Never use a supplied ID for display.
    left = {row["path"]: row for row in before}
    right = {row["path"]: row for row in after}
    paths = left.keys() | right.keys()
    if len(left) != len(before) or len(right) != len(after):
        return reason
    changed = {p for p in paths if left.get(p) != right.get(p)}
    return reason+checkout_suffix(paths, changed)


def registered(root: Path) -> list[dict]:
    raw = git(root, "worktree", "list", "--porcelain", "-z")
    result = []
    missing = set()
    for record in raw.decode().split("\0\0"):
        if not record:
            continue
        fields = {}
        for line in record.split("\0"):
            key, _, value = line.partition(" ")
            fields[key] = value
        path = Path(fields["worktree"])
        require(path.is_absolute(), "unavailable-checkout")
        try:
            name = path.resolve().as_posix()
        except (OSError, RuntimeError) as exc:
            raise Blocked("unavailable-checkout") from exc
        if not path.is_dir() or "HEAD" not in fields or "prunable" in fields:
            missing.add(name)
        else:
            result.append(dict(path=name, head=fields["HEAD"], branch=fields.get("branch")))
    if missing:
        names = missing | {row["path"] for row in result}
        raise Blocked("unavailable-checkout"+checkout_suffix(names, missing))
    return result


def pending_file(root: Path, name: str, allow_missing: bool) -> str | None:
    target = root
    for part in name.split("/"):
        require(part not in ("", ".", "..") and "\\" not in part and ":" not in part,
                "unsafe-path")
        target /= part
        require(not target.is_symlink() and not target.is_junction(), "linked-input")
    try:
        with target.open("rb") as fh:
            return hashlib.file_digest(fh, "sha256").hexdigest()
    except FileNotFoundError:
        require(allow_missing, "unreadable-input")
        return None


def layer(path: Path) -> dict:
    # Read raw working bytes. A status refresh could run repository-defined clean filters.
    index = git(path, "ls-files", "-s", "-z")
    flags = git(path, "ls-files", "-v", "-z")
    require(all(row.startswith(b"H ") for row in flags.split(b"\0")[:-1]),
            "hidden-or-conflicted-index")
    staged = git(path, "diff-index", "--cached", "--no-renames", "--no-ext-diff",
                 "--raw", "-z", "HEAD", "--").decode().split("\0")[:-1]
    changes = dict(zip(staged[1::2], staged[::2], strict=True))
    actual = {}
    for row in index.decode().split("\0")[:-1]:
        info, name = row.split("\t", 1)
        mode, oid, stage = info.split()
        require(stage == "0" and mode in ("100644", "100755"), "unsupported-index")
        actual[name] = pending_file(path, name, True)
    untracked = git(path, "ls-files", "--others", "--exclude-standard", "-z")
    loose = {name: pending_file(path, name, False)
             for name in untracked.decode().split("\0")[:-1]}
    return dict(index=sha(index), staged=changes, working=actual, untracked=loose)


def custody(owners: dict, trees: list[dict]) -> list[dict]:
    paths = {w["path"] for w in trees}
    missing = paths ^ owners.keys()
    if missing:
        raise Blocked("checkout-set"+checkout_suffix(paths | owners.keys(), missing))
    require(len(trees) == len(owners), "duplicate-checkout")
    result = {}
    for tree in sorted(trees, key=lambda t: checkout_id(t["path"])):
        name = tree["path"]
        suffix = checkout_suffix(paths, {name})
        try:
            owner, disposition = owners[name]
        except (TypeError, ValueError) as exc:
            raise Blocked("resolve-owner"+suffix) from exc
        require(isinstance(owner, str) and owner.strip() and disposition == "preserve",
                "resolve-owner"+suffix)
        try:
            path = Path(name)
            require(git(path, "rev-parse", "HEAD").decode().strip() == tree["head"],
                    "checkout-head")
            result[name] = dict(tree, id=checkout_id(name), owner=owner, disposition=disposition, **layer(path))
        except (OSError, subprocess.SubprocessError, Blocked) as exc:
            raise Blocked("inspect-checkout"+suffix) from exc
    return [result[t["path"]] for t in trees]


def environment(root: Path) -> dict:
    versions = dict(python=platform.python_version(), platform=platform.platform())
    with operation("version", "git", 90):
        versions["git"] = git(root, "--version").decode().strip()
        if not versions["git"].startswith("git version ") or len(versions["git"].splitlines()) != 1:
            raise ValueError
    for tool in ("uv", "node", "pnpm"):
        with operation("version", tool, 15) as observation:
            command = shutil.which(tool)
            if not command:
                observation["outcome"] = "absent"
                versions[tool] = None
                continue
            raw = subprocess.check_output([command, "--version"], timeout=15,
                                          stderr=subprocess.DEVNULL)
            value = raw.decode().strip()
            prefix = {"uv": "uv ", "node": "v", "pnpm": ""}[tool]
            if (not re.match(r"^[0-9]+[.][0-9]+", value.removeprefix(prefix))
                    or len(value.splitlines()) != 1):
                raise ValueError
            versions[tool] = value
    package = root/"node_modules/@fission-ai/openspec/package.json"
    versions["openspec"] = parse(package.read_bytes())["version"] if package.is_file() else None
    config = git(root, "config", "--list", "-z").split(b"\0")
    versions["checkout"] = [line.decode().split("\0", 1)[0] for line in config
                            if line.startswith((b"core.autocrlf\n", b"core.eol\n", b"core.safecrlf\n"))]
    versions["settings"] = [sha(line) for line in config if line.startswith(
        (b"core.autocrlf\n", b"core.eol\n", b"core.safecrlf\n", b"filter."))]
    return versions


def external(path: Path, trees: list[dict]) -> None:
    require(not any(p.is_symlink() or p.is_junction() for p in (path, *path.parents)),
            "linked-location")
    require(path.is_absolute() and path.resolve() == path and path.parent.is_dir()
            and not any(path.is_relative_to(t["path"]) for t in trees), "private-output-required")
    require(not any((p/".git").exists() for p in path.parents), "checkout-output")


def publish(path: Path, raw: bytes) -> None:
    # An exclusive hard link publishes only a fully written, closed file.
    with tempfile.TemporaryDirectory(dir=path.parent) as folder:
        staged = Path(folder)/"record"
        with staged.open("xb") as out:
            out.write(raw)
            out.flush()
            os.fsync(out.fileno())
        os.link(staged, path)


def readback_failure(record: dict, current: dict) -> str:
    reason = "manifest-drift"
    prior = record.get("worktrees")
    if not isinstance(prior, list) or not all(isinstance(row, dict) for row in prior):
        return reason
    # Only diagnose changes in a pinned, otherwise matching record. No unknown
    # locations, field substitutions or supplied identifiers may be reflected.
    if encode({**record, "worktrees": current["worktrees"]}) != encode(current):
        return reason
    known = {row["path"]: row for row in current["worktrees"]}
    if len(prior) != len(known):
        return reason
    for row in prior:
        path = row.get("path")
        if (not isinstance(path, str) or path not in known or row.keys() != known[path].keys()
                or row["id"] != checkout_id(path) or row["owner"] != known[path]["owner"]
                or row["disposition"] != known[path]["disposition"]):
            return reason
    return checkout_failure(reason, prior, current["worktrees"])


def execute(args: argparse.Namespace) -> dict:
    journal = Journal()
    token = _current.set(journal)
    try:
        with operation("registration"):
            root = args.repo.resolve(strict=True)
            trees = registered(root)
            path = args.out.absolute()
            external(path, trees)
            external(args.policy.absolute(), trees)
        journal.open(args, trees)
        with operation("policy"):
            raw = args.policy.read_bytes()
            policy = parse(raw)
            validate(policy)
        stamp = datetime.now(timezone.utc).isoformat()
        old = None
        with operation("input"):
            if args.action == "check":
                old = path.read_bytes()
                require(sha(old) == args.pin, "manifest-pin")
                record = parse(old)
                require(record["version"] == 1, "manifest-version")
                stamp = record["observed"]
                require(datetime.fromisoformat(stamp).tzinfo == timezone.utc, "observation-time")
            else:
                require(not path.exists() and args.pin is None, "new-output-required")
        with operation("refs"):
            refs = observe(root, policy)
        with operation("custody"):
            work = custody(policy["owners"], trees)
        with operation("source"):
            details = source(root, policy)
        with operation("environment"):
            versions = environment(root)
        with operation("lineage"):
            result = dict(version=1, observed=stamp, policy=sha(raw), environment=versions,
                          refs={**refs, **lineage(root, policy)}, worktrees=work, **details)
        with operation("recheck"):
            final_trees = registered(root)
            if final_trees != trees:
                raise Blocked(checkout_failure("checkout-drift", trees, final_trees))
            final_work = custody(policy["owners"], trees)
            if final_work != work:
                raise Blocked(checkout_failure("checkout-drift", work, final_work))
            require(observe(root, policy) == refs and args.policy.read_bytes() == raw,
                    "observation-drift")
            payload = encode(result)
            external(path, trees)
        if old is None:
            with operation("ready-to-publish"):
                require(not path.exists(), "new-output-required")
            journal.close()
            with operation("publication"):
                publish(path, payload)
        else:
            with operation("readback"):
                require(old == path.read_bytes(), "manifest-drift")
                if payload != old:
                    raise Blocked(readback_failure(record, result))
        return dict(state="eligible", scope="baseline-only", pin=sha(payload),
                    source=policy["inventory"], entries=len(details["entries"]), checkouts=len(work))
    except ERRORS as exc:
        if journal.failure and journal.failure[0] is exc:
            raise Blocked(journal.failure[1]) from exc
        raise
    finally:
        _current.reset(token)
        journal.close()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("capture", "check"))
    for name in ("repo", "policy", "out"):
        parser.add_argument("--"+name, type=Path, required=True)
    parser.add_argument("--pin")
    parser.add_argument("--diagnostics", type=Path)
    args = parser.parse_args(argv)
    try:
        result = execute(args)
    except (Blocked, JournalError) as exc:
        result = dict(state="blocked", reason=str(exc))
    except ERRORS:
        result = dict(state="blocked", reason="check-inputs-access-and-git")
    print(json.dumps(result, sort_keys=True))
    return 0 if result["state"] == "eligible" else 2


if __name__ == "__main__":
    raise SystemExit(main())
