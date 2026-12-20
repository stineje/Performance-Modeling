"""TCP Reno and Vegas analytic illustrations."""
from math import sqrt


def reno_rate(p, rtt, timeout, b=2, window=float("inf")):
    """Padhye-style simplified steady-state sending rate (packets/s).
    Include timeout term and advertised-window cap.
    """
    if not 0 <= p <= 1 or rtt <= 0 or timeout <= 0 or b <= 0 or window <= 0:
        raise ValueError("Invalid model parameters")
    if p == 0:
        return window/rtt
    denominator = rtt*sqrt(2*b*p/3) + timeout*min(1,3*sqrt(3*b*p/8))*p*(1+32*p*p)
    return min(window/rtt, 1/denominator)


def vegas_backlog(window, rtt, base_rtt):
    if window < 0 or not 0 < base_rtt <= rtt: raise ValueError("Invalid RTT/window")
    return window*(rtt-base_rtt)/rtt


def vegas_update(window, rtt, base_rtt, alpha, beta):
    backlog = vegas_backlog(window, rtt, base_rtt)
    if backlog < alpha: return window+1
    if backlog > beta: return max(1,window-1)
    return window


def vegas_rate(p, rtt, base_rtt, alpha, beta, window_max):
    """Lecture 1 bulk Vegas throughput model; slide 16."""
    if not 0 < p < 1 or not 0 < base_rtt <= rtt or window_max <= 0 or not 0 < alpha <= beta:
        raise ValueError("Invalid Vegas parameters")
    w = min((alpha+beta)/2*rtt/(rtt-base_rtt),window_max) if rtt>base_rtt else window_max
    return ((1-p)/p+w)/(((1-p)/(p*w)+w/32+9/8)*rtt)


def reno_full_rate(p, rtt, timeout, b=2, window=float("inf")):
    """Padhye et al. equation (31), with equations (23), (28), and (30)."""
    if not 0 < p < 1 or rtt <= 0 or timeout <= 0 or b <= 0 or window <= 0:
        raise ValueError("Require 0 < p < 1 and positive model parameters")
    from math import expm1, log1p
    qlog = log1p(-p)
    uncapped = (2+b)/(3*b)+sqrt(8*(1-p)/(3*b*p)+((2+b)/(3*b))**2)
    w = min(uncapped,window)
    # Algebraically equivalent to the published loss-timeout probability.
    q = min(1, (-expm1(3*qlog))*(1+(1-p)**3-(1-p)**w)/(-expm1(w*qlog)))
    factor = 1+sum(2**(k-1)*p**k for k in range(1,7))
    rounds = b*w/2+1 if uncapped < window else b*w/8+(1-p)/(p*w)+2
    return ((1-p)/p+w+q/(1-p))/(rtt*rounds+q*timeout*factor/(1-p))
