# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.9.0] - 2026-12-10

### Added

- **`TypeScriptKG` takes `embedder=`.** A caller that serves several KGs, such
  as kg-rag, passes the embedder it already holds, and `TypeScriptKG` loads no
  model of its own. Without it, nothing changes: the default model loads on
  first use.
- **An Art Techno logo.** The arrow function, `=>`, drawn as traces: two gold
  bars run into a copper chevron that ends in a die, with the tagline
  TYPESCRIPT AS A GRAPH. `scripts/build_logo.py` draws the mark, a 64 px icon
  and a banner as SVG under `assets/` and writes the PNGs. The README shows
  the banner at the top, by absolute raw URL so PyPI shows it too.
- **A paper banner for GitHub's light mode.** The README shows the dark
  banner in dark mode and a paper one in light mode.

### Changed

- **Requires kgmodule-utils 0.35.0**, whose `KGModule` takes `embedder=`.
- **A lock test.** It fails if the lock would install two versions of one
  package on Linux, macOS or Windows.
- **The skill's paths work from a global install.**
- **The lock is back on sentence-transformers 5.7.0.** It had resolved 6.0.1;
  kgmodule-utils 0.35.0 caps it below 6. filelock moves to 4.4.2, which
  closes its open security advisories.

## [0.8.2] - 2026-11-14

### Fixed

- **Calls across files are resolved.** A CALLS edge always pointed at a
  function in the calling file, so a function used only from another module
  had no callers and was reported as an orphan. Calls to a name bound by a
  relative import (named, aliased or default) now point at the defining file.
- **JSX elements count as calls.** `<Badge />` is a CALLS edge to `Badge`;
  lowercase intrinsic tags are not. The call collector's depth limit rose
  from 10 to 100 so deeply nested JSX is reached.
- **Extensionless imports find `.tsx` and `index` files.** `./Card` resolved
  to `Card.ts` even when only `Card.tsx` exists, leaving the IMPORTS edge
  dangling.
- **The analysis report states the configured scope.** `tscodekg analyze`
  printed "Included directories: all" regardless of `[tool.tscodekg]`; the
  analyzer now reads `include` and `exclude` from pyproject.toml when not
  given them.

On knowledge_press's web app, orphaned declarations fell from 294 to 54.

## [0.8.1] - 2026-11-02

### Security

- **The `viz` extra allows Streamlit 1.66.** It capped Streamlit below
  1.60, and every Streamlit before 1.66.1 caps Pillow below 13, so an
  install with `viz` stayed on Pillow 12.3.0 and its 41 advisories. The cap
  is now `<1.67`; the floor is unchanged.
