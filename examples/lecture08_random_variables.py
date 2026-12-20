"""Lecture 8: PMFs, CDFs and expectations."""
from vernon.distributions import *


def run():
    print("Uniform 5..14 PMF and mean:",uniform_pmf(8,5,14),(5+14)/2)
    print("Processor ID PMF:",uniform_pmf(16,1,256))
    print("Disk ID PMF:",uniform_pmf(2,1,8))
    print("Uniform(30,90) F(60):",uniform_cdf(60,30,90))
    print("Discrete uniform(20,29) F(24):",discrete_uniform_cdf(24,20,29))
    print("Exponential P(10<=X<=30):",exponential_cdf(30,.05)-exponential_cdf(10,.05))
    print("Finite Zipf(0) catalog:",zipf_pmf(20,0))
    print("Bernoulli busy indicator mean U=.75:",.75)

if __name__ == "__main__": run()
