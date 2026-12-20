"""Lecture 2: contention, open and closed workload models."""
from vernon.queues import measure, open_mm1, closed_mva, synthetic_queue


def run():
    print("CPU demand: 100 visits * 10 ms =", 100*.010, "s")
    # Invented aggregate counters demonstrate the formulas on slide 39.
    print("Synthetic counters:", measure(100,10000,100,200))
    for service in (3,1.5):
        print("Open, lambda=0.2/s", service, open_mm1(.2,service))
        print("Closed, 8 clients, Z=10 s", service, closed_mva(8,[service],10))
    print("Seeded open M/M/1 experiment:", synthetic_queue(.2,3,50000))
    print("Illustrative overload:", open_mm1(.5,3))

if __name__ == "__main__": run()
