# d=6 cross case at level e=pq: H1=<(x,y)>, H2=<(x,y^-1)>, x order 3 mod p, y order 6 mod q.
# Test whether F_ev := even part of 1_{S1}-1_{S2} (S_i = {g-1 unit mod pq : g in ±H_i, g != 1}) is of the form a(u)+b(v),
# i.e. orthogonal to all even characters nontrivial mod p and mod q. If NOT, (**) moduli differ => not isospectral.
import sys
from math import gcd
def primes(lo,hi):
    return [p for p in range(lo,hi) if all(p%i for i in range(2,int(p**.5)+1)) and p>1]
def el(p,o): return [x for x in range(2,p) if pow(x,o,p)==1 and all(pow(x,c,p)!=1 for c in range(1,o))]
def test(p,q,x,y):
    yi=pow(y,-1,q)
    def S(yy):
        out={}
        for j in range(6):
            for sg in (1,-1):
                u=(sg*pow(x,j,p)-1)%p; v=(sg*pow(yy,j,q)-1)%q
                if (sg,j)==(1,0): continue
                if u and v: out[(u,v)]=out.get((u,v),0)+1
        return out
    F={}
    for k,c in S(y).items(): F[k]=F.get(k,0)+c
    for k,c in S(yi).items(): F[k]=F.get(k,0)-c
    G={}
    for (u,v),c in F.items():
        G[(u,v)]=G.get((u,v),0)+c; G[(p-u,q-v)]=G.get((p-u,q-v),0)+c
    # double-centering: (I-P_p)(I-P_q)G == 0 ?
    rows={};cols={};tot=0
    for (u,v),c in G.items(): rows[u]=rows.get(u,0)+c; cols[v]=cols.get(v,0)+c; tot+=c
    P,Q=p-1,q-1
    pts=set(G)|{(u,v) for u in rows for v in cols}
    for u in range(1,p):
        for v in range(1,q):
            val=G.get((u,v),0)-rows.get(u,0)/Q-cols.get(v,0)/P+tot/(P*Q)
            if abs(val)>1e-9: return False   # not of form a+b  => distinguished
    return True
bad=[]
for p in primes(7,int(sys.argv[1])):
    if p%3!=1: continue
    for q in primes(7,int(sys.argv[2])):
        if q%6!=1 or q==p: continue
        for x in el(p,3):
            for y in el(q,6):
                if test(p,q,x,y): bad.append((p,q,x,y))
print('undistinguished at level pq:',bad[:20],len(bad))
