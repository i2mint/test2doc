"""Base functionality for test2doc"""

import inspect
import textwrap
from typing import Union
from collections.abc import Iterable, Generator
import ast
from ast import parse as ast_parse

try:
    # Try ast.parse (3.9+)
    from ast import unparse as ast_unparse
except ImportError:
    from astunparse import unparse as ast_unparse

Blocks = Iterable[str]
StringGenerator = Generator[str, None, None]


def ast_block_line_coordinates(src_string: str):
    """
    Walks AST of src_string, yielding (lineno, end_lineno) coordinates of its nodes,
    when a node has
    """
    for block in ast.walk(ast_parse(src_string)):
        if hasattr(block, "lineno"):
            yield block.lineno, block.end_lineno


def real_line_indices(line_indices):
    for lower_bound, upper_bound in line_indices:
        yield lower_bound - 1, upper_bound


def line_blocks(lines, line_indices) -> Blocks:
    r"""Generate blocks from lines and line_indices.
    ``line_indices`` are (i, j) pairs; what will be generated are the
    ``'\n'``.join(lines[i:j])`` strings
    """
    for lower_bound, upper_bound in line_indices:
        yield "\n".join(lines[lower_bound:upper_bound])


def _intervals_and_compliments(sorted_intervals, max_bound=None, min_bound=0):
    """
    Yield the disjoint (i, j) intervals taken from ``sorted_intervals``, also
    yielding the gaps between the input intervals.

    >>> list(_intervals_and_compliments([(2, 4), (5, 6), (6, 8)], max_bound=11))
    [(0, 1), (1, 4), (4, 4), (4, 6), (6, 5), (5, 8), (8, 11)]

    :param sorted_intervals: Sorted (i, j) pairs
    :param max_bound: The lowest index to yield (default 0)
    :param min_bound: The highest index to yield (default is ``sorted_intervals[-1][-1]``
    :return: A generator of integer pairs
    """
    max_bound = max_bound or sorted_intervals[-1][-1]
    max_so_far = min_bound
    for lower_bound, upper_bound in sorted_intervals:
        if upper_bound >= max_so_far:
            yield max_so_far, lower_bound - 1
            yield lower_bound - 1, upper_bound
        max_so_far = max(upper_bound, max_so_far)
    yield max_so_far, max_bound


def _top_level_line_coordinates(src_string: str):
    """(first line, last line) of each top-level statement of ``src_string``, its
    decorators included: the statements nested in a compound one belong to its block.

    >>> list(_top_level_line_coordinates("x = 1\\nif x:\\n    y = 2"))
    [(1, 1), (2, 3)]
    """
    for statement in ast_parse(src_string).body:
        decorators = getattr(statement, "decorator_list", ())
        first = min([statement.lineno, *(d.lineno for d in decorators)])
        yield first, statement.end_lineno


def _merge_line_sharing(sorted_intervals):
    """Merge (first, last) line intervals that share a line (``x = 1; y = (`` ...).

    >>> _merge_line_sharing([(1, 2), (2, 2), (3, 3)])
    [(1, 2), (3, 3)]
    """
    merged = []
    for first, last in sorted_intervals:
        if merged and first <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(last, merged[-1][1]))
        else:
            merged.append((first, last))
    return merged


def _normalize_newlines(src: str) -> str:
    """Match Python's physical lines without splitting on form feeds or U+2028."""
    return src.replace("\r\n", "\n").replace("\r", "\n")


def src_string_to_blocks(src_string: str):
    """Blocks of executable strings taken from ``src_string``: one per top-level
    statement, and one per run of lines between them (comments, blank lines).

    >>> src_string_to_blocks("x = 1\\nif x:\\n    y = 2\\n# done")
    ['x = 1', 'if x:\\n    y = 2', '# done']
    """
    lines = _normalize_newlines(src_string).split("\n")
    # Keep the AST's line numbers and trim only the outer blank lines.
    nonblank = (i for i, line in enumerate(lines) if line.strip(" \t\f"))
    first = next(nonblank, None)
    if first is None:
        return []
    last = max(nonblank, default=first) + 1
    statement_lines = _merge_line_sharing(
        sorted(set(_top_level_line_coordinates(src_string)))
    )
    intervals = _intervals_and_compliments(
        statement_lines, min_bound=first, max_bound=last
    )
    return list(line_blocks(lines, ((i, j) for i, j in intervals if i < j)))


