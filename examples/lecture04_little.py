"""Lecture 4: further numerical operational-law solutions."""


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

if __name__ == "__main__": run()
