"""CLI for the MATLAB fitting scripts and CDF tutorial."""
from argparse import ArgumentParser
from bisect import bisect_right
from csv import writer
from math import exp, log
from pathlib import Path
from statistics import mean
from vernon.fitting import (positive_samples, lognormal_fit, lognormal_ccdf,
                            fit_all, gamma_ccdf)


def read_numbers(path):
    return [float(token) for token in Path(path).read_text().split()]


def read_points(path):
    points = read_numbers(path)
    if len(points)%2: raise ValueError("Expected pairs of x and CCDF")
    return list(zip(points[::2],points[1::2]))


def grid(values, mode):
    ordered=sorted(values)
    if mode=="zsccdffit":
        # MATLAB histogram uses 50 ms-spaced centers. Include a final
        # bin so observations beyond the last midpoint are captured.
        size=max(1,int(max(ordered)//50)+1)
        return [50*i+25 for i in range(size)]
    if mode=="zsv2ccdffit":
        n=len(ordered)
        cut=[ordered[0],ordered[max(0,int(n*.5)-1)],ordered[max(0,int(n*.98)-1)],ordered[-1]]
        result=set(cut)
        for a,b,count in zip(cut,cut[1:],(10,50,50)):
            result.update(a+(b-a)*i/count for i in range(count+1))
        return sorted(result)
    return sorted(set(ordered))


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("samples",type=Path)
    parser.add_argument("--mode",choices=("cdffit","tutorial","zsccdffit","zsv2ccdffit","lognormalfit"),default="cdffit")
    parser.add_argument("--ccdf",type=Path,help="Optional two-column CCDF for Pareto regression")
    parser.add_argument("--output",type=Path,default=Path("build/ccdf.csv"))
    args=parser.parse_args()
    clip=.5 if args.mode in ("zsccdffit","zsv2ccdffit") else None
    values=positive_samples(read_numbers(args.samples),clip)
    ordered=sorted(values)
    sample_variance=args.mode in ("tutorial","zsccdffit","zsv2ccdffit")
    mu,sigma=lognormal_fit(values,sample_variance)
    rate=1/mean(values)
    full = None
    if args.mode in ("cdffit","tutorial"):
        full = fit_all(values,read_points(args.ccdf) if args.ccdf else None,sample_variance)
        print(full)
    else:
        print(dict(exponential_rate=rate,lognormal_mu=mu,lognormal_sigma=sigma))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open("w",newline="") as f:
        out=writer(f)
        columns = ["x","empirical_ccdf","exponential_ccdf","lognormal_ccdf"]
        if full: columns += ["gamma_ccdf","weibull_ccdf","pareto_ccdf"]
        if args.mode=="lognormalfit": columns.append("ln_lognormal_ccdf")
        out.writerow(columns)
        for x in grid(values,args.mode):
            threshold=x+25 if args.mode=="zsccdffit" else x
            empirical=(len(ordered)-bisect_right(ordered,threshold))/len(ordered)
            ln_ccdf=lognormal_ccdf(x,mu,sigma)
            result=[x,empirical,exp(-rate*x),ln_ccdf]
            if full:
                result += [gamma_ccdf(x,full["gamma_alpha"],full["gamma_beta"]),
                           exp(-(x/full["weibull_beta"])**full["weibull_alpha"]),
                           min(1,(full["pareto_k"]/x)**full["pareto_alpha"])]
            if args.mode=="lognormalfit": result.append(log(ln_ccdf) if ln_ccdf else "-inf")
            out.writerow(result)
    print("Wrote",args.output)

if __name__ == "__main__": main()