def _blocks_to_docs_lines(blocks: Blocks) -> StringGenerator:
    for block in blocks:
        if block.lstrip().startswith("#"):
            for line in block.strip().split("\n"):
                yield "text", line.lstrip().removeprefix("#").removeprefix(" ")
        else:
            yield "code", block


from itertools import groupby
from operator import itemgetter


def _blocks_to_docs(blocks: Blocks) -> StringGenerator:
    key_getter = itemgetter(0)
    val_getter = itemgetter(1)
    grouped = groupby(_blocks_to_docs_lines(blocks), key=key_getter)
    for kind, section_strs in grouped:
        section = "\n".join(map(val_getter, section_strs))
        if kind == "text":
            yield f"{section}\n"
        elif kind == "code":
            yield f"```python\n{section}\n```\n"


def blocks_to_docs(blocks: Blocks) -> str:
    return "\n".join(_blocks_to_docs(blocks))


Code = Union[Blocks, str, object]


def code_to_src_string(code: Code) -> str:
    if not isinstance(code, str):
        # dedent so a nested function's still-indented source parses (3.12 raises
        # IndentationError otherwise); dedent preserves line numbers used below.
        src_string = textwrap.dedent(inspect.getsource(code))
        tree = ast_parse(src_string)
        first_line_of_body = tree.body[0].body[0].lineno
        body_lines, _ = inspect.getsourcelines(code)
        code = "".join(body_lines[(first_line_of_body - 1) :])
    assert isinstance(code, str)
    code = _normalize_newlines(code)
    src_string = textwrap.dedent(code).strip("\n")
    try:
        ast_parse(src_string)
    except IndentationError:
        # A line at column 0 (the text of a multiline string, or only the first line)
        # leaves no common margin: measure it on the other lines. The indented lines of
        # such a string lose that margin too.
        return inspect.cleandoc(code)
    except SyntaxError:  # for the caller to find
        pass
    return src_string


def code_to_docs(code: Code) -> str:
    """code (multi kinds) -> src_string -> blocks -> docs"""
    # if not isinstance(code, Iterable):
    #     blocks = inspect.getsourcelines(code)[1:]
    # else:
    #     if isinstance(code, str):
    #         blocks = src_string_to_blocks(code)
    #     else:
    #         # consider code to be an iterable of code strings, and glue them together
    #         assert isinstance(code, Iterable), \
    #             f'code should be a string at this point: Was {type(code)}'
    #         blocks = code
    src_string = code_to_src_string(code)
    blocks = src_string_to_blocks(src_string)
    return blocks_to_docs(blocks)


# ---------------------------------------------------------------------------------------
# Validity


def is_valid_python_code(src_string: str):
    """True if, and only if, ``src_string`` is valid python.
    Valid python is defined as 'ast.parse(src_string)` doesn't raise a ``SyntaxError``'
    """
    try:
        ast_parse(src_string)
        return True
    except SyntaxError:
        return False


def are_all_valid_python_code(blocks: Blocks):
    """True if, and only if, all blocks are valid python code"""
    return all(map(is_valid_python_code, blocks))


def is_proper_partition(blocks: Blocks, src_string: str):
    """True if, and only if, the blocks can be assembled to make src_string"""
    joined = _normalize_newlines("\n".join(blocks))
    return joined.strip() == _normalize_newlines(src_string).strip()


def is_valid_blocks_of_src_string(blocks: Blocks, src_string: str):
    """Check that the blocks are valid Python and reconstruct the source."""
    blocks = list(blocks)  # Both checks must see the same blocks, even for generators.
    return are_all_valid_python_code(blocks) and is_proper_partition(blocks, src_string)
