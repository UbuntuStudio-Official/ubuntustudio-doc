# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------

import json
import os

project = 'Ubuntu Studio Documentation'
copyright = '2026, Ubuntu Studio / brucekomike'
author = 'brucekomike'
release = os.environ.get("UBUNTUSTUDIO_DOC_VERSION_TITLE", "Development (tenacious)")
language = 'en'

DOCS_VERSION = os.environ.get("UBUNTUSTUDIO_DOC_VERSION", "development")
DOCS_VERSION_TITLE = os.environ.get("UBUNTUSTUDIO_DOC_VERSION_TITLE", release)
DOCS_SOURCE_BRANCH = os.environ.get("UBUNTUSTUDIO_DOC_SOURCE_BRANCH", "main")
SEED_REF = os.environ.get("UBUNTUSTUDIO_SEED_REF", "tenacious")
SEED_COMMIT = os.environ.get("UBUNTUSTUDIO_SEED_COMMIT", "unknown")
SEED_PLATFORM = os.environ.get("UBUNTUSTUDIO_SEED_PLATFORM", "tenacious")
DOCS_VERSIONS = json.loads(os.environ.get("UBUNTUSTUDIO_DOC_VERSIONS", "[]"))

myst_substitutions = {
    "seed_branch": SEED_REF,
    "seed_platform": SEED_PLATFORM,
    "doc_version": DOCS_VERSION_TITLE,
}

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
    '__pycache__', '*.pyc',
    '.DS_Store', '._*',
]

# -- Options for HTML output -------------------------------------------------

html_theme = 'furo'
html_static_path = ['_static']
html_title = f"Ubuntu Studio Documentation — {DOCS_VERSION_TITLE}"
html_last_updated_fmt = ''
html_css_files = [
    "footer.css",
    "version-language-selector.css",
]

html_logo = '_static/UbuntuStudio-tag-dev.svg'
html_favicon = '_static/favicon.png'

html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#009BF9",
        "color-brand-content": "#009BF9",
    },
    "dark_css_variables": {
        "color-brand-primary": "#38B6FF",
        "color-brand-content": "#38B6FF",
    },
    "navigation_with_keys": True,
    "top_of_page_buttons": ["view", "edit"],
    "source_repository": "https://github.com/UbuntuStudio-Official/ubuntustudio-doc",
    "source_branch": DOCS_SOURCE_BRANCH,
    "source_directory": "docs/source/",
}

html_context = {
    "version_language_selector": {
        "versions": [
            {
                "slug": version["slug"],
                "name": version["title"],
                "current": version["slug"] == DOCS_VERSION,
            }
            for version in DOCS_VERSIONS
        ],
    },
    "seed_ref": SEED_REF,
    "seed_commit": SEED_COMMIT,
}

html_sidebars = {
    "**": [
        "sidebar/scroll-start.html",
        "sidebar/brand.html",
        "sidebar/search.html",
        "sidebar/navigation.html",
        "sidebar/ethical-ads.html",
        "sidebar/scroll-end.html",
        "sidebar/version-language-selector.html",
        "sidebar/variant-selector.html",
    ]
}


def _set_generated_snapshot_source_links(app, pagename, templatename, context, doctree):
    if pagename == "zz-generated/seed-snapshot":
        repository = "https://github.com/UbuntuStudio-Official/ubuntustudio-doc"
        context["theme_source_view_link"] = f"{repository}/blob/{DOCS_SOURCE_BRANCH}/docs/build_versioned_docs.py"
        context["theme_source_edit_link"] = f"{repository}/edit/{DOCS_SOURCE_BRANCH}/docs/build_versioned_docs.py"


def setup(app):
    app.connect("html-page-context", _set_generated_snapshot_source_links)

highlight_language = 'text'

ogp_site_url = 'https://ubuntustudio.org/'
ogp_site_name = 'Ubuntu Studio Documentation'
ogp_use_first_image = True
