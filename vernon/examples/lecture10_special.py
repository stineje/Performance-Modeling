"""Lecture 10: special distributions and size-weighted CDFs."""
from vernon.distributions import *
from pathlib import Path
from vernon.fitting import fit_all, lognormal_ccdf, gamma_ccdf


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

    print("\nWorked calculations from expanded Lecture 10:")
    for q in (.5,.99):
        print("Pareto(10,1.5) quantile",q,10/(1-q)**(1/1.5))
    for x in (20,100,1000):
        print("Pareto byte vs object tail",x,1-pareto_cdf(x,10,1.5),1-pareto_mass_cdf(x,10,1.5))
    print("Weibull scale 43.3 shape .816 rate coefficient",43.3**(-.816))
    print("CCDF from four observations",empirical_ccdf([2,4,4,10]))
    data=Path(__file__).resolve().parents[1]/"data"/"samples.txt"
    samples=[float(x) for x in data.read_text().split()]
    params=fit_all(samples,sample_variance=True)
    print("All-data tutorial fit",params)
    for x in (20,100):
        observed=sum(v>x for v in samples)/len(samples)
        exponential=1-exponential_cdf(x,params["exponential_rate"])
        lognormal=lognormal_ccdf(x,params["lognormal_mu"],params["lognormal_sigma"])
        gamma=gamma_ccdf(x,params["gamma_alpha"],params["gamma_beta"])
        weibull=1-weibull_cdf(x,params["weibull_beta"],params["weibull_alpha"])
        pareto=1-pareto_cdf(x,params["pareto_k"],params["pareto_alpha"])
        print("Tail at",x,"empirical, exp, lognormal, gamma, Weibull, Pareto",
              observed,exponential,lognormal,gamma,weibull,pareto)
    print("Geometric(.25) moments",geometric_moments(.25),"variance",28-16,
          "P(3)",geometric_pmf(3,.25),"PGF(.5)",geometric_pgf(.5,.25))

if __name__ == "__main__": run()
