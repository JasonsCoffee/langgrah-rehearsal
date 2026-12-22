"""One fresh Antigravity process per request. No project working directory."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from .ai_models import ModelError

MODEL = "gemini-4-neon-medium"
SETTINGS = {
    "useG1Credits": False,
    "permissions": {"deny": [
        "command(*)", "read_file(*)", "write_file(*)", "mcp(*)",
        "read_url(*)", "execute_url(*)", "download_url(*)",
    ]},
}
SCHEMA = {
    "type": "object",
    "properties": {"files": {"type": "object", "additionalProperties": {"type": "string"}},
                   "reason": {"type": "string"}},
    "required": ["files", "reason"],
    "additionalProperties": False,
}


_EDIT = {name: {"type":"string"} for name in ("path","source","expected","replacement")}
_EDIT.update(start={"type":"integer"},end={"type":"integer"})
COMPACT_SCHEMA = {
    "type":"object", "additionalProperties":False, "required":["format","edits","reason"],
    "properties":{"format":{"type":"string","enum":["compact-v1"]}, "reason":{"type":"string"},
                  "edits":{"type":"array","items":{"type":"object","properties":_EDIT,
                           "required":list(_EDIT),"additionalProperties":False}}},
}


def _unique(pairs: list[tuple[str,object]]) -> dict:
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate event key")
    return dict(pairs)


def executable_path() -> str:
    installed = Path.home() / "AppData/Local/agy/bin/agy.exe"
    if os.name == "nt" and installed.is_file():
        return str(installed)
    return shutil.which("agy") or "agy"


def _run(executable: str, args: list[str], payload: bytes, timeout: int) -> bytes:
    # Never pass provider keys or workspace-specific Git settings to a worker.
    env = {k: v for k, v in os.environ.items() if k.upper() in {
        "PATH", "HOME", "USERPROFILE", "SYSTEMROOT", "APPDATA", "LOCALAPPDATA",
        "TMP", "TEMP", "TMPDIR", "LANG", "USER", "USERNAME", "HOMEDRIVE", "HOMEPATH",
        "PATHEXT", "HTTP_PROXY", "HTTPS_PROXY", "NO_PROXY", "ALL_PROXY",
    }}
    try:
        with TemporaryDirectory(prefix="agy-") as folder:
            process = subprocess.run([executable, *args], cwd=folder, env=env,
                                     input=payload, capture_output=True, timeout=timeout)
        if process.returncode or len(process.stdout) > 16_000_000:
            raise ModelError("Antigravity CLI failed or exceeded response size")
        return process.stdout
    except (OSError, subprocess.SubprocessError):
        raise ModelError("Antigravity CLI unavailable or timed out") from None


def quota_report(executable: str) -> dict:
    """Read the account-wide Gemini pool, independently of local token budgets."""
    try:
        data = json.loads(_run(executable, ["usage", "--json"], b"", 30))
        if data["status"] != "SUCCESS":
            raise ValueError
        groups = data["command"]["data"]["groups"]
        group, = (g for g in groups if g["name"] == "Gemini Models")
        report = {}
        for window in ("5h", "weekly"):
            bucket, = (b for b in group["buckets"] if b["id"] == "gemini-" + window)
            fraction = bucket["remaining_fraction"]
            reset = bucket.get("reset_time")
            if (bucket["window"] != window or type(fraction) not in (int, float)
                    or not 0 <= fraction <= 1 or (reset is not None and not isinstance(reset, str))):
                raise ValueError
            report[window] = {"remaining_percent": round(fraction * 100, 2), "reset_time": reset}
        report["observed_at"] = datetime.now(timezone.utc).isoformat()
        return report
    except (ValueError, KeyError, TypeError):
        raise ModelError("Gemini subscription quota unavailable") from None


def exchange(executable: str, prompt: str, timeout: int, *, compact: bool = False) -> list[dict]:
    # A single user event followed by EOF avoids shell limits and conversation reuse.
    message = {"event": "user", "message": {"content": prompt}}
    args = ["--input-format", "stream-json", "--output-format", "stream-json",
            "--model", MODEL, "--disable-slash-commands", "--settings", json.dumps(SETTINGS),
            "--json-schema", json.dumps(COMPACT_SCHEMA if compact else SCHEMA), "--print-timeout", f"{timeout}s"]
    raw = _run(executable, args, (json.dumps(message) + "\n").encode(), timeout + 5)
    try:
        events = [json.loads(line,object_pairs_hook=_unique) for line in raw.splitlines() if line.strip()]
        if not all(isinstance(e, dict) for e in events):
            raise ValueError
        return events
    except ValueError:
        raise ModelError("Invalid Antigravity event stream") from None
