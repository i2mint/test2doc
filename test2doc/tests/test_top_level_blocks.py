"""Blocks are cut at top-level statements: each source line appears once."""

from test2doc.base import (
    blocks_to_docs,
    is_valid_blocks_of_src_string,
    src_string_to_blocks,
)

SRC = (
    "x = 1\n"
    "if x:\n"
    "    y = 2\n"
    "    z = 3\n"
    "# A comment\n"
    "w = f(\n"
    "    1,\n"
    ")\n"
    "\n"
    "for i in range(2):\n"
    "    print(i)"
)


def test_compound_statements_are_one_block_each():
    blocks = src_string_to_blocks(SRC)
    assert is_valid_blocks_of_src_string(blocks, SRC)
    assert "if x:\n    y = 2\n    z = 3" in blocks
    assert "for i in range(2):\n    print(i)" in blocks


def test_each_line_is_written_once():
    docs = blocks_to_docs(src_string_to_blocks(SRC))
    for line in ("if x:", "    z = 3", "w = f(", "    print(i)"):
        assert docs.count(line + "\n") == 1, line


def test_a_trailing_comment_is_kept():
    src = "x = 1\n# the end"
    assert src_string_to_blocks(src) == ["x = 1", "# the end"]


def test_decorators_stay_with_their_function():
    src = "@decorate\ndef f():\n    return 1\n# after"
    assert src_string_to_blocks(src) == ["@decorate\ndef f():\n    return 1", "# after"]


def test_statements_sharing_a_line_are_one_block():
    for src in ("x = 1; y = (\n    2)\nz = 3", "y = (1,\n  2); z = 3\nw = 4"):
        blocks = src_string_to_blocks(src)
        assert is_valid_blocks_of_src_string(blocks, src), blocks
        assert len("\n".join(blocks).splitlines()) == len(src.splitlines())


def test_trailing_blank_lines_add_no_block():
    assert src_string_to_blocks("x = 1\n\n") == ["x = 1"]
