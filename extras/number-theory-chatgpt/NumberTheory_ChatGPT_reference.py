"""Independent reference checks for the Number Theory PPL prototypes.
These tests do not execute or compile PPL. Run with Python 3, scipy, numpy, mpmath.
"""
from math import gcd, isqrt, log, floor, exp, cos, sin, atan, pi
import csv
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.stats import burr12
from scipy.optimize import minimize_scalar
def sieve(n):
    flags=[False]+[True]*n;flags[1]=False
    for i in range(2,isqrt(n)+1):
        if flags[i]:
            flags[i*i:n+1:i]=[False]*(((n-i*i)//i)+1)
    return flags
f=sieve(50000)
def goldbach(n):
    return [(p,n-p) for p in range(2,n//2+1) if f[p] and f[n-p]]
assert goldbach(4)==[(2,2)]
assert goldbach(100)==[(3,97),(11,89),(17,83),(29,71),(41,59),(47,53)]
assert all(goldbach(n) for n in range(4,1001,2))
primes=[i for i in range(2,10001) if f[i]]
gaps=[b-a for a,b in zip(primes,primes[1:])]
twin=[(a,b) for a,b in zip(primes,primes[1:]) if b-a==2]
assert len(primes)==1229 and len(twin)==205 and max(gaps)==36
print("PrimeLab: pi(10000)=1229; x/ln(x) =",10000/log(10000))
print("GoldbachLab: six unordered partitions for 100",goldbach(100))
print("TwinPrimeLab: 205 pairs, maximum gap 36 after",primes[gaps.index(36)])
def sig(n):
    v=n;prod=1;p=2
    while p*p<=v:
        power=term=1
        while v%p==0:
            v//=p;power*=p;term+=power
        prod*=term;p=3 if p==2 else p+2
    if v>1:prod*=1+v
    return prod
assert [sig(n)-n for n in (1,6,12,28)]==[0,6,16,28]
assert not any(sig(n)==2*n for n in range(1,10000,2))
even=[2**(p-1)*(2**p-1) for p in range(2,20) if mp.isprime(2**p-1) if hasattr(mp,'isprime')] if hasattr(mp,'isprime') else [2**(p-1)*(2**p-1) for p in range(2,20) if all((2**p-1)%j for j in range(2,isqrt(2**p-1)+1))]
assert even==[6,28,496,8128,33550336,8589869056,137438691328]
print("PerfectLab:",even,"none odd through 9999")
def egcd(a,b):
    r0,r1=a,b;s0,s1=1,0;t0,t1=0,1
    while r1:
        q,r=divmod(r0,r1);r0,r1=r1,r;s0,s1=s1,s0-q*s1;t0,t1=t1,t0-q*t1
    return r0,s0,t0
v=egcd(240,46);assert v==(2,-9,47) and 240*v[1]+46*v[2]==v[0]
assert pow(7,560,561)==1
print("EuclidLab: gcd(240,46)=2; Bezout (-9,47); 7^560 mod 561=1")
points=[(x,y) for x in range(97) for y in range(97) if (y*y-x**3-2*x-3)%97==0]
assert len(points)+1==100
print("EllipticLab: y^2=x^3+2x+3 mod 97 gives #E=100 (99 affine + infinity)")
n=100;w=[0.0]*n;p=2.0**-n;w[-1]=p
for j in range(n-1,0,-1):
    p*= (j+1)/(n-j);w[j-1]=w[j]+p
logs=np.log(np.arange(1,n+1));w=np.array(w)*(-1.0)**np.arange(n)
def zeta(sigma,t):
    s=complex(sigma,t)
    return np.sum(w*np.exp(-s*logs))/(1-np.exp((1-s)*log(2)))
mp.mp.dps=30
err=max(abs(zeta(sigma,t)-complex(mp.zeta(complex(sigma,t)))) for sigma in (.1,.3,.5,.7,.9,2) for t in range(0,51,2))
assert err<1e-10
grid=np.linspace(0,50,251);magnitudes=[abs(zeta(.5,t)) for t in grid];hits=[]
for j in range(1,len(grid)-1):
    if magnitudes[j]<=magnitudes[j-1] and magnitudes[j]<=magnitudes[j+1]:
        lo,hi=grid[j-1],grid[j+1]
        for _ in range(40):
            m1=lo+(hi-lo)/3;m2=hi-(hi-lo)/3
            if abs(zeta(.5,m1))<abs(zeta(.5,m2)):hi=m2
            else:lo=m1
        t=(lo+hi)/2;mag=abs(zeta(.5,t))
        if mag<2e-5:hits.append((t,mag))
assert len(hits)==10
assert max(abs(t-float(mp.zetazero(j).imag)) for j,(t,mag) in enumerate(hits,1))<1e-6
print("RiemannLab: 100-term eta formula reference max error on sampled grid",err)
print("Ten critical-line near-zero candidates:",[round(t,6) for t,mag in hits])
def collatz(n):
    seed=n;steps=0;peak=n;pkstep=0
    while n>1:
        n=n//2 if n%2==0 else 3*n+1;steps+=1
        if n>peak:peak=n;pkstep=steps
    return seed,steps,peak,pkstep,n,1,peak/seed
rows=np.array([collatz(n) for n in range(1,5001)])
assert tuple(rows[26,:6])==(27,111,9232,77,1,1)
assert rows[:,1].max()==237 and rows[:,2].max()==8153620
for a,pars in [(rows[:,2],(1.3899904477546077,1.0748025542227266,9380.027614140949)),(rows[rows[:,6]>1,6]-1,(1.7407166130127958,.6137707463495063,2.2673590908004695))]:
    c,k,scale=pars;ll=burr12.logpdf(a,c,k,scale=scale).sum();print("CollatzLab Burr check",len(a),c,k,scale,ll)
print("Reference checks passed. PPL firmware compile and timings still outstanding.")
