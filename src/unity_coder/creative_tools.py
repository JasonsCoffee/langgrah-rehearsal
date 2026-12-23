"""Host-only creative operations. Callbacks and policy observations are trusted."""
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from .core.resource_admission import Deferred
from typing import TypeVar

from .core.authority import Denied, Request
from .core.budget import BudgetLedger
from .core.creative_tools import Operation
from .production_assets import Library, Selection

T = TypeVar("T")


def source(lib: Library, kind: str, target: str, missing: Callable[[], T]) -> Selection | T:
    revision = lib._revision()
    choice = lib.select(kind, target)
    lib._check(revision)
    result = missing() if choice.action == "missing" else choice
    lib._check(revision)
    return result


def local_account(ledger: BudgetLedger) -> Callable[[Operation, str], bool]:
    """Local deterministic tools consume no model tokens. Preserve dispatch intent."""
    def account(op: Operation, event: str) -> bool:
        key = "creative-" + op.pin
        if event == "reserve":
            ledger.reserve(key, op.unit, 0, 0, binding=op.pin)
            ledger.dispatch(key)
        elif event == "unknown":
            ledger.uncertain(key)
        elif event == "settle":
            ledger.reconcile(key, 0, 0)
        elif event == "cancel":
            ledger.reconcile(key, 0, 0, outcome="not_sent")
        else:
            raise Denied("Unknown accounting event")
        return True
    return account


@contextmanager
def _capacity(lib: Library, op: Operation) -> Iterator[Callable[[], None]]:
    try:
        with lib.previews.schedule.reserve((op.unit,), op.mode, op.candidate, op.pin) as check:
            yield check
    except Deferred as exc:
        raise Denied("Capacity unavailable or reconciliation required") from exc


def perform(lib: Library, op: Operation, account: Callable[[Operation, str], bool],
            effect: Callable[[], T]) -> T:
    """Host permission covers the complete operation pin, including current creative scope."""
    revision = lib._revision()
    if not op.valid():
        raise Denied("Invalid operation")
    req = Request("coder", op.unit, "work" if op.destination == "local" else "send",
                  op.pin, op.destination)

    def current() -> None:
        lib._check(revision)
        if lib.permit(req) is not True:
            raise Denied("Operation not permitted")
        lib._check(revision)

    current()
    pending = None
    with _capacity(lib, op) as check:
        try:
            check()
            current()
            if account(op, "reserve") is not True:
                raise Denied("No reservation")
            try:
                check()
                current()
            except Exception:
                account(op, "cancel")
                raise
        except (Denied, ValueError) as exc:
            pending = exc
        if pending is None:
            try:
                result = effect()
            except BaseException:
                account(op, "unknown")
                raise
            if account(op, "settle") is not True:
                raise Denied("Reconciliation required")
    if pending is not None:
        raise pending
    current()
    return result