- **Lock refresh** (#33): Pillow 13.0.0, Streamlit 1.66.1, certifi
  2026.10.23, filelock 4.2.7, setuptools 84.2.1 and virtualenv 21.15.2,
  clearing the 56 open Dependabot alerts.

## [0.8.0] - 2026-10-26

### Changed

- **The MCP server is built on the fleet's shared base, `kg_utils.mcp`.**
  Step 2 of `kgrag_priv/docs/MCP_CENTRALIZATION_PLAN.md` (sweep item 93), the
  same port PyCodeKG made in step 1. **Breaking for agents and configs:** four
  tools take the fleet's canonical names, the same on every KG server, with no
  aliases (decided by EGS 2026-10-25): `graph_stats` is `stats`,
  `query_codebase` is `query`, `pack_snippets` is `pack`, and
  `get_node(include_edges=True)` is `get_node` followed by the new
  `neighbors(node_id, rels, direction, limit)`. The server now has 20 tools:
  the five canonical ones first, then TypeScriptKG's 15, unchanged apart from
  how they reach the graph. A test checks the canonical tools' names, order
  and shared parameter schemas against PyCodeKG's.
- **`query` and `pack` keep TypeScriptKG's richer search:** hybrid reranking
  by default, the per-module cap, and IMPLEMENTS and EXTENDS among the default
  relations. Two changes: `rels` takes a list (`["CALLS"]`) instead of a
  comma-separated string, and `query` returns structured JSON only, so its
  `format="markdown"` option is gone. `stats` and `get_node` return JSON
  rather than Markdown, with the same content.
- **`tscodekg mcp` is the fleet's standard command:** `--repo`, `--db`,
  `--vectors`, `--model`, `--transport stdio|streamable-http`, `--host`,
  `--port`, and `--manifest`, which prints the tool list as JSON without
  opening the graph. `--transport sse` is gone; it is deprecated in the MCP
  specification. `tscodekg-mcp` is kept for Claude Desktop and Copilot configs
  and is now the same command. Registering it does not import `mcp`, so other
  `tscodekg` commands start as before.
- **The server opens the graph per session and closes it after**, instead of
  holding a module-level instance, and refuses a repository with no graph
  (`tscodekg: no graph at ...`) instead of warning and serving it empty. Under
  stdio, stray output from a tool or a C library goes to stderr and can no
  longer corrupt the protocol stream.
- **The instructions are generated** from a short hand-written preamble and
  each tool's docstring, so they cannot drift from the tools. CLAUDE.md's and
  AGENTS.md's instruction-sync rule and the `sync-mcp-docs` skill now say so.
  The docs and skills use the new names.
- **`TypeScriptKG.stats()` returns the fleet stats shape** from kgmodule-utils
  0.29.0: `{"kind": "code", "nodes": {"total", "by_kind"}, "edges": {"total",
  "by_rel"}}` plus extras (`meaningful_nodes`, `docstring_coverage`, ...).
  **Breaking for outside readers** of `stats()["total_nodes"]`,
  `["total_edges"]`, `["node_counts"]` and `["edge_counts"]`. The analysis
  report flattens it with `kg_utils.stats.flat_stats`, and snapshots record
  the same flat keys as before.

### Fixed

- **`list_nodes` and `find_node` work as the first call of a session.** They
  read the lazy store's private `_store` field, which is still `None` before
  anything opens it, and answered "No database store available". They use
  the `store` property now, as PyCodeKG does.

**Needs `kgmodule-utils` 0.29.0:** the floor is
`kgmodule-utils[semantic,sqlite-vec,mcp]>=0.29.0`, and its `[mcp]` extra
replaces the direct `mcp` pin.

## [0.7.0] - 2026-09-26

### Changed

- **A snapshot saved without VERSION records the repo's own version**, read
  from its root `package.json` or, failing that, its `CITATION.cff`. It used
  to record `tscode-kg`'s version, so a snapshot of `knowledge_press` 1.23.0
  said 0.6.0. The tool's version is still in `tool_version`, and the key is
  still a UTC timestamp; only an explicit VERSION becomes the key.

## [0.6.0] - 2026-09-21

### Added

- **The MCP server closes the graph on shutdown** (`kgrag_priv` sweep item 5),
  via `FastMCP(lifespan=...)` -- the resource-cleanup pattern `genealogy_kg`
  set and the fleet standards record. One hook covers both the stdio and SSE
  transports, since both route through the same underlying `Server.run()`.
  Verified through `mcp.shared.memory`'s in-process transport: a real
  `Server.run()`/lifespan cycle, not a mocked `close`.

### Changed

- **Fleet dependency floors raised and relocked** (`kgrag_priv` sweep item 46):
  `kgmodule-utils` to `>=0.23.0`. The three packages released on 2026-09-20 and put
  every consumer's lock behind them within hours; this is the routine
  currency bump that follows.

- **The `kg` Poetry group is gone** (`kgrag_priv` sweep item 50, phase 1).
  It held `doc-kg` and `pycode-kg`, tools this repo runs but never imports. Under the fleet's
  "tools are global" rule a tool is installed once with `uv tool` and is
  never a dependency of the repo; 20 of 22 clones were carrying their own
  copy, and every copy was a lock entry that drifted on each release.

- **`ruff` floor raised from `>=0.4.0` to `>=0.15`**, inside the existing
  `<0.16` cap (`kgrag_priv` sweep item 49, tier 1). Every fleet lock already
  installs 0.15, so the old floor meant nothing. `mcp` moves to 1.30.0 in the
  lock.
- **`mcp` floor raised from `>=1.0.0` to `>=1.3.0`**, keeping the `<2` cap
  (`kgrag_priv` sweep item 47). `tscodekg-mcp` passes `instructions=` to
  `FastMCP`, which 1.3.0 is the first release to accept, and
  `mcp.server.fastmcp` does not exist at all below 1.2.0. The lock already
  resolved far above it, so the floor was wrong rather than the environment.

## [0.5.1] - 2026-09-17

### Changed

- **`kgmodule-utils` floor raised to `>=0.22.0`** (was `>=0.20.0`), and the
  maintainer-only `kg` group's `pycode-kg` to `>=0.27.1` (was `>=0.27.0`),
  for the fleet's current releases. Nothing in this repo depends on either
  specifically; this is a currency bump.

### Fixed

- **A failing analysis phase no longer aborts the whole run.** `tscodekg
  analyze` after `tscodekg build-sqlite` produced no report at all and an
  error naming an internal table -- `sqlite3.OperationalError: no such table:
  vec_nodes` -- because phase 4 seeds on a semantic query and `build-sqlite`
  deliberately builds the graph without the vector index. It is a supported
  command, so that combination is a supported state.

  The individual phases already guard the errors they expect
  (`AttributeError`, `ValueError`, `RuntimeError`); the ones worth surviving
  are the ones nobody predicted. `_run_phase` now catches per phase, records
  the failure, and continues. Only phase 4 needs the index -- the other
  thirteen are pure SQL -- so the run that produced nothing now produces
  thirteen-fourteenths of a report.

  A degraded run says so. Both the printed and the `--report` output carry an
  **Incomplete Analysis** section naming each phase that could not run, the
  reason, and the command that fixes it. A phase that fails silently leaves
  its section empty, which reads as a finding about the codebase rather than
  as a missing build step.

  Found while building SwiftKG, which is ported from this module and
  inherited the same defect.

- **The "build the index" hint survives `kgmodule-utils` 0.22.0.** The
  degraded-run notice was keyed on the old raw driver text (`no such table:
  vec_nodes`). 0.22.0 reports a missing store as `VectorStoreNotFoundError`
  ("Vector store not found: <path>. ..."), so with the new floor phase 4 still
  failed and was recorded, but the explanation and the `tscodekg build` fix
  never rendered. The match now accepts either message.

## [0.5.0] - 2026-09-08

### Changed

- **The snapshot manager is now one class attribute.** `SnapshotManager` was an
  `__init__` whose entire body forwarded to `super()` to change one string;
  `kgmodule-utils` 0.20.0 reads `package_name` off the class, so the method goes
  and the attribute stays. `snapshots.py` drops from 68 lines to 55. Seven of
  the fleet's eight KG modules carried the same override.

- **The floor on `kgmodule-utils` moves to `>=0.20.0`**, a hard requirement
  rather than a preference: against 0.19.x the base has no `package_name` class
  attribute, so every snapshot's `tool` field would read `"kg-utils"`.

### Fixed

- **The `doc-kg` and `pycode-kg` tooling pins** now floor on the releases that
  retired those packages' own snapshot overrides -- doc-kg 0.26.0 and
  pycode-kg 0.27.0 -- so `poetry install --with kg` cannot resolve a dockg or
  pycodekg predating the shared extension points into an environment that
  depends on them.


## [0.4.0] - 2026-09-06

### Added

- **`tscodekg update`** — incremental upsert of the knowledge graph, mirroring
  `pycodekg update`. Same options as `build`; it refreshes changed nodes without
  clearing the stores.

- **`tscodekg build-sqlite` and `tscodekg build-index`** — the two build stages
  as named commands, matching pycodekg. They reach the same halves as
  `build --graph-only` / `build --index-only`, and unlike `build`/`update` they
  keep `--wipe`, as pycodekg's stages do. `build-index` accepts both `--sqlite`
  and `--db` for the graph path: pycodekg spells it `--db` on one stage and
  `--sqlite` on the other, an inconsistency its own skill lists under common
  mistakes, so both work here rather than either being a trap.

### Changed

- **`tscodekg build` now always wipes**, matching `pycodekg build`, `dockg build`
  and `memorykg build`. The whole fleet rebuilds in full by default, because
  leaving stale data behind is the surprising outcome rather than the safe one.

- Dev tooling moved from a `dev` extra to an optional Poetry group, so it no
  longer ships in the wheel and can no longer be pip-installed. Install it with
  `poetry install --with dev`.

- Floors raised to the current fleet releases: `kgmodule-utils >=0.19.1`,
  `doc-kg >=0.24.1` and `pycode-kg >=0.26.0` in the `kg` group. `ruff` gained
  the fleet's `<0.16` cap. The `kgmodule-utils` floor had stopped at `0.18.0`
  since this project's first release -- see the `### Fixed` entry below.

### Removed

- **BREAKING — `tscodekg build --wipe` is gone.** It was an opt-in flag on a
  build that defaulted to an incremental upsert, i.e. the inverse of every other
  KG CLI in the fleet. Scripts passing `--wipe` should drop it; scripts relying
  on the old *default* should call `tscodekg update` instead.

### Fixed

- **Snapshots were keyed on a git tree hash, unresolvable from the moment
  they were written.** The `kgmodule-utils` floor read `>=0.18.0`, from
  before the fleet's key-scheme change existed, so `snapshot save VERSION`
  accepted the tag and silently ignored it: `Snapshot.key` fell back to
  `tree_hash`, which is read before `git add` stages the snapshot and so
  names a tree that is never committed. Confirmed live before fixing it --
  `tscodekg snapshot save 1.0.0` against a scratch repo produced a
  40-character hex filename, not `1.0.0.json`.

  `snapshot save` now passes `key=`/`subject=` through to the shared
  manager, and takes a new `--subject` option (what was measured, e.g.
  `repo:tscode-kg`, separate from the version, which names the measuring
  tool). The pre-commit hook needed no template change: it never passed a
  `VERSION`, so its captures now correctly key on a UTC timestamp instead
  of an unresolvable hash, automatically. Existing tree-hash-keyed
  snapshots stay addressable by the key they were stored under -- the
  manifest loader dual-reads both shapes.

  `docs/SNAPSHOTS.md`, `docs/CHEATSHEET.md`, `docs/MCP.md` and this
  repo's `README.md` described the tree-hash scheme as the design, not a
  bug, and are corrected to match.

- Documentation described commands that could not run: `--wipe` appeared at 24
  sites across the skills and `docs/`, and `docs/INSTALLATION.md` listed `kg`
  and `dev` as extras (`kg` is a Poetry group; `dev` no longer exists) and
  advertised `pyvista[jupyter]` for `viz3d`, which `pyproject.toml` deliberately
  avoids.

- **`release.yml` had no PyPI publish job.** The `0.2.0` and `0.3.0` releases
  reached PyPI through a manual `poetry publish`, not CI -- the workflow only
  ever created the GitHub Release. A `publish` job using PyPI Trusted
  Publishing now follows the release job, matching every other package in the
  fleet.

- **`README.md` had no badges and no citation metadata**, unlike every other
  released package in the fleet. Added the standard badge row (Python,
  license, PyPI, version, CI, Poetry, DOI) and a `## Citation` section
  pointing at `CITATION.cff`.

## [0.3.0] - 2026-08-03

Dependency-declaration corrections. No changes under `src/`, but the published
metadata changes, which is why this is a minor rather than a patch.

### Changed

- **`kgmodule-utils` floor lifted to `>=0.9.0`**; lock regenerated. The floor
  had drifted a release behind the published version, so a fresh install could
  resolve an older shared core than the one this package is tested against.

- **`pycode-kg` is declared again — as a Poetry group, not a dependency.**
  TypeScriptKG never imports it; PyCodeKG indexes this repo's Python source
  from the outside, through the `pycodekg` CLI in `.git/hooks/pre-commit`. That
  needs the binary on disk, which is exactly what a group provides:

  ```bash
  poetry install --with kg
  ```

  This supersedes the standing "install it by hand"
  (`poetry run pip install pycode-kg`) workaround. That workaround existed for
  a real reason: declaring pycode-kg forced poetry to reconcile its
  `transformers` pin against this project's own, and the constraints
  deadlocked — `kgmodule-utils>=0.9.0` needs `transformers>=5.5.0,<6` while
  pycode-kg 0.20.0 capped `transformers<4.57`. The old
  `pycode-kg>=0.20.0,<0.21` ceiling had quietly held this repo on the pre-CVE
  `transformers` line.

  **That constraint no longer exists.** pycode-kg 0.21.4 does not pin
  `transformers` at all — it inherits `kgmodule-utils[semantic]>=0.10.0`, the
  same source this project already uses. Verified: locking with the group
  resolves cleanly and leaves `transformers` at 5.14.1, unchanged.

  A group rather than an extra because groups are locked and installable but
  are never written into wheel metadata, so no published extra acquires a
  sibling package.

- **`doc-kg` joins the same group**, so every repo in the KG fleet exposes the
  same `poetry install --with kg`. TypeScriptKG has no DocKG index today, so
  the CLI is available rather than required.

### Removed

- **The `kgdeps` extra.** It put `doc-kg` into *published* metadata, where it
  did not belong: nothing here imports DocKG or invokes `dockg`, and the only
  trace of it in the repo is the literal string `".dockg"` in an exclusion list
  in `src/tscode_kg/extractor.py`. The dependency this package actually has
  (pycode-kg) went undeclared while one it does not have was published — the
  two halves of the same mistake.

  Nothing in the fleet referenced `tscode-kg[kgdeps]`. Contributors who used it
  want `poetry install --with kg`.

## [0.2.0] - 2026-07-29

### Changed

- **`kgmodule-utils` floor lifted to `>=0.8.0`**; lock regenerated. 0.8.0
  defaults `vector_backend` to `"auto"`, which matches what TypeScriptKG
  already requests explicitly.

- **BREAKING: vector store migrated from LanceDB to sqlite-vec**, mirroring the
  PyCodeKG/DocKG refactor. `kgmodule-utils[semantic,sqlite-vec]>=0.8.0` and
  `TypeScriptKG.__init__` now passes `vector_backend="sqlite-vec"` to the
  `KGModule` base class. Vectors live in a single `.tscodekg/vectors.sqlite`
  file. **Migration: run `tscodekg build` once after upgrading.**
  - `TypeScriptKG(repo_root, db_path, vectors_path)` — `lancedb_dir` renamed
    to `vectors_path`.
  - CLI: `--lancedb` → `--vectors` on `build` and `mcp`.
  - MCP server: `--lancedb` → `--vectors`.
- **Migrated type checker from mypy → [ty](https://github.com/astral-sh/ty)**
  across `pyproject.toml` and `.pre-commit-config.yaml`
  (`poetry run ty check src/`). `[tool.mypy]` replaced with
  `[tool.ty.environment]` / `[tool.ty.rules]` (`unresolved-import = "ignore"`
  mirrors mypy's `ignore_missing_imports`).
- **Dependency layout reorganized to match what the code actually requires.**
  `kgmodule-utils` (bare, for the `NodeSpec`/`EdgeSpec`/`KGExtractor` types
  `extractor.py` is built on) and `click` (drives the `tscodekg` command
  group) moved from the `kg` extra to core `dependencies`; `kg` keeps
  `kgmodule-utils[semantic,sqlite-vec]`, `mcp`, and `networkx` for the
  full build/query/analyze/MCP path.
- Bumped `rich>=14.3.3,<15`, `tree-sitter>=0.25.0`,
  `tree-sitter-typescript>=0.23.2` to match current releases.

- **`mcp` upper-bounded to `<2`.** mcp 2.0 removed the bundled
  `mcp.server.fastmcp` module — FastMCP was split out into the standalone
  `fastmcp` package — so the previously unbounded `mcp>=1.0.0` let a clean
  install from PyPI pull 2.x and break `tscodekg-mcp` at import. Lift only
  alongside a port to the standalone package.

- **BREAKING (packaging): the `kg` extra is dissolved into core dependencies.**
  `kgmodule-utils[semantic,sqlite-vec]`, `mcp`, and `networkx` are now
  unconditional, and `tscode-kg[kg]` is no longer a valid install target — use
  plain `tscode-kg`. Installing with the old extra name will fail.

  The split had become incoherent. `[project.scripts]` advertised
  `tscodekg-mcp` unconditionally while the package it needs sat behind an
  extra, so a base install handed the user a command that could not run. The
  split also could not be repaired by promoting `mcp` alone: `mcp_server.py`
  imports `kg_utils.semantic` and `tscode_kg.kg` at module level, so a base
  install would simply have failed on a different import.

  This aligns TypeScriptKG with the rest of the KG family — pycode_kg, doc_kg,
  memory_kg, diary_kg, Metabo_kg, agent_kg, and kgrag all carry `mcp` in core
  dependencies, and pycode_kg has no such extra at all. Cost: a base install
  now pulls the sentence-transformers/torch stack. `kgdeps`, `viz`, `viz3d`,
  and `dev` are unchanged.

### Added

- **Import-level MCP server tests** (`tests/test_mcp_server.py`). `mcp_server.py`
  builds its `FastMCP` instance and registers all 19 tools at module import, so
  an incompatible `mcp` breaks `tscodekg-mcp` at import time — invisibly to
  anyone with a pinned lock file. With `mcp` now a core dependency these run
  unconditionally, including in CI, which installs `--extras dev`.

- **New `kgdeps` optional-dependency group** (`pycode-kg>=0.20.0`,
  `doc-kg>=0.18.1`) so PyCodeKG and DocKG are usable directly from within
  this repo.
- **`.pre-commit-config.yaml`** and `.secrets.baseline`, adapted from
  PyCodeKG's config (ruff check/format, detect-secrets, `ty`, pytest as
  local hooks); installed via `pre-commit install`.
- **`tscode_kg/centrality.py`** — Structural Importance Ranking (weighted
  PageRank over CALLS/INHERITS/IMPLEMENTS/EXTENDS/IMPORTS/CONTAINS edges),
  ported from PyCodeKG and adapted to the TS/JS node/edge vocabulary
  (`interface`, `IMPLEMENTS`, `EXTENDS`).
- **`tscode_kg/coderank.py`** — global/personalized weighted PageRank and
  hybrid query ranking utilities, ported from PyCodeKG's schema-agnostic
  `ranking/coderank.py`.
- **`callers(node_id, rel, paths)` MCP tool** — precise reverse lookup of
  every caller (or subclass/implementer/importer via `rel`) of a node,
  resolving cross-module `sym:` stubs; mirrors PyCodeKG's tool of the same
  name.
- **`centrality(top, kinds, group_by)` MCP tool** — SIR PageRank ranking of
  nodes or modules, backed by the local `centrality.py`; mirrors PyCodeKG's
  tool of the same name.
- **`tscodekg analyze` CLI command** (and `tscodekg-analyze` script alias) —
  runs the 14-phase `TSCodeKGAnalyzer` and emits a Markdown report
  (`--report`, `--write-centrality`), matching `pycodekg analyze`.
- **Temporal snapshots** (`tscode_kg/snapshots.py`) — `SnapshotManager` bound
  to the `tscode-kg` package over the shared `kg_utils.snapshots` base;
  snapshots stored in `.tscodekg/snapshots/{tree_hash}.json` with a manifest,
  mirroring PyCodeKG's `.pycodekg/snapshots/` layout.
- **`tscodekg snapshot` CLI group** — `save` / `list` / `show` / `diff` /
  `prune`, matching `pycodekg snapshot`. `save` runs the analyzer for issue
  counts and hotspots and degrades to a stats-only snapshot when the semantic
  extras are unavailable (so the pre-commit hook works on graph-only builds).
- **`tscodekg install-hooks`** (and `tscodekg-install-hooks`) — installs a
  pre-commit git hook that rebuilds the index, captures a tree-hash-keyed
  snapshot, stages `.tscodekg/snapshots/`, and then runs the pre-commit
  framework checks. Skip per-commit with `TSCODEKG_SKIP_SNAPSHOT=1`.
- **`tscodekg init`** (and `tscodekg-init`) — one-command setup: scaffolds
  `[tool.tscodekg]`, downloads the embedding model, builds the graph,
  installs the hook, and captures an initial snapshot.
- **`tscodekg download-model`** (and `tscodekg-download-model`) — caches the
  embedding model locally for offline builds.
- **`snapshot_list` / `snapshot_show` / `snapshot_diff` MCP tools** with
  freshness metadata vs. the live graph, mirroring PyCodeKG.
- **GitHub Actions CI** (`.github/workflows/ci.yml`: ruff lint + format,
  `ty` type check, pytest excluding integration marks) and **release
  workflow** (`.github/workflows/release.yml`: build wheel/sdist and create
  a GitHub Release from `release-notes.md` on `v*` tags), adapted from
  PyCodeKG.
- **`poetry.toml`** (`virtualenvs.in-project = true`) matching PyCodeKG and
  KG_utils.
- **`tests/test_snapshots.py`** — snapshot capture/save/list/diff round-trip
  tests.
- **`tscode_kg/explain.py`** — shared `render_explain` presenter (metadata,
  JSDoc, callers, callees, kind-aware role labels) backing both the CLI and
  MCP `explain` surfaces; role heuristics adapted to TS/JS (interfaces,
  type-level declarations, JS runtime protocol members).
- **`tscode_kg/bridge.py`** — module connectivity (bridge centrality), and
  **`tscode_kg/framework_detector.py`** — framework-like hub detection
  (0.6 × SIR + 0.4 × connectivity), both ported from PyCodeKG.
- **Seven MCP tools completing PyCodeKG tool parity (19 total)**:
  `bridge_centrality`, `framework_nodes`, `find_definition_at`, `explain`,
  `rank_nodes`, `query_ranked`, `explain_rank` — signatures mirror PyCodeKG
  (rank tools default to the TS relation set incl. IMPLEMENTS/EXTENDS).
- **Four CLI commands**: `explain`, `centrality` (+ `tscodekg-centrality`
  alias), `bridges`, `framework-nodes`.
- **Repo/doc parity**: `CLAUDE.md`, `CITATION.cff`, and a `docs/` set
  (INSTALLATION, MCP, CHEATSHEET, SNAPSHOTS, CODERANK, Analyze,
  pull_request_template) adapted from PyCodeKG.
- **`skills/` directory** with repo-local Claude Code skills: `tscodekg`
  (+ installation/cheatsheet references), `tscodekg-thorough-analysis`,
  `setup-tscodekg-mcp`, `sync-mcp-docs`, `changelog-commit`, `release`.
- **Tests**: `test_centrality.py`, `test_coderank.py`, `test_explain.py`,
  `test_bridge.py`, `test_exclusions.py` adapted from PyCodeKG's suite.
- **Streamlit visualizer** (`tscode_kg/app.py`, `tscodekg viz` +
  `tscodekg-viz`) — port of PyCodeKG's interactive graph explorer over the
  shared `kg_utils` GraphStore, with the TS kind palette (interface,
  type_alias, enum, namespace shapes/colors), IMPLEMENTS/EXTENDS edge colors,
  JSDoc labels, TypeScript snippet highlighting, and `TSCODEKG_DB` /
  `TSCODEKG_VECTORS` env vars. Requires the new `viz` extra
  (streamlit, pyvis, plotly).
- **3-D visualizer** (`tscode_kg/viz3d.py` + `layout3d.py`, `tscodekg viz3d`
  + `tscodekg-viz3d`) — port of the PyVista/PyQt5 Allium & Funnel renderer:
  TS kinds colored/sized/stratified (interfaces share the class layer and
  octahedron LOD geometry), IMPLEMENTS/EXTENDS edge checkboxes and colors,
  interface counts in the stats panel and title bar, and a JSDoc popup that
  parses both `:param:` and `@param` doc styles. Requires the new `viz3d`
  extra (pyvista, PyQt5, pyvistaqt, param, markdown, trame-vtk).
- **Snapshot timeline** (`tscode_kg/viz3d_timeline.py`,
  `tscodekg viz-timeline` + `tscodekg-viz-timeline`) — Plotly 2-D/3-D
  temporal metrics visualization over `.tscodekg/snapshots/`, adapted to the
  dict-based kg_utils snapshot metrics; `tests/test_viz3d_timeline.py`
  ported (20 tests).
- **`pycode-kg>=0.20.0,<0.21` added to the `dev` and `kgdeps` extras** —
  this repo is Python, so a dev checkout needs `pycodekg` for the check-in
  indexing/snapshot workflow. Note this pulls the semantic stack
  (sentence-transformers) into `poetry install --extras dev`; move it out
  if CI install weight becomes a problem.
- **Removed the `[tool.poetry.group.dev.dependencies]` group** — it
  duplicated the PEP-621 `dev` extra entry-for-entry (PyCodeKG has no such
  group either), and every duplicated declaration multiplies Poetry's
  marker-override re-solve rounds during `poetry lock`. Install dev tools
  with `poetry install --extras dev` / `pip install -e ".[dev]"` as before.
- **`viz3d` extra uses plain `pyvista`, not `pyvista[jupyter]`** — the
  jupyter extra's trame/jupyter subtree sends Poetry's resolver into
  runaway marker-split re-solving (the lock never converged). The Qt
  interactor doesn't need it; install `pyvista[jupyter]` manually for
  in-notebook rendering or HTML export. Viz extras carry version brackets
  matching PyCodeKG's proven lockfile versions.

### Fixed

- **Clarified repo self-indexing: this repository is Python, so PyCodeKG —
  not TypeScriptKG — indexes it on commit.** CLAUDE.md now directs agents to
  the PyCodeKG MCP tools for exploring this codebase (`pycodekg init --repo .`
  installs the hook), `[tool.pycodekg] include = ["src"]` was added to
  pyproject.toml, `.gitignore` ignores `.pycodekg/` artifacts while keeping
  `.pycodekg/snapshots/` committable, and the pre-commit large-file and
  detect-secrets excludes cover both `.tscodekg/` and `.pycodekg/`.
  `tscodekg install-hooks` remains the product feature for TS/JS repos.
- **MCP `analyze_repo` wrote Rich phase output to stdout**, which carries the
  MCP protocol on the stdio transport; the analyzer now runs against a silent
  console (matching PyCodeKG) and falls back to a stats-only report instead
  of re-running the noisy analyzer.
- **`.gitignore` ignored `.tscodekg/snapshots/` and `**/.tscodekg/`
  wholesale**, which would have made the pre-commit hook's
  `git add .tscodekg/snapshots/` a silent no-op. Now only generated
  artifacts (graph/vectors SQLite, models, lancedb leftovers) are ignored
  and snapshots are committable, matching PyCodeKG.
- **Extractor/kg.py imported from `kg_utils.types`**, which doesn't exist in
  the currently published `kgmodule-utils` 0.6.2 (real layout is
  `kg_utils.specs` and `kg_utils.extractor`) — this crashed `import tscode_kg`
  and the `tscodekg` CLI entirely on a clean install.
- **Removed the hard runtime dependency on `pycode_kg`.** `analysis.py`'s
  CodeRank/centrality phases and `mcp_server.py`'s `DEFAULT_MODEL`/
  `DEFAULT_RELS` previously imported from `pycode_kg`, an undeclared
  dependency not installed by any extra; they now use the local
  `centrality.py`/`coderank.py` ports and `kg_utils` directly.
- Dead, unused `from pycode_kg.module.extractor import EdgeSpec, NodeSpec`
  import in `tests/test_extractor.py` that was blocking every extractor test
  from running.
- mypy loop-variable type collision in `analysis.py`'s SIR report renderer
  (`m` reused across two different types in one function scope).
- Two stale assertions in `tests/test_kg.py::test_analyze_returns_markdown`
  that no longer matched the actual report header/table text.
- Stale README/docstring claims: embedding model was `nomic-embed-text-v1.5`
  (actually `BAAI/bge-small-en-v1.5`, the `kgmodule-utils` shared default);
  `KGModule` credited to `pycode-kg` instead of `kgmodule-utils`.
