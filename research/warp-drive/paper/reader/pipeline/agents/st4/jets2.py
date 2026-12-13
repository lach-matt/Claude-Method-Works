exec(open('jets.py').read().split("pairs = ")[0])
keys = {'uv': (0, 1), 'uth': (0, 2), 'thth': (2, 2), 'p1p1': (3, 3), 'p2p2': (4, 4)}
rows = []
hi = []
for key, (i, j) in keys.items():
    R0 = sp.expand(ric(i, j).subs(taylor).doit().subs(u, 0)).subs({eps: 1, eta: 0})
    row = [sp.simplify(R0.coeff(sp.Derivative(J1[n], v))) for n in names]
    rows.append(row)
    hi.append([R0.has(sp.Derivative(J1[n], (v, 2))) for n in names])
    others = [n for n in names if R0.has(sp.Derivative(J1[n], th)) or R0.has(sp.Derivative(J1[n], th, v))]
    print(key, 'd_v J1 coefficients:', row)
    print('    d_v^2 J1 present:', hi[-1], ' angular derivatives of jets present for:', others)
M = sp.Matrix(rows)
print('rank of d_v-principal matrix:', M.rank())
print('det:', sp.factor(sp.simplify(M.det())))
