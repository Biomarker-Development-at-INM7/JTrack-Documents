# Minimal makefile for Sphinx documentation
#

# You can set these variables from the command line, and also
# from the environment for the first two.
SPHINXOPTS    ?=
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = source
BUILDDIR      = build

# Put it first so that "make" without argument is like "make help".
help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help Makefile html html-en html-de translations-check translations-update

PYTHON ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)

html:
	$(PYTHON) build_languages.py --output "$(BUILDDIR)/html" -- $(SPHINXOPTS) $(O)

html-en:
	$(PYTHON) -m sphinx -b html -D language=en -d "$(BUILDDIR)/doctrees/en" "$(SOURCEDIR)" "$(BUILDDIR)/html/en" $(SPHINXOPTS) $(O)

html-de:
	$(PYTHON) -m sphinx -b html -D language=de -d "$(BUILDDIR)/doctrees/de" "$(SOURCEDIR)" "$(BUILDDIR)/html/de" $(SPHINXOPTS) $(O)

translations-check:
	$(PYTHON) translations.py check

translations-update:
	$(PYTHON) translations.py update

# Catch-all target: route all unknown targets to Sphinx using the new
# "make mode" option.  $(O) is meant as a shortcut for $(SPHINXOPTS).
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
