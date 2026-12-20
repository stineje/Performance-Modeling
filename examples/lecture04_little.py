"""Lecture 4: further numerical operational-law solutions."""
from vernon.queues import measure, open_network, closed_mva


def run():
    print("Customers:",3*2.5)
    print("MS counts at 2 and 2.25 years:",65*2,65*2.25)
    print("Utilization:",.5*1.5)
    print("Service seconds:",.75/5,"utilization with 100 ms:",5*.1)
    x=64/(3+.2)
    print("File server requests/s:",x,"mean requests:",x*.2)
    print("Paging disk visits per transaction:",.8/.01/5)
    print("CPU throughput jobs/min:",.75/3*60)
    for ms_time in (1.75,2,2.25):
        phd=180-65*ms_time
        print("MS years assumed:",ms_time,"PhD count:",phd,"PhD years:",phd/10,
              "overall years:",180/75)
    print("At 13 min and 15 requests/min, maximum hit fraction:",8/(.5*13*15))

    print("\nWorked calculations from expanded Lecture 4:")
    counters=measure(15,120,45,60)
    print("CPU counters",counters,"demand",counters["V"]*counters["S"])
    print("Bottleneck capacity",1/max(.12,.15))
    print("Queue: Q=1.5, U=.6, X=.2; q,W,R",1.5-.6,(1.5-.6)/.2,1.5/.2)
    print("Interactive system: response",30/6-4,"thinking",6*4,"service population",6*(30/6-4))
    print("Response target X",32/(2+.5),"disk cap",1/.10)
    print("Node utilization from class demand",3*.08+2*.20,3*.10+2*.04,
          "CPU after B doubles",3*.08+4*.20)
    print("Weighted class response: population",4*.5+1*2,"response",(4*.5+1*2)/(4+1))
    print("Node residence: class Q",8*.03,5*.08,"aggregate R",(8*.03+5*.08)/13)
    for label,demands in (("baseline",[.12,.15]),("CPU",[.06,.15]),("disk",[.12,.075])):
        result=closed_mva(16,demands,.8)
        print(label,"capacity",1/max(demands),"open R",open_network(4,[1,1],demands)["R"],
              "closed X,R",result.throughput,result.response)

if __name__ == "__main__": run()
