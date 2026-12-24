"""Study listener with real host checks and a socket-free transport."""
from pathlib import Path
from types import SimpleNamespace
import json

import pytest

import unity_coder.playable_review as api

NAME = "2026-12-24-review-playable-candidates"


@pytest.fixture
def study(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1]/"scripts"))
    import verify_playable_review as driver
    base = tmp_path/"dev"
    change = base/"openspec/changes/archive"/NAME
    delta = change/"specs/playable-review/spec.md"
    delta.parent.mkdir(parents=True)
    delta.write_bytes(b"original")
    private = tmp_path/"study"
    target = private/"revised"
    session = "a"*32
    (target/session).mkdir(parents=True)
    (target/session/"image.png").write_bytes(b"image")
    receipt = target/(session+".json")
    receipt.write_text(json.dumps(dict(files=driver.media.tree(target/session))))
    pin = driver.digest(receipt.read_bytes())
    (target/"host.json").write_bytes(b"host")
    (private/"judge.json").write_bytes(b"judge")
    (private/"decisions.json").write_bytes(b"[]")
    profile = base/"profile"
    profile.write_bytes(b"profile")
    identity = dict(run="run", revision="contract", candidate="c", version=2)
    scope = dict(identity, build="b", evidence="pair", reference="original",
                 assessment=driver.digest(b"judge"), policy=driver.digest(b"profile"))
    view = dict(identity, usage={}, state="Owner review", review=dict(
        scope=scope, available=True, ready=True, build="b",
        results=dict(captures={"frame": [session, pin]})))
    files = {"photo": ("revised/"+session+"/image.png", driver.digest(b"image"))}
    monkeypatch.chdir(base)
    monkeypatch.setattr(driver, "BASE", base)
    monkeypatch.setattr(driver, "PROFILE", profile)
    monkeypatch.setattr(driver, "paired", lambda *_: (view, files))
    monkeypatch.setattr(driver.media, "confirm", lambda *_: {})
    for key, value in dict(REVIEW_ARCHIVE=NAME, REVIEW_ARCHIVE_GRANT="inspect",
            REVIEW_SPEC=driver.digest(b"original"), REVIEW_FIRST="first", REVIEW_PAIR="pair",
            REVIEW_HISTORY=driver.digest(b"[]"), MEDIA_HOST=driver.digest(b"host"),
            REVIEW_RIGHTS="inspect,launch,behavior,visual,reject,request_changes").items():
        monkeypatch.setenv(key, value)
    record = SimpleNamespace(delta=delta, private=private, receipt=receipt, calls=0)

    class Transport:
        def __init__(self, host, media):
            self.session = api.Session("127.0.0.1:12345")
            self.server_port = 12345
            self.host, self.media = host, media

        def __enter__(self):
            return self

        def __exit__(self, *args):
            self.session.close()

        def handle_request(self):
            record.calls += 1
            record.check(self.host, self.media)
            self.session.close()

    monkeypatch.setattr(api, "Workspace", Transport)

    def run(check):
        record.check = check
        driver.serve(private, {})
    record.run = run
    return record


def test_moved_review_reopens_read_only(study):
    stamps = []
    def inspect(host, media):
        view = host(dict(action="inspect"))
        assert view["archive"] == NAME and not view["ready"]
        assert not view["actions"] and not view["launch"]
        assert media.read("photo") == b"image"
        stamps.append(host(dict(action="current"))["stamp"])
        assert stamps[-1] == view["stamp"]
        for action in ("launch", "behavior", "visual", "reject", "request_changes",
                       "defer", "resume", "reconcile", "deliver"):
            with pytest.raises(ValueError):
                host(dict(action=action, stamp=view["stamp"], operation="active", note="x"))
        assert not (study.private/"review-actions.guard").exists()
        assert not (study.private/"session.json").exists()
    study.run(inspect)
    study.run(inspect)
    assert len(stamps) == 2 and stamps[0] == stamps[1]
    assert (study.private/"decisions.json").read_bytes() == b"[]"


@pytest.mark.parametrize("failure", ["delta", "receipt", "history", "revoked"])
def test_recheck_before_disclosure(study, failure):
    def inspect(host, media):
        assert media.read("photo") == b"image"
        path = dict(delta=study.delta, receipt=study.receipt,
                    history=study.private/"decisions.json", revoked=study.private/"revoked")[failure]
        path.write_bytes(b"substitute")
        with pytest.raises(ValueError):
            media.read("photo")
        with pytest.raises(ValueError):
            host(dict(action="inspect"))
    study.run(inspect)
    assert study.calls == 1


@pytest.mark.parametrize("name", ["", "../"+NAME, NAME+"/../"+NAME, "latest", NAME+","+NAME,
                                   "2026-12-25-review-playable-candidates", "2026-12-24-other"])
def test_exact_archive_only(study, monkeypatch, name):
    monkeypatch.setenv("REVIEW_ARCHIVE", name)
    with pytest.raises(ValueError):
        study.run(lambda *_: pytest.fail("unexpected disclosure"))
    assert study.calls == 0


@pytest.mark.parametrize("key", ["REVIEW_SPEC", "REVIEW_HISTORY", "REVIEW_ARCHIVE_GRANT"])
def test_wrong_pin_or_active_credentials(study, monkeypatch, key):
    monkeypatch.setenv(key, "wrong")
    with pytest.raises(ValueError):
        study.run(lambda *_: pytest.fail("foreign evidence"))
    assert study.calls == 0


def test_link_and_active_loss(study, monkeypatch):
    original = Path.is_symlink
    monkeypatch.setattr(Path, "is_symlink", lambda path: path == study.delta.parent or original(path))
    with pytest.raises(ValueError):
        study.run(lambda *_: pytest.fail("linked selection"))
    monkeypatch.setattr(Path, "is_symlink", original)
    monkeypatch.delenv("REVIEW_ARCHIVE")
    with pytest.raises(ValueError):
        study.run(lambda *_: pytest.fail("implicit archive"))
    assert study.calls == 0
