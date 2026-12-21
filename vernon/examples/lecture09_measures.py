"""Lecture 9: densities, moments, transforms and variance."""
from math import exp, sqrt
from random import Random
from vernon.distributions import *


def run():
    print("Uniform(30,90) density:",1/60,"probability 30..60:",.5)
    rate=.05
    print("Exponential density at 10:",exponential_pdf(10,rate))
    print("Mean:",1/rate,"second moment:",2/rate**2,"variance:",1/rate**2,"CV:",1)
    print("Laplace transform s=.1:",exponential_laplace(.1,rate))
    # Correct the swapped variable in the slide's intermediate CDF expression.
    age, extra = 10,20
    print("Memorylessness:",(exp(-rate*age)-exp(-rate*(age+extra)))/exp(-rate*age),
          exponential_cdf(extra,rate))
    print("Example measured moments (synthetic processor counts):",sample_stats([1,2,4,8,16]))

    print("\nWorked calculations from expanded Lecture 9:")
    print("PDF normalization checks",.5**2,1/4+1.5/2)
    normalizer=1/8
    m=normalizer*4**3/3
    m2=normalizer*4**4/4
    print("Triangular PDF",normalizer,"P(1..3)",(9-1)/16,
          "mean",m,"variance",m2-m*m,"CV",sqrt(m2-m*m)/m)
    print("Conditional exponential survival exp(-.6)",exp(-.2*3))
    print("Exponential Laplace at s=.3",exponential_laplace(.3,.2))
    print("Independent exponential sum rate .2: mean",2/.2,"variance",2/.2**2)
    print("Sample [1,2,4,5]",sample_stats([1,2,4,5]),"n-1 variance",10/3)
    for count in (10,1000,100000):
        rng=Random(4233)
        stats=sample_stats([exponential_rng(.2,rng) for _ in range(count)])
        print("Inverse transform",count,stats,"mean standard error",5/sqrt(count))
    # M/G/1 mean-wait expression shown as an optional model contrast.
    for cv in (0,1,2):
        mean_service=.1
        rate=5
        m2=mean_service**2*(1+cv**2)
        waiting=rate*m2/(2*(1-rate*mean_service))
        print("Variability example",cv,"W",waiting,"R",waiting+mean_service)

if __name__ == "__main__": run()
