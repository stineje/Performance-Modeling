"""Lecture 6: deterministic, open and closed MVA."""
from vernon.queues import open_mm1, open_network, closed_mva, bounds, simulate_fcfs


def run():
    print("Deterministic 12/min, S=3 s, R=3 s, Q=U=.6:",
          simulate_fcfs([5*i for i in range(1000)],[3]*1000))
    print("Random single queue:",open_mm1(12/60,3))
    print("Two-node open network:",open_network(12/60,[1,4],[3,1]))
    for n in (1,2,4,8,16):
        result=closed_mva(n,[3,4],think=10)
        print("Illustrative closed network",result,"bounds:",bounds(n,[3,4],10))

if __name__ == "__main__": run()
