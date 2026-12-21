import math
import unittest
from random import Random
from vernon.queues import bounds, closed_mva, measure, open_mm1, open_network, simulate_fcfs, visit_counts
from vernon.distributions import (exponential_cdf, exponential_rng, geometric_moments,
    geometric_pgf, hyperexponential, pareto_mass_cdf, pareto_moment, sample_stats,
    uniform_cdf, discrete_uniform_cdf, zipf_pmf)
from vernon.fitting import (empirical_ccdf, fit_all, gamma_ccdf, gamma_fit, lognormal_fit,
    pareto_regression, weibull_fit)
from vernon.network import reno_rate, reno_full_rate, vegas_backlog, vegas_rate
from solutions.assignment05 import cdf
from solutions.dates import days_between


class Models(unittest.TestCase):
    def test_queue_laws(self):
        self.assertAlmostEqual(visit_counts([1],[[.8]])[0],5)
        self.assertEqual(visit_counts([1,0,0],[[0,.5,.5],[0,0,0],[0,0,0]]),(1,.5,.5))
        self.assertEqual(measure(100,10000,100,200)["V"],100)
        self.assertAlmostEqual(open_mm1(.2,3)["R"],7.5)
        self.assertEqual(open_mm1(.5,3)["R"],math.inf)
        network=open_network(.2,[1,4],[3,1])
        self.assertAlmostEqual(network["R"],27.5)
        self.assertAlmostEqual(network["Q"],.2*network["R"])

    def test_mva(self):
        r=closed_mva(1,[3,4],think=10)
        self.assertAlmostEqual(r.throughput,1/17)
        self.assertEqual(r.response,7)
        r=closed_mva(32,[3,4],think=10)
        self.assertAlmostEqual(sum(r.queue)+10*r.throughput,32)
        upper,lower=bounds(32,[3,4],10)
        self.assertLessEqual(r.throughput,upper)
        self.assertGreaterEqual(r.response,lower)

    def test_trace(self):
        result=simulate_fcfs([0,1,5],[2,2,1])
        self.assertAlmostEqual(result["W"],1/3)
        self.assertAlmostEqual(result["Q"],result["X"]*result["R"])
        self.assertAlmostEqual(result["U"],5/6)

    def test_distributions(self):
        self.assertAlmostEqual(exponential_cdf(30,.05)-exponential_cdf(10,.05),.3834004995642)
        self.assertEqual(uniform_cdf(60,30,90),.5)
        self.assertEqual(discrete_uniform_cdf(24,20,29),.5)
        self.assertAlmostEqual(sum(zipf_pmf(20,0)),1)
        self.assertAlmostEqual(pareto_moment(1,5,4/3),20)
        self.assertEqual(pareto_moment(2,5,4/3),math.inf)
        self.assertEqual(pareto_mass_cdf(5,5,4/3),0)
        self.assertEqual(geometric_moments(.2)[0],5)
        self.assertAlmostEqual(geometric_pgf(1,.2),1)
        mean, second, cv=hyperexponential((.95,.05),(.1,1/210))
        self.assertAlmostEqual(mean,20)
        self.assertAlmostEqual(second,4600)
        self.assertAlmostEqual(cv,math.sqrt(4200)/20)

    def test_rng(self):
        rng=Random(547)
        results=sample_stats([exponential_rng(2,rng) for _ in range(100000)])
        self.assertAlmostEqual(results["mean"],.5,delta=.005)
        self.assertAlmostEqual(results["variance"],.25,delta=.01)

    def test_fits(self):
        self.assertEqual(empirical_ccdf([1,1,2]),[(1,1/3),(2,0)])
        alpha,k=pareto_regression([(2,1),(4,.25),(8,.0625),(10,0)])
        self.assertAlmostEqual(alpha,2)
        self.assertAlmostEqual(k,2)
        mu,sigma=lognormal_fit([1,2,3,4])
        self.assertAlmostEqual(math.exp(mu+sigma*sigma/2),2.5)
        rng=Random(547)
        sample=[rng.expovariate(.5) for _ in range(20000)]
        ga,gb=gamma_fit(sample)
        wa,wb=weibull_fit(sample)
        self.assertAlmostEqual(ga,1,delta=.04)
        self.assertAlmostEqual(gb,2,delta=.1)
        self.assertAlmostEqual(wa,1,delta=.04)
        self.assertAlmostEqual(wb,2,delta=.1)
        self.assertGreater(fit_all(sample[:500])["weibull_lambda"],0)
        for x in (.5,3,10):
            self.assertAlmostEqual(gamma_ccdf(x,1,2),math.exp(-x/2))
            self.assertAlmostEqual(gamma_ccdf(x,2,2),math.exp(-x/2)*(1+x/2))

    def test_tcp(self):
        self.assertEqual(reno_rate(0,.1,1,window=32),320)
        self.assertLess(reno_rate(.05,.1,1),reno_rate(.01,.1,1))
        self.assertGreater(reno_full_rate(.01,.1,1,window=64),0)
        self.assertAlmostEqual(vegas_backlog(20,.06,.05),10/3)
        expected=(99+15)/((99/15+15/32+9/8)*.1)
        self.assertAlmostEqual(vegas_rate(.01,.1,.08,2,4,64),expected)

    def test_assignment_dates(self):
        self.assertEqual([cdf(x) for x in (-1,0,3,4)],[0,0,1,1])
        self.assertEqual(days_between(1,12,3,4),51)
        self.assertEqual(days_between(1,12,3,4,2024),52)


if __name__=="__main__": unittest.main()
