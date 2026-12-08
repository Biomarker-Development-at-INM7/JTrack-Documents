"""Reject incomplete German translations before Sphinx writes published output."""
from pathlib import Path
import subprocess
import sys
import tempfile
from string import Formatter

from babel.messages.catalog import Catalog
from babel.messages.pofile import read_po, write_po
from sphinx.errors import SphinxError
from sphinx.util import logging

LOGGER = logging.getLogger(__name__)


def extract(source, destination, confdir=None):
    """Always extract fresh English messages, independent of cached doctrees."""
    command = [sys.executable, '-m', 'sphinx', '-q', '-E', '-b', 'gettext',
               '-D', 'language=en', '-D', 'gettext_compact=0']
    if confdir:
        command += ['-c', str(confdir)]
    command += [str(source), str(destination)]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        raise SphinxError('Translation message extraction failed:\n' + result.stdout + result.stderr)
    from jtrack_ui import export_template
    export_template(destination)
    # Stable source locations, independent of the temporary directory or checkout.
    for path in Path(destination).rglob('*.pot'):
        catalog = read_catalog(path)
        for message in catalog:
            locations = []
            for filename, line in message.locations:
                resolved = (Path(destination) / filename).resolve()
                try:
                    filename = resolved.relative_to(Path(source).resolve()).as_posix()
                except ValueError:
                    pass
                locations.append((filename, line))
            message.locations = locations
        with path.open('wb') as stream:
            write_po(stream, catalog, width=100)


def read_catalog(path):
    with path.open('r', encoding='utf-8') as stream:
        return read_po(stream, abort_invalid=True)


def problems(templates, locale):
    """Compare current source IDs, not just the potentially stale PO inventory."""
    failures = []
    for path in sorted(Path(templates).rglob('*.pot')):
        relative = path.relative_to(templates).with_suffix('.po')
        translated_path = Path(locale) / relative
        translated = read_catalog(translated_path) if translated_path.exists() else Catalog(locale='de')
        for original in read_catalog(path):
            if not original.id:
                continue
            entry = translated.get(original.id, original.context)
            if entry is None:
                reason = 'missing or changed source text'
            elif 'fuzzy' in entry.flags:
                reason = 'outdated translation (fuzzy; needs review)'
            else:
                values = entry.string if isinstance(entry.string, (tuple, list)) else [entry.string]
                reason = 'missing translation' if not values or any(not value or not value.strip() for value in values) else None
            if reason is None:
                # Validate placeholders against the fresh source flags as well.
                original.string = entry.string
                errors = original.check(catalog=translated)
                if 'python-brace-format' in original.flags:
                    try:
                        fields = lambda text: {field for _, field, _, _ in Formatter().parse(text) if field is not None}
                        if fields(original.id) != fields(entry.string):
                            errors.append('format placeholders differ from the English source')
                    except ValueError as error:
                        errors.append(str(error))
                if errors:
                    reason = 'invalid translation: ' + '; '.join(map(str, errors))
            if reason:
                failures.append((str(relative), original.id, reason))
    return failures


def describe(failures):
    rows = [f'German translation check failed: {len(failures)} missing or outdated text translations.']
    for filename, message, reason in failures[:20]:
        text = message[0] if isinstance(message, (tuple, list)) else message
        rows.append(f'  {filename}: {reason}: {text[:140]!r}')
    if len(failures) > 20:
        rows.append(f'  ... and {len(failures) - 20} more.')
    rows += ['Run docs/.venv/bin/python docs/translations.py update, then translate/review',
             'docs/source/locale/de/LC_MESSAGES/*.po. Remove fuzzy only after review.',
             'English builds and English screenshots remain allowed.']
    return '\n'.join(rows)


def check_german(app):
    language = (app.config.language or 'en').replace('-', '_').split('_')[0]
    # Gettext extraction must stay available even while German is incomplete.
    if language != 'de' or app.builder.name == 'gettext':
        return
    with tempfile.TemporaryDirectory(prefix='jtrack-translation-check-') as temporary:
        templates = Path(temporary)
        extract(app.srcdir, templates, app.confdir)
        failures = problems(templates, Path(app.srcdir) / 'locale/de/LC_MESSAGES')
    if failures:
        raise SphinxError(describe(failures))
    LOGGER.info('German translation check passed: all current source messages translated.')


def update_catalogs(templates, locale):
    for path in sorted(Path(templates).rglob('*.pot')):
        target = Path(locale) / path.relative_to(templates).with_suffix('.po')
        catalog = read_catalog(target) if target.exists() else Catalog(locale='de', project='JTrack', copyright_holder='INM-7', fuzzy=False)
        catalog.update(read_catalog(path), keep_user_comments=True, update_header_comment=False)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('wb') as stream:
            write_po(stream, catalog, width=100, include_previous=True)


def setup(app):
    app.connect('builder-inited', check_german)
    return {'version': '1.0', 'parallel_read_safe': True, 'parallel_write_safe': True}
