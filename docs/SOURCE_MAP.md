# Source inventory and coverage

The supplied archive contains several copies of the same lectures in handout formats. We used one readable copy of each topic. The code and explanations are original Python adaptations of Mary K. Vernon's CS 547, Computer System Modeling Fundamentals (UW–Madison), and the attached teaching materials. The source archive contains no explicit redistribution license for the lecture PDFs, so the repository includes the newly written examples and documentation with references to original filenames.

| Supplied material | Python recreation and worked topics |
|---|---|
| 0.formulas.pdf, formulas.mv.pdf | examples/formulas.py (Stirling, e limit, L'Hôpital example, Taylor/Maclaurin, geometric and arithmetic sums, binomial/Pascal identities) |
| 1.intro.6up.pdf | examples/lecture01_intro.py (semaphore effective processing power, sensitivity using MVA, streaming logarithmic bandwidth approximation, Vegas throughput, architecture and simulator-validation discussion below) |
| 2.measures.6up.pdf; 2.measures.6up-gs.pdf; 2.measures.4up-gs.pdf | examples/lecture02_measures.py, vernon/queues.py (measurements, demands, open/closed workloads, FCFS simulation) |
| 3.laws.6up-gs.pdf; 3.laws.4up-gs.pdf | examples/lecture03_laws.py (forced flow split, overload, media disk capacity and cache measurements, visits, Vegas) |
| 4.laws.6up.pdf; 4.laws.4up-gs.pdf | examples/lecture04_little.py (Little's law, utilization, file server, paging disk, CPU, student populations, class aggregation) |
| 6.mva.6up.pdf | examples/lecture06_mva.py (D/D/1, M/M/1, open routing, closed MVA, bounds) |
| 8.rvs.2up.pdf; 8.rvs.4up-gs.pdf | examples/lecture08_random_variables.py (discrete and continuous uniforms, exponential probabilities, Bernoulli, finite Zipf) |
| 9.RVmeasures.2up.pdf; 9.RVmeasures.4up-gs.pdf | examples/lecture09_measures.py (density, expectation, raw moments, Laplace transform, variance, memoryless property) |
| X.specialF.2up.pdf; X.specialF.4up-gs.pdf | examples/lecture10_special.py (exponential quantiles, Pareto moments, mass-weighted CDF, eTeach model curves, geometric PMF/PGF) |
| X2.workload.2up.pdf; X2.workload.4up-gs.pdf | examples/lecture12_workload.py (conditional expectation, exponential mixtures, illustrative correlated workload) |
| X3.tcp.2up.pdf; X3.tcp.4up-gs.pdf; Padhye.pdf | examples/lecture13_tcp.py, vernon/network.py (Reno approximation and full Eq. 31, bounded sending rate, Vegas) |
| cdffit.m; zsccdffit.m; zsv2ccdffit.m; lognormalfit.m; CDFfit.tutorial.txt | examples/fit_cdfs.py (each original script has a mode, fitting exponential, gamma, Weibull, lognormal and Pareto) |
| CS 547-1 Fall 2000: Assignment 5.pdf | solutions/assignment05.py, docs/SOLUTIONS.md (all five questions) |
| Dates.java; CS 547: jdb Tutorial.pdf; jdb - The Java Debugger.pdf | solutions/dates.py, docs/SOLUTIONS.md (Python dates and pdb exercise) |
| UW-Madison CS 547-1: Schedule of Topics.pdf | Lecture numbering retained. The schedule references additional lectures and assignments not included in the archive. |
| 547.content.txt; HowToAccessOffsite.txt; bc.tokenring.txt | Course motivation, administrative instructions, and a reading pointer to Berry and Chandy; no executable problem. |
| 8.rvs.2up.prn.txt | Empty file. |

## Inputs missing from the ZIP

- Lecture 1 architectural Erlebacher, LU and Water IPC data, memory request register counts, simulator validation and media caching traces. The figures give qualitative outcomes and approximate curves, without underlying simulator and trace data. The architectural explanation is that contention, remote accesses, cache miss frequency, and memory-level parallelism can depend on workload. Reconstructing the original IPC values requires those inputs.
- NCSA O2K job traces and scheduler data (lectures 2–4, 8–9, 12), BIBS and eTeach measured arrivals (10), P2P sessions and original TCP transfer traces (12–13 and Padhye). The supplied model parameters can be evaluated and their curves recreated. The original empirical curves, original validation-error statistics, and the original trace-based homework are unavailable.
- The source schedule mentions lectures 5, 7 and 11 and additional later topics. Their handouts and assignments were not supplied. The bounds helper follows the standard single-class bottleneck laws mentioned in the notes. The fitting code includes the gamma, Weibull and lognormal topics used by the supplied scripts.

## Implementation decisions

- The lecture 3 rounded media example uses 2,100 visits/disk and 175 requests/s. Python also shows the unrounded 2,109.375 and 175.78125.
- In the split-flow overload example, each server's completion rate is capacity-limited. Little's law with finite stationary residence time is used only in stable cases.
- Lecture 6's deterministic trace includes finite-window startup/drain effects. The theoretical steady-state values are R=3 seconds, U=Q=0.6. MVA assumes the product-form single-class FCFS/exponential or compatible service model, as appropriate.
- The infinite Zipf distribution requires exponent greater than one. To demonstrate the slides' alpha=0 graph with exponent one, use a finite 20-item catalog. This choice is illustrative.
- The slides' memoryless proof has swapped variables in its middle lines. Python checks survival for an extra duration t after an elapsed duration x. A discrete CDF interval includes its left endpoint via F(a−), whereas the continuous examples can use F(a).
- The exponential and lognormal fits use the same moments as the MATLAB scripts, but use the estimated log-space mu (not the raw sample mean) as the lognormal location. The CCDF uses P(X>x) and retains the final zero row for CSV. Its log is undefined; omit that row when plotting on log axes.
- Weibull uses the scale/shape form. The eTeach illustration uses scale 43.3 seconds and shape 0.816; lambda in the alternate exponent form is scale raised to −shape. The empirical trace is missing.
- The fitting modes use population or sample variance according to their source scripts. The 50 ms mode uses bin-end empirical CCDF, and the segmented mode builds 10/50/50 intervals across the original percentiles. This avoids zero-width steps with repeated samples.
- TCP throughput is packets per second sent, including losses, under the paper's long-lived Reno assumptions. The sweeps use illustrative RTT and RTO. The full model and its approximation are both supplied.
