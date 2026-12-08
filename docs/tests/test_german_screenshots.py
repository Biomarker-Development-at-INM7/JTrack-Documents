from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest
import sys
from docutils import nodes
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'_ext'))
from german_screenshots import localize_directives, copy_raw_assets, DIRECTIVES, RAW

SOURCE=Path(__file__).resolve().parents[1]/'source'


class GermanScreenshotsTests(unittest.TestCase):
    def test_all_override_targets_exist_in_uploaded_folder(self):
        for name in set(DIRECTIVES.values()) | set(RAW.values()):
            self.assertTrue((SOURCE/'image/DE'/name).is_file(),name)

    def test_directive_replacement_happens_before_image_collection(self):
        with tempfile.TemporaryDirectory() as directory:
            source=Path(directory);(source/'image/DE/Social/iOS/administrator').mkdir(parents=True)
            (source/'image/DE/Social/iOS/administrator/SocialAdmintools.jpg').touch()
            dependencies=[]
            app=SimpleNamespace(config=SimpleNamespace(language='de'),srcdir=source,
                env=SimpleNamespace(note_dependency=dependencies.append))
            tree=nodes.document('','');tree+=nodes.image(uri='image/Social/SocialAdminMenu.jpg')
            localize_directives(app,tree)
            self.assertEqual(tree[0]['uri'],'image/DE/Social/iOS/administrator/SocialAdmintools.jpg')
            self.assertEqual(dependencies,['image/DE/Social/iOS/administrator/SocialAdmintools.jpg'])

    def test_english_directive_is_not_replaced(self):
        app=SimpleNamespace(config=SimpleNamespace(language='en'))
        tree=nodes.document('','');tree+=nodes.image(uri='image/Social/SocialAdminMenu.jpg')
        localize_directives(app,tree)
        self.assertEqual(tree[0]['uri'],'image/Social/SocialAdminMenu.jpg')

    def test_raw_image_copy_preserves_nested_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            image = root/'source/image/DE/Social/Android/garmin/screen.jpg'
            image.parent.mkdir(parents=True)
            image.write_bytes(b'example-image')
            app = SimpleNamespace(config=SimpleNamespace(language='de'),
                srcdir=root/'source', outdir=root/'html',
                builder=SimpleNamespace(format='html'))
            copy_raw_assets(app, None)
            target = root/'html/_static/DE/Social/Android/garmin/screen.jpg'
            self.assertEqual(target.read_bytes(), image.read_bytes())

    def test_english_build_does_not_copy_german_raw_images(self):
        with tempfile.TemporaryDirectory() as directory:
            app = SimpleNamespace(config=SimpleNamespace(language='en'),
                outdir=Path(directory)/'html', builder=SimpleNamespace(format='html'))
            copy_raw_assets(app, None)
            self.assertFalse(Path(app.outdir).exists())
