"""Local presentation over an authenticated host. The client cannot supply paths."""
from collections.abc import Callable
from dataclasses import dataclass
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.resources import files
import json
from pathlib import Path
import secrets
import time

from .core.ownership import confined_path
from .production_assets import Library


@dataclass(frozen=True)
class Media:
    root: Path
    files: dict[str, tuple[str, str]]
    authorize: Callable[[str], object]

    def read(self, key: str) -> bytes:
        try:
            grant = self.authorize(key)
            if not grant:
                raise ValueError
            name, expected = self.files[key]
            data = confined_path(self.root, name).read_bytes()
            if sha256(data).hexdigest() == expected and grant == self.authorize(key):
                return data
        except (KeyError, OSError, ValueError, RuntimeError, TypeError):
            pass
        raise ValueError("Media unavailable. Refresh access and evidence.")


def scoped_media(root: Path, library: Library, entries: dict, grant: Callable) -> Media:
    """Entries are host-pinned (path, digest, asset ID, asset revision) tuples."""
    def current(key: str) -> object:
        _, _, asset, pin = entries[key]
        row = library.search("").get(asset)
        if row and row.revision == pin:
            return grant(asset, pin, key)
        return None
    return Media(root, {k: (v[0], v[1]) for k,v in entries.items()}, current)


class Session:
    def __init__(self, host: str):
        self.host = host
        self.token = secrets.token_urlsafe(32)
        self.deadline = time.monotonic()+3600

    def valid(self, host: str, origin: str, token: str) -> bool:
        return (time.monotonic() < self.deadline and host == self.host
                and origin == "http://"+host and bool(token)
                and secrets.compare_digest(self.token, token))

    def close(self) -> None:
        self.deadline = 0
        self.token = ""


class Workspace(ThreadingHTTPServer):
    """A single local operator session. All private operations use authenticated POST."""
    def __init__(self, operation: Callable[[dict], dict], media: Media):
        super().__init__(("127.0.0.1", 0), _Handler)
        self.session = Session(f"127.0.0.1:{self.server_port}")
        self.operation = operation
        self.media = media

    def server_close(self) -> None:
        if hasattr(self, "session"):
            self.session.close()
        super().server_close()


class _Handler(BaseHTTPRequestHandler):
    server: Workspace
    pages = {"/": ("index.html","text/html"), "/review.js": ("review.js","text/javascript"),
             "/review.css": ("review.css","text/css")}

    def log_message(self, format: str, *args: object) -> None:
        pass

    def reply(self, code: int, data: bytes, mime: str = "application/json") -> None:
        self.send_response(code)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy",
                         "default-src 'self'; img-src blob:; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        try:
            self.wfile.write(data)
        except ConnectionError:
            # A disconnected client must reopen durable receipts before any retry.
            self.close_connection = True

    def do_GET(self) -> None:
        if self.headers.get("Host") != self.server.session.host or self.path not in self.pages:
            self.reply(404, b"{}")
            return
        page, mime = self.pages[self.path]
        data = files("unity_coder").joinpath("review_workspace", page).read_bytes()
        self.reply(200, data, mime+"; charset=utf-8")

    def do_POST(self) -> None:
        try:
            self.connection.settimeout(5)
            headers = self.headers
            session = self.server.session
            def current() -> bool:
                return session.valid(headers.get("Host",""), headers.get("Origin",""),
                                     headers.get("X-Review",""))
            length = int(headers.get("Content-Length","0"))
            if (not current() or headers.get("Content-Type") != "application/json"
                    or not 0 < length <= 4096 or headers.get("Transfer-Encoding")):
                raise ValueError
            body = json.loads(self.rfile.read(length))
            if type(body) is not dict or not current():
                raise ValueError
            if self.path == "/media" and set(body) == {"key"}:
                data = self.server.media.read(body["key"])
                mime = "image/png"
            elif self.path == "/review":
                result = self.server.operation(body)
                data = json.dumps(result, allow_nan=False).encode()
                mime = "application/json"
            else:
                raise ValueError
            if not current():
                raise ValueError
        except Exception:
            self.reply(403, b'{"error":"Refresh the session, permission and selected evidence."}')
            return
        self.reply(200, data, mime)



