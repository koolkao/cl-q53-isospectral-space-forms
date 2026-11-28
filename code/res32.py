# (3,2) reduced to m=pq: residue at zeta^{-1} (k=1, generic kappa not in ±H mod pq):
#   Res(H,kappa) = 1/(c(H) D(H,kappa)) + 1/(c(H) D(H,kappa^{-1})),
#   c(H)=prod_{g in ±H, g!=1}(1-z^{g-1}), D(H,k)=prod_{h in ±H}(1-z^{k h-1}), z=e^{2 pi i/pq}.
# Lens isospectrality at level pq <=> Res equal (Galois gives all k). Search collisions between H1=<(x,y)>, H2=<(x,y^2)>.
import numpy as np, sys
from math import gcd
def primes(lo,hi): return [p for p in range(lo,hi) if p>1 and all(p%i for i in range(2,int(p**.5)+1))]
def crt(a,p,b,q): return (a*q*pow(q,-1,p)+b*p*pow(p,-1,q))%(p*q)
def run(p,q,tol=1e-11):
    m=p*q; x=next(t for t in range(2,p) if pow(t,3,p)==1); y=next(t for t in range(2,q) if pow(t,3,q)==1)
    Hs=[[crt(pow(x,j,p),p,pow(yy,j,q),q) for j in range(3)] for yy in (y,y*y%q)]
    U=np.array([u for u in range(1,m) if gcd(u,m)==1])
    out=[]
    for H in Hs:
        G=np.array(sorted({h for h in H}|{(-h)%m for h in H}))
        c=np.prod([1-np.exp(2j*np.pi*((g-1)%m)/m) for g in G if g!=1])
        # kappa classes mod ±H and inversion is irrelevant (Res symmetric in kappa<->kappa^{-1})
        seen=set(); vals=[]
        for k in U:
            k=int(k)
            if k in seen: continue
            cls={k*g%m for g in G}; ki=pow(k,-1,m); cls|={ki*g%m for g in G}; seen|=cls
            if k in set(G.tolist()): continue
            def D(kk): return np.prod(1-np.exp(2j*np.pi*((kk*G-1)%m)/m))
            vals.append((1/(c*D(k))+1/(c*D(ki)),k))
        out.append(vals)
    hits=[]
    allv=[(v.real,v.imag,0,k) for v,k in out[0]]+[(v.real,v.imag,1,k) for v,k in out[1]]
    allv.sort()
    for a in range(len(allv)):
        for b in range(a+1,len(allv)):
            if allv[b][0]-allv[a][0]>tol*max(1,abs(allv[a][0])): break
            if allv[a][2]!=allv[b][2] and abs(complex(allv[a][0],allv[a][1])-complex(allv[b][0],allv[b][1]))<tol*max(1,abs(complex(allv[a][0],allv[a][1]))):
                hits.append((allv[a],allv[b]))
    return hits
lo,hi=int(sys.argv[1]),int(sys.argv[2])
ps=[p for p in primes(7,hi//7+1) if p%3==1]
cnt=0
for i,p in enumerate(ps):
    for q in ps[i+1:]:
        if p*q<lo or p*q>hi: continue
        h=run(p,q); cnt+=1
        if h:
            import subprocess
            for A,B in h[:5]:
                o=subprocess.run(['python3','verify32.py',str(p),str(q),str(A[2]),str(A[3]),str(B[2]),str(B[3])],capture_output=True,text=True).stdout.split()[-1]
                print('HIT',p,q,A[2],A[3],B[2],B[3],'mp reldiff',o,flush=True)
print('done pairs',cnt,flush=True)
