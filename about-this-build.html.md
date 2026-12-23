# About this build

This documentation was built on **2026-12-23 16:12 UTC** from commit 06548bd on branch master, for **test2doc 0.0.5** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.5) is behind the latest release on PyPI (0.0.6): `pip install test2doc` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 06548bdaa009c8fef0cedc6441653e8f644a70cf |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/test2doc       |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/test2doc                                                               |
| Run          | 51378235328                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 06548bdaa009c8fef0cedc6441653e8f644a70cf (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.28  |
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

Latest release: 0.0.6, newer than the documented version (0.0.5).

## Reproduce

```bash
git clone https://github.com/i2mint/test2doc && cd test2doc
git checkout 06548bdaa009c8fef0cedc6441653e8f644a70cf
pip install "epythet==0.2.28"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
