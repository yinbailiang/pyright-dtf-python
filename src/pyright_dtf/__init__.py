# -*- coding: utf-8 -*-
# pyright: reportUnusedImport=false

__title__ = 'pyright-dtf'
__author__ = 'yinbailiang'
__license__ = 'MIT'
__copyright__ = 'Copyright 2021 Robert Craigie, 2026 yinbailiang'

import os

from . import errors as errors
from .cli import *
from ._version import (
    __version__ as __version__,
    __pyright_version__ as __pyright_version__,
)

if os.environ.get('PYRIGHT_DTF_DEBUG'):
    import logging

    logging.basicConfig(format='%(asctime)-15s - %(levelname)s - %(name)s - %(message)s')
    logging.getLogger('pyright').setLevel(logging.DEBUG)
