"""Version sandbox: install two versions of a package side by side.

Each version gets its own virtual environment so probes can run against
the old and the new version independently.
"""

from __future__ import annotations

import subprocess
import sys
import venv
from dataclasses import dataclass
from pathlib import Path

SANDBOX_ROOT = Path(".sandboxes")


@dataclass
class Environment:
    package: str
    version: str
    path: Path

    @property
    def python(self) -> Path:
        if sys.platform == "win32":
            return self.path / "Scripts" / "python.exe"
        return self.path / "bin" / "python"

    def run(self, code: str) -> subprocess.CompletedProcess:
        """Run a snippet of Python code inside this environment."""
        return subprocess.run(
            [str(self.python), "-c", code],
            capture_output=True,
            text=True,
            timeout=120,
        )


def create(package: str, version: str) -> Environment:
    """Create (or reuse) a virtual environment with package==version installed."""
    path = SANDBOX_ROOT / f"{package}-{version}"
    env = Environment(package, version, path)
    if not env.python.exists():
        venv.create(path, with_pip=True)
        subprocess.run(
            [str(env.python), "-m", "pip", "install", "--quiet", f"{package}=={version}"],
            check=True,
        )
    return env


def pair(package: str, old: str, new: str) -> tuple[Environment, Environment]:
    """Create the two environments for a version transition."""
    return create(package, old), create(package, new)
