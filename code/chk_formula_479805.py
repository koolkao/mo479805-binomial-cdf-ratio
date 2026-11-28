from mpmath import mp, mpf, quad, binomial
mp.dps=40
def F(n,p,j):
    if j<0: return mpf(0)
    return sum(binomial(n,i)*p**i*(1-p)**(n-i) for i in range(0,min(j,n)+1))
def h(n,p,k): return (F(n,p,k)+F(n,p,k+1))/(F(n,p,k-1)+F(n,p,k))/(n-k)
for p in [mpf('0.3'),mpf('0.8')]:
    x=1-p
    for k in [1,2,4]:
        K=lambda j: quad(lambda u: u**j*((1-x*u)/(1-x))**(k-1),[0,1])
        for j in [2,3,6]:
            n=j+k
            T=((1-x)**2/x+2*(k+1)*(K(j-1)-x*K(j)))/((1-x)+2*k*x*K(j))
            print(float(p),k,j, mp.nstr((k+1)*h(n,p,k),15), mp.nstr(T,15))
