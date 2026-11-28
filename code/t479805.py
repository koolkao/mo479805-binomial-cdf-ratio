# MO 479805: X~Bin(n,p), Y~Bin(m,p), n>m, k in 1..m-1:
# (1/(m-k)) (F_Y(k)+F_Y(k+1))/(F_Y(k-1)+F_Y(k)) >= (1/(n-k)) (F_X(k)+F_X(k+1))/(F_X(k-1)+F_X(k)) ?
from mpmath import mp, mpf, binomial
mp.dps=50
def cdf(n,p):
    out=[]; s=mpf(0)
    for j in range(n+1):
        s+=binomial(n,j)*p**j*(1-p)**(n-j); out.append(s)
    return out
worst=(1e9,None)
import itertools
for p in [mpf(x)/100 for x in [1,5,10,20,30,40,50,60,70,80,90,95,99]]:
    for n in range(3,41):
        FX=cdf(n,p)
        for m in range(2,n):
            FY=cdf(m,p)
            for k in range(1,m):
                L=(FY[k]+FY[k+1])/(FY[k-1]+FY[k])/(m-k)
                R=(FX[k]+FX[k+1])/(FX[k-1]+FX[k])/(n-k)
                r=L/R
                if r<worst[0]: worst=(r,(float(p),n,m,k))
print(worst)
