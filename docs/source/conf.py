# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------

project = 'Ubuntu Studio Documentation'
copyright = '2026, Ubuntu Studio / brucekomike'
author = 'brucekomike'
release = 'tenacious'
language = 'en'

# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx_inline_tabs",
    "sphinxext.opengraph",
    "sphinx_copybutton",
    "myst_parser",
    "sphinx.ext.githubpages",
    "sphinx_design",
]

myst_enable_extensions = [
    "amsmath",
    "colon_fence",
    "deflist",
    "dollarmath",
    "fieldlist",
    "html_admonition",
    "html_image",
    "linkify",
    "replacements",
    "smartquotes",
    "strikethrough",
    "substitution",
    "tasklist",
]

source_suffix = {
    '.rst': 'restructuredtext',
    '.txt': 'markdown',
    '.md': 'markdown',
    '': 'markdown',
}

templates_path = ['_templates']
exclude_patterns = [
    '_build', 'build', 'Thumbs.db',
    '.gitignore', '.gitattributes', '.git', 'Makefile',
    '*.py', '*.bat', '*.sh', 'LICENSE',
    'requirements.txt', '*venv',
    '.DS_Store', '._*',
]

# -- Options for HTML output -------------------------------------------------

html_theme = 'furo'
html_static_path = ['_static']
html_title = "Ubuntu Studio Documentation"
html_last_updated_fmt = ''
html_css_files = [
    "footer.css",
]

html_favicon = '_static/favicon.png'

html_theme_options = {
    "light_logo": "UbuntuStudio-logo-2022_RGB.svg",
    "dark_logo": "UbuntuStudio-logo-2022_RGB_Reverse.svg",
    "light_css_variables": {
        "color-brand-primary": "#009BF9",
        "color-brand-content": "#009BF9",
    },
    "dark_css_variables": {
        "color-brand-primary": "#38B6FF",
        "color-brand-content": "#38B6FF",
    },
    "navigation_with_keys": True,
}

highlight_language = 'text'

ogp_site_url = 'https://ubuntustudio.org/'
ogp_site_name = 'Ubuntu Studio Documentation'
ogp_use_first_image = True
