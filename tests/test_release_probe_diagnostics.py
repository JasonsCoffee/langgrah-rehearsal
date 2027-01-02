"""Offline controls for safe baseline probe diagnostics."""
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

from test_release_baseline import Study, TOOL, digest
from test_release_blockers import args, tool


@pytest.fixture(scope="module")
def fixture(tmp_path_factory):
    return Study(tmp_path_factory.mktemp("diagnostic"))


def blocked(tool, cmd, capsys, reason):
    assert tool.main(cmd) == 2
    out, err = capsys.readouterr()
    assert not err
    assert json.loads(out) == {"state": "blocked", "reason": reason}


def rows(file):
    raw = file.read_text(encoding="utf8")
    assert "PRIVATE_SENTINEL" not in raw and str(file.parent) not in raw.replace("\\\\", "\\")
    return [json.loads(line) for line in raw.splitlines()]


@pytest.mark.parametrize("name,kind,reason", [
    ("pnpm", "timeout", "timeout"), ("node", "denied", "access"),
    ("uv", "missing", "launch"), ("pnpm", "bad", "exit"), ("node", "bytes", "invalid"),
])
def test_tool_failure(tool, fixture, tmp_path, monkeypatch, capsys, name, kind, reason):
    calls = []
    monkeypatch.setattr(tool.shutil, "which", lambda x: "PRIVATE_SENTINEL" if x == name else None)

    def fail(command, **kw):
        calls.append(kw["timeout"])
        if kind == "bytes":
            return b"PRIVATE_SENTINEL\xff"
        raise {"timeout": subprocess.TimeoutExpired(command, 15),
               "denied": PermissionError(13, "PRIVATE_SENTINEL"),
               "missing": FileNotFoundError("PRIVATE_SENTINEL"),
               "bad": subprocess.CalledProcessError(42, command, stderr=b"PRIVATE_SENTINEL")}[kind]

    monkeypatch.setattr(subprocess, "check_output", fail)
    log = tmp_path/"journal"
    cmd = args(fixture)
    expected = f"version-{name}-{reason}"
    blocked(tool, cmd, capsys, expected)
    blocked(tool, cmd + ["--diagnostics", str(log)], capsys, expected)
    assert calls == [15, 15] and not fixture.out.exists()
    records = rows(log)
    pair = [row for row in records if row.get("tool") == name]
    assert [row["event"] for row in pair] == ["start", "end"]
    assert pair[0]["seq"] == pair[1]["seq"] and pair[0]["timeout"] == 15
    assert pair[1]["elapsed"] >= 0 and pair[1]["outcome"] == reason
    if kind == "bad":
        assert pair[1]["returncode"] == 42
    if kind == "denied":
        assert pair[1]["errno"] == 13


def test_git_and_policy_failures(tool, fixture, capsys, monkeypatch):
    def fail(cmd, **kw):
        assert kw["timeout"] == 90
        raise subprocess.CalledProcessError(128, cmd, stderr=b"PRIVATE_SENTINEL")

    with monkeypatch.context() as scoped:
        scoped.setattr(subprocess, "run", fail)
        blocked(tool, args(fixture), capsys, "git-exit")
    cmd = args(fixture)
    cmd[cmd.index("--policy")+1] += ".absent"
    blocked(tool, cmd, capsys, "policy-access")
    assert not fixture.out.exists()


def test_optional_absence(tool, fixture, monkeypatch):
    monkeypatch.setattr(tool.shutil, "which", lambda _: None)
    versions = tool.environment(fixture.repo)
    assert all(versions[name] is None for name in ("uv", "node", "pnpm"))


def test_locations(tool, fixture, tmp_path, capsys):
    old = tmp_path/"old"
    old.write_bytes(b"original")
    policy = fixture.policy.read_bytes()
    for dest in (old, fixture.out, fixture.policy, fixture.peer/"file", fixture.repo/"file",
                 tmp_path/"absent"/"file", tmp_path/"NUL", tmp_path/"log:stream"):
        blocked(tool, args(fixture) + ["--diagnostics", str(dest)], capsys, "diagnostics-location")
    assert fixture.policy.read_bytes() == policy and old.read_bytes() == b"original"
    assert not fixture.out.exists() and not (fixture.peer/"file").exists()
    assert not (fixture.repo/"file").exists()


def test_redirect(tool, fixture, tmp_path, capsys):
    target = tmp_path/"real"
    target.mkdir()
    link = tmp_path/"link"
    if os.name == "nt":
        import _winapi
        _winapi.CreateJunction(str(target), str(link))
    else:
        link.symlink_to(target, target_is_directory=True)
    blocked(tool, args(fixture) + ["--diagnostics", str(link/"record")], capsys,
            "diagnostics-location")
    assert not (target/"record").exists()


def test_interrupted_journal(tool, fixture, tmp_path, capsys, monkeypatch):
    log = tmp_path/"journal"
    write = os.write

    def interrupt(fd, data):
        if b'"end"' in bytes(data):
            raise OSError("PRIVATE_SENTINEL")
        return write(fd, data)

    monkeypatch.setattr(os, "write", interrupt)
    blocked(tool, args(fixture) + ["--diagnostics", str(log)], capsys, "diagnostics-write")
    records = rows(log)
    assert records and all(row["event"] == "start" for row in records)
    assert not fixture.out.exists()


def test_fixture_failure_and_identity(tmp_path):
    s = Study(tmp_path)
    raw_policy = s.policy.read_bytes()
    s.policy.write_bytes(b"PRIVATE_SENTINEL")
    s.run(ok=False)
    failed, = tmp_path.glob("probe-*.jsonl")
    before = failed.read_bytes()
    assert rows(failed)[-1]["outcome"] == "invalid"
    s.policy.write_bytes(raw_policy)
    pin = s.run()
    raw = s.out.read_bytes()
    assert pin == digest(raw)
    s.run(pin)
    traces = list(tmp_path.glob("probe-*.jsonl"))
    assert len(traces) == 3 and failed.read_bytes() == before
    for trace in traces:
        events = rows(trace)
        assert all(e["version"] == 1 for e in events)
        assert [e["seq"] for e in events if e["event"] == "start"] == sorted(
            e["seq"] for e in events if e["event"] == "end")
    result = subprocess.run([sys.executable, "-B", str(TOOL), *args(s, pin)],
                            capture_output=True, timeout=120)
    assert result.returncode == 0 and not result.stderr and json.loads(result.stdout)["pin"] == pin
    assert s.out.read_bytes() == raw and set(tmp_path.glob("probe-*.jsonl")) == set(traces)
