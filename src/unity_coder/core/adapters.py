"""StackAdapter is the sole boundary for language and toolchain behavior."""

from dataclasses import dataclass
from pathlib import Path
from typing import Literal, Mapping, Protocol

from .contracts import Interface
from .evidence import CompileResult, CostProfile, TestResult, Violation
from .ownership import PathRules


@dataclass(frozen=True)
class SymbolSpan:
    start: int
    end: int
    body: int
    declarations: tuple[tuple[int,int], ...]


class StackAdapter(PathRules, Protocol):
    def symbol_span(self, path: str, source: bytes, symbol: str, signature: str) -> SymbolSpan: ...
    def parse_check(self, files: Mapping[str, str | bytes]) -> tuple[Violation, ...]: ...
    def check_interfaces(self, files: Mapping[str, str | bytes], interfaces: tuple[Interface, ...]) -> tuple[Violation, ...]: ...
    def compile(self, project_root: Path) -> CompileResult: ...
    def run_tests(self, project_root: Path) -> TestResult: ...
    def resolve_test_symbol(self, test_id: str) -> tuple[str, str]: ...
    def lock_scope(self, project_root: Path) -> Literal["project", "directory", "none"]: ...
    def cost_profile(self) -> CostProfile: ...
