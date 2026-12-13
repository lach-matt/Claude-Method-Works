exec(open('jets.py').read().split("pairs = ")[0])
keys = {'uv': (0, 1), 'thth': (2, 2), 'p1p1': (3, 3), 'p2p2': (4, 4), 'uth': (0, 2)}
for key, (i, j) in keys.items():
    R0 = sp.expand(ric(i, j).subs(taylor).doit().subs(u, 0)).subs({eps: 1, eta: 0})
    present = [n for n in names if R0.has(J1[n])]
    print(key, 'first jets present:', present, '| b1 present:', R0.has(J1['b']))
