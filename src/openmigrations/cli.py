"""Command-line entry point."""

from __future__ import annotations

import argparse
from pathlib import Path

from . import probes, sandbox


def main() -> None:
    parser = argparse.ArgumentParser(prog="openmigrations")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("probe", help="Run a probe file against two versions of a package")
    p.add_argument("package")
    p.add_argument("old_version")
    p.add_argument("new_version")
    p.add_argument("probe_file", type=Path)

    args = parser.parse_args()

    if args.command == "probe":
        old, new = sandbox.pair(args.package, args.old_version, args.new_version)
        result = probes.run_probe(old, new, args.probe_file.read_text())
        print(f"{args.old_version}: {result.old_output}")
        print(f"{args.new_version}: {result.new_output}")
        print("DIFFERENT" if result.differs else "same")


if __name__ == "__main__":
    main()
