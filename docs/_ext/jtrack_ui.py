"""Shared interface messages for templates, search, and accessible navigation."""
from pathlib import Path
from babel.messages.catalog import Catalog
from babel.messages.pofile import read_po, write_po

MESSAGES = {
    'language': 'Language',
    'search_results': 'Search Results',
    'summary': '{headings} matching headings · {matches} text matches across {pages} pages.',
    'no_matches': 'No matches found. Try another word or a shorter phrase.',
    'matching_headings': 'Matching headings',
    'matches_in_text': 'Matches in text',
    'expand_hint': 'Expand a page to see its text matches from top to bottom.',
    'collapse': 'Collapse',
    'expand': 'Expand',
    'repo_description': 'Explore JTrack code, issues, and other details on GitHub.',
    'repo_link': 'View repository',
    'powered_by': 'Powered by Sphinx & Furo',
}


def export_template(destination):
    catalog = Catalog(project='JTrack', fuzzy=False)
    for key, text in MESSAGES.items():
        catalog.add(text, auto_comments=[f'Interface: {key}; preserve any {{placeholders}}.'])
    with (Path(destination) / 'jtrack-ui.pot').open('wb') as stream:
        write_po(stream, catalog)


def translations(source, language):
    result = dict(MESSAGES)
    if (language or 'en').split('_')[0].split('-')[0] == 'de':
        path = Path(source) / 'locale/de/LC_MESSAGES/jtrack-ui.po'
        if path.exists():
            with path.open(encoding='utf-8') as stream:
                catalog = read_po(stream)
            for key, message in MESSAGES.items():
                entry = catalog.get(message)
                if entry and entry.string and 'fuzzy' not in entry.flags:
                    result[key] = entry.string
    return result
