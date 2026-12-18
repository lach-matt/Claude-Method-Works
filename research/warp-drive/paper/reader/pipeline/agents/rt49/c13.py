from sympy import *
from base import *
import time,pickle
t=time.time()
PI=expand(PE*102400)  # integer-ish coefficients? check denominators
pp=Poly(PI,i)
print([factor_terms(c) for c in pp.all_coeffs()][:2])
d=discriminant(pp)
d=Poly(expand(d.as_expr() if hasattr(d,'as_expr') else d),k,h)
print('time',time.time()-t, d.degree(k), d.degree(h))
pickle.dump(d.as_expr(),open('discfull.pkl','wb'))
