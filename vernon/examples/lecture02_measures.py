"""Lecture 2: contention, open and closed workload models."""
from vernon.queues import measure, open_mm1, closed_mva, synthetic_queue, simulate_fcfs
from math import isclose


def run():
    print("CPU demand: 100 visits * 10 ms =", 100*.010, "s")
    # Invented aggregate counters demonstrate the formulas on slide 39.
    print("Synthetic counters:", measure(100,10000,100,200))
    for service in (3,1.5):
        print("Open, lambda=0.2/s", service, open_mm1(.2,service))
        print("Closed, 8 clients, Z=10 s", service, closed_mva(8,[service],10))
    print("Seeded open M/M/1 experiment:", synthetic_queue(.2,3,50000))
    print("Illustrative overload:", open_mm1(.5,3))

    print("\nWorked calculations from expanded Lecture 2:")
    print("Unit conversion: demand",20*.004,"node throughput",2*20,"utilization",2*20*.004)
    arrivals=[0,1,5]
    services=[2,2,1]
    departure=0
    print("Job arrival service start departure wait response")
    for i,(arrival,service) in enumerate(zip(arrivals,services),1):
        start=max(arrival,departure)
        departure=start+service
        print(i,arrival,service,start,departure,start-arrival,departure-arrival)
    trace=simulate_fcfs(arrivals,services)
    print("Drained trace:",trace,"queued excluding service",trace["Q"]-trace["U"])
    assert isclose(trace["Q"],trace["X"]*trace["R"])
    print("Incomplete job [-2,3] clipped to [0,10]:",min(3,10)-max(-2,0))
    # Illustrative link: rate and mean packet size, using SI units.
    rate, packet_bytes, link_bps = 500, 1000, 10e6
    service=packet_bytes*8/link_bps
    print("Internet link: service",service,"utilization",rate*service)
    print("If exponential packet service is assumed:",open_mm1(rate,service))
    print("Resource upgrade: open versus closed")
    for service in (3,1.5):
        world=open_mm1(.2,service)
        closed=closed_mva(8,[service],10)
        print(service,"open X,R,Q",world["X"],world["R"],world["Q"],
              "closed X,R,Q,U",closed.throughput,closed.response,closed.queue[0],closed.utilization[0])
        assert isclose(8,closed.throughput*(10+closed.response))
    print("Closed throughput improvement",closed_mva(8,[1.5],10).throughput/closed_mva(8,[3],10).throughput-1)
    print("Open response reduction",1-open_mm1(.2,1.5)["R"]/open_mm1(.2,3)["R"])
    print("Multiclass CPU: A demand",20/200,"B demand",35/50,
          "mean demand",(20+35)/(200+50),"utilization",(20+35)/100)
    print("Population conservation: arrivals 120 minus departures 100 =",120-100)

if __name__ == "__main__": run()
