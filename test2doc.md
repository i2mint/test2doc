> built 2026-12-28 06:17 UTC from 41b8b97 (master) · test2doc 0.0.7. Details: build_info.json

# index.html.md

# test2doc

Generate documentation from tests.

To install:	`pip install test2doc`

# Motivation

If you’re like me, you think that having tests and documentation is good,
but writing them is soul-killing.
It’s repetitive and so easy to deviate from a consistent look, make mistakes,
and all that jazz.

Fortunately, there are tools out there to help out.
Tools that will transform your docs into tests, so you not only can
make sure that the examples in your docs actually work,
but also get some test coverage from your docs.

That’s `doc2test` stuff, and it’s nice.

But what about `test2doc`?

What if you have a nicely commented test function like the following one in
your `tests/` folder:

```python
def test_func(func, wrap):
    from inspect import signature

    # Just wrapping the func gives you a sort of copy of the func.
    wrapped_func = wrap(func)  # no transformations
    # The behavior remains the same:
    assert wrapped_func(2, "co") == "coco" == func(2, "co")
    # ... and the signature as well:
    assert str(signature(wrapped_func)) == "(a, b: str, c='hi')"
```

Who’s going to read that?

The nerds, okay, but not the normal people, the many users you’d have if
you had this as a nicely formatted documentation.

Something that would look like

## About `test_func(func, wrap)`

```python
from inspect import signature
```

Just wrapping the func gives you a sort of copy of the func.

```python
wrapped_func = wrap(func)  # no transformations
```

The behavior remains the same:

```python
assert wrapped_func(2, "co") == "coco" == func(2, "co")
```

… and the signature as well:

```python
assert str(signature(wrapped_func)) == "(a, b: str, c='hi')"
```

## You know what I’m getting at…

Do it like this:

```python
from test2doc import code_to_docs

docs = code_to_docs(test_func)
```


# api.html.md

# API reference

