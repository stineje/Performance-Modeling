"""Lecture 3: forced flow, Little's law and capacity checks."""
from vernon.queues import visit_counts
from vernon.network import vegas_backlog, vegas_update


def run():
    for rate in (1,1.5):
        x1 = min(rate,1/.6)
        x2 = min(.5*x1,1/1.5)
        x3 = min(.5*x1,1/1)
        print("Split flow:",rate,x1,x2,x3,"system departures",x2+x3,
              "stable" if .5*rate*1.5<1 else "overload")
    visits = 1800*300/8/4/8
    print("Media visits per disk:", visits, "requests/s:",visits*5/60,
          "(slides round to 2100 and 175)")
    print("Visits with return probability .8:", visit_counts([1],[[.8]]))
    seconds = (50+4*500)/5/.5
    streams = 15/60*.33*seconds
    print("Media cache average stream seconds",seconds,"concurrent",streams,
          "bandwidth MB/s",streams*.5,"available 8")
    print("Vegas backlog and next window:",vegas_backlog(20,.06,.05),vegas_update(20,.06,.05,2,4))

    print("\nWorked calculations from expanded Lecture 3:")
    for routing, external in (([[0,.8],[1,0]],[1,0]),
                              ([[0,.5,.25],[1,0,0],[1,0,0]],[1,0,0])):
        print("Routing matrix",routing,"visits",visit_counts(external,routing))
    print("Branching CPU and disk: throughput",tuple(4*v for v in (4,2,1)),
          "utilization",tuple(4*d for d in (.16,.16,.12)),"capacity",1/.16)
    demands=(.6,.5*1.5,.5)
    print("Split demands",demands,"capacity",1/max(demands))
    print("Disk utilization balanced",175/250,"skewed",.3*(8*175)/250)
    print("Trace clipped occupancy and Little's law: area 6, T=6, Q",6/6)
    node_rate, response, service=400,.025,.002
    print("Storage Q,U,q,W",node_rate*response,node_rate*service,
          node_rate*(response-service),response-service)
    print("Job trace: waiting",30*2,"running",30*3,"system",30*(2+3))
    # Illustrative job's allocated processor count and runtime.
    cores=[4,8,16]; runtime=[2,1,3]; duration=10
    print("Core-time integration",sum(c*t for c,t in zip(cores,runtime)),
          "mean allocated cores",sum(c*t for c,t in zip(cores,runtime))/duration)
    print("Media hit fraction upper bound",8/(.25*820*.5))
    print("Bandwidth for a 10-percent cache hit rate",.10*.25*820*.5)
    print("Vegas at W=24:",vegas_backlog(24,.06,.04),vegas_update(24,.06,.04,2,4))

if __name__ == "__main__": run()
