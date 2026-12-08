from pathlib import Path
import runpy
import tempfile
from types import SimpleNamespace
import unittest
from docutils import nodes

CONF = Path(__file__).resolve().parents[1] / 'source/conf.py'


class LocalizedImagesTests(unittest.TestCase):
    def test_raw_images_use_german_sibling_and_fall_back_to_english(self):
        localize = runpy.run_path(str(CONF))['localize_raw_images']
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / '_static').mkdir()
            (root / '_static/screen.de.png').touch()
            tree = nodes.document('', '')
            tree += nodes.raw('', '<img src="_static/screen.png"><img src="_static/other.png">', format='html')
            app = SimpleNamespace(srcdir=root, config=SimpleNamespace(language='de'))
            localize(app, tree, 'index')
            self.assertIn('src="_static/screen.de.png"', tree.astext())
            self.assertIn('src="_static/other.png"', tree.astext())

    def test_english_images_remain_english(self):
        localize = runpy.run_path(str(CONF))['localize_raw_images']
        tree = nodes.document('', '')
        tree += nodes.raw('', '<img src="screen.png">', format='html')
        localize(SimpleNamespace(config=SimpleNamespace(language='en')), tree, 'index')
        self.assertEqual(tree.astext(), '<img src="screen.png">')
