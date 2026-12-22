"""Disposable trusted host used only by the compiler acceptance tests."""
from hashlib import sha256
import json
from pathlib import Path

from test_contracts import Rules
from test_game_design import seed
from unity_coder.core.architect_boundary import discover_context


def fixture(name):
    return json.loads(Path(f"tests/fixtures/production_contracts/{name}.json").read_bytes())


def specialist(role, discipline="illustration", handler=None):
    from unity_coder.core.specialists import Specialist

    return Specialist(discipline, role, "compose", "layout-v1", "inspect", "1",
                      handler or (lambda unit: dict(operation="compose", subject=unit["task"])))


def registry():
    from unity_coder.core.specialists import Registry

    return Registry([specialist(role) for role in ("planner", "worker", "verifier")])


def setup(root):
    root.mkdir(exist_ok=True)
    (root / "tasks.md").write_text("- [ ] Round\n- [ ] Bonus\n")
    data = dict(root={"path": str(root)}, state="ready", schemaName="synthetic",
                changeName="demo", contextFiles={"tasks": ["tasks.md"]},
                tasks=[dict(id=str(i), description=name, done=False, sourcePath="tasks.md", line=i)
                       for i, name in enumerate(["Round", "Bonus"], 1)])
    for name in ("presentation", "coding-profile", "environment"):
        (root / (name + ".json")).write_text(json.dumps({"id": name}))
    (root / "Tests").mkdir()
    (root / "Tests/H.txt").write_bytes(b"frozen behavior")
    return seed(root), discover_context(root, data, sources={"brief": "brief-v1.bin", "owner": "owner-d1.bin"})


def compiler(root):
    from unity_coder.core.contract_compiler import Compiler

    store, context = setup(root)
    grants = set()
    host = Compiler(root, Rules(), store, context, registry(), fixture("policy"),
                    lambda action, binding: (action, binding) in grants)
    return host, grants


def make(host, **kwargs):
    return host.compile(fixture("journeys"), fixture("checks"), **kwargs)


def approve(bundle, grants):
    grants.update((action, bundle.digest) for action in
                  ("scope", "review", "red", "baseline", "tests", "tools", "revision"))


def pins():
    return {k: sha256(("result-" + k).encode()).hexdigest() for k in "ABCDEFGH"}
