import sympy as sp
i, x, w, h, e, s = sp.symbols('iota x varpi h e s')
F1 = (5*i**3 - 20*i**2 + 5*i + 30 + x*(-9*i**2 + 15*i - 3) + x**2*(i - 1)
      + w*(-5*i**4 + 33*i**3 - 71*i**2 + 45*i + 10 + x*(8*i**3 - 32*i**2 + 33*i + 1) + x**2*(-3*i**2 + 6*i - 2)))
F2 = (6*i**4 - 19*i**3 + 6*i**2 + 21*i - 10 + x*(-2*i**3 + 4*i**2 - i - 1)
      + w*(-4*i**5 + 25*i**4 - 49*i**3 + 21*i**2 + 21*i - 6 + x*(3*i**4 - 12*i**3 + 12*i**2 - 3)))
F3 = -i*(i - 2)*(i - 1)**2*(i + 1)*(w*i - 3*w - 1)
a = (3*x + 10)/4
A = sp.Poly(sp.expand(F1.subs(i, a + s)), s)
Aj = [sp.expand(A.coeff_monomial(s**k)) for k in range(5)]
def maj(expr, subs):
    """replace every coefficient by abs value in the polynomial in the free symbols, then substitute"""
    syms = sorted(expr.free_symbols, key=lambda t: t.name)
    P = sp.Poly(sp.expand(expr), *syms)
    tot = 0
    for mon, c in P.terms():
        term = abs(c)
        for sy, k in zip(syms, mon):
            term *= subs[sy]**k
        tot += term
    return tot
