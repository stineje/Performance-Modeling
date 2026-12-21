"""Numerical checks of the two copies of the mathematical formula handout."""
from math import comb, e, factorial, exp, sqrt, pi, sin


def run():
    n=20
    print("Stirling relative error:",sqrt(2*pi*n)*(n/e)**n/factorial(n)-1)
    print("Definition of e:",(1+1/100000)**100000)
    print("L'Hopital example sin(x)/x at x=.00001:",sin(.00001)/.00001)
    print("Exponential Maclaurin at x=1:",sum(1/factorial(i) for i in range(21)),exp(1))
    p=.5
    print("Finite geometric sum:",sum(p**i for i in range(11)),(1-p**11)/(1-p))
    print("Infinite geometric partial sum:",sum(p**i for i in range(100)),1/(1-p))
    print("Arithmetic sum:",sum(range(1,n+1)),n*(n+1)//2)
    print("Binomial theorem:",sum(comb(5,k)*2**k*3**(5-k) for k in range(6)),5**5)
    print("Pascal identity:",comb(6,3),comb(5,3)+comb(5,2))

if __name__ == "__main__": run()
