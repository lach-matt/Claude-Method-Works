#!/usr/bin/env python3
"""Ch 47 (RR37): lem:gd-r8-3 (a)-(b), the radial systems eq:gd-r8-1, the vector type, and the indicial roots.

On the Tangherlini metric g = -f dv^2 + 2 dv dr + r^2 gamma_{S^3}, f = 1 - m0/r^2, with the Hodge box d delta + delta d:
  1. scalar type omega = a S dv + b S dr + c dS, S = sin((l+1)chi)/sin(chi) (zonal, Delta S = -l(l+2) S), l = 1, 2, 3:
     the three components of eq:gd-r8-1 and delta omega = -r^-3[(r^3 a)' + (r^3 f b)' - k^2 r c] S;
  2. vector type omega = w(r) Y, Y = F(chi) sin^2(theta) dphi with F generic (co-closed on S^3):
     box omega = -r^-2[r (r f w')' ] Y + r^-2 w (delta d Y)_{S^3}, no dv or dr component; Y Killing (F = sin^2 chi) has
     (delta d Y)_{S^3} = 4 Y = (l+1)^2 Y at l = 1;
  3. indicial roots at m0 = 0 (Cartesian components ~ r^(-iota)): scalar type of degree l >= 1 and of degree 0,
     vector type; and the gap statements of (c).
  python3 check_radial_systems.py
"""
import sympy as sp

v, r = sp.symbols('v r', positive=True)
m0 = sp.symbols('m0', positive=True)
f = 1 - m0 / r**2
X1, th, ph = sp.symbols('chi theta phi', real=True)
X = [v, r, X1, th, ph]
g = sp.zeros(5, 5)
g[0, 0] = -f
g[0, 1] = g[1, 0] = 1
g[2, 2] = r**2
g[3, 3] = r**2 * sp.sin(X1)**2
g[4, 4] = r**2 * sp.sin(X1)**2 * sp.sin(th)**2
ginv = g.inv()
sqrtg = r**3 * sp.sin(X1)**2 * sp.sin(th)
ok = True


def check(name, expr):
    global ok
    e = sp.simplify(expr)
    res = (e == 0)
    ok &= res
    print(('PASS ' if res else 'FAIL ') + name + ('' if res else '   residual: ' + str(e)))


def delta1(w):
    return -sum(sp.diff(sqrtg * sum(ginv[m, n] * w[n] for n in range(5)), X[m]) for m in range(5)) / sqrtg


def d1(w):
    return sp.Matrix(5, 5, lambda a, b: sp.diff(w[b], X[a]) - sp.diff(w[a], X[b]))


def delta2(F):
    Fup = ginv * F * ginv.T
    up = [-sum(sp.diff(sqrtg * Fup[m, l], X[m]) for m in range(5)) / sqrtg for l in range(5)]
    return [sum(g[n, l] * up[l] for l in range(5)) for n in range(5)]


def box(w):
    dl = delta1(w)
    dd = delta2(d1(w))
    return [sp.diff(dl, X[n]) + dd[n] for n in range(5)], dl


# 1. scalar types
a = sp.Function('a')(r)
b = sp.Function('b')(r)
c = sp.Function('c')(r)
for l in (1, 2, 3):
    S = sp.sin((l + 1) * X1) / sp.sin(X1)
    k2 = l * (l + 2)
    check(f'l={l}: Delta_S3 S = -k^2 S', sp.diff(sp.sin(X1)**2 * sp.diff(S, X1), X1) / sp.sin(X1)**2 + k2 * S)
    om = [a * S, b * S, c * sp.diff(S, X1), 0, 0]
    bx, dl = box(om)
    Ev = -(r * (r**2 - m0) * a.diff(r, 2) + 3 * (r**2 - m0) * a.diff(r) - k2 * r * a) / r**3
    Er = -(r**2 * (r**2 - m0) * b.diff(r, 2) + (3 * r**3 + m0 * r) * b.diff(r) - (k2 * r**2 + 3 * r**2 - 3 * m0) * b
           + 2 * k2 * r * c - 3 * r**2 * a) / r**4
    Eth = -(r * (r**2 - m0) * c.diff(r, 2) + (r**2 + m0) * c.diff(r) - k2 * r * c + 2 * r**2 * a
            + 2 * (r**2 - m0) * b) / r**3
    check(f'l={l}: E_v', sp.simplify(bx[0] - Ev * S))
    check(f'l={l}: E_r', sp.simplify(bx[1] - Er * S))
    check(f'l={l}: E_theta', sp.simplify(bx[2] - Eth * sp.diff(S, X1)))
    check(f'l={l}: no other angular components', sp.simplify(bx[3]) + sp.simplify(bx[4]))
    check(f'l={l}: delta omega', sp.simplify(dl + ((r**3 * a).diff(r) + (r**3 * f * b).diff(r) - k2 * r * c) / r**3 * S))

# l = 0: no c
S0 = sp.Integer(1)
bx0, _ = box([a, b, 0, 0, 0])
check('l=0: E_v', bx0[0] - (-(r * (r**2 - m0) * a.diff(r, 2) + 3 * (r**2 - m0) * a.diff(r)) / r**3))
check('l=0: E_r', bx0[1] - (-(r**2 * (r**2 - m0) * b.diff(r, 2) + (3 * r**3 + m0 * r) * b.diff(r) - (3 * r**2 - 3 * m0) * b
                              - 3 * r**2 * a) / r**4))

