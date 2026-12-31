# Archived setup.py

Historical record of the version 2.0 notebook environment. Do not install these dependencies. The recorded environment predates the Pillow security updates.

~~~python
from setuptools import setup, find_packages

setup(
    name='collatz',
    version='2.0',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'anytree',
        'bokeh',
        'gmpy2',
        'ipython',
        'matplotlib',
        'networkx',
        'numpy',
        'Pillow',
        'rich',
        'sympy'
    ]
)
~~~
