"""Lecture 12: conditional expectations and hyperexponential workload."""
from vernon.distributions import hyperexponential, hyperexponential_cdf, exponential_cdf, exponential_rng, sample_stats
from math import exp
from random import Random
from statistics import mean


def run():
    weights=(.95,.05)
    rates=(1/10,1/210)
    print("Hyperexponential mean, second raw moment, CV:",hyperexponential(weights,rates))
    for x in (10,30,60,90,180):
        print(x,hyperexponential_cdf(x,weights,rates),exponential_cdf(x,1/20))
    # Illustrative conditional workload, not the original O2K trace.
    rng=Random(547)
    rows=[(rng.choice([4,16,64]),rng.random()) for _ in range(1000)]
    memory=[(n,n*(1+u)) for n,u in rows]
    for processors in (4,16,64):
        print("Synthetic mean memory given processors",processors,
              mean(m for n,m in memory if n==processors))
    print("Mixture mean service computed from job classes:",sum(w/r for w,r in zip(weights,rates)))

    print("\nWorked calculations from expanded Lecture 12:")
    print("Weighted memory mean",mean(m for _,m in memory))
    for processors in (4,16,64):
        group=[m for n,m in memory if n==processors]
        print("Memory class",processors,"count",len(group),"mean",mean(group))
    print("Bayes partition example P(E), P(B|E)",.7*.1+.3*.4,.3*.4/(.7*.1+.3*.4))
    print("Homework mixture moments",hyperexponential((.8,.2),(.5,1/12)))
    survival=.8*exp(-5/2)+.2*exp(-5/12)
    posterior=.2*exp(-5/12)/survival
    print("Tail at five",survival,"long posterior",posterior,
          "mean residual",2*(1-posterior)+12*posterior)
    rng=Random(4233)
    observations=[exponential_rng(.5 if rng.random()<.8 else 1/12,rng) for _ in range(100000)]
    print("Mixture simulation",sample_stats(observations))
    from vernon.queues import open_mm1
    print("Conditional queue response n=3, S=2",4*2,
          "Stationary response",open_mm1(.25,2)["R"])
    print("Core-time association",.75*4*10+.25*64*40,
          "independent approximation",(.75*4+.25*64)*(.75*10+.25*40))
    print("Peak/off-peak arrivals per hour",2*3600,10*3600,"overall rate",(2+10)/2)

if __name__ == "__main__": run()
