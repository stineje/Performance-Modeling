"""Lecture 6: deterministic, open and closed MVA."""
from vernon.queues import open_mm1, open_network, closed_mva, bounds, simulate_fcfs, synthetic_queue
from math import isclose


def run():
    print("Deterministic 12/min, S=3 s, R=3 s, Q=U=.6:",
          simulate_fcfs([5*i for i in range(1000)],[3]*1000))
    print("Random single queue:",open_mm1(12/60,3))
    print("Two-node open network:",open_network(12/60,[1,4],[3,1]))
    for n in (1,2,4,8,16):
        result=closed_mva(n,[3,4],think=10)
        print("Illustrative closed network",result,"bounds:",bounds(n,[3,4],10))

    print("\nWorked calculations from expanded Lecture 6:")
    for rho in (.2,.5,.8,.9,.95):
        result=open_mm1(rho/.1,.1)
        print("rho",rho,"X",result["X"],"R",result["R"],"Q",result["Q"])
    print("Birth-death at rho=.6: p0,p1,p2",[(1-.6)*.6**n for n in range(3)])
    for n in (1,2):
        print("Repair model",n,closed_mva(n,[2],8))
    for n in (1,2,4,8,16,32):
        model=closed_mva(n,[3,4],10)
        x_hi,r_lo=bounds(n,[3,4],10)
        print("MVA table",n,"X",model.throughput,"X bound",x_hi,
              "R",model.response,"R lower",r_lo,"Q",model.queue,"U",model.utilization)
        assert isclose(model.throughput*10+sum(model.queue),n)
        assert model.throughput<=x_hi+1e-10 and model.response>=r_lo-1e-10
    for n in (1,2,4,8,16,32):
        result=closed_mva(n,[.12,.15],.8)
        print("HW1 bottleneck curve",n,result.throughput,result.response,bounds(n,[.12,.15],.8))
    for rho in (.5,.9):
        run=synthetic_queue(rho/.1,.1,50000,4233)
        theory=open_mm1(rho/.1,.1)
        print("Simulation rho",rho,"R",run["R"],"theory",theory["R"])
        assert isclose(run["Q"],run["X"]*run["R"])

if __name__ == "__main__": run()
