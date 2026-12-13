from __future__ import annotations

import re
import sys
import subprocess

import pyright_dtf
from pyright_dtf._utils import install_pyright
from pyright_dtf._version import __release_tag__, __pyright_version__

VERSION_REGEX = re.compile(r'pyright-dtf (?P<version>\d+\.\d+\.\d+)')


def test_version_metadata() -> None:
    assert pyright_dtf.__pyright_version__ == __pyright_version__
    assert __release_tag__ == f'v{__pyright_version__}-dtf.10'


def test_bundled_cli_exists() -> None:
    dist = install_pyright(tuple(), quiet=True)
    assert (dist / 'index.js').is_file()
    assert (dist / 'package.json').is_file()


def test_module_invocation() -> None:
    proc = subprocess.run(
        [sys.executable, '-m', 'pyright_dtf', '--version'],
        check=True,
        stdout=subprocess.PIPE,
    )
    match = VERSION_REGEX.search(proc.stdout.decode('utf-8'))
    assert match is not None
    assert match.group('version') == __pyright_version__
