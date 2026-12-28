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
