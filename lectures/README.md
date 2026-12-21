# Beamer lecture notes

Editable LaTeX Beamer decks for the ten lecture topics supplied in the Mary K. Vernon CS 547 archive. The numbering matches the original course handouts, including the gaps in the supplied material. Prepared by James E. Stine for ECEN 4233, Spring 2027, with attribution to Mary K. Vernon. The expanded collection comprises 256 slides with learning objectives, explanatory diagrams, step-by-step derivations, worked examples, and Python commands where applicable. The expanded slides develop the original topics with additional illustrative numerical examples, some aligned with the homework.

**Course textbook** — Leonard Kleinrock, [*Queueing Systems, Volume I: Theory*](https://www.wiley.com/en-us/shop/general-introductory-statistics/queueing-systems-volume-i-p-9780471491101), Wiley, 1975. ISBN 978-0-471-49110-1.

| Deck | Topic | Slides | Original handout |
|---|---|---:|---|
| 01 | Introduction to modeling | 28 | 1.intro.6up.pdf |
| 02 | Contention and measures | 28 | 2.measures.6up.pdf |
| 03 | Fundamental laws | 28 | 3.laws.6up-gs.pdf |
| 04 | Little's law applications | 23 | 4.laws.6up.pdf |
| 06 | Mean value analysis | 24 | 6.mva.6up.pdf |
| 08 | Random variables | 23 | 8.rvs.2up.pdf |
| 09 | Distributions and measures | 25 | 9.RVmeasures.2up.pdf |
| 10 | Special distributions | 27 | X.specialF.2up.pdf |
| 12 | Conditional expectation and workload | 25 | X2.workload.2up.pdf |
| 13 | TCP throughput | 25 | X3.tcp.2up.pdf, Padhye.pdf |

## Teaching the background slides

The 22 new slides use short experiments and historical context. Pause before revealing the answer by covering the lower block or asking the question before advancing.

| Deck | Discussion prompt | Point to draw out |
|---|---|---|
| 01 | What happens at 150 requests per second? | Compare seconds of CPU work demanded with seconds available. |
| 02 | Can a half-idle server have a queue? | Pair the arrivals while keeping total work fixed. |
| 03 | How would you count the red squares without reading the axes twice? | Assign rows and columns to different groups. Compare their totals, then cut the trace at 3 seconds. |
| 04 | Where would you put a counter to measure utilization? | Follow one request through two visits and match rates to times. |
| 06 | What follows simply from removing the tagged customer? | Counting gives the remaining population. The arrival theorem supplies its distribution. |
| 08 | Would a profiler and a trace agree on the miss fraction? | Ask whether the sample is a request or an instant. |
| 09 | Which service sequence would you prefer to encounter at a random time? | Longer jobs are both easier to encounter and slower to finish. |
| 10 | Would you cache the largest file? | Ask for reuse data before estimating savings. |
| 12 | What changes if we hold the read fraction fixed? | Separate a workload shift from changes in class performance. |
| 13 | What is the customer in this use of Little's law? | Trace a byte from transmission until acknowledgment. |

Historical references are linked on the relevant slides. The six-second trace in Lecture 3 is a classroom illustration of the accounting identity. [Little's 1961 paper](https://doi.org/10.1287/opre.9.3.383) gives the stochastic theorem and its assumptions. See also [MIT's profile of Little](https://news.mit.edu/2024/institute-professor-emeritus-john-little-dies-1009), [Reiser and Lavenberg on mean value analysis](https://research.ibm.com/publications/mean-value-analysis-of-closed-multichain-queuing-networks), and [RFC 5681](https://www.rfc-editor.org/rfc/rfc5681.html).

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
