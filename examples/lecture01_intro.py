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

    print("\nWorked calculations from expanded Lecture 1:")
    print("CPU execution time (s):", 100e6/(2*1e9))
    for population in (8,16):
        result=closed_mva(population,[100],think=1460)
        print("Semaphore",population,"wait (us)",result.response-100,
              "effective processors",result.throughput*1560)
    print("Semaphore bound (effective processors):",1560/100)
    for penalty in (50,20):
        cpi=.5+.02*penalty
        print("Memory miss penalty",penalty,"CPI",cpi,"IPC",1/cpi)
    print("Memory bandwidth (GB/s)",8*1e9*.02*64/1e9,
          "instruction capacity (GIPS)",8e9/(.02*64)/1e9)
    print("Little's law validation: predicted occupancy",10*.8,
          "observed",5,"relative discrepancy",abs(10*.8-5)/5)
    from vernon.network import reno_rate
    print("Validation RTT sensitivity",reno_rate(.01,.08,.4,2,64),reno_rate(.01,.04,.4,2,64))
    print("Response relative error",abs(.22-.20)/.20,
          "rate relative error",abs(180/10-200/10)/(200/10))

if __name__ == "__main__": run()
