"""Reference calculations for ECEN 4233 Homework 2."""
from math import exp, sqrt, log1p
from pathlib import Path
import csv
from random import Random
from statistics import mean
from vernon.distributions import (exponential_cdf, exponential_laplace,
    sample_stats, pareto_cdf, pareto_mass_cdf, pareto_moment, geometric_pmf,
    geometric_moments, geometric_pgf, zipf_pmf, hyperexponential,
    hyperexponential_cdf)
from vernon.fitting import fit_all, lognormal_ccdf
from vernon.network import reno_rate, reno_full_rate, vegas_backlog, vegas_update


def exponential_rng(rate, rng):
    if rate <= 0:
        raise ValueError("rate must be positive")
    return -log1p(-rng.random())/rate


def ks_distance(values, cdf):
    """Supremum of absolute CDF difference, evaluating both sides of jumps."""
    ordered=sorted(values)
    n=len(ordered)
    return max(max(abs(cdf(x)-(i-1)/n),abs(cdf(x)-i/n))
               for i,x in enumerate(ordered,1))


def main():
    print("H2.1 PMF")
    values=[1,2,4,8]
    probs=[.2,.3,.4,.1]
    m=sum(x*p for x,p in zip(values,probs))
    m2=sum(x*x*p for x,p in zip(values,probs))
    print("CDF", [sum(probs[:i]) for i in range(1,5)],
          "mean",m,"second",m2,"variance",m2-m*m,"CV",sqrt(m2-m*m)/m)

    print("\nH2.2 PDF and exponential")
    print("PDF normalizer",1/8,"mean",8/3,"second",8,"variance",8-(8/3)**2)
    print("P(1<=X<=3)",(3**2-1**2)/16)
    print("exponential CDF at 10",exponential_cdf(10,.2),
          "memoryless extra 3",exp(-.2*3),"Laplace(.3)",exponential_laplace(.3,.2))

    print("\nH2.3 inverse transform")
    for count in (10,1000,100000):
        rng=Random(4233)
        samples=[exponential_rng(.2,rng) for _ in range(count)]
        print(count,sample_stats(samples))

    print("\nH2.4 Pareto")
    print("mean",pareto_moment(1,10,1.5),"second",pareto_moment(2,10,1.5))
    for x in (20,100,1000):
        print(x,"object tail",1-pareto_cdf(x,10,1.5),"mass tail",1-pareto_mass_cdf(x,10,1.5))

    print("\nH2.5 Geometric and Zipf")
    print("P(X=3)",geometric_pmf(3,.25),"tail",.75**4,
          "moments",geometric_moments(.25),"PGF(.5)",geometric_pgf(.5,.25))
    z=zipf_pmf(8,0)
    print("Zipf(0), N=8",z,"first two mass",sum(z[:2]))

    print("\nH2.6 Mixture")
    weights=(.8,.2); rates=(.5,1/12)
    print("mean, second, CV",hyperexponential(weights,rates))
    survival=1-hyperexponential_cdf(5,weights,rates)
    print("tail at 5",survival,"long-class posterior",.2*exp(-5/12)/survival,
          "matched exponential tail",exp(-5/4))
    rng=Random(4233)
    samples=[]
    for _ in range(100000):
        rate=.5 if rng.random()<.8 else 1/12
        samples.append(exponential_rng(rate,rng))
    print("mixture simulation",sample_stats(samples))

    print("\nH2.7 Fit and validation")
    path=Path(__file__).resolve().parents[1]/"data"/"samples.txt"
    observations=[float(x) for x in path.read_text().split()]
    train,test=observations[::2],observations[1::2]
    fits=fit_all(train)
    print(fits)
    exp_cdf=lambda x: exponential_cdf(x,fits["exponential_rate"])
    logn_cdf=lambda x: 1-lognormal_ccdf(x,fits["lognormal_mu"],fits["lognormal_sigma"])
    print("heldout KS exp",ks_distance(test,exp_cdf),"lognormal",ks_distance(test,logn_cdf))
    for x in (20,100):
        print(x,"empirical tail",mean(y>x for y in test),
              "exp tail",1-exp_cdf(x),"lognormal tail",1-logn_cdf(x))

    # Include the empirical step endpoints and model curves for plotting.
    destination=Path("build/homework02-validation.csv")
    destination.parent.mkdir(parents=True,exist_ok=True)
    with destination.open("w",newline="") as output:
        writer=csv.writer(output)
        writer.writerow(("x","empirical","exponential","lognormal"))
        ordered=sorted(test)
        for i,x in enumerate(ordered,1):
            if x == ordered[-1]:
                continue
            writer.writerow((x, (len(ordered)-i)/len(ordered),
                             1-exp_cdf(x),1-logn_cdf(x)))
    print("Plot data:",destination)

    print("\nH2.8 TCP")
    for p in (.001,.01,.05):
        approx=reno_rate(p,.08,.4,2,64)
        full=reno_full_rate(p,.08,.4,2,64)
        print(p,approx,full,"relative difference",abs(approx-full)/full)
    print("window cap at zero loss",reno_rate(0,.08,.4,2,64))
    print("Vegas backlog",vegas_backlog(24,.06,.04),"next window",vegas_update(24,.06,.04,2,4))

if __name__ == "__main__":
    main()
