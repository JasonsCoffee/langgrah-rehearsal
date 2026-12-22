"""Host-owned versioned capabilities. Input data never names executable imports."""
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class Specialist:
    discipline: str
    role: str
    operation: str
    format: str
    hook: str
    version: str
    handler: Callable[[dict], dict]

    def pin(self) -> dict[str, str]:
        return {key: getattr(self, key) for key in
                ("discipline", "role", "operation", "format", "hook", "version")}


class Registry:
    roles = ("planner", "worker", "verifier")

    def __init__(self, providers: Iterable[Specialist] = ()) -> None:
        self._providers: list[Specialist] = []
        for provider in providers:
            self.register(provider)

    def register(self, provider: Specialist) -> None:
        if (provider.role not in self.roles or not callable(provider.handler)
                or not all(isinstance(v, str) and v.strip() for v in provider.pin().values())):
            raise ValueError("Invalid specialist registration")
        self._providers.append(provider)

    def resolve(self, request: Mapping[str, object]) -> dict[str, Specialist]:
        selected = {}
        for role in self.roles:
            matches = [p for p in self._providers if p.role == role and all(
                request.get(k) == v for k, v in p.pin().items() if k != "role")]
            if len(matches) != 1:
                raise ValueError(f"Expected one eligible {role}, found {len(matches)}")
            selected[role] = matches[0]
        return selected
