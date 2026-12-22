"""Frozen local paired workload. No provider or editor access."""
from hashlib import sha256
import json
from pathlib import Path
import re
from types import SimpleNamespace

from test_contracts import load
from test_model_coding_workers import Calls
from unity_coder.adapters.unity import UnityAdapter
from unity_coder.core.coding_workers import ModelCodingWorkers

F = json.loads((Path(__file__).parent / "fixtures/worker_context/repair.json").read_bytes())
PATH = F["path"]
RAW = ("public class DinerActions {\r\n    int value;\r\n"
       "    public void ReorderQueue(int from, int to) { value = missing; }\r\n"
       + "".join(f"    int field{i};\r\n" for i in range(F["lines"])) + "}\r\n").encode()
OLD = F["before"].encode()
EXPECTED = RAW.replace(OLD, F["after"].encode())
FILES = {PATH: RAW.decode(), F["peer"]: RAW.decode() + "// " + F["marker"]}


def digest(data):
    return sha256(data).hexdigest()


def edit():
    start = RAW.index(OLD)
    return dict(path=PATH, source=digest(RAW), start=start, end=start + len(OLD),
                expected=digest(OLD), replacement=F["after"])


def response(compact):
    body = dict(format="compact-v1", edits=[edit()]) if compact else dict(files={PATH: EXPECTED.decode()})
    return json.dumps(dict(body, reason="Repair diagnostic"), sort_keys=True)


def job(bundle, **kwargs):
    from unity_coder.core.worker_context import Scope
    contract = load(bundle)
    options = dict(adapter=UnityAdapter(), unit=contract.units[1].id, contract=contract.sha256,
                   base=F["base"], stage="green", destination="offline", path=PATH,
                   source=digest(RAW), symbol=F["symbol"], signature=F["signature"],
                   diagnostic=digest(F["diagnostic"].encode()), checks=("compile", "affected"),
                   input_limit=F["input"], target=F["target"], authorize=lambda *args: True)
    return Scope(**(options | kwargs))


def workers(bundle, compact, reply=None, **kwargs):
    contract = load(bundle)
    unit = contract.units[1]
    coder = Calls("coder", F["model"], reply if reply is not None else response(compact))
    coder.client.compact = compact
    coder.client.destination = lambda: "offline"
    coder.client.reserve_input = lambda prompt: len(prompt.encode()) + 1024
    worker = ModelCodingWorkers(contract, coder, Calls("judge", "independent", ""),
                                max_output_tokens=F["output"], **kwargs)
    if compact:
        worker.scope_for = lambda *args: job(bundle)
    return worker, unit, coder


def repair(worker, unit, files=None):
    return worker.code(unit, "green", FILES if files is None else files, F["diagnostic"], "repair")


def measure(bundle, compact):
    worker, unit, coder = workers(bundle, compact)
    patch = repair(worker, unit)
    assert patch.files == {PATH: EXPECTED}
    adapter = UnityAdapter()
    assert not adapter.parse_check(patch.files)
    assert not adapter.check_interfaces(patch.files, unit.interfaces)
    assert re.search(rb"value = from;", patch.files[PATH]) and OLD not in patch.files[PATH]
    assert len(coder.prompts) == 1
    prompt = coder.prompts[0][2]
    def tokens(text):
        return len(re.findall(r"\w+|[^\w\s]", text))
    return dict(input=tokens(prompt), output=tokens(coder.reply), marker=F["marker"] in prompt,
                original=digest(RAW), result=digest(patch.files[PATH]), prompt=digest(prompt.encode()),
                response=digest(coder.reply.encode()), version=worker.contract.contract_version)


if __name__ == "__main__":
    import tempfile
    from test_contracts import bundle
    with tempfile.TemporaryDirectory(dir="..") as root:
        fixture = bundle.__wrapped__(Path(root).resolve())
        print(json.dumps([measure(fixture, False) for _ in range(F["runs"])]))
