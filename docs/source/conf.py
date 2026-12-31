# Configuration file for the Sphinx documentation builder.

# -- Project information

project = 'Hướng dẫn học thiết kế đồ họa với Inkscape'
copyright = '2026, Nhóm biên soạn'
author = 'Nhóm biên soạn'

release = '1.0'
version = '1.0'

# -- General configuration

extensions = [
    'sphinx.ext.duration',
    'sphinx.ext.intersphinx',
]

# Intersphinx allows this documentation to reference objects documented
# by other Sphinx projects, such as Python and Sphinx itself.
intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}

templates_path = ['_templates']
exclude_patterns = []

# -- Options for HTML output

html_static_path = ['_static']
html_theme = 'sphinx_rtd_theme'

# -- Options for EPUB output

epub_show_urls = 'footnote'
