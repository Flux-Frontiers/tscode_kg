"""TypeScriptKG uses the embedder it is given and loads no model of its own (fleet item 129)."""

from __future__ import annotations

from pathlib import Path

import pytest
from kg_utils.contract import check_embedder
from kg_utils.embedder import Embedder
from kg_utils.testing import HashEmbedder

from tscode_kg.extractor import _HAS_TREE_SITTER
from tscode_kg.kg import TypeScriptKG

pytestmark = pytest.mark.skipif(not _HAS_TREE_SITTER, reason="tree-sitter-typescript not installed")


def test_query_embeds_with_the_embedder_it_is_given(
    tmp_repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """One caller, one model: kg-rag hands every KG the embedder it already holds."""

    def reopen(embedder: Embedder | None = None) -> TypeScriptKG:
        return TypeScriptKG(
            tmp_repo, tmp_path / "graph.sqlite", tmp_path / "vectors.sqlite", embedder=embedder
        )

    built = reopen(HashEmbedder())
    built.build(wipe=True)
    built.close()

    def refuse(*_args, **_kwargs):
        raise AssertionError("TypeScriptKG loaded a model of its own")

    monkeypatch.setattr("kg_utils.pipeline.SentenceTransformerEmbedder", refuse)

    # Without an embedder the KG loads its own, so the refusal above is a real check.
    with pytest.raises(AssertionError, match="loaded a model of its own"):
        reopen().query("user service", k=3)

    assert check_embedder(reopen, HashEmbedder(), "user service") == []
    assert reopen(HashEmbedder()).query("user service", k=3).nodes
