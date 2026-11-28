import sympy as sp
p=sp.symbols('p',positive=True); q=1-p
for k in range(1,9):
    h1=(2-p**(k+1))/(2-2*p**(k+1)-(k+1)*p**k*q)
    A=2-2*p**(k+2)-(k+2)*p**(k+1)*q
    B=2*(2-2*p**(k+2)-2*(k+2)*p**(k+1)*q-sp.binomial(k+2,2)*p**k*q**2)
    num=sp.factor(sp.expand((2-p**(k+1))*B-A*(2-2*p**(k+1)-(k+1)*p**k*q)))
    print(k,num)
