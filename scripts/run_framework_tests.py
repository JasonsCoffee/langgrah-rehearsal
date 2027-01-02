"""Opt-in offline framework regression runner. See docs/framework-test-execution.md."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import platform
import signal
import subprocess
import sys
import time
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
PHASES = ("setup", "call", "teardown")
WORKERS = 6
POLICY = "asus-20m-v2"
LIMIT_NS = 1_200_000_000_000
LEGACY_MAX_NS = 899_999_999_999
MANIFEST = "f2c797927fa5e5a8e490c7e8f567a406a250c00b31beeafa6f5c6ab996a60813"
COST_PIN = "ab547c1198cdea3964164084d67115618c55423e69bc680a8a35199e817f6a7a"


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def digest(data: object) -> str:
    return sha256(json.dumps(data, sort_keys=True, allow_nan=False).encode()).hexdigest()


def read(path: Path) -> dict:
    return json.loads(path.read_bytes())


def save(path: Path, data: object) -> None:
    with path.open("x", encoding="utf8") as stream:
        json.dump(data, stream, sort_keys=True, allow_nan=False)


def check_environment(env: dict[str, str]) -> None:
    for key in ("PYTEST_ADDOPTS", "PYTEST_PLUGINS", "PYTHONPATH", "PYTHONHOME"):
        require(not env.get(key), f"Unexpected {key}")


def check_inventory(original: list[str], reference: list[str], collected: list[str],
                    expected: str, actual: str) -> None:
    require(actual == expected, "input drift")
    require(bool(original) and len(set(original)) == len(original), "original IDs")
    require(set(original) <= set(reference), "lost original case")
    require(len(set(reference)) == len(reference), "duplicate reference")
    require(Counter(reference) == Counter(collected), "collection mismatch")


def check_phases(ids: list[str], rows: list[dict], run: str, worker: str, code: int) -> None:
    expected = [(case, phase) for case in ids for phase in PHASES]
    require(len(ids) == len(set(ids)) and bool(ids), "empty or duplicate assignment")
    for row in rows:
        require(row["run"] == run and row["worker"] == worker, "stale or foreign result")
        require(row["outcome"] == "passed", f'{row["nodeid"]} {row["outcome"]}')
    actual = [(row["nodeid"], row["phase"]) for row in rows]
    require(expected == actual, f"phase mismatch: missing {list((Counter(expected)-Counter(actual)))[:3]}")
    require(code == 0, f"worker exit {code}")


def inputs() -> tuple[dict, str]:
    manifest = read(ROOT / "scripts/framework_test_inventory.json")
    require(digest(manifest) == MANIFEST, "inventory drift")
    for name, expected in manifest["files"].items():
        path = ROOT / name
        require(not path.is_symlink() and sha256(path.read_bytes()).hexdigest() == expected,
                f"original changed: {name}")
    paths = subprocess.check_output(
        ["git", "--no-optional-locks", "ls-files", "-co", "--exclude-standard", "-z",
         "src", "scripts", "tests", "conftest.py", "pyproject.toml", "uv.lock", "pnpm-lock.yaml"],
        cwd=ROOT).decode().split("\0")[:-1]
    hashes = {name: sha256((ROOT / name).read_bytes()).hexdigest() for name in paths}
    import importlib.metadata as metadata
    from importlib.util import find_spec
    location = Path(find_spec("unity_coder").origin).resolve()
    require(location == (ROOT / "src/unity_coder/__init__.py").resolve(), "foreign framework")
    versions = sorted((p.name, p.version) for p in metadata.distributions())
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip()
    import shutil
    git = sha256(Path(shutil.which("git")).read_bytes()).hexdigest()
    return manifest, digest([head, hashes, git, sys.version, sys.executable, platform.platform(), versions])


class Observer:
    def __init__(self, folder: Path, run: str, worker: str):
        self.folder = folder
        self.identity = {"run": run, "worker": worker}
        # Session-owned reporting streams have the same lifetime as pytest stdout.
        # Never open files in the middle of a fixture's audited operations.
        self.streams = {name: (folder / name).open("x", encoding="utf8")
                        for name in ("events.jsonl", "warnings.jsonl", "errors.jsonl")}

    def pytest_unconfigure(self, config) -> None:
        for stream in self.streams.values():
            stream.close()

    def append(self, name: str, **fields: object) -> None:
        print(json.dumps({**self.identity, **fields}), file=self.streams[name], flush=True)

    def pytest_collection_finish(self, session) -> None:
        save(self.folder / "ids.json", [item.nodeid for item in session.items])

    def pytest_deselected(self, items) -> None:
        self.append("errors.jsonl", deselected=[item.nodeid for item in items])

    def pytest_collectreport(self, report) -> None:
        if not report.passed:
            self.append("errors.jsonl", collection=str(report.longrepr))

    def pytest_warning_recorded(self, warning_message, when, nodeid, location) -> None:
        self.append("warnings.jsonl", category=warning_message.category.__name__,
                    text=str(warning_message.message), nodeid=nodeid, when=when)

    def pytest_runtest_logreport(self, report) -> None:
        self.append("events.jsonl", nodeid=report.nodeid, phase=report.when,
                    seconds=report.duration, outcome="xpass" if hasattr(report, "wasxfail")
                    else report.outcome, traceback=report.longreprtext if report.failed else "")


def own_descendants() -> None:
    """A non-inherited Windows job handle closes with the worker, including on crash."""
    if os.name != "nt":
        return
    import ctypes as c
    from ctypes import wintypes as w

    class Limits(c.Structure):
        _fields_ = [("times", c.c_longlong * 2), ("flags", w.DWORD),
                    ("working", c.c_size_t * 2), ("processes", w.DWORD),
                    ("affinity", c.c_size_t), ("classes", w.DWORD * 2),
                    ("io", c.c_ulonglong * 6), ("memory", c.c_size_t * 4)]

    kernel = c.WinDLL("kernel32", use_last_error=True)
    kernel.CreateJobObjectW.restype = w.HANDLE
    handle = w.HANDLE(kernel.CreateJobObjectW(None, None))
    info = Limits()
    info.flags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    if not (handle and kernel.SetInformationJobObject(handle, 9, c.byref(info), c.sizeof(info))
            and kernel.AssignProcessToJobObject(handle, w.HANDLE(-1))):
        raise c.WinError(c.get_last_error())


def worker_main(folder: Path) -> int:
    own_descendants()
    import pytest
    req = read(folder / "request.json")
    options = ["-q", "-vv", "-p", "no:cacheprovider", "--basetemp", str(folder / "p")]
    if req["collect"]:
        options.append("--collect-only")
    sys.path.insert(0, str(Path.cwd()))
    return int(pytest.main(options + req["modules"],
                           plugins=[Observer(folder, req["run"], req["worker"])]))


def run_worker(root: Path, folder: Path, modules: list[str], run: str, worker: str,
               timeout: int, collect: bool = False) -> int:
    folder = folder.resolve()
    folder.mkdir()
    env = os.environ.copy()
    for key, name in (("HOME", "h"), ("TEMP", "t"), ("UV_CACHE_DIR", "u"),
                      ("APPDATA", "a"), ("LOCALAPPDATA", "l"), ("XDG_CACHE_HOME", "x"),
                      ("XDG_CONFIG_HOME", "cfg")):
        (folder / name).mkdir()
        env[key] = str(folder / name)
    env.update(USERPROFILE=env["HOME"], TMP=env["TEMP"], TMPDIR=env["TEMP"],
               UV_OFFLINE="1", UV_NO_SYNC="1", PYTHONDONTWRITEBYTECODE="1",
               GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_TERMINAL_PROMPT="0", LANGSMITH_TRACING="false",
               LANGCHAIN_TRACING_V2="false", DO_NOT_TRACK="1", OPENSPEC_TELEMETRY="0")
    save(folder / "request.json", dict(modules=modules, run=run, worker=worker, collect=collect))
    start = time.monotonic_ns()
    expired = False
    with (folder / "output.log").open("xb") as log:
        proc = subprocess.Popen([sys.executable, "-B", str(Path(__file__).resolve()), "--worker",
                                 str(folder)], cwd=root, stdout=log, stderr=subprocess.STDOUT,
                                env=env, start_new_session=os.name != "nt")
        try:
            proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            expired = True
        finally:
            if os.name == "nt":
                if proc.poll() is None:
                    subprocess.run(["taskkill.exe", "/PID", str(proc.pid), "/T", "/F"],
                                   stdout=log, stderr=subprocess.STDOUT, timeout=20)
            else:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            proc.wait(timeout=20)
    code = 124 if expired else proc.returncode
    save(folder / "exit.json", dict(code=code, timeout=expired, pid=proc.pid,
                                   elapsed_ns=time.monotonic_ns()-start))
    return code


def lines(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_bytes().splitlines()] if path.exists() else []


def verify_worker(folder: Path, ids: list[str], run: str, label: str) -> list[dict]:
    rows = lines(folder / "events.jsonl")
    observed = {r["nodeid"] for r in rows if r["phase"] == "teardown"}
    unfinished = set(ids) - observed
    require(not unfinished, f"{label} unfinished: {len(unfinished)} cases, including {sorted(unfinished)[:3]}")
    require(not lines(folder / "errors.jsonl"), "selection or collection error")
    require(json.loads((folder / "ids.json").read_bytes()) == ids, "worker collection changed")
    status = read(folder / "exit.json")
    require(not status["timeout"], "timeout")
    check_phases(ids, rows, run, label, status["code"])
    warnings = lines(folder / "warnings.jsonl")
    require(all(w["run"] == run and w["worker"] == label for w in warnings), "foreign warning")
    return warnings


def schedule(modules: list[str], costs: dict[str, float], cap: int) -> tuple[list[str], list[list[str]]]:
    require(1 <= cap <= WORKERS, "worker limit")
    require(len(set(modules)) == len(modules), "duplicate module")
    isolated = [m for m in modules if m not in costs]
    groups = [[] for _ in range(cap)]
    totals = [0.0] * cap
    for module in sorted((m for m in modules if m in costs), key=lambda m: -costs[m]):
        index = totals.index(min(totals))
        groups[index].append(module)
        totals[index] += costs[module]
    return isolated, [sorted(group, key=modules.index) for group in groups if group]


def execute(root: Path, folder: Path, assignments: dict[str, list[str]], costs: dict[str, float],
            cap: int, run: str) -> dict[str, list[str]]:
    exclusive, groups = schedule(list(assignments), costs, cap)
    work = {f"w{i}": group for i, group in enumerate(groups)}
    if exclusive:
        work["solo"] = exclusive
    save(folder / "plan.json", work)

    def dispatch(label: str) -> int:
        return run_worker(root, folder / label, work[label], run, label, 14400)

    if exclusive and dispatch("solo"):
        raise ValueError("exclusive worker failed, see private logs")
    with ThreadPoolExecutor(max_workers=cap) as pool:
        statuses = list(pool.map(dispatch, [k for k in work if k != "solo"]))
    require(not any(statuses), "parallel worker failed, see private logs")
    return work


def check_pair(first: dict, second: dict) -> None:
    require(first["run"] != second["run"] and second["attempt"] == first["attempt"] + 1,
            "not consecutive")
    for key in ("pin", "config"):
        require(first[key] == second[key], f"different {key}")
    # Unversioned evidence retains the original strict 15-minute rule.
    maximum = LEGACY_MAX_NS
    if "policy" in first or "policy" in second:
        require(first.get("policy") == second.get("policy") == POLICY, "different timing policy")
        maximum = LIMIT_NS
    for result in (first, second):
        elapsed = result["elapsed_ns"]
        require(type(elapsed) is int and 0 < elapsed <= maximum, "elapsed budget")
        require(result["passed"] is True, "unsuccessful run")


def group_ids(ids: list[str]) -> dict[str, list[str]]:
    result = {}
    for case in ids:
        result.setdefault(case.split("::")[0], []).append(case)
    return result


def original_ids(manifest: dict, ids: list[str]) -> list[str]:
    groups = group_ids(ids)
    original = []
    for module, expected in manifest["modules"].items():
        require(module in groups and digest(sorted(groups[module])) == expected,
                f"frozen collection changed: {module}")
        original.extend(groups[module])
    return original


def costs() -> dict[str, float]:
    table = read(ROOT / "scripts/framework_test_costs.json")
    require(digest(table) == COST_PIN, "scheduling inventory drift")
    return table


def configure_git() -> str:
    """Use the same Git for Windows installation without its extra launcher process."""
    import shutil
    path = Path(shutil.which("git")).resolve()
    direct = path.parents[1] / "ucrt64/bin/git.exe"
    if os.name == "nt" and path.parent.name == "cmd" and direct.is_file():
        for args in (["--version"], ["--exec-path"], ["config", "--list"], ["rev-parse", "HEAD"]):
            require(subprocess.check_output([path, *args]) == subprocess.check_output([direct, *args]),
                    "Git launchers differ")
        os.environ["PATH"] = str(direct.parent) + os.pathsep + os.environ["PATH"]
        path = direct
    return sha256(path.read_bytes()).hexdigest()


def run_id(folder: Path) -> str:
    return read(folder / "identity.json")["run"]


def pytest_configure(config) -> None:
    """Record the ordinary serial pytest command when explicitly loaded as a plugin."""
    if "FRAMEWORK_SERIAL_DIR" in os.environ:
        path = Path(os.environ.pop("FRAMEWORK_SERIAL_DIR"))
        os.environ.pop("PYTHONPATH", None)
        config.pluginmanager.register(Observer(path, run_id(path), "serial"))


def file_pin(folder: Path) -> str:
    return digest({p.relative_to(folder).as_posix(): sha256(p.read_bytes()).hexdigest()
                   for pattern in ("*.json", "*.jsonl", "*.log", "*/*.json", "*/*.jsonl", "*/*.log")
                   for p in folder.glob(pattern) if p != folder / "receipt.json"})


def serial(folder: Path, manifest: dict, pin: str) -> None:
    import shutil
    env = dict(os.environ, PYTHONPATH=str(ROOT), FRAMEWORK_SERIAL_DIR=str(folder))
    with (folder / "output.log").open("xb") as log:
        child = subprocess.run([shutil.which("uv"), "run", "--offline", "--no-sync", "pytest",
                                "-q", "-vv", "-p", "scripts.run_framework_tests",
                                "-p", "no:cacheprovider", "--basetemp", str(folder / "p")],
                               cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
    save(folder / "exit.json", dict(code=child.returncode, timeout=False))
    ids = json.loads((folder / "ids.json").read_bytes())
    check_inventory(original_ids(manifest, ids), ids, ids, pin, inputs()[1])
    verify_worker(folder, ids, run_id(folder), "serial")
    save(folder / "receipt.json", dict(pin=pin, files=file_pin(folder)))


def reference(path: Path, pin: str) -> tuple[list[str], list[dict]]:
    require(read(path / "receipt.json") == dict(pin=pin, files=file_pin(path)), "reference drift")
    ids = json.loads((path / "ids.json").read_bytes())
    return ids, verify_worker(path, ids, run_id(path), "serial")


def warning_set(rows: list[dict]) -> Counter:
    return Counter((r["category"], r["text"], r["nodeid"], r["when"]) for r in rows)


def assess(folder: Path, manifest: dict, expected: list[str], warnings: list[dict]) -> int:
    discovery = folder / "collect"
    require(read(discovery / "request.json") == dict(modules=[], run=run_id(folder),
                                                     worker="collect", collect=True),
            "discovery assignment drift")
    require(read(discovery / "exit.json")["code"] == 0 and
            not lines(discovery / "errors.jsonl"), "discovery failure")
    ids = json.loads((discovery / "ids.json").read_bytes())
    original = original_ids(manifest, ids)
    check_inventory(original, expected, ids, digest(expected), digest(ids))
    by_module = group_ids(ids)
    exclusive, parallel = schedule(list(by_module), costs(), WORKERS)
    work = {f"w{i}": group for i, group in enumerate(parallel)}
    if exclusive:
        work["solo"] = exclusive
    require(work == read(folder / "plan.json"), "assignment drift")
    require(not lines(discovery / "events.jsonl"), "unexpected execution in discovery")
    actual = {p.parent.name for p in folder.glob("*/events.jsonl") if p.parent != discovery}
    require(actual == set(work), "unexpected worker reports")
    seen = []
    for label, group in work.items():
        require(read(folder / label / "request.json") == dict(
            modules=group, run=run_id(folder), worker=label, collect=False), "worker assignment drift")
        assigned = [case for name in group for case in by_module[name]]
        seen.extend(verify_worker(folder / label, assigned, run_id(folder), label))
    require(warning_set(seen) == warning_set(warnings), "warnings changed")
    return len(ids)


def full(folder: Path, ref: Path, manifest: dict, pin: str) -> None:
    expected, warnings = reference(ref, pin)
    discovery = folder / "collect"
    require(run_worker(ROOT, discovery, [], run_id(folder), "collect", 300, True) == 0,
            "collection failed")
    ids = json.loads((discovery / "ids.json").read_bytes())
    check_inventory(original_ids(manifest, ids), expected, ids, digest(expected), digest(ids))
    require(not lines(discovery / "errors.jsonl"), "discovery errors")
    try:
        execute(ROOT, folder, group_ids(ids), costs(), WORKERS, run_id(folder))
    except BaseException:
        completed = {r["nodeid"] for path in folder.glob("*/events.jsonl")
                     for r in lines(path) if r["phase"] == "teardown"}
        save(folder / "unfinished.json", sorted(set(ids) - completed))
        raise
    count = assess(folder, manifest, expected, warnings)
    require(pin == inputs()[1], "inputs changed during run")
    save(folder / "receipt.json", dict(pin=pin, files=file_pin(folder), count=count))


def pair(folder: Path, ref: Path, pin: str, config: str) -> None:
    import shutil
    trials = []
    for attempt in (1, 2):
        destination = folder / str(attempt)
        cmd = [shutil.which("uv"), "run", "--offline", "--no-sync", "python",
               "scripts/run_framework_tests.py", "--output", str(destination),
               "--reference", str(ref)]
        start = time.perf_counter_ns()
        code = subprocess.run(cmd, cwd=ROOT).returncode
        elapsed = time.perf_counter_ns() - start
        receipt = destination / "receipt.json"
        trial = dict(policy=POLICY, run=run_id(destination), attempt=attempt, elapsed_ns=elapsed, pin=pin,
                     config=config, passed=code == 0, receipt=digest(read(receipt)) if receipt.exists() else "")
        save(folder / f"attempt-{attempt}.json", trial)
        print(f"Attempt {attempt}: {elapsed/1e9:.3f} s, exit {code}", flush=True)
        require(code == 0, "failed benchmark")
        require(read(receipt)["pin"] == pin and read(receipt)["files"] == file_pin(destination),
                "child input or output drift")
        trials.append(trial)
    save(folder / "pair.json", {"digest": digest(trials), "run": run_id(folder)})
    check_pair(*trials)


def review(folder: Path, ref: Path, manifest: dict, pin: str, config: str) -> None:
    expected, warnings = reference(ref, pin)
    trials = []
    for attempt in (1, 2):
        child = folder / str(attempt)
        trial = read(folder / f"attempt-{attempt}.json")
        require(trial.get("policy") == POLICY and trial["pin"] == pin and trial["config"] == config and trial["attempt"] == attempt
                and trial["run"] == run_id(child), "trial binding")
        count = assess(child, manifest, expected, warnings)
        receipt = read(child / "receipt.json")
        require(receipt == dict(pin=pin, files=file_pin(child), count=count)
                and digest(receipt) == trial["receipt"], "report drift")
        trials.append(trial)
    require(read(folder / "pair.json") == {"digest": digest(trials), "run": run_id(folder)},
            "timing records changed")
    check_pair(*trials)
    print(f"Verified {len(expected)} cases in each run")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--serial", action="store_true")
    mode.add_argument("--pair", action="store_true")
    mode.add_argument("--review", action="store_true")
    parser.add_argument("--reference", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    check_environment(os.environ)
    require(Path.cwd().resolve() == ROOT, "run from the framework root")
    git = configure_git()
    manifest, pin = inputs()
    folder = args.output.resolve()
    require(not folder.is_relative_to(ROOT), "use new private storage outside this checkout")
    if not args.review:
        folder.mkdir()
        save(folder / "identity.json", {"run": uuid4().hex})
    if args.serial:
        serial(folder, manifest, pin)
        print("Reference verified", pin)
        return
    require(args.reference is not None, "supply --reference")
    ref = args.reference.resolve()
    config = digest([POLICY, git, COST_PIN, WORKERS, read(ref / "receipt.json")])
    if args.review:
        review(folder, ref, manifest, pin, config)
    elif args.pair:
        pair(folder, ref, pin, config)
    else:
        full(folder, ref, manifest, pin)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--worker"]:
        sys.exit(worker_main(Path(sys.argv[2])))
    main()

