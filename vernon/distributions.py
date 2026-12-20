"""Probability distributions and transforms used in the lectures."""
from math import exp, expm1, floor, inf, log, log1p, sqrt
from statistics import mean, pvariance


def exponential_cdf(x, rate):
    if rate <= 0: raise ValueError("rate must be positive")
    return -expm1(-rate*x) if x >= 0 else 0.0


def exponential_pdf(x, rate):
    if rate <= 0: raise ValueError("rate must be positive")
    return rate*exp(-rate*x) if x >= 0 else 0.0


def exponential_rng(rate, rng):
    if rate <= 0: raise ValueError("rate must be positive")
    return -log1p(-rng.random())/rate


def exponential_laplace(s, rate):
    return rate/(rate+s)


def uniform_cdf(x, a, b):
    if b <= a: raise ValueError("Require b > a")
    return min(1.0, max(0.0, (x-a)/(b-a)))


def discrete_uniform_cdf(x, a, b):
    if b < a: raise ValueError("Require b >= a")
    return min(1.0, max(0.0, (floor(x)-a+1)/(b-a+1)))


def uniform_pmf(k, a, b):
    return 1/(b-a+1) if a <= k <= b and int(k)==k else 0.0


def zipf_pmf(n, alpha):
    """Finite catalog, with exponent 1+alpha, including alpha=0."""
    if n < 1 or alpha < 0: raise ValueError("Invalid catalog")
    values = [k**(-1-alpha) for k in range(1,n+1)]
    total = sum(values)
    return [x/total for x in values]


def pareto_cdf(x, minimum, alpha):
    if minimum <= 0 or alpha <= 0: raise ValueError("Invalid Pareto parameters")
    return 1-(minimum/x)**alpha if x >= minimum else 0.0


def pareto_moment(order, minimum, alpha):
    return alpha*minimum**order/(alpha-order) if alpha > order else inf


def exponential_mass_cdf(x, rate):
    return 1-exp(-rate*x)*(1+rate*x) if x >= 0 else 0.0


def pareto_mass_cdf(x, minimum, alpha):
    if alpha <= 1: raise ValueError("Size bias requires finite mean")
    return pareto_cdf(x, minimum, alpha-1)


def weibull_cdf(x, scale, shape):
    if scale <= 0 or shape <= 0: raise ValueError("Invalid Weibull parameters")
    return -expm1(-(x/scale)**shape) if x >= 0 else 0.0


def geometric_pmf(k, p):
    if not 0 < p <= 1: raise ValueError("Invalid probability")
    return p*(1-p)**(k-1) if k >= 1 and int(k)==k else 0.0


def geometric_pgf(z, p):
    if not 0 < p <= 1 or abs((1-p)*z)>=1: raise ValueError("Outside convergence region")
    return p*z/(1-(1-p)*z)


def geometric_moments(p):
    return 1/p, (2-p)/p**2


def hyperexponential(weights, rates):
    if len(weights)!=len(rates) or not weights or min(weights)<0 or min(rates)<=0 or abs(sum(weights)-1)>1e-10:
        raise ValueError("Invalid mixture")
    first = sum(w/r for w,r in zip(weights,rates))
    second = sum(2*w/r**2 for w,r in zip(weights,rates))
    return first, second, sqrt(second-first**2)/first


def hyperexponential_cdf(x, weights, rates):
    hyperexponential(weights, rates)
    return sum(w*exponential_cdf(x,r) for w,r in zip(weights,rates))


def sample_stats(values):
    m = mean(values)
    variance = pvariance(values)
    return dict(mean=m, variance=variance, cv=sqrt(variance)/m if m else inf)


def empirical_ccdf(values):
    ordered = sorted(values)
    result = []
    for i, x in enumerate(ordered, 1):
        if i == len(ordered) or x != ordered[i]:
            result.append((x, (len(ordered)-i)/len(ordered)))
    return result
