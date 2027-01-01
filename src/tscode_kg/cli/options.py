"""
cli/options.py -- helpers shared by the TypeScriptKG CLI commands.
"""

from __future__ import annotations

from pathlib import Path

import click
from kg_utils.store import graph_is_built


def require_graph(db_path: str | Path) -> None:
    """Stop a command that reads the graph when none was built, before it creates one.

    :param db_path: Path to the SQLite graph.
    :raises click.ClickException: If the file is missing or holds no nodes.
    """
    if not graph_is_built(db_path):
        raise click.ClickException(f"No graph at {db_path}. Build it first with 'tscodekg build'.")
