"""Differential execution of probe programs.

A probe is a small Python program that exercises part of a package's public
API and prints a result. Running the same probe against the old and new
version and comparing the outputs reveals behavioral changes.
"""

from __future__ import annotations

from dataclasses import dataclass

from .sandbox import Environment


@dataclass
class ProbeResult:
    probe: str
    old_output: str
    new_output: str

    @property
    def differs(self) -> bool:
        return self.old_output != self.new_output


def _output(env: Environment, code: str) -> str:
    result = env.run(code)
    if result.returncode != 0:
        last_line = result.stderr.strip().splitlines()[-1:] or [""]
        return f"ERROR: {last_line[0]}"
    return result.stdout.strip()


def run_probe(old: Environment, new: Environment, code: str) -> ProbeResult:
    """Run one probe against both versions."""
    return ProbeResult(code, _output(old, code), _output(new, code))
