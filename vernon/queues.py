"""Operational laws and single-class queueing models. Use consistent time units."""
from dataclasses import dataclass
from math import inf
from random import Random


def visit_counts(external, routing):
    """Solve V = external + V P. Rows of P contain outbound probabilities."""
    n = len(external)
    if any(len(row) != n or min(row) < 0 or sum(row) > 1 + 1e-12 for row in routing) or len(routing) != n:
        raise ValueError("Expected a substochastic square routing matrix")
    a = [[float(i == j) - routing[j][i] for j in range(n)] + [float(external[i])]
         for i in range(n)]
    for i in range(n):
        pivot = max(range(i, n), key=lambda k: abs(a[k][i]))
        a[i], a[pivot] = a[pivot], a[i]
        if abs(a[i][i]) < 1e-12:
            raise ValueError("Routing has no unique finite visit counts")
        scale = a[i][i]
        a[i] = [v / scale for v in a[i]]
        for j in range(n):
            if j != i:
                factor = a[j][i]
                a[j] = [x - factor * y for x, y in zip(a[j], a[i])]
    return tuple(row[-1] for row in a)


def measure(completions, visits, busy, duration):
    """Operational estimates from one measurement interval."""
    return dict(X=completions / duration, V=visits / completions,
                S=busy / visits, X_node=visits / duration, U=busy / duration)


def open_mm1(rate, service):
    """M/M/1 with mean service time S and Poisson arrival rate."""
    if rate < 0 or service <= 0:
        raise ValueError("Require nonnegative arrival rate and positive service time")
    rho = rate * service
    if rho >= 1:
        return dict(X=min(rate, 1 / service), U=1.0, R=inf, Q=inf, W=inf)
    response = service / (1 - rho)
    return dict(X=rate, U=rho, R=response, Q=rate * response, W=response-service)


def open_network(rate, visits, service):
    """Open Jackson network at single-server queues with exponential service."""
    if len(visits) != len(service):
        raise ValueError("One visit count per service center required")
    nodes = [open_mm1(rate*v, s) for v, s in zip(visits, service)]
    return dict(nodes=nodes, R=sum(v*n["R"] for v, n in zip(visits, nodes) if v),
                Q=sum(n["Q"] for n in nodes))


@dataclass(frozen=True)
class MVAResult:
    population: int
    throughput: float
    response: float
    residence: tuple
    queue: tuple
    utilization: tuple


def closed_mva(population, demands, think=0, delay=0):
    """Exact single-class MVA for product-form FCFS exponential servers.
    demands[k] is total service per transaction. Think is external delay;
    delay is the sum of internal infinite-server demands.
    """
    if population < 1 or think < 0 or delay < 0 or not demands or min(demands) < 0 or sum(demands)+think+delay <= 0:
        raise ValueError("Invalid population or demands")
    q = [0.0]*len(demands)
    for n in range(1, population+1):
        r = [d*(1+old) for d, old in zip(demands, q)]
        response = sum(r)+delay
        x = n/(think+response)
        q = [x*t for t in r]
    return MVAResult(population, x, response, tuple(r), tuple(q), tuple(x*d for d in demands))


def bounds(population, demands, think=0):
    """Asymptotic bottleneck upper throughput and lower response bounds."""
    d = sum(demands)
    maximum = max(demands)
    x = min(1/maximum, population/(d+think))
    return x, max(d, population*maximum-think)


def simulate_fcfs(arrivals, services):
    """FCFS trace replay, empty initially, all jobs drained. Time from first arrival to last departure."""
    if len(arrivals) != len(services) or not arrivals:
        raise ValueError("Need paired arrivals and service durations")
    if any(b < a for a,b in zip(arrivals, arrivals[1:])) or min(services)<0:
        raise ValueError("Require ordered arrivals and nonnegative service")
    finish = arrivals[0]
    waits, residence = [], []
    for arrival, service in zip(arrivals, services):
        start = max(arrival, finish)
        finish = start+service
        waits.append(start-arrival)
        residence.append(finish-arrival)
    duration = finish-arrivals[0]
    if duration <= 0:
        raise ValueError("Zero observation duration")
    n = len(arrivals)
    return dict(X=n/duration, U=sum(services)/duration, W=sum(waits)/n,
                R=sum(residence)/n, Q=sum(residence)/duration)


def synthetic_queue(rate, service, count, seed=547):
    rng = Random(seed)
    arrivals, services = [], []
    time = 0.0
    for _ in range(count):
        time += rng.expovariate(rate)
        arrivals.append(time)
        services.append(rng.expovariate(1/service))
    return simulate_fcfs(arrivals, services)
