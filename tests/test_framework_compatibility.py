"""M01 offline reference and reversible compatibility acceptance."""
import ast
from copy import deepcopy
import hashlib
import importlib
import json
from pathlib import Path
import socket
import sys

import pytest

from fakes import FakeAdapter, FakeTransport
from test_contracts import bundle, load
from test_verification import verification, run
from unity_coder.core.evidence import CostProfile, CompileResult, TestResult as Result
from unity_coder.core.verification import VerificationLadder

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "tests/fixtures/framework_compatibility/manifest.json"
PIN = "38b4844ce654a5a23b3a63c10cff80e1da14cbf15d280b14bd19e02abce112f5"
DATA = json.loads(FILE.read_bytes())


@pytest.fixture(autouse=True)
def isolated(monkeypatch, tmp_path):
    attempts = []

    def deny(*args, **kwargs):
        attempts.append("network")
        raise AssertionError("external access")

    monkeypatch.setattr(socket.socket, "connect", deny)
    monkeypatch.setattr(socket, "getaddrinfo", deny)
    monkeypatch.setattr(socket.socket, "sendto", deny)
    for name in ("OPENAI_API_KEY", "GOOGLE_API_KEY", "LANGSMITH_API_KEY", "OPENROUTER_API_KEY"):
        monkeypatch.delenv(name, raising=False)
    # Audit hooks cannot be unregistered. Disconnect this observer after the test.
    active = [True]

    def audit(event, args):
        if not active[0]:
            return
        if event == "open":
            if not isinstance(args[0], (str, bytes)) or not args[1] or not set(args[1]) & set("wax+"):
                return
        elif event not in {"os.remove", "os.rename", "os.mkdir", "os.rmdir"}:
            return
        for path in args[:2] if event == "os.rename" else args[:1]:
            if isinstance(path, str) and not Path(path).resolve().is_relative_to(tmp_path.resolve()):
                attempts.append(event)
                raise AssertionError("write outside fixture root")

    monkeypatch.setattr(sys, "dont_write_bytecode", True)
    sys.addaudithook(audit)
    try:
        yield
    finally:
        active.clear()
        active.append(False)
    assert not attempts


@pytest.fixture
def gate(monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    return importlib.import_module("framework_compatibility")


def test_replay_five_frozen_cases(gate, tmp_path):
    assert hashlib.sha256(FILE.read_bytes()).hexdigest() == PIN
    report = gate.replay(FILE, PIN, tmp_path / "run")
    assert report["simulated"] == {k: v["expected"] for k, v in DATA["cases"].items()}
    assert report["provider_receipts"] is None and report["missing"] == []
    assert gate.replay(FILE, "0" * 64, tmp_path / "changed")["missing"]
    assert not (tmp_path / "changed").exists()
    assert gate.replay(tmp_path / "absent", PIN, tmp_path / "unused")["missing"]


def test_failed_requests(gate, tmp_path):
    assert gate.fault("malformed", tmp_path / "bad") == "held"
    assert gate.fault("depleted", tmp_path / "empty") == "blocked"


class Audio(FakeAdapter):
    def __init__(self, insensitive):
        super().__init__()
        self.insensitive = insensitive

    def normalise_path(self, path):
        return path.casefold() if self.insensitive else path

    def is_generated(self, path):
        return path.endswith(".wavecache")

    def compile(self, project_root):
        return CompileResult(True)

    def run_tests(self, project_root):
        return Result(("mix",), ("mix",), ("mix",), ())

    def resolve_test_symbol(self, test_id):
        return test_id

    def lock_scope(self, project_root):
        return "directory"

    def cost_profile(self):
        return CostProfile(1, 1)


def test_audio_case_and_overlap(bundle):
    first, second = bundle[0]["units"][1:3]
    first["owns"] = ["Runtime/Script/Queue/Mix.wav"]
    second["owns"] = ["Runtime/Script/Queue/mix.wav"]
    assert load(bundle, Audio(False)).owner_of(second["owns"][0]) == second["id"]
    with pytest.raises(ValueError, match="collision"):
        load(bundle, Audio(True))
    second["owns"] = first["owns"]
    with pytest.raises(ValueError, match="collision"):
        load(bundle, Audio(False))


def test_generated_and_stale(verification):
    _, _, patches, _ = verification
    patches["U1-state"] = {"Runtime/Script/Queue/generated.wavecache": b"mix"}
    assert run(verification, Audio(False)).status == "passed"
    assert run(verification, Audio(False), FakeTransport(stale=True)).status == "operational"
    assert run(verification, Audio(False), frozen_paths=tuple(patches["U1-state"])).gate == "ownership"


def test_portable_core():
    for path in (ROOT / "src/unity_coder/core").rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_bytes())):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                modules = [a.name for a in node.names] + [getattr(node, "module", "") or ""]
                for module in modules:
                    assert not set(module.split(".")) & {"unity", "dotnet", "csharp", "tree_sitter_c_sharp"}
                    assert not module.startswith("unity_coder.adapters.")


def test_history_and_authority(gate):
    archive = DATA["archive"]
    candidate = archive["evidence"]["candidate"]
    for current, providers in [(candidate, {"fixture"}), ("changed", {"fixture"}), (candidate, set())]:
        report = gate.history(archive, archive["links"], current, providers)
        assert report["evidence"] == archive["evidence"]
        assert not report["resume"] and not report["delivery"]
        assert report["compatible"] == (current == candidate and bool(providers))
    for name in archive["links"]:
        forged = deepcopy(archive)
        forged["evidence"][name] += "changed"
        with pytest.raises(ValueError):
            gate.history(forged, archive["links"], candidate, {"fixture"})


@pytest.mark.parametrize("kind", ["future", "truncated", "corrupt"])
def test_invalid_inputs_are_read_only(gate, tmp_path, kind):
    source = tmp_path / "input"
    raw = DATA["truncated"] if kind == "truncated" else json.dumps(DATA.get(kind, {"identity": {}}))
    source.write_bytes(raw.encode())
    with pytest.raises(ValueError, match="unsupported|damaged"):
        gate.migrate(source, tmp_path / "copy", DATA["archive"])
    assert list(tmp_path.iterdir()) == [source] and source.read_bytes() == raw.encode()


def test_migration_and_native_receipt_reuse(gate, tmp_path):
    archive = deepcopy(DATA["archive"])
    source = tmp_path / "original"
    original = json.dumps(DATA["old"], indent=1).encode()
    source.write_bytes(original)
    partial = tmp_path / "partial"
    with pytest.raises(InterruptedError):
        gate.migrate(source, partial, archive, interrupt=True)
    assert not (partial / "complete.json").exists()
    assert gate.restore(partial) == original
    results = []
    for name, src in [("one", source), ("two", source), ("again", tmp_path / "one/current.json")]:
        dest = tmp_path / name
        result = gate.migrate(src, dest, archive)
        assert json.loads((dest / "current.json").read_bytes()) == DATA["current"]
        assert json.loads((dest / "complete.json").read_bytes()) == result
        assert result["before"] == hashlib.sha256(src.read_bytes()).hexdigest()
        assert result["archive"] == DATA["archive"]
        assert result["totals"] == [1033, 38] and result["dispatches"] == 0
        assert gate.restore(dest) == src.read_bytes()
        results.append(result["after"])
    assert len(set(results)) == 1 and source.read_bytes() == original
    assert archive == DATA["archive"]
    (partial / "original.json").write_bytes(b"changed")
    with pytest.raises(ValueError):
        gate.restore(partial)
