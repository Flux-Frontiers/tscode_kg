# Release Notes -- v0.9.0

> Released: 2026-12-10

TSCodeKG 0.9.0 lets a caller hand `TypeScriptKG` the embedder it already
holds. kg-rag serves many KGs from one process; with this release it can pass
its one embedder to TSCodeKG instead of letting each store load its own copy
of the model.

## What changed

**`TypeScriptKG` takes `embedder=`.** The new keyword-only argument accepts
any `kg_utils.embedder.Embedder`. When it is given, queries and builds use it
and no model loads. When it is left out, nothing changes: the default model
loads on first use, as before.

**A logo.** An Art Techno mark, the arrow function `=>` drawn as traces, with
a banner at the top of the README in a dark version and a paper version for
GitHub's light mode.

**Dependencies.** Requires kgmodule-utils 0.35.0, whose `KGModule` takes the
embedder. The lock returns to sentence-transformers 5.7.0, since
kgmodule-utils 0.35.0 caps it below 6, and moves filelock to 4.4.2. A new test
fails if the lock would install two versions of one package on any platform.

## Upgrading

Nothing to do. Existing calls, the CLI and the MCP server work unchanged, and
no rebuild is needed.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
