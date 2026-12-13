"""Downloads and extracts the bundled pyright-dtf CLI into the package."""

import io
import os
import re
import sys
import json
import shutil
import tarfile
import urllib.request
from pathlib import Path

import certifi

ROOT_DIR = Path(__file__).resolve().parent.parent
VERSION_FILE = ROOT_DIR / 'src' / 'pyright_dtf' / '_version.py'
DIST_DIR = VERSION_FILE.parent / 'dist'

# Some environments ship no usable default CA bundle (for example, NixOS).
# Fall back to certifi when downloading the CLI tarball.
os.environ.setdefault('SSL_CERT_FILE', certifi.where())


def _read_version(name: str) -> str:
    match = re.search(rf'^{name}\s*=\s*[\'\"]([^\'\"]+)[\'\"]', VERSION_FILE.read_text(), re.MULTILINE)
    if not match:
        raise RuntimeError(f'{name} is not set in {VERSION_FILE}')

    return match.group(1)


__release_tag__ = _read_version('__release_tag__')
__pyright_version__ = _read_version('__pyright_version__')

RELEASE_URL = (
    'https://github.com/yinbailiang/pyright-dtf/releases/download/'
    f'{__release_tag__}/pyright-dtf-cli-{__pyright_version__}.tgz'
)


def _should_download() -> bool:
    if '--force' in sys.argv:
        return True

    pkg_path = DIST_DIR / 'package.json'
    if not pkg_path.exists():
        return True

    pkg_json = json.loads(pkg_path.read_text())
    if pkg_json['version'] == __pyright_version__:
        print(
            f'skipping download as the current pyright-dtf version ({__pyright_version__}) is already downloaded. use --force to override'
        )
        return False

    return True


def _fetch(url: str) -> bytes:
    with urllib.request.urlopen(url) as response:
        if response.status != 200:
            raise RuntimeError(f'expected HTTP 200 from {url} but got {response.status}')

        return response.read()


def download_tarball(*, url: str) -> None:
    if not _should_download():
        return

    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)

    local_path = os.environ.get('PYRIGHT_DTF_TARBALL')
    if local_path:
        print(f'using local tarball {local_path}')
        body = Path(local_path).read_bytes()
    else:
        print(f'downloading tarball from {url}')
        body = _fetch(url)

    with tarfile.open(fileobj=io.BytesIO(body)) as tar:
        members = tar.getmembers()

        # npm tarballs always contain one `package/` directory; strip the prefix
        # so the CLI files land directly in the package's dist directory.
        for member in members:
            if member.path.startswith('package/'):
                member.path = member.path.replace('package/', '', 1)
            else:
                raise RuntimeError(f'expected tar member path to start with `package/` but got {member.path}')

        try:
            tar.extractall(path=DIST_DIR, members=members, filter='data')
        except TypeError:
            # The `filter` parameter was added in Python 3.12.
            tar.extractall(path=DIST_DIR, members=members)

    pkg_json = json.loads((DIST_DIR / 'package.json').read_text())
    if pkg_json['version'] != __pyright_version__:
        raise RuntimeError(
            f'expected pyright-dtf version {__pyright_version__} but the tarball contains {pkg_json["version"]}'
        )


def main() -> None:
    download_tarball(url=RELEASE_URL)


if __name__ == '__main__':
    main()
