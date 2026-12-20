"""Reference calculations for ECEN 4233 Homework 1."""
from math import isclose
from statistics import mean, stdev
from vernon.queues import (measure, visit_counts, open_network, open_mm1,
                           simulate_fcfs, closed_mva, bounds, synthetic_queue)


def mva_reference(population, demands, think):
    """Independent iteration of the student exercise."""
    queue = [0.0 for _ in demands]
    for n in range(1, population+1):
        residence = [d*(1+q) for d,q in zip(demands, queue)]
        response = sum(residence)
        throughput = n/(think+response)
        queue = [throughput*r for r in residence]
    utilization = [throughput*d for d in demands]
    return throughput, response, queue, utilization


def main():
    print("H1.1 counters")
    cpu = measure(2400, 7200, 288, 600)
    disk = measure(2400, 3600, 360, 600)
    for node in (cpu, disk):
        node["D"] = node["V"] * node["S"]
        print(node)
        assert isclose(node["X"] * node["D"], node["U"])
    print("capacity", 1 / max(cpu["D"], disk["D"]))

    print("\nH1.2 routing")
    visits = visit_counts([1, 0, 0], [[0, .5, .25], [1, 0, 0], [1, 0, 0]])
    service = [.04, .08, .12]
    demands = [v*s for v,s in zip(visits, service)]
    print("visits", visits, "demands", demands, "capacity", 1/max(demands))
    print(open_network(4, visits, service))
    assert visits == (4, 2, 1)

    print("\nH1.3 Little and interactive")
    q = 3*.4+2*1.2
    print("class populations", 3*.4, 2*1.2, "aggregate response", q/5)
    print("interactive response", 30/6-4, "queue", 6*(30/6-4))

    print("\nH1.4 FCFS trace")
    arrivals = [0, 1, 2, 7, 8, 12]
    services = [3, 2, 1, 2, 4, 1]
    previous = 0
    for i,(a,s) in enumerate(zip(arrivals,services),1):
        start=max(a,previous)
        departure=start+s
        print(i,a,s,start,departure,start-a,departure-a)
        previous=departure
    trace = simulate_fcfs(arrivals,services)
    print(trace)
    assert isclose(trace["Q"], trace["X"]*trace["R"])

    print("\nH1.5 M/M/1")
    for service_time in (.12,.09):
        print(service_time,open_mm1(6,service_time))
    print("service target", .3/(1+6*.3))

    print("\nH1.6 MVA")
    for n in (1,2,4,8,16,32):
        result = closed_mva(n,[.12,.15],.8)
        x,r,q,u=mva_reference(n,[.12,.15],.8)
        assert isclose(x,result.throughput) and isclose(r,result.response)
        assert all(isclose(a,b) for a,b in zip(q,result.queue))
        assert all(isclose(a,b) for a,b in zip(u,result.utilization))
        print(n, f"X={result.throughput:.6f}", f"R={result.response:.6f}",
              "Q", result.queue, "U", result.utilization, "bounds",bounds(n,[.12,.15],.8))
        assert isclose(sum(result.queue)+.8*result.throughput,n)

    print("\nH1.7 Simulation replications")
    for rho in (.5,.9):
        service_time=.1
        rate=rho/service_time
        theory=open_mm1(rate,service_time)
        for count in (1000,50000):
            responses=[]
            for seed in (4233,4234,4235,4236,4237):
                run=synthetic_queue(rate,service_time,count,seed)
                assert isclose(run["Q"],run["X"]*run["R"],rel_tol=1e-10)
                responses.append(run["R"])
            average=mean(responses)
            print(rho,count,"mean response",average,"spread",stdev(responses),
                  "relative error",abs(average-theory["R"])/theory["R"])
    print("\nH1.8 Upgrade decision")
    for label, d in (("baseline",[.12,.15]),("CPU",[.06,.15]),("disk",[.12,.075])):
        # Each demand represents a single visit in this design exercise.
        o=open_network(4,[1,1],d)
        c=closed_mva(16,d,.8)
        print(label,"open response",o["R"],"closed response",c.response,
              "closed throughput",c.throughput, "capacity",1/max(d))

if __name__ == "__main__":
    main()
