# Beamer lecture notes

Editable LaTeX Beamer decks for the ten lecture topics supplied in the Mary K. Vernon CS 547 archive. The numbering matches the original course handouts, including the gaps in the supplied material. Prepared by James E. Stine for ECEN 4233, Spring 2027, with attribution to Mary K. Vernon. The expanded collection comprises 204 slides with learning objectives, explanatory diagrams, step-by-step derivations, worked examples, and Python commands where applicable. The expanded slides develop the original topics with additional illustrative numerical examples, some aligned with the homework.

| Deck | Topic | Slides | Original handout |
|---|---|---:|---|
| 01 | Introduction to modeling | 22 | 1.intro.6up.pdf |
| 02 | Contention and measures | 20 | 2.measures.6up.pdf |
| 03 | Fundamental laws | 21 | 3.laws.6up-gs.pdf |
| 04 | Little's law applications | 19 | 4.laws.6up.pdf |
| 06 | Mean value analysis | 20 | 6.mva.6up.pdf |
| 08 | Random variables | 20 | 8.rvs.2up.pdf |
| 09 | Distributions and measures | 20 | 9.RVmeasures.2up.pdf |
| 10 | Special distributions | 22 | X.specialF.2up.pdf |
| 12 | Conditional expectation and workload | 19 | X2.workload.2up.pdf |
| 13 | TCP throughput | 21 | X3.tcp.2up.pdf, Padhye.pdf |

## Build

From the repository root, with TeX Live or MacTeX installed:

```bash
cd lectures
make
```

This builds all decks into `pdf/`. To build only one:

```bash
make pdf/lecture06-mva.pdf
```

You can also compile an individual source directly with `pdflatex` from this directory. Dependencies are Beamer, AMS math, booktabs, TikZ and PGFPlots, all available in typical full TeX Live installations. The common preamble controls the 16:9 layout, red accents, numbering, and reusable queue diagrams.

The supplied archive included measured plots whose underlying traces were absent; these decks use analytic curves, supplied numerical parameters and clearly labeled illustrations. They are expanded teaching adaptations organized by the supplied lecture topics. The Python example modules live in the repository root; execute the indicated module commands from that root.
