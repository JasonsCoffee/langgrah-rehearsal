"""Test-only rendezvous and process boundary for in-flight observations."""
from collections.abc import Callable
from concurrent.futures import Future, ThreadPoolExecutor, wait
import importlib
import os
from pathlib import Path
import signal
import subprocess
import sys
from threading import Condition
from time import monotonic
from typing import TypeVar

T = TypeVar("T")


class Gate:
    """One operation, one action while all expected callbacks are parked."""

    def __init__(self, expected: set[str], stage: str, *, readiness: float = 30,
                 parked: float = 45, completion: float = 30):
        if not expected:
            raise ValueError("empty observation")
        self.expected = frozenset(expected)
        self.stage = stage
        self.readiness, self.parked, self.completion = readiness, parked, completion
        self.arrived: set[str] = set()
        self.released = False
        self._condition = Condition()
        self._failure: Exception | None = None
        self._start = monotonic()

    def _detail(self, phase: str) -> str:
        return (f"{phase} after {monotonic() - self._start:.3f}s, stage={self.stage}, "
                f"expected={sorted(self.expected)}, arrived={sorted(self.arrived)}")

    def wait_for_arrival(self, name: str, timeout: float) -> bool:
        with self._condition:
            return self._condition.wait_for(lambda: name in self.arrived, timeout)

    def park(self, name: str, stage: str) -> None:
        with self._condition:
            try:
                if stage != self.stage:
                    raise AssertionError(self._detail(f"unexpected stage {stage}"))
                if name not in self.expected:
                    raise AssertionError(self._detail(f"unexpected {name}"))
                if name in self.arrived:
                    raise AssertionError(self._detail(f"duplicate {name}"))
                if self.released:
                    raise AssertionError(self._detail(f"late arrival {name}"))
                self.arrived.add(name)
                self._condition.notify_all()
                if not self._condition.wait_for(lambda: self.released, self.parked):
                    raise TimeoutError(self._detail("parked"))
            except Exception as exc:
                # A rejected worker may be inside a pool waiting to join its peer.
                self._failure = self._failure or exc
                self._condition.notify_all()
                raise

    def _wake(self, future: Future) -> None:
        with self._condition:
            self._condition.notify_all()

    def _ready(self, future: Future) -> None:
        with self._condition:
            deadline = self._start + self.readiness
            self._condition.wait_for(
                lambda: self._failure or future.done() or self.arrived == self.expected,
                max(0, deadline - monotonic()))
            if self._failure:
                raise self._failure
            if future.done():
                future.result()
                raise AssertionError(self._detail("early completion"))
            if self.arrived != self.expected or monotonic() > deadline:
                raise TimeoutError(self._detail("readiness"))

    def run(self, work: Callable[[], T], action: Callable[[], None]) -> T:
        # A pool context would implicitly join forever on the timeout path.
        pool = ThreadPoolExecutor(1)
        self._start = monotonic()
        primary = None
        try:
            future = pool.submit(work)
            future.add_done_callback(self._wake)
            try:
                self._ready(future)
                action()
            except BaseException as exc:
                primary = exc
            finally:
                with self._condition:
                    self.released = True
                    self._condition.notify_all()
            try:
                if wait([future], timeout=self.completion).not_done:
                    raise TimeoutError(self._detail("completion"))
                result = future.result()
                if self._failure:
                    raise self._failure
            except BaseException as exc:
                if primary is None:
                    raise
                if exc is not primary:
                    primary.add_note(f"cleanup: {exc!r}")
            if primary is not None:
                raise primary
            return result
        finally:
            pool.shutdown(wait=False)


def supervise(command: list[str], log: Path, timeout: float = 120) -> None:
    """Capture failures outside the owned process, including a stuck pool exit."""
    deadline = monotonic() + timeout
    with log.open("xb") as output:
        child = subprocess.Popen(command, stdout=output, stderr=subprocess.STDOUT,
                                 start_new_session=os.name != "nt")
        try:
            code = child.wait(timeout=max(0, deadline - monotonic()))
        except BaseException as exc:
            if child.poll() is None:
                if os.name == "nt":
                    child.kill()  # Child owns a kill-on-close Windows job.
                else:
                    os.killpg(child.pid, signal.SIGKILL)
            child.wait(timeout=5)
            output.write(b"watchdog: owned process terminated\n")
            if isinstance(exc, subprocess.TimeoutExpired):
                raise TimeoutError("observation watchdog expired") from exc
            raise
    if code:
        raise AssertionError(log.read_text(encoding="utf8", errors="replace"))


def isolated(body: Callable) -> Callable:
    """Collect once in pytest and execute the real fixture and assertions together."""
    def case(tmp_path: Path) -> None:
        log = tmp_path / "observation.log"
        supervise([sys.executable, "-I", "-B", "-u", "-X", "utf8", str(Path(__file__).resolve()),
                   body.__module__, body.__name__, str(tmp_path)], log)
        if b"observation complete" not in log.read_bytes().splitlines():
            raise AssertionError("child exited without completing the observation")

    case.__name__ = body.__name__
    case.body = body
    return case


def _child(module: str, name: str, root: Path) -> None:
    sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path.cwd())]
    from scripts.run_framework_tests import own_descendants
    own_descendants()
    from test_contracts import bundle
    from test_workspaces import workspace
    from test_local_executor import local

    # These three fixtures are plain factories with no finalizers. Build them
    # in the child so no live lease, lock, or worker must cross a process.
    project = bundle.__wrapped__(root)
    tree = workspace.__wrapped__(project, root)
    target = getattr(importlib.import_module(module), name)
    target.body(local.__wrapped__(tree, root))
    print("observation complete", flush=True)


if __name__ == "__main__":
    _child(sys.argv[1], sys.argv[2], Path(sys.argv[3]))
