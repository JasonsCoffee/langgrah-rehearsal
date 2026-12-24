"""Schema-aware disposable archive, interruption and evidence inspection."""
import pytest

from test_delivery_verify import (call, case, project, local, bundle, workspace, needs_cli,
                                  CHANGE, Path, json)

pytestmark = needs_cli


def verified(c):
    call(c, "reconcile")
    return call(c, "verify")


def archive(c, sync=True):
    proof = verified(c)
    preview = call(c, "plan", sync=sync)
    assert preview["completion"] == proof["completion"]
    c.allowed.update({"sync" if sync else "skip", "archive"})
    receipt = call(c, "archive", plan=preview["pin"])
    assert receipt["completion"] == c.head
    return receipt


def test_sync_interruption_and_history(case):
    c = case
    proof = verified(c)
    spec = c.config["root"]/"openspec/specs/queue/spec.md"
    preview = call(c, "plan", sync=True)
    pin = preview["pin"]
    assert not spec.exists() and "Preserve identity" in str(preview["changes"])
    with pytest.raises(ValueError):
        call(c, "archive", plan=pin)
    assert c.folder.exists() and not spec.exists()
    c.allowed.update({"sync", "archive"})
    destination = c.config["root"]/preview["destination"]
    destination.mkdir(parents=True)
    with pytest.raises(ValueError):
        call(c, "archive", plan=pin)
    destination.rename(destination.with_name("other"))
    assert not spec.exists()
    path = c.folder/"design.md"
    old = path.read_bytes()
    path.write_bytes(b"concurrent")
    with pytest.raises(ValueError):
        call(c, "archive", plan=pin)
    assert not spec.exists()
    path.write_bytes(old)

    class Crash(Exception):
        pass
    def cut(stage):
        if stage == "after_sync":
            raise Crash
    c.config["checkpoint"] = cut
    with pytest.raises(Crash):
        call(c, "archive", plan=pin)
    assert spec.exists() and c.folder.exists()
    c.config["checkpoint"] = lambda _: None
    receipt = call(c, "archive", plan=pin)
    assert not c.folder.exists() and (destination/".openspec.yaml").exists()
    assert receipt == call(c, "archive", plan=pin)
    assert "Preserve identity" in spec.read_text(encoding="utf8")
    assert call(c, "history", pin=pin)["proof"] == proof
    c.allowed.remove("inspect")
    with pytest.raises(ValueError):
        call(c, "history", pin=pin)
    c.allowed.add("inspect")
    target = destination/"tasks.md"
    old = target.read_bytes()
    target.write_bytes(b"substitute")
    with pytest.raises(ValueError):
        call(c, "history", pin=pin)
    target.write_bytes(old)
    record = c.run/"delivery/plan.json"
    saved = record.read_bytes()
    for data in (b"{", b'{"format_version":0}', b'{"format_version":99}'):
        record.write_bytes(data)
        with pytest.raises(ValueError):
            call(c, "history", pin=pin)
        assert record.read_bytes() == data
    record.write_bytes(saved)
    assert call(c, "history", pin=pin)["proof"] == proof


def test_explicit_no_sync(case):
    c = case
    receipt = archive(c, False)
    assert receipt["sync"] is False
    assert not (c.config["root"]/"openspec/specs/queue/spec.md").exists()
    assert not c.folder.exists()
    assert call(c, "history", pin=receipt["pin"])["proof"]["completion"] == c.head
