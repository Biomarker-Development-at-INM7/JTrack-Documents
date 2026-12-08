# English and German documentation

English `.rst` files in `docs/source` are the source of truth. German translations
live in `docs/source/locale/de/LC_MESSAGES/*.po`. Both languages share the document
structure, section anchors, images, and resources.

## Build and preview

From the repository root:

```sh
make -C docs html
```

This builds **both languages**, checking German translation coverage, and creates
`docs/build/html/index.html` with links to English and German. Open that file in
your browser. Each page has an English / Deutsch switcher above the sidebar search.
It keeps the current page, section, and search query. Search uses the active
language's content and interface text.

For a build in another directory:

```sh
docs/.venv/bin/python docs/build_languages.py --output /private/tmp/jtrack-preview
```

To build one language independently:

```sh
make -C docs html-en
make -C docs html-de
```

These commands write to `docs/build/html/en` and `docs/build/html/de`. The local
switcher expects sibling `en` and `de` directories; both builds must exist for
both switcher links to work.

## After editing English documentation

```sh
make -C docs translations-update
# Translate new msgstr values and review any fuzzy entries in the PO files.
make -C docs translations-check
make -C docs html
```

The equivalent standalone maintenance commands are:

```sh
docs/.venv/bin/python docs/translations.py update
docs/.venv/bin/python docs/translations.py check
```

The update retains existing translations, flags similar changed paragraphs as
`fuzzy`, and gives new text an empty `msgstr`. Review translations before removing
a `#, fuzzy` flag. Preserve RST markup, reference targets, URLs, code identifiers,
and app control labels that readers need to match against screenshots. The German
text uses formal address (Sie). Names, publication titles, code, and interface
labels may deliberately remain in English.

German builds stop **before writing HTML** if any current source message is
missing, empty, fuzzy, or has invalid format placeholders. The check extracts
fresh English messages: skipping catalog updates cannot silently publish an old
translation for a changed paragraph. Removed messages do not block builds. The
error lists affected PO files, up to 20 examples, and the total. English builds
and gettext extraction remain available independently.

The check covers all documentation pages, raw HTML prose, and the custom sidebar
and search interface catalog `jtrack-ui.po`. Custom interface source strings live
in `docs/_ext/jtrack_ui.py`. The check verifies coverage, flags, and placeholders;
it cannot judge linguistic accuracy or whether the documentation matches app behavior.

## German screenshots (optional)

Keep the English original and add a sibling with `.de` before its extension:

- `JDashStudyView.png` → `JDashStudyView.de.png`
- `SocialAdminMenu.jpg` → `SocialAdminMenu.de.jpg`

Sphinx substitutes localized images for image directives. The configuration also
substitutes localized files in raw HTML `src` attributes (including `_static`
images). Missing German images fall back to English and do not block a build.
Logos and other language-neutral images can remain shared.

### Organized screenshot library

Uploaded assets are grouped under `docs/source/image/DE` by product, platform,
and topic, for example:

- `JDash/account`, `JDash/studies`, `JDash/surveys`
- `EMA/Android/setup`, `EMA/Android/calendar`
- `Social/Android/enrollment`, `permissions`, `active-labeling`, `administrator`, `garmin`, `overview`
- `Social/iOS/enrollment`, `permissions`, `administrator`, `garmin`, `overview`

`DE` identifies the documentation version that uses the screenshot. It does not
require every UI label to be German: controls available only in English in the
German app are intentionally shown as supplied. Do not treat those as missing
translations or modify their pixels. Existing original images stay in their
product folders and remain available to English builds.

`docs/_ext/german_screenshots.py` maps English image references to these nested
paths. `DIRECTIVES` runs before Sphinx collects images. `RAW` handles raw HTML;
the build mirrors the nested library under `_static/DE`. Explicit source and PO
raw-image references must use the same subfolders. New screenshots without an
English counterpart use `only:: language_de` image blocks; their explanatory
text can still be shared and translated in both languages.

## Read the Docs

1. Keep the existing English project linked to this repository.
2. Import the same repository as a German translation project; set its language
   to **German** and use the same `readthedocs.yaml` configuration and version.
3. In the English project's **Translations** settings, add the German project.
4. Build matching versions for both languages.

Read the Docs supplies `READTHEDOCS_LANGUAGE`; `conf.py` uses it to choose the
language. `-D language=de` also works for explicit Sphinx builds. Hosted switcher
links use `https://jtrack.readthedocs.io/<language>/<version>/<page>`; local builds
use relative links. Keep the hosted domain setting in `language_context` aligned
if the documentation domain changes. Linking translation projects is an account
configuration step and is not performed by a Git commit.

Reference: https://docs.readthedocs.com/platform/stable/localization.html
