# OpenMigrations

**What will actually break if I upgrade this dependency, and how do I fix it automatically?**

OpenMigrations is an open, machine-readable knowledge base of breaking changes and verified migration fixes for the most-depended-upon npm and PyPI packages.

> Status: early development. The experimental engine is being built; contributions and feedback are welcome.

## The problem

Dependency bots open millions of upgrade pull requests every week. When an upgrade crosses a major version, developers are on their own: the information they need is scattered across changelogs, issues and diffs, written for humans, and often incomplete. Many of the changes that hurt the most are never documented at all — a changed default value, a new exception, a subtly different return type.

The result is upgrade paralysis: projects freeze on outdated versions, and security patches are delayed because nobody can estimate what an upgrade will cost.

## The approach: every upgrade is an experiment

For each major version transition of a package, OpenMigrations:

1. **Discovers breaking changes by execution, not just by reading.** AI-generated probe programs run against the old and new versions side by side, surfacing behavioral changes no changelog mentions.
2. **Measures real-world blast radius.** The test suites of real downstream projects are run against the new version to see which breaking changes actually break code in the wild, and how often.
3. **Computes an Upgrade Cost Score** — a single, comparable number capturing how risky and how much work an upgrade is.
4. **Ships verified, self-tested fixes.** Each mechanical breaking change comes with a codemod validated on real dependent codebases.

## Outputs

- An open dataset of migration records (see [`schema/migration-record.schema.json`](schema/migration-record.schema.json))
- A public API
- An MCP server, so AI coding agents can query verified upgrade knowledge instead of guessing
- Codemods (jscodeshift / ast-grep for JavaScript and TypeScript, LibCST for Python)

## Who it is for

OpenMigrations is infrastructure. It is designed to be built on by dependency bots, IDEs, AI coding agents, security scanners and package registries.

## Architecture

```
registry + changelog collector
        │
        ▼
version sandbox (old & new side by side)
        │
        ├──► probe generation & differential execution
        ├──► downstream test runner (blast radius)
        ▼
breaking-change records ──► codemod writer ──► verification on real dependents
        │
        ▼
Upgrade Cost Score ──► dataset · API · MCP server
```

## Repository layout

```
src/openmigrations/   version sandbox, differential probes, CLI
probes/               probe programs, one folder per package
data/                 migration records (JSON)
codemods/             verified codemods
schema/               JSON schema for migration records
tests/
```

## Quick start

```
pip install -e .
openmigrations probe <package> <old_version> <new_version> probes/<package>/<probe>.py
```

## Roadmap

See [ROADMAP.md](ROADMAP.md).

## License

Code: MIT. Dataset: to be released under CC BY 4.0.
