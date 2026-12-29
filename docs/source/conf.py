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
]

templates_path = ['_templates']
exclude_patterns = []

# -- Options for HTML output

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

# -- Options for EPUB output

epub_show_urls = 'footnote'
