"""Blocks are cut at top-level statements: each source line appears once."""

import pytest

from test2doc.base import (
    blocks_to_docs,
    code_to_docs,
    code_to_src_string,
    is_proper_partition,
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


def test_only_outer_blank_lines_are_ignored():
    assert src_string_to_blocks("\n\nx = 1") == ["x = 1"]
    src = "\n \n# intro\nx = 1\n\ny = 2\n\n"
    blocks = src_string_to_blocks(src)
    assert blocks == ["# intro", "x = 1", "", "y = 2"]
    assert is_valid_blocks_of_src_string(blocks, src)


@pytest.mark.parametrize("src", ["", "\n \t\n"])
def test_empty_source(src):
    assert src_string_to_blocks(src) == []
    assert is_proper_partition([], src)
    assert code_to_docs(src) == ""


def test_partition_checks_distinguish_empty_and_consumed_iterators():
    assert not is_proper_partition([], "x = 1")
    assert not is_valid_blocks_of_src_string(iter(["x = 1"]), "")
    assert is_valid_blocks_of_src_string(iter(["x = 1"]), "x = 1")


def test_initial_compound_statement_keeps_its_indentation():
    def demo():
        if True:
            x = 1

    src = "if True:\n    x = 1"
    assert code_to_src_string(demo) == src
    assert code_to_src_string(src) == src
    assert code_to_docs(demo) == code_to_docs(src)


def test_comment_lines_preserve_markdown_and_paragraph_breaks():
    src = "# # Heading\n# first\n#second\n\n#   indented"
    assert code_to_docs(src) == "# Heading\nfirst\nsecond\n\n  indented\n"


@pytest.mark.parametrize("separator", ["\x0c", "\u2028"])
def test_separators_inside_strings_do_not_shift_blocks(separator):
    statement = f"x = 'a{separator}b'"
    src = f"{statement}\ny = 2"
    blocks = src_string_to_blocks(src)
    assert blocks == [statement, "y = 2"]
    assert is_valid_blocks_of_src_string(blocks, src)


@pytest.mark.parametrize("newline", ["\r\n", "\r"])
def test_python_newlines(newline):
    src = f"x = 1{newline}y = 2"
    blocks = src_string_to_blocks(src)
    assert blocks == ["x = 1", "y = 2"]
    assert is_valid_blocks_of_src_string(blocks, src)


def _flush_left_text():
    assert "a\nb\n" == """a
b
"""


def test_flush_left_text_in_a_multiline_string():
    src = '''assert "a\\nb\\n" == """a\nb\n"""'''
    assert code_to_src_string(_flush_left_text) == src
    assert src in code_to_docs(_flush_left_text)


def test_source_that_is_not_python_is_given_back():
    assert code_to_src_string("x = (") == "x = ("


def test_only_the_first_line_is_flush_left():
    assert code_to_src_string("x = 1\n    y = 2") == "x = 1\ny = 2"