| [`test2doc`](_autosummary/test2doc.html.md#module-test2doc)   | Generate documentation from tests.   |
|-----------------------------------------------------------------------------|--------------------------------------|


# _autosummary/test2doc.html.md

# test2doc

Generate documentation from tests.

### See Also

- From [mkcodes](https://github.com/ryneeverett/mkcodes): A command-line utility for
  pulling python code blocks out of markdown files.

### Modules

| [`base`](_autosummary/test2doc.base.html.md#module-test2doc.base)                     | Base functionality for test2doc        |
|------------------------------------------------------------------------------------------------|----------------------------------------|
| [`doctest_utils`](_autosummary/test2doc.doctest_utils.html.md#module-test2doc.doctest_utils)   | Doctest utils                          |
| [`misc`](_autosummary/test2doc.misc.html.md#module-test2doc.misc)                     | Miscellaneous functions for test2doc.  |
| [`notebook_utils`](_autosummary/test2doc.notebook_utils.html.md#module-test2doc.notebook_utils) | Utils for jupyter (ipython) notebooks. |


# _autosummary/test2doc.base.html.md

# test2doc.base

Base functionality for test2doc

### Functions

| [`are_all_valid_python_code`](_autosummary/test2doc.base.html.md#test2doc.base.are_all_valid_python_code)(blocks)                 | True if, and only if, all blocks are valid python code                                                                                            |
|----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| [`ast_block_line_coordinates`](_autosummary/test2doc.base.html.md#test2doc.base.ast_block_line_coordinates)(src_string)            | Walks AST of src_string, yielding (lineno, end_lineno) coordinates of its nodes, when a node has                                                  |
| `blocks_to_docs`(blocks)                                                                           |                                                                                                                                                   |
| [`code_to_docs`](_autosummary/test2doc.base.html.md#test2doc.base.code_to_docs)(code)                                | code (multi kinds) -> src_string -> blocks -> docs                                                                                                |
| `code_to_src_string`(code)                                                                         |                                                                                                                                                   |
| [`is_proper_partition`](_autosummary/test2doc.base.html.md#test2doc.base.is_proper_partition)(blocks, src_string)           | True if, and only if, the blocks can be assembled to make src_string                                                                              |
| [`is_valid_blocks_of_src_string`](_autosummary/test2doc.base.html.md#test2doc.base.is_valid_blocks_of_src_string)(blocks, src_string) | Check that the blocks are valid Python and reconstruct the source.                                                                                |
| [`is_valid_python_code`](_autosummary/test2doc.base.html.md#test2doc.base.is_valid_python_code)(src_string)                  | True if, and only if, `src_string` is valid python.                                                                                               |
| [`line_blocks`](_autosummary/test2doc.base.html.md#test2doc.base.line_blocks)(lines, line_indices)                  | Generate blocks from lines and line_indices.                                                                                                      |
| `real_line_indices`(line_indices)                                                                  |                                                                                                                                                   |
| [`src_string_to_blocks`](_autosummary/test2doc.base.html.md#test2doc.base.src_string_to_blocks)(src_string)                  | Blocks of executable strings taken from `src_string`: one per top-level statement, and one per run of lines between them (comments, blank lines). |

### test2doc.base.are_all_valid_python_code(blocks)

True if, and only if, all blocks are valid python code

### test2doc.base.ast_block_line_coordinates(src_string)

Walks AST of src_string, yielding (lineno, end_lineno) coordinates of its nodes,
when a node has

### test2doc.base.code_to_docs(code)

code (multi kinds) -> src_string -> blocks -> docs

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### test2doc.base.is_proper_partition(blocks, src_string)

True if, and only if, the blocks can be assembled to make src_string

### test2doc.base.is_valid_blocks_of_src_string(blocks, src_string)

Check that the blocks are valid Python and reconstruct the source.

### test2doc.base.is_valid_python_code(src_string)

True if, and only if, `src_string` is valid python.
Valid python is defined as ‘ast.parse(src_string)\` doesn’t raise a `SyntaxError`’

### test2doc.base.line_blocks(lines, line_indices)

Generate blocks from lines and line_indices.
`line_indices` are (i, j) pairs; what will be generated are the
`'\n'`.join(lines[i:j])\`\` strings

* **Return type:**
  [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

### test2doc.base.src_string_to_blocks(src_string)

Blocks of executable strings taken from `src_string`: one per top-level
statement, and one per run of lines between them (comments, blank lines).

```pycon
>>> src_string_to_blocks("x = 1\nif x:\n    y = 2\n# done")
['x = 1', 'if x:\n    y = 2', '# done']
```


# _autosummary/test2doc.doctest_utils.html.md

# test2doc.doctest_utils

Doctest utils

### Functions

| `assertions_to_doctest`(txt)                    |    |
|-------------------------------------------------|----|
| `remove_assertion`(txt)                         |    |
| `txt_to_doctest_txt`(txt[, assertions_as_repl]) |    |


# _autosummary/test2doc.misc.html.md

# test2doc.misc

Miscellaneous functions for test2doc.

### Functions

| [`add_toc_to_markdown`](_autosummary/test2doc.misc.html.md#test2doc.misc.add_toc_to_markdown)(md_text)                   | This function takes markdown text as input and returns markdown text with a clickable table of contents based on the headers in the text.   |
|-------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| [`markdown_to_pdf`](_autosummary/test2doc.misc.html.md#test2doc.misc.markdown_to_pdf)(markdown_text)                 | This function takes a markdown text and converts it to a PDF.                                                                               |
| [`rename_file`](_autosummary/test2doc.misc.html.md#test2doc.misc.rename_file)(file, renamer_function, \*[, ...]) | This function takes a list of files and renames them using the provided renamer function.                                                   |
| `renamer_function`(filepath)                                                                    |                                                                                                                                             |

### test2doc.misc.add_toc_to_markdown(md_text)

This function takes markdown text as input and returns markdown text
with a clickable table of contents based on the headers in the text.

#### NOTE
In some cases, the function screws up the markdown.
So whatever you do, make a backup if replacing the original.
For more robust solutions, seach a more complete package, or use a service
(for example, [https://derlin.github.io/bitdowntoc/](https://derlin.github.io/bitdowntoc/))

### test2doc.misc.markdown_to_pdf(markdown_text)

This function takes a markdown text and converts it to a PDF.

This is a very basic function. For more, look for a more complete package or use
a service (e.g. [https://www.pdfforge.org/online/en/markdown-to-pdf](https://www.pdfforge.org/online/en/markdown-to-pdf))

### test2doc.misc.rename_file(file, renamer_function, `*`, dry_run=True, verbose=True)

This function takes a list of files and renames them using the provided renamer function.


# _autosummary/test2doc.notebook_utils.html.md

# test2doc.notebook_utils

Utils for jupyter (ipython) notebooks.

### Functions

| `cells_with_largest_output`(notebook[, n, ...])                                                  |                                                                                                                              |
|--------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| [`clear_outputs_of_cell_ids`](_autosummary/test2doc.notebook_utils.html.md#test2doc.notebook_utils.clear_outputs_of_cell_ids)(notebook, cell_ids)   | Empty the outputs of the cells whose id is in `cell_ids`; `notebook` is a dict (changed in place) or a path to load.         |
| [`clear_outputs_of_largest_output_cells`](_autosummary/test2doc.notebook_utils.html.md#test2doc.notebook_utils.clear_outputs_of_largest_output_cells)(notebook) | Empty the outputs of the `n` cells with the largest outputs; `notebook` is a dict (changed in place) or a path, loaded once. |
| [`ensure_notebook_dict`](_autosummary/test2doc.notebook_utils.html.md#test2doc.notebook_utils.ensure_notebook_dict)(notebook)                  | The notebook as a dict: loaded from a path (`str` or `Path`), or as given.                                                   |
| [`get_output_size`](_autosummary/test2doc.notebook_utils.html.md#test2doc.notebook_utils.get_output_size)(cell)                           | Return total size of cell outputs in characters.                                                                             |
| [`sort_notebook_cells`](_autosummary/test2doc.notebook_utils.html.md#test2doc.notebook_utils.sort_notebook_cells)(notebook, \*[, key, ...])   | Sort notebook cells by rank computed by key function (applied to cells)                                                      |

### test2doc.notebook_utils.clear_outputs_of_cell_ids(notebook, cell_ids)

Empty the outputs of the cells whose id is in `cell_ids`; `notebook` is a
dict (changed in place) or a path to load.

### test2doc.notebook_utils.clear_outputs_of_largest_output_cells(notebook, n=5, egress=<function <lambda>>)

Empty the outputs of the `n` cells with the largest outputs; `notebook` is
a dict (changed in place) or a path, loaded once.

### test2doc.notebook_utils.ensure_notebook_dict(notebook)

The notebook as a dict: loaded from a path (`str` or `Path`), or as given.

### test2doc.notebook_utils.get_output_size(cell)

Return total size of cell outputs in characters.

* **Return type:**
  [`int`](https://docs.python.org/3/builtins/functions.html#int)

### test2doc.notebook_utils.sort_notebook_cells(notebook, \*, key=<function <lambda>>, reverse=False, cell_egress=<function <lambda>>)

Sort notebook cells by rank computed by key function (applied to cells)

* **Parameters:**
  * **notebook** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)) – Path to notebook file or notebook dictionary
  * **key** ([`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)[[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)], [`float`](https://docs.python.org/3/builtins/functions.html#float)]) – Function to compute rank from cell dict (default: returns 0)
  * **reverse** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, return largest ranks instead of smallest (default: False)
* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`int`](https://docs.python.org/3/builtins/functions.html#int), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]]
* **Returns:**
  List of (rank, cell_index, cell_dict) tuples sorted by rank


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-28 06:17 UTC** from commit 41b8b97 on branch master, for **test2doc 0.0.7** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 41b8b97a2b0396c6936833916886a37411e9d181 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/test2doc       |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/test2doc                                                               |
| Run          | 52237972197                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 41b8b97a2b0396c6936833916886a37411e9d181 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #87346a                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.7, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/test2doc && cd test2doc
git checkout 41b8b97a2b0396c6936833916886a37411e9d181
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


