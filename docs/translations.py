"""Update German catalogs or check translation completeness without building HTML."""
import argparse
from pathlib import Path
import sys
import tempfile

DOCS = Path(__file__).resolve().parent
sys.path.insert(0, str(DOCS / '_ext'))
from translation_guard import describe, extract, problems, update_catalogs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['update', 'check'])
    args = parser.parse_args()
    source = DOCS / 'source'
    locale = source / 'locale/de/LC_MESSAGES'
    with tempfile.TemporaryDirectory(prefix='jtrack-translations-') as temporary:
        templates = Path(temporary)
        extract(source, templates)
        if args.action == 'update':
            update_catalogs(templates, locale)
            print(f'Updated German catalogs in {locale}. Review fuzzy entries and fill empty msgstr values.')
        failures = problems(templates, locale)
    if failures:
        print(describe(failures))
        return 1 if args.action == 'check' else 0
    print('German translations are complete for the current source text.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