class ReviewHost:
    """One projection for a registered control service and locally authenticated actions."""

    def __init__(self, root: Path, observe: Callable[[], dict],
                 actor: Callable[[str], str | None], package: Path,
                 claim: Callable, can_defer: Callable[[dict, str], bool], *, archive: str | None = None):
        from .core.playable_review import Decisions, Eligibility
        self.root, self.observe, self.archive = root, observe, archive
        self.actor = lambda action: actor(action) if archive is None or action == "inspect" else None
        self.package, self.claim, self.can_defer = package, claim, can_defer
        def eligibility() -> Eligibility:
            view = self.current()
            return Eligibility(view["scope"], view["ready"])

        self.book = Decisions(root, eligibility, self.actor)

    def current(self) -> dict:
        if not self.actor("inspect"):
            raise ValueError("Access revoked")
        snapshot = self.observe()
        data = snapshot["review"]
        scope = data["scope"]
        if (not data.get("available") or snapshot["state"] == "blocked"
                or any(snapshot[k] != scope[k] for k in ("candidate", "revision", "run"))
                or data["build"] != scope["build"] or not self.actor("inspect")):
            raise ValueError("Refresh the registered review")
        # The trusted observation aggregates mandatory checks. Require the
        # corresponding independent recommendation from that same observation.
        judge = data.get("results", {}).get("independent")
        ready = (self.archive is None and data.get("ready") is True and isinstance(judge, dict)
                 and judge.get("recommend") is True and judge.get("blockers") == [])
        return {**snapshot, **data, "ready": ready, **{k: snapshot[k] for k in
                ("state", "version", "run", "candidate", "revision", "usage")}}

    def inspect(self) -> dict:
        view = self.current()
        view.pop("review")
        history = self.book.history()
        rows = [r["action"] for r in history if r["scope"] == view["scope"]]
        closed = bool({"reject", "request_changes"}.intersection(rows))
        view["history"] = [*view.get("history", []), *history]
        labels = dict(behavior="Accept behavior", visual="Accept visuals", defer="Defer limitation",
                      request_changes="Request changes", reject="Reject")
        view["actions"] = {k: v for k,v in labels.items() if not closed and self.actor(k)
                           and (k not in ("behavior", "visual") or view["ready"] is True)}
        view["launch"] = bool(not closed and self.actor("launch"))
        if self.archive is not None:
            view.update(archive=self.archive, state="Archived · read only",
                        pending="Historical decisions only", actions={}, launch=False)
        elif closed:
            view["state"] = "Impact review" if "request_changes" in rows else "Rejected"
            view["pending"] = "Direction closed. Review the affected work before proceeding."
        elif view["ready"] is True:
            pending = sorted({"behavior", "visual"}.difference(rows))
            view["pending"] = "Awaiting "+", ".join(pending) if pending else "Reviewed. No delivery grant."
        view["stamp"] = sha256(json.dumps(view, sort_keys=True, allow_nan=False).encode()).hexdigest()
        if not self.actor("inspect") or self.book.history() != history:
            raise ValueError("Refresh changed authority or history")
        return view

    def __call__(self, body: dict) -> dict:
        from .adapters.unity.playable_review import launch
        from .core.storage import file_guard
        action = body["action"]
        if action in ("inspect", "current"):
            view = self.inspect()
            return view if action == "inspect" else {"stamp": view["stamp"]}
        if self.archive is not None:
            raise ValueError("Archived reviews are read only")
        with file_guard(self.root, "review-actions.guard"):
            view = self.inspect()
            if view["stamp"] != body["stamp"]:
                raise ValueError("Refresh stale request")
            if action == "launch" and view["launch"]:
                with self.claim():
                    receipt = launch(self.root, self.package, view["build"], view["candidate"],
                                     body["operation"], lambda: self.inspect()["stamp"] == body["stamp"])
                return dict(message="Started player · session "+receipt["session"], receipt=receipt)
            if action not in view["actions"] or (action == "defer" and
                    self.can_defer(view["scope"], body["note"]) is not True):
                raise ValueError("Action unavailable")
            entry = self.book.record(view["scope"], action, body["operation"], body["note"], view["ready"])
            return dict(message="Recorded "+action, receipt=entry)


def local_request(port: int, token: str, body: dict) -> dict:
    """CLI client for an operator-issued private session."""
    from http.client import HTTPConnection
    client = HTTPConnection("127.0.0.1", port, timeout=30)
    try:
        client.request("POST", "/review", json.dumps(body), {
            "Content-Type": "application/json", "Origin": f"http://127.0.0.1:{port}", "X-Review": token})
        response = client.getresponse()
        if response.status != 200:
            raise ValueError("Refresh session or authority")
        return json.loads(response.read())
    finally:
        client.close()
