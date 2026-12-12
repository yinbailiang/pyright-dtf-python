"""Downloads and extracts the bundled pyright-dtf CLI into the package."""

import io
import os
import sys
import json
import shutil
import tarfile
from pathlib import Path

import pyright_dtf
from pyright_dtf import _mureq
from pyright_dtf._version import __release_tag__, __pyright_version__

DIST_DIR = Path(pyright_dtf.__file__).parent / 'dist'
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
            f'skipping download as the current pyright version ({__pyright_version__}) is already downloaded. use --force to override'
        )
        return False

    return True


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
        rsp = _mureq.get(url, max_redirects=5)
        rsp.raise_for_status()
        body = rsp.body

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
            f'expected pyright version {__pyright_version__} but the tarball contains {pkg_json["version"]}'
        )


def main() -> None:
    download_tarball(url=RELEASE_URL)


if __name__ == '__main__':
    main()
