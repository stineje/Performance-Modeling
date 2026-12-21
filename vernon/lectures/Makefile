PDFLATEX ?= pdflatex
SOURCES := $(wildcard lecture*.tex)
PDFS := $(SOURCES:%.tex=pdf/%.pdf)

.PHONY: all clean
all: $(PDFS)

pdf/%.pdf: %.tex common.tex
	mkdir -p pdf
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error -output-directory=pdf "$<"
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error -output-directory=pdf "$<"

clean:
	rm -f pdf/*.aux pdf/*.log pdf/*.nav pdf/*.out pdf/*.snm pdf/*.toc
