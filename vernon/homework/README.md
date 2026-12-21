# ECEN 4233 -- Spring 2027 homework

James E. Stine, University of Nebraska–Lincoln.

Two assignments worth 100 points each, with eight multi-part problems per assignment. They combine analytical work, programming, simulation, and interpretation.

| Assignment | Student handout | Instructor solutions |
|---|---|---|
| 1: Operational laws, queues, mean value analysis | [PDF](pdf/homework01.pdf) · [LaTeX](homework01.tex) | [PDF](pdf/homework01-solutions.pdf) · [LaTeX](homework01-solutions.tex) |
| 2: Probability, workload characterization, TCP | [PDF](pdf/homework02.pdf) · [LaTeX](homework02.tex) | [PDF](pdf/homework02-solutions.pdf) · [LaTeX](homework02-solutions.tex) |

The instructor solution keys and corresponding Python scripts are included in this complete instructor repository. Distribute the student PDFs and any required modeling modules/data separately if assigning the problems for credit.

## Run the reference solutions

From the root of the repository:

```bash
python3 -m solutions.homework01
python3 -m solutions.homework02
```

Homework 2 reads the repository's synthetic interarrival observations in `data/samples.txt` and writes positive-held-out CCDF values to `build/homework02-validation.csv` for plotting. The plot in the instructor key uses the included copy under `homework/figures/`. To reproduce the plot data, run the reference script and copy that CSV into the figures folder.

## Build the LaTeX handouts

```bash
make -C homework
```

Requires a standard TeX Live or MacTeX installation with TikZ and PGFPlots. Compiled PDFs are included.

All point totals and subproblem allocations were checked. The reference scripts were run, including independent MVA iteration and seeded simulation replications. The four PDFs were compiled and visually reviewed.
