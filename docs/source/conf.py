# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
# import os
# import sys
# sys.path.insert(0, os.path.abspath('.'))


import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '_ext'))

# -- Project information -----------------------------------------------------

project = 'JTrack'
copyright = '2026, INM-7'
author = 'Mamaka Narava, Mehran Turna & Jona M. Fischer'

# The full version, including alpha/beta/rc tags
release = '2.32 (12/26)'

master_doc = 'index'
PYTHONUTF8 = 1
# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    'sphinx.ext.autodoc',
    'translation_guard',
    'german_screenshots'
]

# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# Select German for its Read the Docs translation project or with -D language=de.
language = os.environ.get('READTHEDOCS_LANGUAGE', 'en')
locale_dirs = ['locale/']
gettext_compact = False
gettext_additional_targets = ['raw']
gettext_allow_fuzzy_translations = False

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#

html_theme = "furo"
html_show_sourcelink = False
html_context = {
    "repo_url": "https://github.com/Biomarker-Development-at-INM7",
    "repo_description": "Explore JTrack code, issues, and other details on GitHub.",
}

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ['_static']
html_css_files = [
    'custom.css',
]
html_js_files = ['jtrack-ui-data.js', 'language-switcher.js', 'collapsible-toc.js', 'search-context-data.js', 'search-context.js']

html_sidebars = {
    "**": [
        "sidebar/brand.html",
        "sidebar/languages.html",
        "sidebar/search.html",
        "sidebar/navigation.html",
        "sidebar/repo.html",
        "sidebar/ethical-ads.html",
        "footer.html",
    ]
}

# Index each section's own text once, with its breadcrumb and destination.
def build_search_context(app, exception):
    if exception is not None or app.builder.format != 'html':
        return
    import json
    from pathlib import Path
    from docutils import nodes
    from html.parser import HTMLParser

    class PlainHTML(HTMLParser):
        def __init__(self):
            super().__init__()
            self.parts = []
        def handle_data(self, data):
            self.parts.append(data)

    def own_text(node):
        parts = []
        for child in node.children:
            if isinstance(child, (nodes.section, nodes.comment, nodes.title)):
                continue
            if isinstance(child, nodes.raw):
                if 'html' in child.get('format', ''):
                    parser = PlainHTML()
                    parser.feed(child.astext())
                    parts.append(' '.join(parser.parts))
            elif isinstance(child, nodes.Element):
                parts.append(own_text(child))
            else:
                parts.append(child.astext())
        return ' '.join(' '.join(parts).split())

    data = []
    for docname in sorted(app.env.found_docs):
        tree = app.env.get_doctree(docname)
        sections = []
        page_title = app.env.titles[docname].astext()
        headings = []

        def collect(node, titles, anchor):
            title_node = next((c for c in node.children if isinstance(c, nodes.title)), None)
            if title_node is not None:
                context = ' '.join(c.astext() for c in node.children
                                   if not isinstance(c, (nodes.title, nodes.comment)))
                headings.append({'heading': title_node.astext(),
                                 'title': ' > '.join(titles) or page_title,
                                 'anchor': anchor,
                                 'text': ' '.join(context.split())})
            # Flush text before descending so matches retain actual page order,
            # including parent text appearing after a nested subsection.
            parts = []
            def flush():
                text = ' '.join(' '.join(parts).split())
                if text:
                    sections.append({'anchor': anchor,
                                     'title': ' > '.join(titles) or page_title,
                                     'text': text})
                parts.clear()
            for child in node.children:
                if isinstance(child, nodes.section):
                    flush()
                    title = next((c.astext() for c in child.children
                                  if isinstance(c, nodes.title)), '')
                    ids = child.get('ids', [])
                    collect(child, titles + ([title] if title else []),
                            ids[0] if ids else anchor)
                elif isinstance(child, nodes.raw):
                    if 'html' in child.get('format', ''):
                        parser = PlainHTML()
                        parser.feed(child.astext())
                        parts.extend(parser.parts)
                elif not isinstance(child, (nodes.comment, nodes.title)):
                    parts.append(own_text(child) if isinstance(child, nodes.Element)
                                 else child.astext())
            flush()

        collect(tree, [], '')
        data.append({'url': app.builder.get_target_uri(docname),
                     'title': page_title, 'sections': sections, 'headings': headings})
    output = Path(app.outdir) / '_static' / 'search-context-data.js'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text('window.JTRACK_SEARCH_CONTEXT = '
                      + json.dumps(data, ensure_ascii=True) + ';\n', encoding='utf-8')


def language_context(app, pagename, templatename, context, doctree):
    from jtrack_ui import translations
    context['jtrack_ui'] = translations(app.srcdir, app.config.language)
    context['repo_description'] = context['jtrack_ui']['repo_description']
    context['language'] = app.config.language
    uri = app.builder.get_target_uri(pagename)
    if os.environ.get('READTHEDOCS') == 'True':
        version = os.environ.get('READTHEDOCS_VERSION', 'latest')
        links = {code: f'https://jtrack.readthedocs.io/{code}/{version}/{uri}'
                 for code in ('en', 'de')}
    else:
        # Local bilingual builds place en/ and de/ next to one another.
        base = Path(app.outdir).parent
        current = Path(app.outdir) / Path(uri).parent
        links = {code: os.path.relpath(base / code / uri, current).replace(os.sep, '/')
                 for code in ('en', 'de')}
    context['language_links'] = links


def build_ui_messages(app, exception):
    if exception is not None or app.builder.format != 'html':
        return
    import json
    from jtrack_ui import translations
    output = Path(app.outdir) / '_static/jtrack-ui-data.js'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text('window.JTRACK_UI = ' + json.dumps(
        translations(app.srcdir, app.config.language), ensure_ascii=True) + ';\n', encoding='utf-8')


def localize_raw_images(app, doctree, docname):
    # Sphinx localizes image directives itself; raw HTML needs the same fallback.
    from docutils import nodes
    import re
    language = app.config.language or 'en'
    if language == 'en':
        return
    for node in doctree.findall(nodes.raw):
        if 'html' not in node.get('format', ''):
            continue
        def replacement(match):
            url = match.group(2)
            if '://' in url or url.startswith(('data:', '/')):
                return match.group(0)
            from german_screenshots import RAW
            if language == 'de' and url in RAW:
                return match.group(1) + '_static/DE/' + RAW[url] + match.group(3)
            original = Path(url)
            translated = original.with_name(original.stem + '.' + language + original.suffix)
            if (Path(app.srcdir) / translated).is_file():
                return match.group(1) + translated.as_posix() + match.group(3)
            return match.group(0)
        text = re.sub(r"(src=[\"'])([^\"']+)([\"'])", replacement, node.astext())
        node.children = [nodes.Text(text)]


def setup(app):
    app.connect('doctree-resolved', localize_raw_images)
    app.connect('html-page-context', language_context)
    app.connect('build-finished', build_ui_messages)
    app.connect('build-finished', build_search_context)
