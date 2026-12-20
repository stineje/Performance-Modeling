# Worked solutions and derivations

## Assignment 5

Source: CS 547-1 Fall 2000, Assignment 5, pages 1–2.

1. For uniform U in [0,1), return −ln(1−U)/λ. Since P(−ln(1−U)/λ ≤ x)=1−exp(−λx) for x≥0, this is exponential. With rate 2, theory gives mean 0.5, variance 0.25, CV 1. The seeded experiments with 10 and 100,000 observations print their own estimates. The latter should generally be much closer to theory. The assignment does not prescribe a rate, so 2 is an explicit example.
2. The proposed piecewise CDF is valid. On [0,3] its derivative is 2x/9≥0, its endpoints join continuously to 0 and 1, and the limiting values are correct.
3. (a) Integral over [0,.5] is 0.25, so it is not normalized. (b) Integrals on [0,∞) are 1/4 and 1.5/2; total 1, with nonnegative density.
4. Mean is 1/λ. Substituting twice the mean into the CDF gives 1−exp(−2) ≈ 0.864665.
5. Integrate x·0.02x from 0 to 10. The result is 0.02·1000/3 = 6.6667 units of rainfall.

## Operational laws

For a measured system, X=C/T, V=C_node/C, S=B/C_node, U=B/T. Combining yields U=XVS=XD. A mean Q is X·R, with a consistent boundary and stable flow. For a saturated single server with S=3 seconds, throughput is limited to 1/3 per second. An arrival rate of 0.5 per second would leave a growing backlog; steady-state mean waiting is unbounded.

A 64-workstation system with Z=3 s and R=.2 s completes 64/(3+.2)=20 requests/s. The mean number of requests at the server is 20·.2=4.

For the paging example, U=.8 and S=.01 s imply 80 paging operations/s. Divide by system throughput 5/s to obtain 16 paging operations per transaction. For the CPU utilization example, .75/(3 s)=.25 jobs/s=15/min.

For 180 students, 65 MS degrees/year, and 10 PhD degrees/year, assuming two years for MS gives 130 MS and 50 PhD students, implying five years per PhD. Overall mean residence time =180/75=2.4 years. Changing assumed MS residence by Δ years changes inferred PhD population by −65Δ, so the exact count depends on the assumed MS residence time.

For 15 streams/minute with duration 13 minutes and throughput .5 MB/s per stream, supporting all streams requires 97.5 MB/s. With 8 MB/s of disk capacity, a simple upper bound on the hit fraction is 8/97.5≈8.2%, assuming each hit streams from disk. Use the stated 13.7 minutes for the alternate media-cache example.

## MVA

For the lecture's open single queue with λ=.2/s and S=3 s, U=.6, R=S/(1−U)=7.5 s and Q=1.5. The two queue example gives utilizations .6 and .8; per-visit responses 7.5 and 5 s. Multiply the second by V=4 to get 20 s/transaction; total 27.5 s.

For the closed case, begin with Q_k(0)=0. At each population n use R_k(n)=D_k[1+Q_k(n−1)], X(n)=n/[Z+sum R_k(n)+internal delay], and Q_k(n)=X(n)R_k(n). With additional delay centers, add their total demand to response but do not apply queueing at those centers.

## Random variables

The exponential interval probability at rate .05 is exp(−.5)−exp(−1.5)≈.3834005. The mean and variance are 20 and 400, with second moment 800 and CV=1. Uniform(30,90) has constant density 1/60 and interval probability P(30≤X≤60)=.5.

A Pareto distribution with k=5 and α=4/3 has mean 20 and infinite second moment. Its mass-weighted CDF has tail exponent α−1=1/3. The exponential with mean 20 has size-weighted CDF 1−exp(−x/20)(1+x/20), which approaches 1 much faster.

In a geometric distribution with success probability .2, the mean is 5 and the second raw moment is 45. Its probability-generating function is pz/[1−(1−p)z]. Its first derivative at 1 yields the mean, and the second derivative at 1 plus that mean yields the second moment.

For the hyperexponential mixture .95·Exp(mean=10) and .05·Exp(mean=210), the mean is 20, the second moment 4600, the variance 4200, and CV≈3.24037. Choose a class first, then draw a conditional exponential. This is a mixture of distributions, rather than an arithmetic sum of simultaneous observations.

## Debugging Dates

The supplied Java program contains syntax errors and an incorrect first month loop index. The Python adaptation uses the standard library calendar and validates dates. The default year is a non-leap year to preserve the exercise's assumption.

```sh
python -m solutions.dates 1 12 3 4
python -m pdb solutions/dates.py 1 12 3 4
```

Expected difference is 51 days. In pdb, enter `b days_between`, `c`, `args`, `n`, `p first`, `n`, `p later`, and `c`. Repeat with `--year 2024` to observe leap year handling (52 days).
