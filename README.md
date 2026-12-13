# pyright-dtf (Python)

![PyPI](https://img.shields.io/pypi/v/pyright-dtf)
![Supported python versions](https://img.shields.io/pypi/pyversions/pyright-dtf)

A Python command-line wrapper around [**pyright-dtf**](https://github.com/yinbailiang/pyright-dtf), a fork of
[Microsoft pyright](https://github.com/microsoft/pyright) that implements
declarative type functions (DTF) as a proposed Python typing feature.

This repository is [`yinbailiang/pyright-dtf-python`](https://github.com/yinbailiang/pyright-dtf-python);
it publishes the `pyright-dtf` package on PyPI.

> This project is not affiliated with Microsoft in any way, shape, or form.

The wheel bundles the matching `pyright-dtf` CLI. Like upstream pyright, it uses
an existing Node.js runtime when available and otherwise installs a private Node
with `nodeenv` on first run, so Node does not need to be installed up front.

## Installation

```bash
pip install pyright-dtf
```

## Usage

```bash
pyright-dtf --help
# or
python -m pyright_dtf --help
```

`pyright-dtf` accepts the same command-line arguments as `pyright`. It analyzes
your project using the bundled DTF-enabled CLI, so files using declarative type
functions type check with full support:

```python
from typing import TypeForm, TypeVar

T = TypeVar('T')

class ToList:
    def __class_getitem__(cls, item: TypeForm[tuple[T]]) -> TypeForm[list[T]]: ...
```

See the [pyright-dtf repository](https://github.com/yinbailiang/pyright-dtf) for
the language feature documentation and the DTF specification.

## Pre-commit

Add the hook to `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/yinbailiang/pyright-dtf-python
    rev: v1.1.415.post4
    hooks:
      - id: pyright-dtf
```

## Language server

```bash
pyright-dtf-langserver --stdio
```

## Node.js

Node.js is resolved in this order:

1. `PYRIGHT_DTF_GLOBAL_NODE` – set to `0` to skip a `node` executable from
   `PATH` (default on).
2. `PYRIGHT_DTF_NODEJS_WHEEL` – set to `0` to skip the optional
   `nodejs-wheel-binaries` extra (`pip install 'pyright-dtf[nodejs]'`).
3. `nodeenv` – installs a private Node in `PYRIGHT_DTF_ENV_DIR`
   (default: a per-user cache directory). This is what a plain
   `pip install pyright-dtf` does on first run when no global Node exists.

## Configuration

Additional environment variables:

- `PYRIGHT_DTF_NODE_VERSION` – Node.js version used by `nodeenv` when it is
  selected.
- `PYRIGHT_DTF_CACHE_DIR` – cache location.
- `PYRIGHT_DTF_DEBUG` – set to `1` for verbose wrapper logging.
- `PYRIGHT_DTF_TARBALL` – only used by `scripts/download_pyright.py` when
  building the package from source; point it at a local
  `pyright-dtf-cli-<version>.tgz`.

## Development

The project uses [uv](https://docs.astral.sh/uv/); `uv sync` installs the
package in editable mode together with the development dependencies.

```bash
uv sync
uv run python scripts/download_pyright.py --force
uv run pytest
uv run ruff check .
uv run ruff format --check
uv build
```

## Credits

This package is a fork of [pyright-python](https://github.com/RobertCraigie/pyright-python)
by Robert Craigie, adapted to distribute the pyright-dtf build. Both upstream
projects are used under their respective licenses; see [LICENSE](./LICENSE).
