# CLAUDE.md

This file provides guidance to Claude Code when working in this repository.

## Agent Identity


This repository is **Python** code (TypeScriptKG is a Python tool that indexes TS/JS repos). To explore *this* codebase, always use the **PyCodeKG** MCP tools before reading files — TypeScriptKG cannot index itself. The TypeScriptKG toolkit below is the product surface, used on TypeScript/JavaScript repositories.

```bash
# Index this repo with PyCodeKG (one-time setup; installs the pycodekg
# pre-commit hook that rebuilds the index and snapshots on every commit)
pycodekg init --repo .
```

---

## Project Overview

**Name:** tscode_kg
**Description:** A tool that indexes TypeScript/JavaScript codebases into a knowledge graph and exposes it via MCP for AI agents
**Stack:** Python/Poetry (tree-sitter extraction, kgmodule-utils SDK)
**Status:** In development

---

## Partnership & Values

**CRITICAL PRINCIPLE:** Consistency is essential. Every decision, pattern, and structure must maintain alignment across the codebase — and with PyCodeKG, the reference implementation of the KG-module approach. Inconsistency creates confusion, technical debt, and friction.

**Our Goal:** Write the cleanest, most efficient, beautiful code possible. Not just functional—exceptional.

---

## TypeScriptKG Toolkit

You have direct access to TypeScriptKG's full power through **two interfaces**:

### MCP Tools (Query the Live Index)
Always use these first — they're faster and source-grounded:

| Tool | Purpose | Example |
|------|---------|---------|
| `stats` | View node/edge counts by kind/relation | Understand graph structure |
| `query(q, k, hop, rels, max_nodes, min_score, max_per_module)` | Hybrid semantic + structural query with precision/diversity controls | "authentication middleware" |
| `pack(q, k, hop, ...)` | Extract source-grounded code snippets | Get relevant code for LLM analysis |
| `get_node(node_id)` | Fetch a single node by stable ID | Precise node lookup |
| `neighbors(node_id, rels, direction, limit)` | A node's one-hop edges and the nodes at their far ends | Immediate neighborhood |
| `callers(node_id, rel)` | Find all callers of a function, resolving cross-module `sym:` stubs | Understand call graph |
| `centrality(top, kinds, group_by)` | SIR PageRank — rank nodes or modules by structural importance | Identify hotspots before refactoring |
| `bridge_centrality(top)` | Module connectivity — orchestrator/hub modules | Understand coupling |
| `framework_nodes(top)` | SIR + connectivity — repo-defining hub modules | Architecture review |
| `explain(node_id)` | Natural-language explanation of a node | Understand a symbol's role |
| `find_definition_at(file, line)` | Reverse-resolve a source location to a node | IDE-style lookup |
| `rank_nodes` / `query_ranked` / `explain_rank` | CodeRank global and query-conditioned ranking | Prioritized exploration |
| `snapshot_list` / `snapshot_show` / `snapshot_diff` | Temporal metric snapshots | Track codebase evolution |

### CLI Commands (Build & Explore Locally)
Build or interact with the knowledge graph from the command line.

Each command is available as a `tscodekg <subcommand>` **or** (where noted) a dedicated `tscodekg-<name>` script — both forms are equivalent:

| Subcommand / Script alias | Purpose |
|---------------------------|---------|
| `init` / `tscodekg-init` | One-command setup: download model, build graph, install hooks, snapshot |
| `build` / `tscodekg-build` | SQLite graph + sqlite-vec index in one step (`--graph-only` / `--index-only` to split) |
| `query` / `tscodekg-query` | Run hybrid query over the graph |
| `pack` / `tscodekg-pack` | Generate source-grounded snippet packs |
| `analyze` / `tscodekg-analyze` | Run thorough codebase analysis |
| `explain` | Natural-language explanation of a node |
| `centrality` / `tscodekg-centrality` | SIR structural importance ranking |
| `bridges` | Module connectivity ranking |
| `framework-nodes` | Framework-like hub module detection |
| `snapshot save/list/show/diff/prune` | Temporal metric snapshots |
| `viz` / `tscodekg-viz` | Launch Streamlit interactive visualizer |
| `viz3d` / `tscodekg-viz3d` | Launch 3D PyVista/PyQt5 visualizer |
| `viz-timeline` / `tscodekg-viz-timeline` | Plotly timeline of snapshot metrics |
| `install-hooks` / `tscodekg-install-hooks` | Install pre-commit git hook for automatic snapshots |
| `download-model` / `tscodekg-download-model` | Cache the embedding model for offline use |
| `mcp` / `tscodekg-mcp` | Start MCP server for Claude/Cursor/Continue |

