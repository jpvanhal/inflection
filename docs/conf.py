import os
import sys

sys.path.insert(0, os.path.abspath('..'))
from inflection import __version__  # noqa: E402

project = 'inflection'
copyright = '2012-2026, Janne Vanhala'
version = release = __version__

extensions = ['sphinx.ext.autodoc', 'sphinx.ext.doctest', 'sphinx.ext.viewcode']
exclude_patterns = ['_build']
