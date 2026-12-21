# Computer System Modeling Fundamentals — Python

Python examples and worked solutions inspired by Mary K. Vernon's CS 547 course materials, prepared from the supplied Vernon archive for computer-system performance modeling.

**Course textbook** — Leonard Kleinrock, [*Queueing Systems, Volume I: Theory*](https://www.wiley.com/en-us/shop/general-introductory-statistics/queueing-systems-volume-i-p-9780471491101), Wiley, 1975. ISBN 978-0-471-49110-1.

## Getting started

This repository requires Python 3.10 or newer and uses the standard library.

```bash
cd vernon-python
python3 -m examples.run_all
python3 -m unittest discover -s tests -v
```

Run a single lecture or the assignment independently.

```bash
python3 -m examples.lecture06_mva
python3 -m examples.lecture13_tcp
python3 -m solutions.assignment05
python3 -m solutions.dates 1 12 3 4
```

## Repository layout

| Path | Purpose |
|---|---|
| `vernon/` | Reusable operational-law, queueing, distribution, fitting and TCP models |
| `examples/` | Numbered runnable lecture examples, formula demonstrations, plotting data generation |
| `lectures/` | Editable Beamer lecture sources, compiled PDFs and build instructions |
| `homework/` | Two 100-point assignments and instructor solution PDFs/LaTeX |
| `solutions/` | Homework reference scripts, Assignment 5 and the Java debugger exercise |
| `data/` | Labeled synthetic samples for the fitting tutorial |
| `tests/` | Unit checks for formulas, fitting, simulation and solutions |
| `docs/SOURCE_MAP.md` | Source-by-source inventory and limitations |
| `docs/SOLUTIONS.md` | Worked calculations and explanations |

## MATLAB fitting tutorial in Python

The supplied MATLAB scripts are represented by modes of one command. All calculations use the Python standard library, including scalar maximum-likelihood fitting of gamma and Weibull shape parameters.

```bash
python3 -m examples.fit_cdfs data/samples.txt --mode cdffit
python3 -m examples.fit_cdfs data/samples.txt --mode tutorial --output build/tutorial.csv
python3 -m examples.fit_cdfs data/samples.txt --mode zsccdffit --output build/fixed.csv
python3 -m examples.fit_cdfs data/samples.txt --mode zsv2ccdffit --output build/segmented.csv
python3 -m examples.fit_cdfs data/samples.txt --mode lognormalfit --output build/lognormal.csv
```

To fit your own dataset, supply a whitespace-separated file with one observation per entry. Supply an existing measured CCDF using `--ccdf path/to/ccdf.txt` for the `cdffit` and `tutorial` modes. The output CSV contains the x coordinates and empirical, exponential and lognormal survival probabilities. Plot the probability columns using a logarithmic vertical axis, excluding zero probabilities. The cdffit and tutorial modes also include gamma, Weibull and Pareto survival curves. The lognormalfit mode includes the natural-log survival column.

Generate the analytic curve data for the lecture figures:

```bash
python3 -m examples.plot_data
```

The results are CSVs in `build/curves/`, suitable for plotting with Python, a spreadsheet, or another tool.

## Scope

The archive contains ten lecture topics, a mathematical formula handout, one assignment with five problems and solutions, four MATLAB files, and a Java debugging example. The original empirical traces and some lecture/assignment materials referenced by the schedule are missing. This repository reproduces numerical and formula-based examples from the supplied lectures and identifies where synthetic inputs or conceptual explanations replace unavailable measurements. See [the source map](docs/SOURCE_MAP.md) for details.

Credits: Mary K. Vernon, University of Wisconsin–Madison, CS 547. The TCP model is based on Padhye, Firoiu, Towsley and Kurose, "Modeling TCP Throughput: A Simple Model and its Empirical Validation", SIGCOMM 1998, included in the source archive. No original handout or trace files are redistributed here.

## Verified results

The full example runner, all five fitting modes, curve generation, and 8 unit-test methods were executed successfully with Python. Representative checks include:

- M/M/1 response 7.5 seconds at λ=0.2/s and mean service 3 seconds.
- Open two-node MVA response 27.5 seconds.
- Hyperexponential mixture mean 20, variance 4200, CV approximately 3.24037.
- Assignment 5 rainfall expectation 6.6667 and probability 0.864665.
- Date difference 51 days in a non-leap year and 52 in 2024.

All example data that is generated locally is identified as illustrative or synthetic in the relevant code and documentation.

## Beamer lecture notes

Ten lecture decks totaling 256 slides, based on the course handouts, are in [lectures/](lectures/README.md). Run `make -C lectures` to compile them, or open the included PDFs in `lectures/pdf/`. All ten decks include expanded worked solutions with corresponding runnable Python examples. The lecture README maps the calculations to their Python modules.

## Homework assignments

The [homework directory](homework/README.md) has two extensive 100-point assignments with separate student handouts and instructor solutions. Run the numerical solution scripts from the repo root using `python3 -m solutions.homework01` and `python3 -m solutions.homework02`. Compile the PDFs with `make -C homework`.
