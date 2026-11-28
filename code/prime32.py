# Level-q rigidity test: q prime = 1 mod 3, C = order-3 subgroup. R(k)=1/D(k)+1/D(k^-1), D(k)=prod_{h in ±C}(1-z^{k h-1}).
# Collisions between distinct classes [k] (mod ±C, inversion) => level-q lens coincidence.
import numpy as np, sys, mpmath as mp
def primes(lo,hi): return [p for p in range(lo,hi) if p>1 and all(p%i for i in range(2,int(p**.5)+1))]
for q in primes(7,int(sys.argv[1])):
    if q%3!=1: continue
    x=next(t for t in range(2,q) if pow(t,3,q)==1); C=[1,x,x*x%q]; G=np.array(sorted(set(C)|{q-c for c in C}))
    seen=set(); vals=[]
    for k in range(1,q):
        if k in seen: continue
        ki=pow(k,-1,q); cls={k*g%q for g in G}|{ki*g%q for g in G}; seen|=cls
        if k in set(G.tolist()): continue
        D=lambda kk: np.prod(1-np.exp(2j*np.pi*((kk*G-1)%q)/q))
        vals.append((1/D(k)+1/D(ki),k))
    vals.sort(key=lambda t:t[0].real)
    for i in range(len(vals)):
        for j in range(i+1,len(vals)):
            if vals[j][0].real-vals[i][0].real>1e-9*max(1,abs(vals[i][0])): break
            if abs(vals[i][0]-vals[j][0])<1e-10*max(1,abs(vals[i][0])): print('COLL',q,vals[i][1],vals[j][1],flush=True)
print('done',flush=True)
