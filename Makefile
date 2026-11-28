# Build the Margazhi fonts, LaTeX package, catalog, samples and specimen.
# Needs Python 3 with fontTools, shapely and brotli; TeX Live with latexmk,
# pdflatex, lualatex and xelatex; poppler (pdftocairo, pdftoppm).

PYTHON ?= python3
WORDS = MARGAZHI MARGASHIRSHA AGRAHAYANA DHANU BRAHMA TIRUPPAVAI VAIKUNTHA EKADASHI KOLAM
TEXENV = TEXINPUTS=$(CURDIR)/latex:

.PHONY: all fonts web sty catalog samples specimen test test-full release clean

all: fonts web sty catalog samples specimen

fonts:
	$(PYTHON) source/kolam-otf.py fonts/otf

web:
	$(PYTHON) source/make-webfonts.py

sty:
	$(PYTHON) source/kolam-glyphs.py sty > latex/margazhi.sty

catalog:
	$(PYTHON) source/kolam-glyphs.py catalog catalog
	cd catalog && for f in *.tex; do \
	  $(TEXENV) latexmk -pdf -interaction=nonstopmode -halt-on-error -silent $$f >/dev/null && \
	  pdftoppm -png -singlefile -r 110 $${f%.tex}.pdf $${f%.tex} && latexmk -c -silent $$f >/dev/null || exit 1; \
	done

samples:
	mkdir -p specimen/words
	for w in $(WORDS); do \
	  f=$$(echo $$w | tr A-Z a-z); \
	  $(PYTHON) source/kolam-glyphs.py word $$w > specimen/words/$$f.tex && \
	  (cd specimen/words && $(TEXENV) latexmk -pdf -interaction=nonstopmode -halt-on-error -silent $$f.tex >/dev/null && \
	   pdftoppm -png -singlefile -r 110 $$f.pdf $$f && latexmk -c -silent $$f.tex >/dev/null) || exit 1; \
	done

specimen:
	cd specimen && lualatex -interaction=nonstopmode -halt-on-error specimen.tex >/dev/null && \
	  pdftoppm -png -singlefile -r 130 -x 0 -y 0 -W 1500 -H 1540 specimen.pdf specimen && \
	  latexmk -c -silent specimen.tex >/dev/null

test:
	for f in fonts/otf/*.otf; do \
	  out=$$($(PYTHON) tests/check-otf.py $$f) || { echo "$$out" | grep PROBLEM; exit 1; }; \
	  echo "$$f: $$(echo "$$out" | tail -1)"; \
	done
	mkdir -p build
	for e in pdflatex lualatex xelatex; do \
	  $(TEXENV) $$e -interaction=nonstopmode -halt-on-error -output-directory=build \
	    -jobname=test-$$e tests/margazhi-test.tex >/dev/null || exit 1; \
	done

test-full: test
	$(PYTHON) tests/compare-otf.py fonts/otf/Margazhi-Regular.otf
	$(PYTHON) tests/compare-otf.py fonts/otf/Margazhi-Bold.otf

release:
	$(PYTHON) source/make-release.py

clean:
	rm -rf build dist source/__pycache__ tests/__pycache__
