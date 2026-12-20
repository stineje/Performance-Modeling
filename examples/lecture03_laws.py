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

if __name__ == "__main__": run()
