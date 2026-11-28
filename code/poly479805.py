import sympy as sp
p=sp.symbols('p'); q=1-p
def F(n,j): return sum(sp.binomial(n,i)*p**i*q**(n-i) for i in range(0,j+1)) if j>=0 else 0
for k in [1,2,3]:
    for n in range(k+1,k+6):
        A1=F(n,k)+F(n,k+1); B1=(n-k)*(F(n,k-1)+F(n,k))
        A2=F(n+1,k)+F(n+1,k+1); B2=(n+1-k)*(F(n+1,k-1)+F(n+1,k))
        d=sp.factor(sp.expand(A1*B2-A2*B1))
        # strip (1-p) powers and check coefficient signs of remaining poly in p
        num=sp.Poly(sp.expand(d/ (1-p)**sp.degree(sp.gcd(sp.Poly(sp.expand(d),p),sp.Poly((1-p)**20,p)),p)),p) if False else None
        print(k,n,d)
