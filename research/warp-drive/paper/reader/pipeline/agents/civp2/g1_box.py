import sympy as sp
exec(open('g1_frame.py').read().split("# check the transport equations")[0])
d3 = lambda f: der(e3, f); d4 = lambda f: der(e4, f); d1 = lambda f: der(e1, f)
F = sp.Function('F')(u, v, th)
sqrtg = sp.sqrt(-h.det())
print('sqrt|det h| =', sp.simplify(sqrtg))
box = sum(sp.diff(sqrtg*hinv[i, j]*sp.diff(F, X[j]), X[i]) for i in range(3) for j in range(3))/sqrtg
c1 = -d3(d4(F)) + d1(d1(F)) + (2*omb - chib/2)*d4(F) - chi/2*d3(F) + 2*eta*d1(F)
c2 = -d4(d3(F)) + d1(d1(F)) + (2*om - chi/2)*d3(F) - chib/2*d4(F) + 2*etab*d1(F)
print('box form 1:', sp.simplify(sp.expand(box - c1)))
print('box form 2:', sp.simplify(sp.expand(box - c2)))
# dust: div_h(q h^{-1} dv) and div_h(q h^{-1} du)
q = sp.Function('q')(u, v, th)
Pv = hinv[:, 1]  # h^{-1} dv components (column for v)
Pu = hinv[:, 0]
div = lambda V: sum(sp.diff(sqrtg*V[i], X[i]) for i in range(3))/sqrtg
print('h^{-1}dv + e3/(2 Om) =', sp.simplify(Pv + e3/(2*Om)))
print('h^{-1}du + e4/(2 Om) =', sp.simplify(Pu + e4/(2*Om)))
print('div(q h^-1 dv) + (e3 q + chib q)/(2 Om):', sp.simplify(div(q*Pv) + (d3(q) + chib*q)/(2*Om)))
print('div(q h^-1 du) + (e4 q + chi q)/(2 Om):', sp.simplify(div(q*Pu) + (d4(q) + chi*q)/(2*Om)))
