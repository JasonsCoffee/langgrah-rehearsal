"""Read-only host observations. Adapters supply canonical project identities."""
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Tool:
    name: str
    version: tuple[int, ...]
    mode: str
    commands: tuple[str, ...]
    permissions: tuple[str, ...]
    expires: float

    def problem(self, name: str, minimum: tuple[int, ...], mode: str,
                command: str, permission: str, now: float) -> str | None:
        if not self.name or self.name != name:
            return f"missing tool {name}"
        if not isfinite(now) or not isfinite(self.expires) or now >= self.expires:
            return f"stale observation of {name}"
        if (not minimum or any(type(n) is not int or n < 0 for n in (*self.version, *minimum))
                or self.version < minimum):
            return f"incompatible version of {name} for {command}"
        if not mode or mode != self.mode:
            return f"unsupported mode {mode} for {name}"
        if not command or command not in self.commands:
            return f"missing command {command} for {name}"
        if not permission or permission not in self.permissions:
            return f"missing permission {permission} for {name}"
        return None


@dataclass(frozen=True)
class Session:
    owner: str
    project: str
    identity: str
    process: str
    revision: str

    def problem(self, candidate: str) -> str | None:
        if (self.owner != "framework" or not all((self.identity, self.process, self.project,
                                                 self.revision)) or candidate != self.revision):
            return (f"Protect {self.owner or 'unknown'} session {self.identity or '?'} "
                    f"on project {self.project or '?'} at revision {self.revision or '?'}")
        return None

    def permits(self, action: str, current: "Session", grants: set[str]) -> bool:
        """The host supplies grants scoped to this exact process and revision."""
        return (action in {"close", "restart"} and action in grants
                and self == current and self.problem(current.revision) is None)
