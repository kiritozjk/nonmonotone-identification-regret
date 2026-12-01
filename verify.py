"""Exact finite corroboration for nonmonotone identification regret."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import prod, factorial
from random import Random

rng=Random(20261202)

def cheb(n):
    a=[1]; b=[0,1]
    if n==0: return a
    for _ in range(1,n):
        c=[0]*(len(b)+1)
        for i,v in enumerate(b): c[i+1]+=2*v
        for i,v in enumerate(a): c[i]-=v
        a,b=b,c
    return b

def parity_law(lo,hi,counts,extra=None):
    A=[]; B=[]
    for i,(l,h) in enumerate(zip(lo,hi)):
        s,t=counts[2*i+1],counts[2*i]
        a=l**s*(1-l)**t; b=h**s*(1-h)**t
        if i==extra: a*=l; b*=h
        A.append((a+b)/2); B.append((a-b)/2)
    return prod(A)+prod(B),prod(A)-prod(B)

def check(n,weights,lo,hi,binary=False):
    r=n+1
    atoms=list(product((0,1),repeat=r)); moment=[F(0)]*(r+1)
    paths=[tuple(2*(hi[i] if b else lo[i])-1 for i,b in enumerate(bits)) for bits in atoms]
    signs=[(-1)**sum(bits) for bits in atoms]
    for i,g in enumerate(paths):
        for j,h in enumerate(paths):
            overlap=sum(w*a*b for w,a,b in zip(weights,g,h)); c=F(signs[i]*signs[j],2**(2*n))
            p=F(1)
            for k in range(r+1): moment[k]+=c*p; p*=overlap
    assert all(x==0 for x in moment[:r]); assert 0<=moment[r]<=F(4,2**n)
    tensor_sq=factorial(r)*prod(weights)*(F(2)*prod(h-l for l,h in zip(lo,hi)))**2
    assert tensor_sq==moment[r]
    regret=F(0); tv=F(0); mass=F(0); zero=0
    for seq in combinations_with_replacement(range(2*r),n):
        counts=[seq.count(j) for j in range(2*r)]
        mult=factorial(n)//prod(factorial(c) for c in counts)
        design=mult*prod(weights[i]**(counts[2*i]+counts[2*i+1]) for i in range(r))
        zg,zh=parity_law(lo,hi,counts); assert zg==zh
        mass+=design*zg
        if not zg: zero+=1; continue
        for i,w in enumerate(weights):
            ng,nh=parity_law(lo,hi,counts,extra=i)
            regret+=design*w*(ng-nh)**2/zg
            tv+=design*w*abs(ng-nh)
    assert mass==1; assert regret<=tv
    assert tv**2<=moment[r]/4
    if binary:
        assert regret==factorial(r)*prod(weights)
        assert tv==regret
    return zero

cases=zeros=0
for n in range(1,5):
    r=n+1
    for j in range(6):
        a=[rng.randrange(1,9) for _ in range(r)]; w=[F(x,sum(a)) for x in a]
        lo=[F(rng.randrange(0,5),8) for _ in range(r)]
        hi=[F(rng.randrange(4,9),8) for _ in range(r)]
        if j==0: lo=[F(0)]*r; hi=[F(1)]*r
        if j==1: w=[F(0)]+[F(1,r-1)]*(r-1)
        zeros+=check(n,w,lo,hi,j==0); cases+=1
print(f'Exact equivalent-prior / overlap / posterior checks: {cases}; zero-likelihood count patterns: {zeros}.')
for n in range(1,6):
    r=n+1; check(n,[F(1,r)]*r,[F(0)]*r,[F(1)]*r,True)
    d={0:F(1)}
    for _ in range(r):
        out={}
        for k,p in d.items():
            out[k]=out.get(k,F(0))+p*F(k,r)
            out[k+1]=out.get(k+1,F(0))+p*F(r-k,r)
        d=out
    assert d[r]==F(factorial(r),r**r)
print('Exact uniform-cell parity lower-bound checks: 5.')
for n in range(1,31):
    c=cheb(n+1); assert c[-1]==2**n
    for j in range(101):
        x=F(2*j-100,100); assert abs(sum(v*x**i for i,v in enumerate(c)))<=1
print('Chebyshev recurrence/grid checks: 3030; all checks passed.')