### Quick Examples

All `tscodekg` commands operate on TypeScript/JavaScript repositories — point
them at a TS/JS repo, not at this one:

```bash
# First-time setup in a TS/JS repo (downloads model, builds graph, installs hooks, snapshots)
tscodekg init --repo /path/to/ts-repo

# Build the knowledge graph
tscodekg build --repo /path/to/ts-repo

# Query the graph
tscodekg query "authentication middleware"

# Generate snippet pack for LLM analysis
tscodekg pack "error handling utilities"

# Run thorough architectural analysis
tscodekg analyze /path/to/ts-repo

# Start MCP server (for IDE integrations)
tscodekg mcp --repo /path/to/ts-repo
```

**Directory Includes:** Configure via `[tool.tscodekg].include` in the target repo's `pyproject.toml` (or `--help` for flags). When unset, all directories are indexed. See README for details.

For detailed options: `tscodekg <command> --help`

---

## Skills

The `tscodekg` and `tscodekg-thorough-analysis` Claude Code skills live in `plugin/skills/`, with a symlink to each at `.claude/skills/<name>`. The other repo-local skills live in `skills/`:

| Skill | Purpose |
|-------|---------|
| `tscodekg` | Install, configure, and use the TypeScriptKG MCP server and CLI |
| `tscodekg-thorough-analysis` | Run and interpret `tscodekg analyze` |
| `setup-tscodekg-mcp` | Wire up `.mcp.json` / IDE configs and verify the server |
| `sync-mcp-docs` | Sync the docs and skills to `tscodekg mcp --manifest` (required rule below) |
| `changelog-commit` | Keep-a-Changelog commit workflow |
| `release` | Version bump, changelog, tag, GitHub Release |

---

## Project-Specific Rules

### No Time Estimates
All plans, roadmaps, and task breakdowns MUST omit time estimates. Use phases, priorities, complexity ratings, and dependencies instead of dates or durations.

- Prefer `:param:` style docstrings

### MCP Tool Docs (Required)
- The server is built on `kg_utils.mcp`. Its instructions are generated: the hand-written `PREAMBLE` in `src/tscode_kg/mcp_server.py` followed by one line per tool, taken from each tool's docstring. Nothing lists the tools by hand, so a tool's docstring *is* its documentation: any change to a tool's signature, parameters, defaults or behavior updates its docstring in the same commit.
- `stats`, `query`, `pack`, `get_node` and `neighbors` are the fleet's canonical tools, the same names on every KG server. `query` and `pack` are TypeScriptKG's richer versions, registered with `server.canonical(...)`, which refuses any change that drops or retypes a canonical parameter. New tools go in `EXTRA_TOOLS`.
- `tscodekg mcp --manifest` prints the live tool list as JSON; generate tool references from it rather than writing them by hand. `tests/test_mcp_server.py` checks the canonical tools against PyCodeKG's.

### PyCodeKG Parity
- TypeScriptKG mirrors PyCodeKG's approach: same MCP tool surface, same CLI conventions, same snapshot/hook workflow, same repo hygiene (pre-commit, detect-secrets, CI). When adding or changing behavior here, check how PyCodeKG does it first and stay consistent unless there is a TS/JS-specific reason to diverge — and document any divergence in the CHANGELOG.
