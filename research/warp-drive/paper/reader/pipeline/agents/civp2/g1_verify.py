import sympy as sp
exec(open('g1_frame.py').read().split("# check the transport equations")[0])
R = {}
R['44'] = Ricf(e4, e4); R['33'] = Ricf(e3, e3); R['34'] = Ricf(e3, e4)
R['41'] = Ricf(e4, e1); R['31'] = Ricf(e3, e1); R['11'] = Ricf(e1, e1)
d3 = lambda f: der(e3, f); d4 = lambda f: der(e4, f); d1 = lambda f: der(e1, f)
H = sp.Rational(1, 2)
eqs = {
 '1 e4chi': d4(chi) - (-chi**2 - 2*om*chi - R['44']),
 '2 e3chib': d3(chib) - (-chib**2 - 2*omb*chib - R['33']),
 '3 e4eta': d4(eta) - (-R['41'] - chi*(eta - etab)),
 '4 e3etab': d3(etab) - (-R['31'] - chib*(etab - eta)),
 '5 e3om': d3(om) - (2*om*omb + H*etab**2 - eta*etab + (R['34'] + R['11'])/4),
 '6 e4omb': d4(omb) - (2*om*omb + H*eta**2 - eta*etab + (R['34'] + R['11'])/4),
 '7 e3chi': d3(chi) - (2*d1(eta) + 2*eta**2 + 2*omb*chi - chi*chib + R['11']),
 '8 e4chib': d4(chib) - (2*d1(etab) + 2*etab**2 + 2*om*chib - chi*chib + R['11']),
 '9 e3eta+e3etab': d3(eta) + d3(etab) - (-4*d1(omb) - (2*omb + chib)*(eta + etab)),
 '10 e4eta+e4etab': d4(eta) + d4(etab) - (-4*d1(om) - (2*om + chi)*(eta + etab)),
 '11 e1 a': d1(a) - (eta + etab)/2,
}
for k, val in eqs.items():
    print(k, sp.simplify(sp.expand(val)))
# commutators acting on a test function
F = sp.Function('F')(u, v, th)
comm = {
 '[e4,e3]': d4(d3(F)) - d3(d4(F)) - (2*om*d3(F) - 2*omb*d4(F) - 2*(eta - etab)*d1(F)),
 '[e4,e1]': d4(d1(F)) - d1(d4(F)) - ((etab + zeta)*d4(F) - chi*d1(F)),
 '[e3,e1]': d3(d1(F)) - d1(d3(F)) - ((eta - zeta)*d3(F) - chib*d1(F)),
}
for k, val in comm.items():
    print(k, sp.simplify(sp.expand(val)))
# wave operator: box F = -1/2(e3 e4 + e4 e3)F + e1 e1 F + first order terms; find them
sqrtg = sp.sqrt(-h.det())
box = sum(sp.diff(sqrtg*hinv[i, j]*sp.diff(F, X[j]), X[i]) for i in range(3) for j in range(3))/sqrtg
cand = -d3(d4(F)) + d1(d1(F)) + om*d3(F) + (omb - chib/2)*d4(F) - chi/2*d3(F) + (eta + etab)/2*d1(F)
print('box check (guess):', sp.simplify(sp.expand(box - cand)))
