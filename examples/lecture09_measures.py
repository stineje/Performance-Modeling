"""Lecture 9: densities, moments, transforms and variance."""
from math import exp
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

if __name__ == "__main__": run()
