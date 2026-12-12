from __future__ import annotations

import logging
from pathlib import Path

log: logging.Logger = logging.getLogger(__name__)


def install_pyright(args: tuple[object, ...], *, quiet: bool | None) -> Path:
    """Returns the path to the bundled pyright-dtf CLI.

    Unlike the upstream pyright-python wrapper, the CLI is always bundled in the
    wheel; there is no runtime download or npm installation.
    """
    _ = (args, quiet)

    bundled_path = Path(__file__).parent / 'dist'
    if not bundled_path.exists():
        raise RuntimeError(
            'pyright-dtf was built without its bundled CLI. Install an official wheel from '
            'https://github.com/yinbailiang/pyright-dtf/releases'
        )

    log.debug('using bundled pyright-dtf at %s', bundled_path)
    return bundled_path
