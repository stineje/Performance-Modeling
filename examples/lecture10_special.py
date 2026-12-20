"""Lecture 10: special distributions and size-weighted CDFs."""
from vernon.distributions import *


def run():
    for r in (.5,1,2.3,3):
        print("Exponential fraction below",r,"means:",exponential_cdf(r,1))
    print("Pareto(5,4/3) moments:",pareto_moment(1,5,4/3),pareto_moment(2,5,4/3))
    for x in (10,20,100,1000):
        print("CDF and mass-weighted CDF",x,exponential_cdf(x,.05),
              exponential_mass_cdf(x,.05),pareto_cdf(x,5,4/3),pareto_mass_cdf(x,5,4/3))
    # eTeach slide parameters; Weibull 43.3 is scale in seconds.
    for x in (20,100,500,1000):
        print("eTeach model CCDF comparison",x,1-exponential_cdf(x,.020),
              1-pareto_cdf(x,8.02,1.135),1-weibull_cdf(x,43.3,.816))
    print("Geometric(.2) PMF:",[geometric_pmf(k,.2) for k in range(1,11)])
    print("Geometric moments and PGF at .5:",geometric_moments(.2),geometric_pgf(.5,.2))

if __name__ == "__main__": run()
