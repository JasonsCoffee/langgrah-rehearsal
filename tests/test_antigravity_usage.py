"""Read-only current and historical quota reports."""
import json
import pytest


def test_live_report_uses_quota_without_prompt(monkeypatch, capsys):
    from unity_coder import antigravity_usage as report
    observed = {"5h": {"remaining_percent": 96.7, "reset_time": None},
                "weekly": {"remaining_percent": 97.68, "reset_time": None},
                "observed_at": "2026-12-15T00:00:00Z"}
    monkeypatch.setattr(report, "quota_report", lambda _: observed)
    report.main([])
    out = capsys.readouterr().out
    assert "96.70%" in out and "97.68%" in out


def test_receipts_are_read_offline_without_replacing_missing_quota(tmp_path, capsys, monkeypatch):
    from unity_coder import antigravity_usage as report
    monkeypatch.setattr(report, "quota_report", lambda _: pytest.fail("unexpected refresh"))
    path = tmp_path / "call.json"
    path.write_text(json.dumps({"operation_id": "id", "model": "gemini-4-neon-medium",
                                "usage": {"total_tokens": 40}, "quota": None}))
    report.main(["--receipt", str(path)])
    out = capsys.readouterr().out
    assert "40" in out and "unavailable" in out and "0%" not in out

