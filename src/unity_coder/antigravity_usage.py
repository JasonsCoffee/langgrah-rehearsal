"""Print current Gemini quota or read one saved usage receipt offline."""
import argparse
import json
from pathlib import Path

from .core.antigravity_cli import executable_path, quota_report


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receipt", type=Path, help="Read a saved worker receipt without contacting Google")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args(argv)
    try:
        if args.receipt:
            report = json.loads(args.receipt.read_bytes())
        else:
            report = {"quota": quota_report(executable_path())}
        quota = report["quota"]
        if args.json:
            print(json.dumps(report, indent=2))
            return
        if args.receipt:
            print(f'{report["model"]} / {report["operation_id"]}')
            print("Usage:", json.dumps(report["usage"]) if report["usage"] else "unavailable")
        if quota is None:
            print("Gemini quota remaining unavailable")
            return
        print(f'Gemini quota remaining as of {quota["observed_at"]}')
        for key, label in (("5h", "Five-hour"), ("weekly", "Weekly")):
            reading = quota[key]
            reset = reading.get("reset_time") or "unknown"
            print(f'{label}  {reading["remaining_percent"]:.2f}%  resets {reset}')
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.exit(1, f"Quota report unavailable ({type(error).__name__})\n")


if __name__ == "__main__":
    main()
