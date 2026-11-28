# d=3,t=2 lens-level search, normalized: S = H ⊎ κH (κ mod ±H), compare across H1 != H2.
# Lens function invariant under S -> uS (u unit) and s -> -s, so compare canonical hashes.
import sys, random
from math import gcd
from lensd import isprime, fac
def run(m):
    U=[x for x in range(1,m) if gcd(x,m)==1]
    Hs={tuple(sorted(pow(r,u,m) for u in range(3))) for r in U if r!=1 and pow(r,3,m)==1 and gcd(r-1,m)==1}
    if len(Hs)<2: return None
    P=next(P for P in range(m*10**7+1,10**14,m) if isprime(P))
    fs=fac(P-1); g=next(g for g in range(2,P) if all(pow(g,(P-1)//f,P)!=1 for f in fs))
    w=pow(g,(P-1)//m,P); W=[pow(w,i,P) for i in range(m)]; zs=[]
    while len(zs)<2:
        z0=random.randrange(2,P-1)
        if pow(z0,m,P)!=1: zs.append(z0)  # exclude poles (z^m = 1)
    def F(S):
        out=[]
        for z in zs:
            tot=0
            for a in range(1,m):
                den=1
                for s in S:
                    e=a*s%m; den=den*(1-W[e]*z)%P*(1-W[m-e]*z)%P
                tot=(tot+pow(den,P-2,P))%P
            out.append(tot)
        return tuple(out)
    seen={}; hits=[]
    for H in Hs:
        reps=[];cov=set()
        for k in U:
            if k in cov: continue
            reps.append(k); cov|={k*h%m for h in H}|{(-k*h)%m for h in H}
        for kap in reps:
            S=list(H)+[kap*h%m for h in H]
            key=F(S)
            for (H2,k2) in seen.get(key,[]):
                if H2!=H: hits.append((H,kap,H2,k2))
            seen.setdefault(key,[]).append((H,kap))
    return hits
from lensd import subgroups
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for m in range(lo,hi+1,2):
    if m%3==0: continue
    h=run(m)
    if h: print('HIT',m,h[:4],flush=True)
print('done',lo,hi,flush=True)
