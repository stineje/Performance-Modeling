"""Lecture 13 and Padhye et al.: steady-state TCP Reno."""
from vernon.network import reno_rate, reno_full_rate


def run():
    # Hypothetical values for a reproducible sensitivity sweep.
    for p in (.001,.005,.01,.02,.05,.08):
        print("loss",p,"sending rate packets/s",reno_rate(p,.1,1,b=2,window=64), "full", reno_full_rate(p,.1,1,b=2,window=64))
    print("Original trace data absent; sweep is analytic, not original validation.")

if __name__ == "__main__": run()
