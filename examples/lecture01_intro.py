"""Lecture 1: examples of using performance models to guide design."""
from math import log
from vernon.network import vegas_rate
from vernon.queues import closed_mva


def run():
    # From pp = n*(hold+think)/(wait+hold+think), infer the cycle's useful time.
    n, wait, pp = 8, 104, 7.5
    useful = pp*wait/(n-pp)
    print("Semaphore: measured wait 177 us, model 104 us, effective processors", pp)
    print("Inferred hold+think (approx, us):", useful)
    print("Effective processors before correction:", n*useful/(177+useful))
    # Separate hold and think means are not supplied: sensitivity example.
    for population in (8,16):
        m = closed_mva(population,[100],think=useful-100)
        print("Illustrative hold=100 us:", population, "mean wait", m.response-100)
    for requests in (10,100,1000):
        print("Streaming normalized requests", requests, "unicast", requests,
              "logarithmic bound", round(1.63*log(requests/1.63),3))
    print("Illustrative Vegas rate (packets/s):", vegas_rate(.01,.05,.04,2,4,64))
    # No original IPC trace or validation graph data is supplied.
    print("Architecture example: see docs/SOURCE_MAP.md for missing benchmark inputs.")

if __name__ == "__main__": run()
