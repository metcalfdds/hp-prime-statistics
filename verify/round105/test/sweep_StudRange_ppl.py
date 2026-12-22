"""sweep_StudRange_ppl.py -- round 105: how far the PPL engine's q crit is from the true one, in per cent (Gauss-Legendre integration here,
160 x 160 nodes; R's own double integration agrees, test_StudRange.py).  Rows: alpha, k; columns: df 3, 4, 5, 6, 8, 12, 30.
    python3 sweep_StudRange_ppl.py 0.001 0.005 0.01 0.02 0.05        (about a minute for each alpha)"""
import sys, math
from oldnew import *
import numpy as np
_e=np.frompyfunc(lambda v:0.5*math.erfc(-v/math.sqrt(2)),1,1)
class norm:
    pdf=staticmethod(lambda x:np.exp(-x*x/2)/math.sqrt(2*math.pi))
    cdf=staticmethod(lambda x:_e(x).astype(float))
gammaln=math.lgamma
def brentq(f,a,b,xtol=1e-9):
    fa=f(a); fb=f(b)
    for _ in range(200):
        c=(a*fb-b*fa)/(fb-fa); fc=f(c)
        if abs(b-a)<xtol or abs(fc)<1e-13: return c
        if fc*fb<0: a,fa=b,fb
        else: fa*=.5
        b,fb=c,fc
    return b
zg,zw=np.polynomial.legendre.leggauss(160); z=(zg*9); w=zw*9
ph=norm.pdf(z)*w; P0=norm.cdf(z)
def rng(x,k):
    x=np.asarray(x)[:,None]
    return k*((norm.cdf(z+x)-P0).clip(0,1)**(k-1)*ph).sum(1)
lg,lw=np.polynomial.legendre.leggauss(160)
def cdf(q,k,v):
    # s = chi/sqrt(v); integrate over t=log s
    a,b=-9,3.0
    t=(lg+1)/2*(b-a)+a; ww=lw*(b-a)/2; s=np.exp(t)
    ld=np.log(2)+v/2*np.log(v/2)-gammaln(v/2)+v*t-v*s*s/2
    return (np.exp(ld)*ww*rng(q*s,k)).sum()
def qc(a,k,v): return brentq(lambda q:cdf(q,k,v)-(1-a),1,400,xtol=1e-9)
if __name__ == '__main__':
    p = S('programs/StudRange_beta_ver02.txt', [P('Quit')]).go(); p.ends = 0
    for al in map(float, sys.argv[1:]):
        for k in (2, 5, 10, 20, 30, 40, 50, 60, 75, 87, 100):
            r = []
            for v in (3, 4, 5, 6, 8, 12, 30):
                p.ns['f_SR_BUILDZ'](48 if k > 5 else 32); r.append('%7.3f' % (100 * (p.ns['f_SR_SRCRIT'](al, k, v, 64) / qc(al, k, v) - 1)))
            print(al, k, *r, flush=True)
