# Search: d=3, t=2 (dim 11). Necessary condition: lens parts L(m; k1H1+k2H1) ~ L(m; k1'H2+k2'H2) isospectral, H1 != H2.
import sys, random
from math import gcd
from itertools import combinations_with_replacement as cwr
def isprime(x):
    if x<2: return False
    i=2
    while i*i<=x:
        if x%i==0: return False
        i+=1
    return True
def run(m,d=3,t=2):
    U=[x for x in range(1,m) if gcd(x,m)==1]
    Hs=set()
    for r in U:
        if pow(r,d,m)==1 and r!=1 and gcd(r-1,m)==1 and all(pow(r,c,m)!=1 for c in range(1,d)):
            Hs.add(frozenset(pow(r,u,m) for u in range(d)))
    if len(Hs)<2: return None
    P=next(P for P in range(m*10**6+1,10**12,m) if isprime(P))
    g=next(g for g in range(2,P) if all(pow(g,(P-1)//f,P)!=1 for f in set(fac(P-1))))
    w=pow(g,(P-1)//m,P); W=[pow(w,i,P) for i in range(m)]
    zs=[]
    while len(zs)<2:
        z0=random.randrange(2,P-1)
        if pow(z0,m,P)!=1: zs.append(z0)  # exclude poles (z^m = 1)
    def F(S):
        out=[]
        for z in zs:
            tot=0
            for a in range(m):
                den=1
                for s in S:
                    e=a*s%m; den=den*(1-W[e]*z)%P*(1-W[(-e)%m]*z)%P
                tot=(tot+pow(den,P-2,P))%P
            out.append(tot)
        return tuple(out)
    seen={}
    hits=[]
    for H in Hs:
        cos=sorted({frozenset(k*h%m for h in H) for k in U},key=min)
        # normalize: first coset may be taken to contain 1 after unit scaling? keep all for safety
        for combo in cwr(range(len(cos)),t):
            S=sorted(x for c in combo for x in cos[c])
            # canonical under +-: lens depends on multiset of {s,-s} pairs
            S=tuple(sorted(min(x,m-x) for x in S))
            key=F(S)
            for (H2,S2) in seen.get(key,[]):
                if H2!=H: hits.append((sorted(H),S,sorted(H2),S2))
            seen.setdefault(key,[]).append((H,S))
    return hits
def fac(n):
    f=[];i=2
    while i*i<=n:
        while n%i==0: f.append(i); n//=i
        i+=1
    if n>1: f.append(n)
    return f
for m in map(int,sys.argv[1:]):
    h=run(m)
    if h is None: continue
    same=[x for x in h if sorted(x[1])==sorted(x[3])]
    print(m,'hits',len(h),'identical-multiset',len(same),'nontrivial',[x for x in h if sorted(x[1])!=sorted(x[3])][:3],flush=True)
