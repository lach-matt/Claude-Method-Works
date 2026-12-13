exec(open('poly.py').read())
s=sp.symbols('s')
F=sp.expand(E1+h*E2+h**2*E3)
# re-center at 2+x
FB=sp.expand(F.subs(i,2+x+s))
pB=sp.Poly(FB,s,x,eta,h)
print('F(2+x+s) terms:',len(pB.terms()))
G=sp.factor(sp.expand(FB.subs(s,0)))
print('F(2+x)=',G)
# collect by h power
for hp in range(3):
    print('h^%d coeff of F(2+x):'%hp, sp.factor(sp.Poly(sp.expand(FB.subs(s,0)),h).coeff_monomial(h**hp)))
