# Release Notes -- v0.10.0

> Released: 2026-12-19

TSCodeKG 0.10.0 ships a Claude Code plugin. Install `tscodekg` once as a
global tool, add the Flux-Frontiers marketplace, and Claude Code starts the
MCP server for every project without a hand-written `.mcp.json` entry.

## What changed

**The `tscodekg` plugin.** The `plugin/` folder holds the plugin manifest,
its `.mcp.json`, a `bin/tscodekg-mcp` wrapper and the skills. The wrapper
runs the globally installed `tscodekg` and refuses a project virtualenv's
copy, so a stale per-repo install cannot shadow the tool. Every generated
file comes from `tscodekg mcp --write-plugin plugin`, and
`tests/test_plugin.py` fails when the committed files differ from what the
server generates. Install it with `/plugin marketplace add
Flux-Frontiers/KGRAG` and `/plugin install tscodekg@flux-frontiers`.

**A global install.** The README quick-start and `docs/INSTALLATION.md` now
install the command with `uv tool install tscode-kg`, the copy the plugin
runs. `pip install tscode-kg` remains the path for using TypeScriptKG as a
library. The `tscodekg` skill gives the same instructions and says that the
plugin already configures the server.

**Skills moved.** The `tscodekg` and `tscodekg-thorough-analysis` skills
live in `plugin/skills/`, and `.claude/skills/` links to them.

**Fixes and dependencies.** The error raised when `kg_utils` is missing no
longer names a `tscode-kg[kg]` extra that does not exist. The package
requires kgmodule-utils 0.37.0, which provides `--write-plugin`. The lock is
refreshed; it brings ty 1.5.0, whose renamed rules are reflected in the
type-check ignore comments.

## Upgrading

Nothing to do for library users: the API, the CLI and the index format are
unchanged, and no rebuild is needed. To use the plugin, run
`uv tool install tscode-kg` (or `uv tool upgrade tscode-kg`), then install
the plugin from the marketplace and remove any `tscodekg` entry from the
project's `.mcp.json`, or Claude Code starts the server twice.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
