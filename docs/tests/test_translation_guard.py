"""Run with docs/.venv/bin/python -m unittest discover -s docs/tests."""
from pathlib import Path
import sys
import tempfile
import unittest

from babel.messages.catalog import Catalog
from babel.messages.pofile import write_po

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '_ext'))
from translation_guard import problems, read_catalog, update_catalogs


class TranslationGuardTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.templates = self.root / 'gettext'
        self.locale = self.root / 'locale'
        self.templates.mkdir()
        self.locale.mkdir()

    def write(self, path, entries):
        catalog = Catalog(locale='de', fuzzy=False)
        for source, translation, flags in entries:
            catalog.add(source, translation, flags=flags)
        with path.open('wb') as stream:
            write_po(stream, catalog)

    def source(self, *texts):
        self.write(self.templates / 'guide.pot', [(text, '', []) for text in texts])

    def translations(self, *entries):
        self.write(self.locale / 'guide.po', entries)

    def test_missing_catalog_is_rejected(self):
        self.source('Permissions')
        self.assertEqual(len(problems(self.templates, self.locale)), 1)

    def test_blank_and_fuzzy_are_rejected(self):
        self.source('Permissions', 'Sensors')
        self.translations(('Permissions', '   ', []), ('Sensors', 'Sensoren', ['fuzzy']))
        self.assertEqual(len(problems(self.templates, self.locale)), 2)

    def test_complete_and_intentionally_unchanged_names_pass(self):
        self.source('Permissions', 'JTrack')
        self.translations(('Permissions', 'Berechtigungen', []), ('JTrack', 'JTrack', []))
        self.assertEqual(problems(self.templates, self.locale), [])

    def test_changed_source_without_catalog_update_is_rejected(self):
        self.source('Check permissions every day.')
        self.translations(('Check permissions.', 'Berechtigungen prüfen.', []))
        self.assertEqual(len(problems(self.templates, self.locale)), 1)

    def test_missing_interface_placeholder_is_rejected(self):
        self.source('{count} results')
        self.translations(('{count} results', 'Ergebnisse', []))
        self.assertEqual(len(problems(self.templates, self.locale)), 1)

    def test_removed_text_does_not_block(self):
        self.source('Permissions')
        self.translations(('Permissions', 'Berechtigungen', []), ('Removed text', '', []))
        self.assertEqual(problems(self.templates, self.locale), [])

    def test_update_retains_translation_and_marks_similar_edits_fuzzy(self):
        self.source('Check permissions every day.', 'JTrack')
        self.translations(('Check permissions every week.', 'Berechtigungen jede Woche prüfen.', []),
                          ('JTrack', 'JTrack', []))
        update_catalogs(self.templates, self.locale)
        updated = read_catalog(self.locale / 'guide.po')
        self.assertEqual(updated['JTrack'].string, 'JTrack')
        self.assertIn('fuzzy', updated['Check permissions every day.'].flags)
        self.assertEqual(len(problems(self.templates, self.locale)), 1)


if __name__ == '__main__':
    unittest.main()
