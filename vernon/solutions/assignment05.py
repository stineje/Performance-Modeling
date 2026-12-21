"""Worked Python solutions to the only assignment PDF supplied (Assignment 5)."""
from math import exp
from random import Random
from vernon.distributions import exponential_rng, sample_stats


def cdf(x):
    return 0.0 if x<0 else (x/3)**2 if x<=3 else 1.0


def run(rate=2.0):
    # Q1: independent repeatable experiments, population variance as requested.
    for n in (10,100000):
        rng=Random(547)
        print("Q1 n=",n,sample_stats([exponential_rng(rate,rng) for _ in range(n)]))
    print("Q1 theory:",dict(mean=1/rate,variance=1/rate**2,cv=1))
    print("Q2 valid CDF: starts at zero, monotonically increases to one, continuous")
    print("Q2 values:",[cdf(x) for x in (-1,0,1,2,3,4)])
    print("Q3a area = .5^2 =",.5**2,"invalid PDF")
    print("Q3b area = 1/4+1.5/2 =",1/4+1.5/2,"valid PDF")
    print("Q4 probability:",1-exp(-2))
    print("Q5 expected rainfall: 0.02 * 10^3 / 3 =",.02*10**3/3)

if __name__ == "__main__": run()
