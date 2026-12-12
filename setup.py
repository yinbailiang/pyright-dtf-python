#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re

from setuptools import setup, find_packages

with open('README.md', 'r') as f:
    readme = f.read()

version = ''
with open('src/pyright_dtf/_version.py') as f:
    match = re.search(r'^__version__\s*=\s*[\'"]([^\'"]*)[\'"]', f.read(), re.MULTILINE)
    if not match:
        raise RuntimeError('version is not set')

    version = match.group(1)

if not version:
    raise RuntimeError('version is not set')


with open('requirements.txt', 'r') as f:
    requirements = f.readlines()


extras = {
    'nodejs': ['nodejs-wheel-binaries'],
}

setup(
    name='pyright-dtf',
    version=version,
    author='yinbailiang',
    author_email='yinbailiang@foxmail.com',
    maintainer='yinbailiang',
    maintainer_email='yinbailiang@foxmail.com',
    license='MIT',
    url='https://github.com/yinbailiang/pyright-dtf-python',
    description='Command line wrapper for the pyright-dtf type checker',
    install_requires=requirements,
    long_description=readme,
    long_description_content_type='text/markdown',
    packages=find_packages(
        where='src',
        include=['pyright_dtf', 'pyright_dtf.*'],
    ),
    package_dir={'': 'src'},
    package_data={'': ['py.typed', 'dist/**']},
    python_requires='>=3.7',
    include_package_data=True,
    zip_safe=False,
    entry_points={
        'console_scripts': [
            'pyright-dtf=pyright_dtf.cli:entrypoint',
            'pyright-dtf-python=pyright_dtf.cli:entrypoint',
            'pyright-dtf-langserver=pyright_dtf.langserver:entrypoint',
            'pyright-dtf-python-langserver=pyright_dtf.langserver:entrypoint',
        ],
    },
    extras_require={
        **extras,
        'all': [req for requirements in extras.values() for req in requirements],
    },
    project_urls={
        'Source': 'https://github.com/yinbailiang/pyright-dtf-python',
        'Tracker': 'https://github.com/yinbailiang/pyright-dtf-python/issues',
    },
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Typing :: Typed',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
    ],
)
