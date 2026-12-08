"""Build both languages together for local browsing with the language switcher."""
import argparse
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parent / 'build/html')
    parser.add_argument('sphinx_options', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    options = args.sphinx_options
    if options[:1] == ['--']:
        options = options[1:]
    source = Path(__file__).resolve().parent / 'source'
    output = args.output.resolve()
    for language in ('en', 'de'):
        subprocess.run([sys.executable, '-m', 'sphinx', '-b', 'html', *options,
                        '-D', f'language={language}', '-d', str(output.parent / 'doctrees' / language),
                        str(source), str(output / language)], check=True)
    # Do not publish this local landing page through Read the Docs.
    (output / 'index.html').write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<title>JTrack documentation / Dokumentation</title>'
        '<h1>JTrack</h1><p><a href="en/index.html" lang="en">English</a> · '
        '<a href="de/index.html" lang="de">Deutsch</a></p></html>', encoding='utf-8')
    print(f'Open {output / "index.html"}')


if __name__ == '__main__':
    main()
