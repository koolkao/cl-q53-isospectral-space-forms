import mpmath as mp, sys
mp.mp.dps=50
def crt(a,p,b,q): return (a*q*pow(q,-1,p)+b*p*pow(p,-1,q))%(p*q)
def res(p,q,which,kap):
    m=p*q; x=next(t for t in range(2,p) if pow(t,3,p)==1); y=next(t for t in range(2,q) if pow(t,3,q)==1)
    yy=y if which==0 else y*y%q
    H=[crt(pow(x,j,p),p,pow(yy,j,q),q) for j in range(3)]
    G=sorted(set(H)|{(-h)%m for h in H})
    z=lambda u: mp.expjpi(mp.mpf(2*(u%m))/m)
    c=mp.fprod([1-z(g-1) for g in G if g!=1]); D=lambda k: mp.fprod([1-z(k*g-1) for g in G])
    ki=pow(kap,-1,m)
    return 1/(c*D(kap))+1/(c*D(ki))
p,q,w1,k1,w2,k2=map(int,sys.argv[1:7])
a=res(p,q,w1,k1); b=res(p,q,w2,k2); print(a); print(b); print('reldiff',mp.nstr(abs(a-b)/abs(a),5))
