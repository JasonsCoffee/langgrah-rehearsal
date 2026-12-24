"""Adversarial scheduling at a fixed evidence identity."""
from concurrent.futures import ThreadPoolExecutor
from threading import Event

import pytest

from unity_coder.playable_review import ReviewHost


class Source:
    def __init__(self, root):
        self.root = root
        self.reads = 0
        self.withdraw_at = 100
        self.reason = "checks"
        self.identity = dict(candidate="c", revision="r", run="a", version=1)
        self.scope = dict(self.identity, build="b", policy="p", evidence="e", reference="f")

    def actor(self, action):
        return None if self.reason == "owner" and self.reads >= self.withdraw_at else "owner"

    def observe(self):
        self.reads += 1
        current = self.reads < self.withdraw_at
        if not current and self.reason == "missing":
            raise ValueError("Unavailable")
        judge = dict(recommend=current or self.reason != "judge", blockers=[])
        return dict(self.identity, state="waiting", usage={}, review=dict(
            available=True, scope=self.scope.copy(), build="b", ready=current,
            results=dict(independent=judge), pending="Checks pending"))

    def open(self):
        return ReviewHost(self.root, self.observe, self.actor, self.root, None, lambda *_: False)


def submit(host, action):
    return host(dict(action=action, operation=action, note="reason", stamp=host.inspect()["stamp"]))


@pytest.mark.parametrize("action", ["behavior", "visual"])
@pytest.mark.parametrize("reason", ["checks", "judge", "owner", "missing"])
@pytest.mark.parametrize("read", [3, 4])
def test_withdraw_during_submission(tmp_path, action, reason, read):
    source = Source(tmp_path)
    source.withdraw_at, source.reason = read, reason
    host = source.open()
    with pytest.raises(ValueError):
        submit(host, action)
    assert not (tmp_path/"decisions.json").exists()


def test_reopen_and_replay_require_current_checks(tmp_path):
    source = Source(tmp_path)
    host = source.open()
    first = submit(host, "behavior")
    assert first == submit(host, "behavior")
    assert not host.book.complete(source.scope)
    assert host.inspect()["pending"] == "Awaiting visual"
    submit(host, "visual")
    assert host.book.complete(source.scope)
    before = (tmp_path/"decisions.json").read_bytes()
    source.withdraw_at = 0
    reopened = source.open()
    assert not reopened.book.complete(source.scope)
    assert "visual" not in reopened.inspect()["actions"]
    with pytest.raises(ValueError):
        reopened.book.record(source.scope, "behavior", "behavior", "reason", True)
    assert before == (tmp_path/"decisions.json").read_bytes()
    submit(reopened, "request_changes")
    assert len(reopened.book.history()) == 3


def test_eligibility_writer_serializes_with_publication(tmp_path, monkeypatch):
    from unity_coder.core import playable_review as core
    source = Source(tmp_path)
    host = source.open()
    entered, release, started, changed = Event(), Event(), Event(), Event()
    write = core.atomic_write

    def pause(*args):
        entered.set()
        assert release.wait(10)
        write(*args)

    def withdraw():
        started.set()
        with host.book.guard():
            source.withdraw_at = 0
            changed.set()

    monkeypatch.setattr(core, "atomic_write", pause)
    with ThreadPoolExecutor(2) as workers:
        vote = workers.submit(submit, host, "visual")
        assert entered.wait(10)
        update = workers.submit(withdraw)
        try:
            assert started.wait(10)
            assert not changed.wait(.1)
        finally:
            release.set()
        vote.result()
        update.result()
    assert changed.is_set() and len(host.book.history()) == 1
    with pytest.raises(ValueError):
        submit(host, "behavior")
