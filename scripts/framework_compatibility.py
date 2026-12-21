"""Offline M01 probes. Run with the measured checkout as the working directory."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path.cwd() / "src"))

from unity_coder.core import model_calls
from unity_coder.core.ai_models import ModelClient, ModelConfig, ModelError
from unity_coder.core.budget import BudgetExhausted, BudgetLedger
from unity_coder.core.model_calls import ModelCalls
from unity_coder.core.storage import atomic_write

FIXTURE = Path(__file__).resolve().parents[1] / "tests/fixtures/framework_compatibility/manifest.json"
PIN = "38b4844ce654a5a23b3a63c10cff80e1da14cbf15d280b14bd19e02abce112f5"


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _fixture(path: Path = FIXTURE) -> dict:
    raw = path.read_bytes()
    if _sha(raw) != PIN:
        raise ValueError("fixture changed")
    return json.loads(raw)


def _ledger(root: Path, run: str, limits: list[int]) -> BudgetLedger:
    return BudgetLedger(root, run, input_limit=limits[0], output_limit=limits[1],
                        max_cycles=limits[2], max_added_units=limits[3])


def _config(model: str) -> ModelConfig:
    return ModelConfig("coder", "openrouter", model, "synthetic", base_url="https://offline.invalid")


def _case(root: Path, name: str, data: dict, case: dict) -> dict:
    limits = data["limits"] if name != "depleted" else [1, 1, 2, 1]
    ledger = _ledger(root, name, limits)
    ledger.begin_cycle(1, _sha(data["feature"].encode()), {"mix": ("mix",)})
    dispatches = []

    def send(url, key, payload, timeout):
        prompt = payload["messages"][0]["content"]
        dispatches.append(prompt)
        if name == "malformed":
            return {}
        reply = case["replies"][len(dispatches) - 1]
        if payload["temperature"] != data["temperature"] or payload["model"] != data["model"]:
            raise ValueError("changed model settings")
        if reply is None:
            raise OSError("synthetic interruption")
        return {"id": f"fixture-{len(dispatches)}", "model": data["model"],
                "choices": [{"finish_reason": "stop", "message": {"content": reply}}],
                "usage": {"prompt_tokens": len(prompt.encode()), "completion_tokens": len(reply.encode())}}

    calls = ModelCalls(ModelClient(_config(data["model"]), transport=send), ledger, name)
    prompt = data["feature"] + "\n" + case["start"]
    visual = case["start"].startswith("meter=")
    accepted = "meter=green" if visual else "gain=1"
    outcome = "failed"
    for attempt in range(2):
        operation = f"request-{attempt}"
        try:
            result = calls.generate(operation, "mix", prompt, max_output_tokens=data["output"])
        except BudgetExhausted:
            outcome = "blocked"
            break
        except ModelError:
            try:
                calls.generate(operation, "mix", prompt, max_output_tokens=data["output"])
            except ModelError as stop:
                if "reconciliation" not in str(stop) or len(dispatches) != 1:
                    raise
                outcome = "held"
                break
            raise ValueError("uncertain request was replayed")
        if result.text == accepted:
            outcome = "pass"
            break
        prompt += "\n" + ("approved " if visual else "expected ") + accepted

    records = json.loads((root / ledger.path).read_bytes())["calls"].values()
    confirmed, held = [0, 0], [0, 0]
    for record in records:
        bucket = confirmed if "actual" in record else held
        for i, count in enumerate(record.get("actual", record["reserved"])):
            bucket[i] += count
    if ledger.totals() != tuple(a + b for a, b in zip(confirmed, held)):
        raise ValueError("accounting mismatch")
    return dict(outcome=outcome, calls=len(dispatches), repairs=attempt, confirmed=confirmed, held=held)


def fault(name: str, root: Path) -> str:
    if name not in {"depleted", "malformed"}:
        raise ValueError("unknown fault")
    data = _fixture()
    return _case(root, name, data, data["cases"]["clean"])["outcome"]


def replay(path: Path, pin: str, dest: Path) -> dict:
    report = {"provider_receipts": None, "simulated": {}, "missing": []}
    if pin != PIN or not path.is_file() or _sha(path.read_bytes()) != pin:
        report["missing"].append("missing or changed fixture")
        return report
    data = _fixture(path)
    dest.mkdir(mode=0o700)
    for name, case in data["cases"].items():
        measured = _case(dest, name, data, case)
        report["simulated"][name] = measured
        if measured != case["expected"]:
            report["missing"].append(name)
    return report


def _main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("expected exact revision and fresh private output directory")

    def git(*args: str) -> str:
        return subprocess.check_output(["git", "--no-optional-locks", *args]).decode().strip()

    def deny_network(event: str, args: tuple) -> None:
        if event in {"socket.connect", "socket.getaddrinfo", "socket.sendto"}:
            raise PermissionError("network disabled for compatibility replay")

    sys.addaudithook(deny_network)
    target = Path(sys.argv[2]).resolve()
    test = FIXTURE.parents[2] / "test_framework_compatibility.py"
    if _sha(test.read_bytes()) != "bc3ad9dcc0fa39264e5ee26272d414834f0acb5758b674d4c9bb612348670905":
        raise SystemExit("missing evidence: frozen test changed")
    root = Path.cwd().resolve()
    if (git("rev-parse", "HEAD") != sys.argv[1] or git("status", "--porcelain", "--", "src")
            or git("rev-parse", "HEAD:src") != _fixture()["src_tree"]
            or Path(model_calls.__file__).resolve() != root / "src/unity_coder/core/model_calls.py"
            or target.is_relative_to(root)):
        raise SystemExit("missing evidence: wrong checkout, source, import or output location")
    report = replay(FIXTURE, PIN, target)
    print(json.dumps(report, sort_keys=True))
    if report["missing"]:
        raise SystemExit(1)

def history(archive: dict, links: dict[str, str], candidate: str, providers: set[str]) -> dict:
    """Inspect pinned history without treating a match as execution authority."""
    evidence = archive["evidence"]
    actual = {key: _sha(value.encode()) for key, value in evidence.items()}
    if archive.get("required_provider") != _fixture()["archive"]["required_provider"]:
        raise ValueError("changed provider requirement")
    if (links != _fixture()["archive"]["links"] or actual != links or archive["links"] != links
            or archive["ledger"]["cycles"][str(archive["contract_version"])]["sha256"] != evidence["contract"]):
        raise ValueError("damaged acceptance evidence")
    compatible = candidate == evidence["candidate"] and archive["required_provider"] in providers
    return dict(evidence=evidence.copy(), compatible=compatible, resume=False, delivery=False)


def _json(value: dict) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def _reuse(root: Path, receipt: dict, archive: dict) -> list[int]:
    """Exercise the real cached-call reader with dispatch prohibited."""
    run = archive["run"]
    state = archive["ledger"]
    ledger = _ledger(root, run, state["limits"])
    atomic_write(root, ledger.path, _json(state))
    key = _sha(receipt["identity"]["call_id"].encode())
    path = f".agent/runs/{run}/model-calls/{key}.json"
    atomic_write(root, path, _json(receipt))

    def deny(*args):
        raise AssertionError("cached receipt caused dispatch")

    calls = ModelCalls(ModelClient(_config("fixture"), transport=deny), ledger, run)
    reply = calls.generate("first", "mix", "mix", max_output_tokens=32)
    if (reply.response_id != receipt["reply"]["response_id"]
            or json.loads((root / ledger.path).read_bytes()) != state
            or json.loads((root / path).read_bytes()) != receipt):
        raise ValueError("changed evidence or ledger")
    return list(ledger.totals())


def restore(dest: Path) -> bytes:
    """Recover bytes for a fresh copy, including after an interrupted conversion."""
    raw = (dest / "original.json").read_bytes()
    if _json(json.loads(raw)) not in (_json(_fixture()["old"]), _json(_fixture()["current"])):
        raise ValueError("unknown rollback source")
    if _sha(raw) != json.loads((dest / "mapping.json").read_bytes())["before"]:
        raise ValueError("damaged rollback copy")
    return raw


def migrate(source: Path, dest: Path, archive: dict, *, interrupt: bool = False) -> dict:
    """Rehearse only the two pinned synthetic shapes. Never convert live records."""
    raw = source.read_bytes()
    data = _fixture()
    try:
        record = json.loads(raw)
    except ValueError as exc:
        raise ValueError("damaged receipt") from exc
    if (_json(record) not in (_json(data["old"]), _json(data["current"]))
            or _json(archive) != _json(data["archive"])):
        raise ValueError("unsupported receipt or archive")
    current = dict(record, identity={"upstream_provider": "", **record["identity"]})
    output = _json(current)
    mapping = dict(before=_sha(raw), after=_sha(output))
    dest.mkdir(mode=0o700)
    atomic_write(dest, "mapping.json", _json(mapping))
    atomic_write(dest, "original.json", raw)
    atomic_write(dest, "current.json", output)
    if interrupt:
        raise InterruptedError("incomplete copy")
    before = _reuse(dest / "old-reader", record, archive)
    after = _reuse(dest / "new-reader", json.loads((dest / "current.json").read_bytes()), archive)
    history(archive, data["archive"]["links"], archive["evidence"]["candidate"], {"fixture"})
    if (before != after or restore(dest) != raw or source.read_bytes() != raw
            or (dest / "current.json").read_bytes() != output):
        raise ValueError("migration diverged")
    result = dict(mapping, totals=after, archive=archive, dispatches=0)
    atomic_write(dest, "complete.json", _json(result))
    return result


if __name__ == "__main__":
    _main()
