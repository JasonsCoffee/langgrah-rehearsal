"""Local retention operator for a private preview project. No implicit cleanup."""
import argparse
import json
import os
from pathlib import Path

from unity_coder.adapters.unity import UnityAdapter
from unity_coder.production_retention import Store, restore


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("report", "preview", "execute", "reconcile",
                                             "preserve", "restore"))
    parser.add_argument("--pin", help="Reviewed plan, accepted revision or trusted package digest")
    parser.add_argument("--summary", action="store_true", help="Omit per-item detail")
    args = parser.parse_args()
    action = args.operation
    if action not in ("report", "preview") and not args.pin:
        parser.error("A reviewed pin is required")

    def permit(operation: str, subject: str) -> bool:
        if operation == "report":
            return True
        return (operation == action and os.environ.get("RETENTION_GRANT") == operation+":"+subject)

    if action == "restore":
        package = restore(Path(os.environ["RETENTION_VAULT"]), args.pin,
                          Path(os.environ["RETENTION_DESTINATION"]), permit)
        print(json.dumps(dict(revision=package["revision"], files=len(package["files"]))))
        return

    # The isolated operator only knows absence of references for a specific,
    # independently reviewed file. General deployments supply live host callbacks.
    def referenced(name: str) -> bool | None:
        return False if os.environ.get("RETENTION_UNUSED") == name else None

    service = Store(Path(os.environ["RETENTION_ROOT"]), os.environ["RETENTION_PROJECT"],
                    os.environ["RETENTION_RUN"], UnityAdapter(), permit, referenced,
                    actor=os.environ["RETENTION_ACTOR"])
    if action in ("report", "preview"):
        result = service.preview()
        if args.summary:
            result["count"] = len(result.pop("items"))
    elif action == "preserve":
        result = dict(package=service.preserve(args.pin, Path(os.environ["RETENTION_VAULT"])))
    elif action == "reconcile":
        result = service.reconcile(args.pin)
    else:
        result = service.execute(args.pin)
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
