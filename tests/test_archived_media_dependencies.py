"""Disclosure must follow the pinned capture even without an inspection request."""
from dataclasses import replace
import json
import os
from pathlib import Path

import pytest

from test_playable_archive import study as study


@pytest.fixture
def pair(study):
    import verify_playable_review as driver
    view, files = driver.paired(None, None)
    review = view["review"]
    roots = {}
    for key, root, group, session in (
        ("photo", "revised", "captures", study.receipt.stem),
        ("original", "first", "baseline", "b"*32),
    ):
        folder = study.private/root/session
        folder.mkdir(parents=True, exist_ok=True)
        (folder/"image.png").write_bytes(key.encode())
        (folder/"image.rgb").write_bytes(b"pixels")
        (folder/"image.json").write_bytes(b'{"x":1}')
        receipt = folder.with_suffix(".json")
        receipt.write_text(json.dumps(dict(session=session, files=driver.media.tree(folder))))
        review["results"][group] = {"frame": [session, driver.digest(receipt.read_bytes())]}
        files[key] = (f"{root}/{session}/image.png", driver.digest(key.encode()))
        roots[key] = folder
    return roots, review, files


def denied(call):
    with pytest.raises(ValueError) as error:
        call()
    assert all(word not in str(error.value) for word in ("study", "image.", "pixels", "private"))


def test_repeat_and_restart(study, pair):
    def check(host, media):
        for key in pair[0]:
            assert media.read(key) == media.read(key) == key.encode()
        assert host.inspect()["actions"] == {}
    study.run(check)
    study.run(check)
    assert (study.private/"decisions.json").read_bytes() == b"[]"


@pytest.mark.parametrize("key", ["photo", "original"])
@pytest.mark.parametrize("name", ["image.rgb", "image.json"])
@pytest.mark.parametrize("ready", [True, False])
def test_companion_only(study, pair, key, name, ready):
    roots, review, _ = pair
    review["ready"] = ready
    path = roots[key]/name

    def check(host, media):
        if ready:
            host.inspect()
            assert media.read(key) == key.encode()
        stat = path.stat()
        path.write_bytes(b"x"*stat.st_size)
        os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns))
        if ready:
            denied(host.inspect)
        denied(lambda: media.read(key))
        denied(lambda: media.read(key))
        denied(host.inspect)
    study.run(check)
    assert (study.private/"decisions.json").read_bytes() == b"[]"


@pytest.mark.parametrize("fault", ["missing", "extra", "unreadable", "link", "junction"])
def test_unverifiable_inventory(study, pair, monkeypatch, fault):
    folder = pair[0]["photo"]
    path = folder/"image.rgb"

    def check(host, media):
        assert media.read("photo") == b"photo"
        if fault == "missing":
            path.unlink()
        elif fault == "extra":
            (folder/"extra").write_bytes(b"unexpected")
        elif fault == "unreadable":
            read = Path.read_bytes

            def guarded(item):
                if item == path:
                    raise PermissionError(str(item))
                return read(item)
            monkeypatch.setattr(Path, "read_bytes", guarded)
        else:
            method = "is_symlink" if fault == "link" else "is_junction"
            original = getattr(Path, method)
            marker = path if fault == "link" else folder
            monkeypatch.setattr(Path, method, lambda item: item == marker or original(item))
        denied(lambda: media.read("photo"))
        denied(host.inspect)
    study.run(check)


@pytest.mark.parametrize("fault", ["malformed", "foreign", "absent", "mapping", "escape"])
def test_unbound_frame(study, pair, fault):
    from verify_playable_review import digest
    roots, review, files = pair
    folder = roots["photo"]
    receipt = study.receipt
    record = json.loads(receipt.read_bytes())
    if fault == "foreign":
        record["session"] = roots["original"].name
    elif fault == "absent":
        del record["files"]["image.png"]
    elif fault == "mapping":
        files["photo"] = (files["photo"][0], digest(b"other"))
    elif fault == "escape":
        files["photo"] = (f"revised/{folder.name}/../{folder.name}/image.png", digest(b"photo"))
    receipt.write_text("[]" if fault == "malformed" else json.dumps(record))
    review["results"]["captures"]["frame"][1] = digest(receipt.read_bytes())

    def check(host, media):
        denied(lambda: media.read("photo"))
        if fault not in {"mapping", "escape"}:
            denied(host.inspect)
    study.run(check)


@pytest.mark.parametrize("key", ["photo", "original"])
def test_change_between_grants(study, pair, key):
    path = pair[0][key]/"image.rgb"

    def check(host, media):
        calls = []

        def change(name):
            grant = media.authorize(name)
            if not calls:
                assert grant
                path.write_bytes(b"broken")
                calls.append(name)
            return grant
        denied(lambda: replace(media, authorize=change).read(key))
        assert calls == [key]
        denied(lambda: media.read(key))
        path.write_bytes(b"pixels")
        assert media.read(key) == key.encode()
    study.run(check)
    assert not (study.private/"review-actions.guard").exists()
    assert (study.private/"decisions.json").read_bytes() == b"[]"
