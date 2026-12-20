# Beamer lecture notes

Editable LaTeX Beamer decks for the ten lecture topics supplied in the Mary K. Vernon CS 547 archive. The numbering matches the original course handouts, including the gaps in the supplied material. Prepared by James E. Stine for ECEN 4233, Spring 2027, with attribution to Mary K. Vernon. The expanded collection comprises 233 slides with learning objectives, explanatory diagrams, step-by-step derivations, worked examples, and Python commands where applicable. The expanded slides develop the original topics with additional illustrative numerical examples, some aligned with the homework.

| Deck | Topic | Slides | Original handout |
|---|---|---:|---|
| 01 | Introduction to modeling | 25 | 1.intro.6up.pdf |
| 02 | Contention and measures | 26 | 2.measures.6up.pdf |
| 03 | Fundamental laws | 24 | 3.laws.6up-gs.pdf |
| 04 | Little's law applications | 21 | 4.laws.6up.pdf |
| 06 | Mean value analysis | 22 | 6.mva.6up.pdf |
| 08 | Random variables | 21 | 8.rvs.2up.pdf |
| 09 | Distributions and measures | 23 | 9.RVmeasures.2up.pdf |
| 10 | Special distributions | 25 | X.specialF.2up.pdf |
| 12 | Conditional expectation and workload | 23 | X2.workload.2up.pdf |
| 13 | TCP throughput | 23 | X3.tcp.2up.pdf, Padhye.pdf |

## Worked examples and reproducible calculations

The 29 additional solution slides develop the numerical problems through assumptions, equations, intermediate calculations, final answers and interpretation. Run each module from the repository root to reproduce the calculations and see the expanded example output.

| Lecture | Python command | Additional worked solutions |
|---|---|---|
| 01 | `python3 -m examples.lecture01_intro` | Calibration, network-model validation, computer-system metrics |
| 02 | `python3 -m examples.lecture02_measures` | Internet-link measurements, open and closed disk upgrades, trace replay |
| 03 | `python3 -m examples.lecture03_laws` | Branching traffic, allocated processors, cache bandwidth |
| 04 | `python3 -m examples.lecture04_little` | Open and closed capacity comparisons |
| 06 | `python3 -m examples.lecture06_mva` | MVA equations, throughput bounds, population conservation |
| 08 | `python3 -m examples.lecture08_random_variables` | Complete discrete-distribution calculations |
| 09 | `python3 -m examples.lecture09_measures` | FCFS variability, sampling and theory comparisons |
| 10 | `python3 -m examples.lecture10_special` | Distribution parameter fitting and survival estimates |
| 12 | `python3 -m examples.lecture12_workload` | Conditional waiting, memory workload and aggregation |
| 13 | `python3 -m examples.lecture13_tcp` | Full TCP Reno calculation and approximation comparison |

Run all example modules with `python3 -m examples.run_all`.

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
