"""Lecture 8: PMFs, CDFs and expectations."""
from vernon.distributions import *
from math import log1p, sqrt
from bisect import bisect_right
from itertools import accumulate


def run():
    print("Uniform 5..14 PMF and mean:",uniform_pmf(8,5,14),(5+14)/2)
    print("Processor ID PMF:",uniform_pmf(16,1,256))
    print("Disk ID PMF:",uniform_pmf(2,1,8))
    print("Uniform(30,90) F(60):",uniform_cdf(60,30,90))
    print("Discrete uniform(20,29) F(24):",discrete_uniform_cdf(24,20,29))
    print("Exponential P(10<=X<=30):",exponential_cdf(30,.05)-exponential_cdf(10,.05))
    print("Finite Zipf(0) catalog:",zipf_pmf(20,0))
    print("Bernoulli busy indicator mean U=.75:",.75)

    print("\nWorked calculations from expanded Lecture 8:")
    values=[1,2,4,8]
    probabilities=[.2,.3,.4,.1]
    cumulative=list(accumulate(probabilities))
    print("Processor values, PMF, CDF",list(zip(values,probabilities,cumulative)))
    print("P(2<=X<=4)",sum(probabilities[1:3]),"conditional P(X=4|X>=4)",.4/.5)
    print("Conditional mean cores",4*.8+8*.2)
    m=sum(x*p for x,p in zip(values,probabilities))
    m2=sum(x*x*p for x,p in zip(values,probabilities))
    print("Moments",m,m2,"variance",m2-m*m,"CV",sqrt(m2-m*m)/m)
    print("Mean allocated cores",5*m*2)
    print("Uniform(30,90) interval 45..75",uniform_cdf(75,30,90)-uniform_cdf(45,30,90))
    print("Discrete uniform 22..24",discrete_uniform_cdf(24,20,29)-discrete_uniform_cdf(21,20,29))
    print("Top two Zipf (8 items)",sum(zipf_pmf(8,0)[:2]))
    print("Sampling for U=.73:",values[bisect_right(cumulative,.73)])
    for u in (.5,.9,.95):
        print("Exponential inverse CDF",u,-log1p(-u)/.05)

if __name__ == "__main__": run()
