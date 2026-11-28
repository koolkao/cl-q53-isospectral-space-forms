# Necessary condition for Type I isospectrality (irreducible, t=1): lens spaces L(m; H1), L(m; H2) isospectral,
# H_i = <r_i> of order d, gcd(r_i-1,m)=1, H1 != H2. Hash: Ikeda lens function at 2 random z mod prime P = 1 mod m.
import sys, random, numpy as np
from math import gcd
def isprime(x):
    if x<2: return False
    i=2
    while i*i<=x:
        if x%i==0: return False
        i+=1
    return True
def fac(n):
    f=set();i=2
    while i*i<=n:
        while n%i==0: f.add(i); n//=i
        i+=1
    if n>1: f.add(n)
    return f
def subgroups(m,d):
    Hs=set()
    for r in range(2,m):
        if gcd(r,m)==1 and gcd(r-1,m)==1 and pow(r,d,m)==1 and all(pow(r,c,m)!=1 for c in range(1,d) if d%c==0):
            Hs.add(tuple(sorted(pow(r,u,m) for u in range(d))))
    return Hs
def lenshash(m,H,P,W,zs):
    a=np.arange(m,dtype=object)
    out=[]
    for z in zs:
        tot=0
        for aa in range(m):
            den=1
            for s in H:
                e=aa*s%m; den=den*(1-W[e]*z)%P*(1-W[(-e)%m]*z)%P
            tot=(tot+pow(den,P-2,P))%P
        out.append(tot)
    return tuple(out)
if __name__!="__main__": pass
else:
  d=int(sys.argv[1]); lo,hi=int(sys.argv[2]),int(sys.argv[3])
  for m in range(lo,hi+1,2):
      if gcd(m,d)!=1: continue
      Hs=subgroups(m,d)
      if len(Hs)<2: continue
      P=next(P for P in range(m*10**7+1,10**14,m) if isprime(P))
      fs=fac(P-1); g=next(g for g in range(2,P) if all(pow(g,(P-1)//f,P)!=1 for f in fs))
      w=pow(g,(P-1)//m,P); W=[pow(w,i,P) for i in range(m)]; zs=[]
      while len(zs)<2:
          z0=random.randrange(2,P-1)
          if pow(z0,m,P)!=1: zs.append(z0)  # exclude poles (z^m = 1)
      seen={}
      def inv(H):
          r=next(x for x in H if all(pow(x,c,m)!=1 for c in range(1,d)))
          return tuple(gcd(pow(r,c,m)-1,m) for c in range(1,d+1) if d%c==0)
      for H in Hs: seen.setdefault((inv(H),)+lenshash(m,H,P,W,zs),[]).append(H)
      hits=[v for v in seen.values() if len(v)>1]
      if hits: print('HIT(same Thm1.7 invariants)',m,d,hits,flush=True)
  print('done',d,lo,hi,flush=True)
  