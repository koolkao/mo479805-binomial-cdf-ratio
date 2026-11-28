from mpmath import mp, mpf, binomial
mp.dps=60
def F(n,p,j):
    if j<0: return mpf(0)
    return sum(binomial(n,i)*p**i*(1-p)**(n-i) for i in range(0,min(j,n)+1))
def h(n,p,k): return (F(n,p,k)+F(n,p,k+1))/(F(n,p,k-1)+F(n,p,k))/(n-k)
for p in ['0.99','0.999','0.9999','0.5','0.01']:
    p=mpf(p)
    for k in [1,2,3]:
        hs=[h(n,p,k) for n in range(k+1,k+40)]
        inc=[i for i in range(len(hs)-1) if hs[i+1]>hs[i]]
        print(float(p),k,'h(k+1..)=',[mp.nstr(v,8) for v in hs[:4]],'... increases at n-index',inc[:5])
