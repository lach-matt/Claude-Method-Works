exec(open('poly.py').read())
s=sp.symbols('s')
F=sp.expand(E1+h*E2+h**2*E3)
Fa=sp.expand(F.subs(i,(10+3*x)/4+s))
p=sp.Poly(Fa,s)
for j,c in enumerate(reversed(p.all_coeffs())):
    c=sp.expand(c)
    ch=sp.Poly(c,h)
    print('s^%d:'%j)
    for hp in range(3):
        cc=sp.expand(ch.coeff_monomial(h**hp))
        if cc!=0: print('   h^%d:'%hp, sp.collect(cc,eta))
