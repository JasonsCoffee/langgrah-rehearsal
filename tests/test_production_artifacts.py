"""Synthetic offline publication and collaboration acceptance controls."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from hashlib import sha256
import json

import pytest

from unity_coder.core.worker_handoff import Assignment, Exchange, Handoff


def registry(root, allow=lambda req: True, verify=lambda item: item.evidence == "verified"):
    from unity_coder.core.production_artifacts import Registry
    return Registry(root, "project/run", allow, verify)


def component(name, content, *dependencies):
    from unity_coder.core.production_artifacts import Artifact
    return Artifact(name, "producer", sha256(content).hexdigest(), "v1", dependencies,
                    ("integrity", "interface"), ("isolated only",), "verified")


def test_publication_isolated_and_denied(tmp_path):
    allowed = True
    verified = True
    reg = registry(tmp_path, lambda req: allowed, lambda a: verified and a.evidence == "verified")
    raw = b"component"
    a = component("asset", raw)
    with pytest.raises(ValueError):
        reg.publish(a, raw)
    reg.initialize()
    for bad in (replace(a, evidence="draft"), replace(a, checks=()), replace(a, sha256="0"*64)):
        with pytest.raises(ValueError):
            reg.publish(bad, raw)
    pin = reg.publish(a, raw)
    assert reg.publish(a, raw) == pin
    dest = tmp_path / "isolated"
    dest.mkdir()
    def integrate(metadata, data):
        assert metadata == a
        (dest / "asset").write_bytes(data)
    reg.use(pin, "consumer", integrate)
    assert (dest / "asset").read_bytes() == raw
    for wrong in (replace(pin, interface="v2"), replace(pin, sha256="1"*64),
                  replace(pin, revision="0"*64)):
        with pytest.raises(ValueError):
            reg.use(wrong, "consumer", lambda *_: pytest.fail("stale use"))
        with pytest.raises(ValueError):
            reg.publish(component("child", b"c", wrong), b"c")
    verified = False
    with pytest.raises(ValueError):
        reg.use(pin, "consumer", integrate)
    assert reg.history(pin, "reader") == a
    verified = True
    allowed = False
    for action in (lambda: reg.history(pin, "reader"), lambda: reg.publish(a, raw),
                   lambda: reg.use(pin, "consumer", integrate)):
        with pytest.raises(ValueError):
            action()
    assert not any(p.name in ("approval.json", "tasks.md") for p in tmp_path.rglob("*"))


def test_publication_compare_and_publish(tmp_path):
    reg = registry(tmp_path)
    reg.initialize()
    first = reg.publish(component("X", b"a"), b"a")
    def replace_first(data):
        try:
            return registry(tmp_path).publish(component("X", data), data, previous=first)
        except ValueError:
            return None
    with ThreadPoolExecutor(max_workers=2) as pool:
        winners = [p for p in pool.map(replace_first, (b"b", b"c")) if p]
    assert len(winners) == 1
    assert reg.hold(winners[0], "reader") is None
    assert reg.hold(first, "reader")


@pytest.mark.parametrize("damage", ["version", "truncated", "content"])
def test_publication_invalid_storage(tmp_path, damage):
    reg = registry(tmp_path)
    reg.initialize()
    pin = reg.publish(component("X", b"sample"), b"sample")
    path, = tmp_path.rglob("*.json")
    doc = json.loads(path.read_bytes())
    doc["version"] = 2 if damage == "version" else 1
    if damage == "content":
        doc["unexpected"] = "corrupt"
    raw = b"{" if damage == "truncated" else json.dumps(doc).encode()
    path.write_bytes(raw)
    with pytest.raises(ValueError):
        registry(tmp_path).use(pin, "reader", lambda *_: pytest.fail("corrupt use"))
    with pytest.raises(ValueError):
        reg.initialize()
    assert path.read_bytes() == raw


def test_propagation_transitive_and_history(tmp_path):
    reg = registry(tmp_path)
    reg.initialize()
    skeleton = component("skeleton", b"s")
    s = reg.publish(skeleton, b"s")
    clip = reg.publish(component("clip", b"c", s), b"c")
    bind = reg.publish(component("binding", b"b", clip), b"b")
    texture = reg.publish(component("texture", b"t"), b"t")
    new = reg.publish(component("skeleton", b"new"), b"new", previous=s)
    resumed = registry(tmp_path)
    assert resumed.history(s, "audit") == skeleton
    assert resumed.history(bind, "audit").dependencies == (clip,)
    for pin in (s, clip, bind):
        assert "skeleton" in resumed.hold(pin, "consumer")
        with pytest.raises(ValueError):
            resumed.use(pin, "consumer", lambda *_: pytest.fail("stale effect"))
    assert resumed.use(texture, "consumer", lambda a, data: data) == b"t"
    with pytest.raises(ValueError):
        resumed.publish(component("preview", b"p", bind), b"p")
    updated = resumed.publish(component("clip", b"c", new), b"c", previous=clip)
    assert updated != clip and resumed.hold(bind, "consumer")
    current = resumed.publish(component("binding", b"b", updated), b"b", previous=bind)
    assert resumed.hold(current, "consumer") is None
    assert resumed.hold(texture, "consumer") is None


def discussion(root, limit=2, permit=lambda req: True, question="q"):
    from unity_coder.core.discussion import Discussion
    a = Assignment("project", "run", 1, "a"*64, "unit", "coder", "base", "offline",
                   ("api@1",), ("no writes",), ("compile",), ("decision",))
    return Discussion(Handoff(root, permit), a, question, limit, "architect")


def begin(root, question="q"):
    d = discussion(root, question=question)
    d.handoff.start(d.assignment)
    d.handoff.record(d.assignment, Exchange(question, "question", "coder", "architect",
                                           "api@1", "Which interface?", "grant"))
    d.initialize()
    return d


def test_discussion_limit_and_resolution(tmp_path):
    d = begin(tmp_path)
    seen = []
    def ask():
        seen.append(1)
        return False, "still disputed"
    first = d.turn("one", ask)
    assert first.status == "open" and discussion(tmp_path).turn("one", ask) == first
    final = discussion(tmp_path).turn("two", ask)
    assert final.status == "escalated" and final.attempts == 2
    for key in ("api@1", "Which interface?", "coder", "architect", "still disputed"):
        assert key in final.summary
    assert discussion(tmp_path).turn("three", ask) == final and len(seen) == 2
    with pytest.raises(ValueError):
        discussion(tmp_path, limit=3).turn("four", ask)
    other = begin(tmp_path, "other")
    assert other.turn("first", lambda: (True, "use v1")).status == "resolved"
    assert other.turn("later", ask).status == "resolved" and len(seen) == 2


def test_discussion_interruption_and_revocation(tmp_path):
    d = begin(tmp_path)
    with pytest.raises(ValueError):
        discussion(tmp_path, permit=lambda _: False).turn("a", lambda: pytest.fail("revoked"))
    def interrupted():
        raise TimeoutError
    with pytest.raises(TimeoutError):
        d.turn("a", interrupted)
    for op in ("a", "b"):
        with pytest.raises(ValueError):
            discussion(tmp_path).turn(op, lambda: pytest.fail("unknown result replayed"))
