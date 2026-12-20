"""Lecture 13 and Padhye et al.: steady-state TCP Reno."""
from vernon.network import reno_rate, reno_full_rate, vegas_backlog, vegas_update
from math import sqrt


def run():
    # Hypothetical values for a reproducible sensitivity sweep.
    for p in (.001,.005,.01,.02,.05,.08):
        print("loss",p,"sending rate packets/s",reno_rate(p,.1,1,b=2,window=64), "full", reno_full_rate(p,.1,1,b=2,window=64))
    print("Original trace data absent; sweep is analytic, not original validation.")

    print("\nWorked calculations from expanded Lecture 13:")
    print("Window sending cap",64/.08,"payload Mbit/s",64/.08*1000*8/1e6)
    print("Congestion avoidance rounds from W=10 to 20 with b=2",2*(20-10))
    p=.01; rtt=.1; timeout=1; b=2
    congestion=rtt*sqrt(2*b*p/3)
    recovery=timeout*min(1,3*sqrt(3*b*p/8))*p*(1+32*p*p)
    print("Worked denominator terms",congestion,recovery,"B",1/(congestion+recovery))
    for rtt in (.04,.08,.16):
        print("RTT sensitivity",rtt,"window cap",64/rtt,"B",reno_rate(.01,rtt,.4,2,64))
    p=.01
    b=2
    w=(2+b)/(3*b)+sqrt(8*(1-p)/(3*b*p)+((2+b)/(3*b))**2)
    q=min(1,(1-(1-p)**3)*(1+(1-p)**3-(1-p)**w)/(1-(1-p)**w))
    factor=1+sum(2**(k-1)*p**k for k in range(1,7))
    rounds=b*w/2+1
    numerator=(1-p)/p+w+q/(1-p)
    denominator=.08*rounds+q*.4*factor/(1-p)
    print("Full model intermediates",w,q,factor,rounds,numerator,denominator,numerator/denominator)
    for p in (.001,.01,.05):
        approx=reno_rate(p,.08,.4,2,64)
        full=reno_full_rate(p,.08,.4,2,64)
        print("Homework parameters",p,approx,full,"relative difference",abs(approx-full)/full)
    print("Validation observed 9700 predicted",97.27*100,"relative error",abs(97.27*100-9700)/9700)
    print("Vegas backlog and next window",vegas_backlog(24,.06,.04),vegas_update(24,.06,.04,2,4))

if __name__ == "__main__": run()
