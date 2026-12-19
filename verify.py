"""Check a sufficient certificate with rational arithmetic. No numerical entropy search."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import json

def require(x):
    if not x:raise ArithmeticError('check failed')
def test(l,i,x):
    d=len(l)-1
    a=l[i]
    if not (0<=x<1):return None
    u=[(v-x*a)/(1-x) for j,v in enumerate(l) if i!=j]
    r=max(map(abs,u))
    wt=lambda v:max(v,-(d-1)*v)
    total=wt(a)+sum(map(wt,u))
    if total>=1:return None
    if 0<a<1 and 2*r*r*(1+(d-1)*a)<a*a*(1-a):
        return 'positive'
    if -F(1,d-1)<=a<0 and x==0 and r<abs(a):
        return 'negative'
def search(l):
    l=list(map(F,l))
    i=max(range(len(l)),key=lambda i:abs(l[i]))
    # Clear common denominators to make the full exact scan inexpensive.
    from math import gcd
    M=1
    for u in l:M=M*u.denominator//gcd(M,u.denominator)
    L=[int(v*M) for v in l];d=len(l)-1
    a=L[i]
    if a<0:
        ty=test(l,i,F(0))
        if ty:return (ty,i,0,sum(l)>1)
        return None
    if not 0<a<M:return None
    for n in range(100):
        u=[100*v-n*a for j,v in enumerate(L) if j!=i]
        if sum(max(v,-(d-1)*v) for v in u)>=(M-a)*(100-n):continue
        if 2*max(map(abs,u))**2*(M+(d-1)*a)>=a*a*(M-a)*(100-n)**2:continue
        require(test(l,i,F(n,100))=='positive')
        return ('positive',i,n,sum(l)>1)
def main():
    l=[F(v,100) for v in (80,39,40,41)]
    require(test(l,0,F(1,2))=='positive')
    require(sum(l)>1 and len(set(l))==4)
    require(F(80+4+2,100)==F(86,100))
    require(test([F(v,100) for v in (-20,11,7,-3)],0,F(0))=='negative')
    print('Strict positive and negative examples passed')
    print('Qutrit normalized Choi overlap',(1+2*sum(l))/9)
    cases=json.loads(Path(__file__).with_name('spectra.json').read_text())
    require(len(cases)==1024)
    count=Counter()
    for label,spec in sorted(cases.items()):
        cert=search(spec)
        if cert is None:continue
        ty,i,n,ent=cert
        count[ty]+=1
        count['Choi witness']+=int(ent)
        print(label,ty,'zero-based axis',i,'x=%d/100'%n,'Choi witness',ent)
    print(dict(count))
if __name__=='__main__':main()
