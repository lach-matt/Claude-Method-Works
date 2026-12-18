import sympy as sp
exec(open('g1_frame.py').read().split("# check the transport equations")[0])
d3 = lambda f: der(e3, f); d4 = lambda f: der(e4, f); d1 = lambda f: der(e1, f)
R31 = Ricf(e3, e1); R41 = Ricf(e4, e1)
print('F5 :', sp.simplify(sp.expand(d3(eta) - (R31 - 2*chib*eta - 4*d1(omb) - 2*omb*(eta + etab)))))
print('F5p:', sp.simplify(sp.expand(d4(etab) - (R41 - 2*chi*etab - 4*d1(om) - 2*om*(eta + etab)))))
# Ricci of h in frame vs 5D: Ric[g5](d_v,d_v) relation is prop:reduction; check 3D trace formula consistency:
R34 = Ricf(e3, e4); R11 = Ricf(e1, e1)
print('scalar curvature check R = -R34 + R11:', sp.simplify(sum(hinv[i,j]*Ric[i,j] for i in range(3) for j in range(3)) - (-R34 + R11)))
