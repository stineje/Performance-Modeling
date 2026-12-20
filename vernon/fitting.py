"""Python counterparts to the four MATLAB helpers.
Gamma and Weibull maximum likelihood fits use scalar root finding.
"""
from math import exp, log, log1p, sqrt, erfc
from statistics import mean, pvariance, variance
from .distributions import empirical_ccdf


def positive_samples(values, replace_nonpositive=None):
    cleaned = [replace_nonpositive if x<=0 and replace_nonpositive is not None else x for x in values]
    if not cleaned or min(cleaned)<=0:
        raise ValueError("Expected positive observations")
    return cleaned


def lognormal_fit(values, sample_variance=False):
    m = mean(values)
    v = variance(values) if sample_variance else pvariance(values)
    sigma2 = log1p(v/m**2)
    return log(m)-sigma2/2, sqrt(sigma2)


def pareto_regression(points):
    pairs = [(log(x),log(y)) for x,y in points if x>0 and 0<y<=1]
    if len(pairs)<2: raise ValueError("Need two positive CCDF points")
    x,y = zip(*pairs)
    mx,my = mean(x),mean(y)
    denominator = sum((a-mx)**2 for a in x)
    if denominator == 0: raise ValueError("Need distinct x values")
    slope = sum((a-mx)*(b-my) for a,b in pairs)/denominator
    alpha = -slope
    if alpha <= 0: raise ValueError("CCDF slope must be negative")
    return alpha, exp((my-slope*mx)/alpha)


def fit_basic(values, points=None, sample_variance=False):
    values = positive_samples(values)
    mu,sigma = lognormal_fit(values,sample_variance)
    points = empirical_ccdf(values) if points is None else points
    alpha,k = pareto_regression(points)
    return dict(mean=mean(values), variance=variance(values) if sample_variance else pvariance(values),
                minimum=min(values), exponential_rate=1/mean(values),
                lognormal_mu=mu, lognormal_sigma=sigma, pareto_alpha=alpha, pareto_k=k)


def _digamma(x):
    # Recurrence to x >= 8, then asymptotic expansion.
    result = 0.0
    while x < 8:
        result -= 1/x
        x += 1
    inverse = 1/x
    square = inverse**2
    return result+log(x)-inverse/2-square*(1/12-square*(1/120-square*(1/252-square/240)))


def _positive_root(function):
    low, high = 1e-8, 1.0
    while function(high) > 0 and high < 1e8:
        high *= 2
    if function(low) < 0 or function(high) > 0:
        raise ValueError("Could not bracket finite shape parameter")
    for _ in range(100):
        middle = (low+high)/2
        if function(middle)>0:
            low = middle
        else:
            high = middle
    return (low+high)/2


def gamma_fit(values):
    values = positive_samples(values)
    if min(values)==max(values): raise ValueError("Constant data has no finite shape MLE")
    m = mean(values)
    target = log(m)-mean(map(log,values))
    shape = _positive_root(lambda a: log(a)-_digamma(a)-target)
    return shape, m/shape


def weibull_fit(values):
    values = positive_samples(values)
    if min(values)==max(values): raise ValueError("Constant data has no finite shape MLE")
    logs = [log(x) for x in values]
    largest = max(logs)
    average = mean(logs)

    def score(a):
        weights = [exp(a*(x-largest)) for x in logs]
        return 1/a+average-sum(x*w for x,w in zip(logs,weights))/sum(weights)

    shape = _positive_root(score)
    scale = exp(largest+log(mean([exp(shape*(x-largest)) for x in logs]))/shape)
    return shape, scale


def fit_all(values, points=None, sample_variance=False):
    values = positive_samples(values)
    result = fit_basic(values, points, sample_variance)
    ga, gb = gamma_fit(values)
    wa, wb = weibull_fit(values)
    result.update(gamma_alpha=ga, gamma_beta=gb, weibull_alpha=wa,
                  weibull_beta=wb, weibull_lambda=wb**(-wa))
    return result


def lognormal_ccdf(x, mu, sigma):
    if x<=0: return 1.0
    if sigma==0: return float(x<exp(mu))
    return erfc((log(x)-mu)/(sqrt(2)*sigma))/2


def curve(values, replace_nonpositive=None, sample_variance=True):
    values = positive_samples(values, replace_nonpositive)
    mu,sigma = lognormal_fit(values, sample_variance)
    rate = 1/mean(values)
    return [(x, ccdf, exp(-rate*x), lognormal_ccdf(x,mu,sigma))
            for x,ccdf in empirical_ccdf(values)]


def gamma_ccdf(x, shape, scale):
    """Regularized upper incomplete gamma via series or continued fraction."""
    from math import lgamma
    if shape<=0 or scale<=0: raise ValueError("Invalid gamma parameters")
    if x<=0: return 1.0
    z=x/scale
    prefactor=exp(shape*log(z)-z-lgamma(shape))
    if z < shape+1:
        term=total=1/shape
        for k in range(1,10000):
            term *= z/(shape+k)
            total += term
            if abs(term) <= abs(total)*1e-14:
                return min(1.0,max(0.0,1-prefactor*total))
    else:
        tiny=1e-300
        b=z+1-shape
        c=1/tiny
        d=1/b
        h=d
        for k in range(1,10000):
            a=-k*(k-shape)
            b += 2
            d=a*d+b
            if abs(d)<tiny: d=tiny
            c=b+a/c
            if abs(c)<tiny: c=tiny
            d=1/d
            delta=d*c
            h *= delta
            if abs(delta-1)<1e-14:
                return min(1.0,max(0.0,prefactor*h))
    raise ArithmeticError("Gamma survival calculation did not converge")
