from polys import *
printed = [ -sp.Rational(35,8) - sp.Rational(363,16)*x - sp.Rational(357,32)*x**2 - sp.Rational(141,64)*x**3 + w*(-sp.Rational(15,16) + sp.Rational(91,16)*x + sp.Rational(85,16)*x**2 + sp.Rational(117,64)*x**3 + sp.Rational(27,256)*x**4),
 -sp.Rational(5,4) - sp.Rational(15,4)*x - sp.Rational(65,16)*x**2 + w*(-sp.Rational(15,4) + sp.Rational(13,2)*x + sp.Rational(69,16)*x**2 + sp.Rational(9,16)*x**3),
 sp.Rational(35,2) + sp.Rational(9,4)*x - w*(11 + sp.Rational(41,4)*x + sp.Rational(15,8)*x**2),
 5 - w*(17 + 7*x), -5*w]
for k in range(5):
    print(k, sp.simplify(Aj[k] - printed[k]) == 0)