# 2. vector type
F = sp.Function('F')(X1)
wv = sp.Function('w')(r)
Yang = [0, 0, F * sp.sin(th)**2]   # components (chi, theta, phi)
# S^3 operators
gam = sp.diag(1, sp.sin(X1)**2, sp.sin(X1)**2 * sp.sin(th)**2)
gaminv = gam.inv()
sqg = sp.sin(X1)**2 * sp.sin(th)
A3 = [X1, th, ph]
divY = sum(sp.diff(sqg * sum(gaminv[m, n] * Yang[n] for n in range(3)), A3[m]) for m in range(3)) / sqg
check('Y co-closed on S^3', divY)
dY = sp.Matrix(3, 3, lambda i, j: sp.diff(Yang[j], A3[i]) - sp.diff(Yang[i], A3[j]))
dYup = gaminv * dY * gaminv.T
dd3 = [sum(gam[n, l] * (-sum(sp.diff(sqg * dYup[m, l], A3[m]) for m in range(3)) / sqg) for l in range(3)) for n in range(3)]
om = [0, 0, wv * Yang[0], wv * Yang[1], wv * Yang[2]]
bxv, dlv = box(om)
check('vector type: delta omega = 0', dlv)
check('vector type: no dv component', bxv[0])
check('vector type: no dr component', bxv[1])
for i in range(3):
    check(f'vector type: angular component {i}',
          sp.simplify(bxv[2 + i] - (-(r * (r * f * wv.diff(r)).diff(r)) / r**2 * Yang[i] + wv / r**2 * dd3[i])))
Fk = sp.sin(X1)**2
check('Killing Y: (delta d Y) = 4 Y on S^3', sp.simplify(dd3[2].subs(F, Fk).doit() - 4 * Yang[2].subs(F, Fk)))

# 3. indicial roots at m0 = 0. Ansatz a = A r^s, b = B r^s, c = C r^(s+1): Cartesian components ~ r^s, iota = -s.
s, l_ = sp.symbols('s l', real=True)
A_, B_, C_ = sp.symbols('A B C')
k2 = l_ * (l_ + 2)
aa, bb, cc = A_ * r**s, B_ * r**s, C_ * r**(s + 1)
Ev0 = -(r**3 * aa.diff(r, 2) + 3 * r**2 * aa.diff(r) - k2 * r * aa)
Er0 = -(r**4 * bb.diff(r, 2) + 3 * r**3 * bb.diff(r) - (k2 * r**2 + 3 * r**2) * bb + 2 * k2 * r * cc - 3 * r**2 * aa)
Eth0 = -(r**3 * cc.diff(r, 2) + r**2 * cc.diff(r) - k2 * r * cc + 2 * r**2 * aa + 2 * r**2 * bb)
rows = [sp.expand(sp.simplify(E / r**(s + 1 if i == 0 else s + 2))) for i, E in enumerate((Ev0, Er0, Eth0))]
M = sp.Matrix([[sp.diff(row, var) for var in (A_, B_, C_)] for row in rows])
det = sp.factor(M.det())
print('   scalar type determinant at m0 = 0:', det)
roots = sp.solve(det, s)
iotas = sorted(set(sp.simplify(-x) for x in roots), key=lambda e: sp.default_sort_key(e))
print('   scalar roots iota = -s:', iotas)
claimed = {-l_ - 1, -l_, 1 - l_, l_ + 1, l_ + 2, l_ + 3}
ok &= set(sp.simplify(x) for x in iotas) == set(sp.simplify(x) for x in claimed)
print('   matches {-l-1, -l, 1-l, l+1, l+2, l+3} for l >= 1:', set(sp.simplify(x) for x in iotas) == set(claimed))
# l = 0: the c-component is absent
M0 = M[0:2, 0:2].subs(l_, 0)
roots0 = sorted(set(-x for x in sp.solve(sp.factor(M0.det()), s)))
print('   scalar type of degree 0 (no dS component): iota =', roots0, '  claimed in the proof: [-1, 0, 2, 3]')
ok &= roots0 == [-1, 0, 2, 3]
print('   the general list at l = 0 would read', sorted([x.subs(l_, 0) for x in claimed]),
      '-> the value 1 is not a root of degree 0')
for l in (1, 2):
    print(f'   l = {l}: scalar roots', sorted(x.subs(l_, l) for x in claimed))
# vector: w = W r^s ; Cartesian components of w Y with |dchi| ~ 1/r are ~ r^(s-1); iota = 1 - s
Wv = sp.symbols('W')
ev = sp.expand(-(r * (r * (Wv * r**s).diff(r)).diff(r)) + (l_ + 1)**2 * Wv * r**s) / (Wv * r**s)
vroots = sorted(set(sp.simplify(1 - x) for x in sp.solve(sp.simplify(ev), s)), key=sp.default_sort_key)
print('   vector roots iota:', vroots, ' claimed {-l, l+2}')
ok &= set(vroots) == {-l_, l_ + 2}

print('ALL PASS' if ok else 'SOME CHECK FAILED')
