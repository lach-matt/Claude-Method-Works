from sympy import *
import pickle
from fractions import Fraction as F
k,h=symbols('kappa h')
d=Poly(expand(pickle.load(open('discfull.pkl','rb'))/h**6),k,h)
terms=[(m[0],m[1],int(c)) for m,c in d.terms()]
def Dt(kap,hh):
    return sum(c*F(kap)**a*hh**b for a,b,c in terms)
def bis(kap,lo,hi,it=60):
    flo=Dt(kap,lo); fhi=Dt(kap,hi)
    if flo*fhi>0: return None
    for _ in range(it):
        mid=(lo+hi)/2; fm=Dt(kap,mid)
        if fm*flo<=0: hi=mid
        else: lo=mid; flo=fm
    return float(lo)
