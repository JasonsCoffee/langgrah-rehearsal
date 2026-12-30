"""One local fast-forward and a private witness under one exact destination grant."""
import os
from pathlib import Path
import re
import subprocess

from .core.authority import Request
from .core.production_retention import identity
from .delivery_archive import hashes, history
from .delivery_planning import Session, check
from .production_retention import location, require


def command(repo: Path, *args: str, data: str | None = None) -> str:
    # Do not inherit an alternate Git directory, index, namespace or object store.
    env = {k:v for k,v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0",
               GIT_ALLOW_PROTOCOL="", GIT_TERMINAL_PROMPT="0")
    result = subprocess.run(["git", "-C", str(repo), "-c", "core.hooksPath=" + os.devnull,
                             "-c", "core.fsmonitor=false", *args], input=data.encode("utf8") if data else None,
                            env=env, capture_output=True, timeout=30)
    check(result.returncode == 0, "Local Git check failed. Reconcile the destination.")
    return result.stdout.decode("utf8").strip()


def destination(repo: Path, ref: str, base: str, head: str) -> str:
    check(repo.is_absolute() and repo == repo.resolve(strict=True)
          and not any(p.is_symlink() or p.is_junction() for p in (repo, *repo.parents)),
          "Select the canonical local repository")
    check(re.fullmatch(r"refs/heads/feature/[A-Za-z0-9][A-Za-z0-9._/-]*", ref) is not None,
          "Only an explicit feature ref is supported")
    command(repo, "check-ref-format", ref)
    check(all(re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", key) for key in (head, base))
          and head != base, "Invalid revision range")
    check(Path(command(repo, "rev-parse", "--show-toplevel")).resolve() == repo,
          "Wrong destination worktree")
    common = Path(command(repo, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    check(common == repo/".git" and not common.is_junction() and not common.is_symlink(),
          "Expected a dedicated local repository")
    command(repo, "merge-base", "--is-ancestor", base, head)
    stat = common.stat()
    return identity([str(repo), stat.st_dev, stat.st_ino, ref])


def observe(repo: Path, ref: str, witness: str) -> tuple[str, str | None]:
    check(not command(repo, "status", "--porcelain=v1", "-uall", "--ignore-submodules=none"),
          "Preserve destination edits before delivery")
    for line in command(repo, "worktree", "list", "--porcelain").splitlines():
        check(line != "branch " + ref, "Feature is checked out")
    rows = command(repo, "for-each-ref", "--format=%(refname) %(objectname) %(symref)",
                   ref, witness)
    refs = {}
    for line in rows.splitlines():
        fields = line.split()
        check(len(fields) == 2 and fields[0] in (ref, witness), "Unexpected or symbolic ref")
        refs[fields[0]] = fields[1]
    check(ref in refs, "Missing feature base")
    return refs[ref], refs.get(witness)


def transfer(s: Session, *, pin: str, repository: Path, ref: str, base: str, publish: bool) -> dict:
    receipt = history(s, pin=pin)
    proof = receipt["proof"]
    s.check_revision(proof)
    head = proof["completion"]
    dest = destination(repository, ref, base, head)
    scope = dict(format_version=1, run=s.run_id, contract=proof["contract"], proof=proof["pin"],
                 actor=s.actor, action="transfer", archive=pin, destination=dest, ref=ref,
                 base=base, completion=head)
    operation = identity(scope)
    witness = "refs/rehearsal/delivery/" + operation
    offer = dict(scope, operation=operation, witness=witness)
    before, after = (base, None), (head, head)
    if not publish:
        s.check_revision(proof)
        check(observe(repository, ref, witness) == before, "Unexpected starting revision")
        return offer
    auth = s.authority
    if auth is None:
        s.once("denied/"+operation+".json", dict(format_version=1, operation=operation,
                                                 reason="Missing destination mandate"))
        raise ValueError("Missing destination mandate")
    req = Request("engine", "delivery", "transfer", operation, dest)

    def authorize(*, consume: bool = False, replay: bool = False) -> None:
        check(auth.root == s.state and auth.run == s.run_id and auth.revision == head
              and auth.identify(req.role, req.unit) == s.actor, "Foreign transfer authority")
        auth.require(req, operation_id=operation, identity=operation, consume=consume,
                     durable=True, replay=replay)

    def current() -> tuple[str, str | None]:
        require(s.permit, "inspect", s.change)
        check(history(s, pin=pin) == receipt and hashes(s.evidence()[2]) == proof["inputs"],
              "Delivery inputs changed")
        check(command(s.candidate, "rev-parse", "HEAD") == head
              and not command(s.candidate, "status", "--porcelain=v1", "-uall"),
              "Completion checkout changed")
        check(destination(repository, ref, base, head) == dest, "Repository changed")
        return observe(repository, ref, witness)

    authorize()
    state = current()
    intended = location(s.folder, "intent.json").exists()
    recorded = location(s.folder, "transfer.json").exists()
    if intended:
        check(s.record("intent.json") == offer, "Conflicting destination intent")
    if recorded or state == after:
        check(intended and state == after, "Unproven prior delivery")
        authorize(replay=True)
        return s.once("transfer.json", offer)
    check(state == before, "Ambiguous delivery. Preserve refs and reconcile.")
    s.check_revision(proof)
    s.once("intent.json", offer)
    authorize(consume=True)
    s.checkpoint("before_transfer")
    check(current() == before, "Concurrent feature edit")
    authorize(replay=True)
    transaction = (f"start\noption no-deref\nupdate {ref} {head} {base}\n"
                   f"option no-deref\ncreate {witness} {head}\nprepare\ncommit\n")
    s.check_revision(proof)
    command(repository, "update-ref", "--stdin", data=transaction)
    s.checkpoint("after_transfer")
    check(current() == after, "Uncertain transfer outcome")
    authorize(replay=True)
    return s.once("transfer.json", offer)
