"""Lecture 12: conditional expectations and hyperexponential workload."""
from vernon.distributions import hyperexponential, hyperexponential_cdf, exponential_cdf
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

if __name__ == "__main__": run()
