# General check: d odd prime, m=p*q (d | p-1, q-1), n=d*d (or given), H1=<(g,h)>, H2=<(g,h^c)>,
# rho_i = sum over coset reps of H_i in K=H1H2 of rho_{k,l}. Compare char polys under A1^aB1^b -> A2^aB2^b.
import numpy as np, sys
from math import gcd
from check17 import crt, rho, blk, group_check, charpoly_key
d,p,q,c,n,l=map(int,sys.argv[1:7]); m=p*q
def elt(pr,o):
    for x in range(2,pr):
        if pow(x,o,pr)==1 and x!=1: return x
g=elt(p,d); h=elt(q,d)
r1=crt(g,p,h,q); r2=crt(g,p,pow(h,c,q),q)
for r in (r1,r2): assert pow(r,d,m)==1 and gcd(r-1,m)==1 and pow(r,n,m)==1 and gcd(n,m)==1
H1=[pow(r1,u,m) for u in range(d)]; H2=[pow(r2,u,m) for u in range(d)]
assert set(H1)!=set(H2)
k=crt(1,p,h,q); ks1=[pow(k,j,m) for j in range(d)]
ks2=[pow(k,(2*j+1)%d,m)*7%m if gcd(7,m)==1 else 0 for j in range(d)]  # different reps on side 2: 7*k^(2j+1)
# side-2 reps must give same multiset: need K*7 = K? no -> use reps of H2 in K: k^(odd shuffle)
ks2=[pow(k,(2*j+1)%d,m) for j in range(d)]
M1=sorted(x*y%m for x in ks1 for y in H1); M2=sorted(x*y%m for x in ks2 for y in H2); assert M1==M2
reps=[]
for r,ks in ((r1,ks1),(r2,ks2)):
    parts=[rho(m,n,d,r,kk,l) for kk in ks]; A=blk([x[0] for x in parts]); B=blk([x[1] for x in parts])
    group_check(A,B,m,n,r)
    Ap=[np.eye(A.shape[0])]; 
    for a in range(1,m): Ap.append(Ap[-1]@A)
    Bp=[np.eye(A.shape[0])]
    for b in range(1,n): Bp.append(Bp[-1]@B)
    reps.append((Ap,Bp))
def ang(X):
    e=np.linalg.eigvals(X); return np.sort(np.mod(np.angle(e)/(2*np.pi),1.0))
def same(X,Y):
    x=ang(X); y=ang(Y); D=np.abs(x-y); D=np.minimum(D,1-D)
    if D.max()<1e-7: return True
    # wraparound near 0/1: compare as circular multisets
    x=np.sort(np.where(x>1-1e-7,x-1,x)); y=np.sort(np.where(y>1-1e-7,y-1,y)); return np.abs(x-y).max()<1e-7
bad=0
for a in range(m):
    for b in range(n):
        if not same(reps[0][0][a]@reps[0][1][b],reps[1][0][a]@reps[1][1][b]): bad+=1
print(f'd={d} m={m} n={n} r1={r1} r2={r2} dim={2*d*d-1}: mismatches {bad}/{m*n}')
