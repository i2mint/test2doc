"""The notebook helpers take a path as well as a loaded notebook."""

import json

from test2doc.notebook_utils import (
    clear_outputs_of_cell_ids,
    clear_outputs_of_largest_output_cells,
)

NB = {
    "cells": [
        {"id": "a", "outputs": [{"text": ["x" * 50]}]},
        {"id": "b", "outputs": [{"text": ["y"]}]},
    ]
}


def test_clear_the_largest_outputs_of_a_notebook_file(tmp_path):
    path = tmp_path / "nb.ipynb"
    path.write_text(json.dumps(NB))
    for given in (str(path), path):
        cleared = clear_outputs_of_largest_output_cells(given, n=1)
        assert [c["outputs"] for c in cleared["cells"]] == [[], [{"text": ["y"]}]]


def test_clear_outputs_of_cell_ids_from_a_file(tmp_path):
    path = tmp_path / "nb.ipynb"
    path.write_text(json.dumps(NB))
    cleared = clear_outputs_of_cell_ids(str(path), ["b"])
    assert cleared["cells"][1]["outputs"] == []
