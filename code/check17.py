# Verify: Gamma_3(91,9,r1) and Gamma_3(91,9,r2), rho = rho_{1,l}+rho_{k,l}+rho_{k^2,l}, are almost conjugate
# (eigenvalue-preserving bijection A1^aB1^b -> A2^aB2^b) and have equal Ikeda generating functions.
import numpy as np, itertools, sys, cmath
from math import gcd
def crt(a,p,b,q):
    for x in range(p*q):
        if x%p==a%p and x%q==b%q: return x
def R(t):
    c,s=np.cos(2*np.pi*t),np.sin(2*np.pi*t); return np.array([[c,s],[-s,c]])
def rho(m,n,d,r,k,l):
    A=np.zeros((2*d,2*d)); B=np.zeros((2*d,2*d))
    for u in range(d): A[2*u:2*u+2,2*u:2*u+2]=R(k*pow(r,u,m)/m)
    for u in range(d-1): B[2*u:2*u+2,2*u+2:2*u+4]=np.eye(2)
    B[2*(d-1):,0:2]=R(l/(n//d))
    return A,B
def blk(ms):
    N=sum(M.shape[0] for M in ms); X=np.zeros((N,N)); i=0
    for M in ms: s=M.shape[0]; X[i:i+s,i:i+s]=M; i+=s
    return X
def group_check(A,B,m,n,r):
    I=np.eye(A.shape[0])
    assert np.allclose(np.linalg.matrix_power(A,m),I) and np.allclose(np.linalg.matrix_power(B,n),I)
    assert np.allclose(B@A@np.linalg.inv(B),np.linalg.matrix_power(A,r%m))
def elements(A,B,m,n):
    Ap=[np.linalg.matrix_power(A,a) for a in range(m)]; Bp=[np.linalg.matrix_power(B,b) for b in range(n)]
    return {(a,b):Ap[a]@Bp[b] for a in range(m) for b in range(n)}
def charpoly_key(M):
    c=np.poly(M); return tuple(np.round(c.real,6))
def main():
    m,n,d=91,9,3
    r1=crt(2,7,3,13); r2=crt(2,7,9,13); k=crt(1,7,3,13)
    print('r1,r2,k',r1,r2,k)
    for r in (r1,r2):
        assert pow(r,3,m)==1 and r%m!=1 and gcd(r-1,m)==1 and gcd(n,m)==1
    # non-isomorphic: <r1> != <r2>
    H1={pow(r1,c,m) for c in range(3)}; H2={pow(r2,c,m) for c in range(3)}
    print('H1',sorted(H1),'H2',sorted(H2),'distinct:',H1!=H2)
    K={x for x in range(m) if gcd(x,m)==1 and pow(x,3,m)==1}
    ks=[1,k,k*k%m]
    U1=sorted(x*h%m for x in ks for h in H1); U2=sorted(x*h%m for x in ks for h in H2)
    print('cosets cover K both sides:',U1==sorted(K)==U2)
    l=int(sys.argv[1]) if len(sys.argv)>1 else 1
    reps=[]
    for r in (r1,r2):
        parts=[rho(m,n,d,r,kk,l) for kk in ks]
        A=blk([p[0] for p in parts]); B=blk([p[1] for p in parts])
        group_check(A,B,m,n,r); reps.append(elements(A,B,m,n))
    # fixed point free: no eigenvalue 1 except identity
    for E in reps:
        for key,M in E.items():
            if key!=(0,0): assert np.min(np.abs(np.linalg.eigvals(M)-1))>1e-6
    print('fixed-point-free OK')
    bad=sum(1 for key in reps[0] if charpoly_key(reps[0][key])!=charpoly_key(reps[1][key]))
    print('elements with different char poly under bijection:',bad,'of',len(reps[0]))
    # Ikeda generating function at random points
    rng=np.random.default_rng(1)
    for z in rng.uniform(-0.9,0.9,4)+1j*rng.uniform(-0.3,0.3,4):
        F=[sum(1/np.linalg.det(np.eye(18)-z*M) for M in E.values())*(1-z*z)/len(E) for E in reps]
        print(z, F[0], abs(F[0]-F[1]))
if __name__=="__main__": main()
