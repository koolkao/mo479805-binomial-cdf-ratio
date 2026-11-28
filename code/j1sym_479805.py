# symbolic identity for general k (P stands for p^k): (2-p^{k+1}) B - A den1 = 2 (1-p)^3 (U + L)
import sympy as sp
p,P,k=sp.symbols('p P k')
q=1-p
den1=2-2*p*P-(k+1)*P*q
A=2-2*p**2*P-(k+2)*p*P*q
B=2*(2-2*p**2*P-2*(k+2)*p*P*q-(k+2)*(k+1)/2*P*q**2)
lhs=sp.expand((2-p*P)*B-A*den1)
# U = sum_{i=1}^{k+1} i p^{2k+1-i} = p^{2k} * S(1/p), S(z)=(1-(k+2)z^{k+1}+(k+1)z^{k+2})/(1-z)^2
# with z=1/p: p^{2k} * (1-(k+2)p^{-k-1}+(k+1)p^{-k-2}) / (1-1/p)^2 = (p^{2k+2} - (k+2) p^{k+1} + (k+1) p^k)/(p-1)^2
U=(P**2*p**2-(k+2)*p*P+(k+1)*P)/(p-1)**2
# L = sum_{i=1}^k i(i+1) p^{i-1} = d^2/dp^2 [ (p^2 - p^{k+2})/(1-p) ]; compute with true symbolic power then substitute
t=sp.symbols('t',positive=True)
f=(t**2-t**(k+2))/(1-t)
L=sp.diff(f,t,2)
L=sp.simplify(L.subs(t,p))
L=L.subs(p**k,P)
L=sp.expand(sp.powsimp(sp.expand(L.rewrite(sp.Pow))))
L=L.replace(lambda e: e.is_Pow and e.base==p and e.exp.has(k), lambda e: P*p**sp.simplify(e.exp-k))
rhs=2*(1-p)**3*(U+L)
print(sp.simplify(sp.together(lhs-rhs)))
for kk in range(1,6):
    print(kk, sp.expand(sp.simplify((lhs-rhs).subs({k:kk,P:p**kk}))))
