PDFLATEX ?= pdflatex
SOURCES := homework01.tex homework02.tex homework01-solutions.tex homework02-solutions.tex
PDFS := $(SOURCES:%.tex=pdf/%.pdf)

.PHONY: all clean
all: $(PDFS)

pdf/%.pdf: %.tex common.tex figures/homework02-validation.csv
	mkdir -p pdf
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error -output-directory=pdf "$<"
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error -output-directory=pdf "$<"

clean:
	rm -f pdf/*.aux pdf/*.log pdf/*.out
