"""TypeScriptKG uses the embedder it is given and loads no model of its own (fleet item 129)."""

from __future__ import annotations

import math
import re
import zlib
from pathlib import Path

import pytest
from kg_utils.contract import check_embedder
from kg_utils.embedder import Embedder

from tscode_kg.extractor import _HAS_TREE_SITTER
from tscode_kg.kg import TypeScriptKG

pytestmark = pytest.mark.skipif(not _HAS_TREE_SITTER, reason="tree-sitter-typescript not installed")


class _HashEmbedder(Embedder):
    """A model-free embedder: each word hashed into one of 384 dimensions.

    It stands in for the sentence-transformer at the model boundary, so this
    test builds and queries a real store in CI, where no model is downloaded.
    """

    dim = 384

    def embed_texts(self, texts: list[str], encode_batch_size: int = 64) -> list[list[float]]:
        return [self._vector(t) for t in texts]

    def embed_query(self, query: str) -> list[float]:
        return self._vector(query)

    def _vector(self, text: str) -> list[float]:
        v = [0.0] * self.dim
        for word in re.findall(r"\w+", text.lower()):
            v[zlib.crc32(word.encode()) % self.dim] += 1.0
        norm = math.sqrt(sum(x * x for x in v)) or 1.0
        return [x / norm for x in v]


def test_query_embeds_with_the_embedder_it_is_given(
    tmp_repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """One caller, one model: kg-rag hands every KG the embedder it already holds."""

    def reopen(embedder: Embedder | None = None) -> TypeScriptKG:
        return TypeScriptKG(
            tmp_repo, tmp_path / "graph.sqlite", tmp_path / "vectors.sqlite", embedder=embedder
        )

    built = reopen(_HashEmbedder())
    built.build(wipe=True)
    built.close()

    def refuse(*_args, **_kwargs):
        raise AssertionError("TypeScriptKG loaded a model of its own")

    monkeypatch.setattr("kg_utils.pipeline.SentenceTransformerEmbedder", refuse)

    # Without an embedder the KG loads its own, so the refusal above is a real check.
    with pytest.raises(AssertionError, match="loaded a model of its own"):
        reopen().query("user service", k=3)

    assert check_embedder(reopen, _HashEmbedder(), "user service") == []
    assert reopen(_HashEmbedder()).query("user service", k=3).nodes
