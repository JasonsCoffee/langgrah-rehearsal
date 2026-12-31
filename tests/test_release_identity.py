"""M11 release source and historical identity negative controls."""
import json
from pathlib import Path

from test_release_baseline import Study, digest, study, write


def test_verified_inventory_and_tamper(study):
    s = study
    pin = s.run()
    raw = s.out.read_bytes()
    data = json.loads(raw)
    assert data["history"]["measured"] != data["history"]["committed"]
    assert data["history"]["assessment"] == s.config["assessment"]
    assert data["history"]["parent"] == s.config["parent"]
    assert data["environment"]["git"] and data["environment"]["python"]
    assert data["exclusions"] and data["locks"]["uv.lock"] == digest(b"fixture")
    assert len(data["entries"]) == 8
    assert all(item["mode"] == "100644" and item["sha256"] for item in data["entries"])
    for key, value in [("version", 99), ("worktrees", []), ("extra", True),
                       ("locks", {}), ("history", {}), ("entries", data["entries"][1:]),
                       ("entries", data["entries"]+[data["entries"][0]]),
                       ("entries", [dict(x, mode="100755") for x in data["entries"]]),
                       ("entries", [dict(x, sha256="0"*64) for x in data["entries"]])]:
        write(s.out, json.dumps(dict(data, **{key: value}), sort_keys=True))
        s.run(digest(s.out.read_bytes()), False)
    s.out.write_bytes(raw)
    s.run("0"*64, False)
    s.run(pin)


def test_private_file_even_under_reviewed_tree(tmp_path):
    s = Study(tmp_path, "private/receipt.json")
    s.run(ok=False)
    assert not s.out.exists()


def test_wrong_sources(study):
    s = study
    for key, value in [("parent", s.config["tips"]["codex/rehearse-end-to-end-production"]),
                       ("inventory", "1"*64), ("report", "missing.md"),
                       ("measured", "0"*64), ("assessment", "0"*64), ("count", 3)]:
        initial = s.config[key]
        s.config[key] = value
        s.save()
        s.run(ok=False)
        assert not s.out.exists()
        s.config[key] = initial


def test_location_independent_source(tmp_path):
    results = []
    for i in ("first", "second"):
        root = tmp_path/i
        root.mkdir()
        s = Study(root)
        s.run()
        results.append(json.loads(s.out.read_bytes()))
    assert results[0]["locks"] == results[1]["locks"]
    assert [x for x in results[0]["entries"] if x["path"].startswith("src/")] == [
        x for x in results[1]["entries"] if x["path"].startswith("src/")]
