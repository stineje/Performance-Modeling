"""Generate CSV series for the analytical lecture plots."""
import csv
from pathlib import Path
from vernon.distributions import *
from vernon.network import reno_rate, reno_full_rate, vegas_rate
from vernon.queues import closed_mva, bounds


def write(path,columns,rows):
    with path.open("w",newline="") as f:
        out=csv.writer(f)
        out.writerow(columns)
        out.writerows(rows)


def main():
    root=Path("build/curves")
    root.mkdir(parents=True,exist_ok=True)
    write(root/"special.csv",("x","exp_cdf","pareto_cdf","exp_mass","pareto_mass"),
          ((x,exponential_cdf(x,.05),pareto_cdf(x,5,4/3),exponential_mass_cdf(x,.05),pareto_mass_cdf(x,5,4/3))
           for x in range(1,1001)))
    write(root/"eteach_models.csv",("seconds","exponential_ccdf","pareto_ccdf","weibull_ccdf"),
          ((x,1-exponential_cdf(x,.02),1-pareto_cdf(x,8.02,1.135),1-weibull_cdf(x,43.3,.816))
           for x in range(0,1201,5)))
    write(root/"hyperexponential.csv",("x","mixture_cdf","exponential_cdf"),
          ((x,hyperexponential_cdf(x,(.95,.05),(1/10,1/210)),exponential_cdf(x,1/20))
           for x in range(181)))
    write(root/"discrete.csv",("k","zipf","geometric","discrete_uniform"),
          ((k,z,geometric_pmf(k,.2),uniform_pmf(k,5,14)) for k,z in enumerate(zipf_pmf(20,0),1)))
    write(root/"uniform_exponential.csv",("x","uniform_cdf","uniform_pdf","discrete_uniform_cdf","exp_cdf","exp_pdf"),
          ((x,uniform_cdf(x,30,90),1/60 if 30<=x<=90 else 0,discrete_uniform_cdf(x,20,29),exponential_cdf(x,.05),exponential_pdf(x,.05)) for x in range(121)))
    write(root/"tcp_sensitivity.csv",("loss","reno","reno_full","vegas"),
          ((p,reno_rate(p,.1,1,window=64),reno_full_rate(p,.1,1,window=64),vegas_rate(p,.1,.08,2,4,64))
           for p in (i/1000 for i in range(1,81))))
    write(root/"mva_sensitivity.csv",("population","throughput","response","throughput_bound","response_bound"),
          ((n,r.throughput,r.response,*bounds(n,[3,4],10)) for n in range(1,65) for r in [closed_mva(n,[3,4],10)]))
    print("Wrote analytical series in",root)

if __name__=="__main__": main()
