# Brute-force indicial matrices of the Minkowski models rho^-2 (2Lbar)^(0), rho^-2 (Box^Y)^(0), rho^-2 (Box^C)^(0)
# on stationary sections homogeneous of degree -iota, type by type (s0, s1, s2, v1, v2, t2), at a point of S^3.
# Checks: the factorisation eq. iii-f1-2-1; lem. iii-f1-2-2; det N_s0 of Box^Y; lem. iii-f1-2-5 (B_Y).
import sympy as sp, sys

io = sp.symbols('iota')
gY, eY, gC, eC, vC = sp.symbols('gamma_U e_U gamma_C e_C v_C')
FULL = len(sys.argv) > 1 and sys.argv[1] == 'symbolic'
if not FULL:   # random rational parameter values (the identity is polynomial in them)
    PV = {gY: sp.Rational(3, 7), eY: sp.Rational(2, 11), gC: sp.Rational(5, 3), eC: sp.Rational(1, 13), vC: sp.Rational(2, 5)}
else:
    PV = {}
x = sp.symbols('x1:5')
r = sp.sqrt(sum(xi**2 for xi in x))
n = [xi/r for xi in x]
g = sp.diag(-1, 1, 1, 1, 1); gi = g
def d(fn, mu): return 0 if mu == 0 else sp.diff(fn, x[mu - 1])
def sym(a, b): return (a*b.T + b*a.T)/2
def tr(h): return sum(gi[m, m]*h[m, m] for m in range(5))
def Gb(h): return h - g*tr(h)/2
def dstar(w): return sp.Matrix(5, 5, lambda m, k: (d(w[k], m) + d(w[m], k))/2)
def delta2(h): return sp.Matrix([-sum(gi[m, m]*d(h[m, k], m) for m in range(5)) for k in range(5)])
def box1(w): return sp.Matrix([-sum(sp.diff(w[k], xi, 2) for xi in x) for k in range(5)])
def box2(h): return sp.Matrix(5, 5, lambda a, b: -sum(sp.diff(h[a, b], xi, 2) for xi in x))
dtb = sp.Matrix([1, 0, 0, 0, 0]); dr = sp.Matrix([0] + n)
cU = dtb/r; cC = (dtb - vC*dr)/r
def ip(a, b): return (a.T*gi*b)[0, 0]
def EU(h): return -gY*(2*h*(gi*cU) - sp.Rational(2, 3)*(1 - eY)*cU*tr(h))
def EC(w): return gC*(2*sym(cC, w) - sp.Rational(2, 3)*(1 - eC)*g*ip(cC, w))
def L2(h):   # 2 Lbar
    return box2(h) + 2*EC(delta2(Gb(h))) + 2*(dstar(EU(Gb(h))) + EC(EU(Gb(h))))
def BoxU(w): return 2*(delta2(Gb(dstar(w))) + EU(Gb(dstar(w))))
def BoxC(w): return 2*delta2(Gb(dstar(w) + EC(w)))

pt = {x[0]: sp.Rational(1, 5), x[1]: sp.Rational(2, 5), x[2]: sp.Rational(2, 5), x[3]: sp.Rational(4, 5)}
pt2 = {x[0]: sp.Rational(2, 3), x[1]: sp.Rational(1, 3), x[2]: sp.Rational(2, 3), x[3]: 0}
def flat(v):
    if v.shape == (5, 5): return [v[a, b] for a in range(5) for b in range(a, 5)]
    return list(v)
def matrix(op, basis):
    cols = []
    rows = []
    for P in (pt, pt2):
        Bp = sp.Matrix([flat(B.subs(P)) for B in basis]).T
        rows.append(Bp)
    A = sp.Matrix.vstack(*rows)
    assert A.rank() == len(basis), 'basis degenerate'
    for B in basis:
        out = op(r**(-io)*B)
        vals = []
        for P in (pt, pt2):
            # multiply by r^(iota+2) before evaluating (r = 1 at both points, so this is only a safeguard)
            vals += [sp.simplify((e*r**(io + 2)).subs(P)) for e in flat(out)]
        vals = sp.Matrix(vals)
        sol, params = A.gauss_jordan_solve(vals)
        assert params.shape[0] == 0
        assert sp.simplify(A*sol - vals) == sp.zeros(len(vals), 1), 'output not in span'
        cols.append(sol)
    M = sp.Matrix.hstack(*cols)
    return M.subs(PV) if PV else M

def dS_(S): return sp.Matrix([0] + [r*sp.diff(S, xi) for xi in x])        # r dS
def spatial(M4):
    M = sp.zeros(5); M[1:, 1:] = M4; return M
I4 = sp.eye(4)
types = {}
# s0
types['s0'] = (0, [dtb*dtb.T, sym(dtb, dr), spatial(I4), dr*dr.T], [dtb, dr])
for l, S in ((1, n[0]), (2, n[0]**2 - n[1]**2)):
    rdS = dS_(S)
    T2 = [S*dtb*dtb.T, S*sym(dtb, dr), sym(dtb, rdS), S*dr*dr.T, S*spatial(I4), sym(dr, rdS)]
    if l >= 2:
        T2.append(spatial(sp.Matrix(4, 4, lambda i, j: r**2*sp.diff(S, x[i], x[j]))))
    types['s%d' % l] = (l, T2, [S*dtb, S*dr, rdS])
V1 = sp.Matrix([0, n[1], -n[0], 0, 0])
types['v1'] = (1, [sym(dtb, V1), sym(dr, V1)], [V1])
V2 = sp.Matrix([0, x[2]*x[1], -x[2]*x[0], 0, 0])/r**2
rdV2 = spatial(sp.Matrix(4, 4, lambda i, j: r*(sp.diff(V2[j + 1], x[i]) + sp.diff(V2[i + 1], x[j]))/2))
types['v2'] = (2, [sym(dtb, V2), sym(dr, V2), rdV2], [V2])
a = sp.Matrix([0, x[1], -x[0], 0, 0]); b = sp.Matrix([0, 0, 0, x[3], -x[2]])
types['t2'] = (2, [sym(a, b)/r**2], [])

Dfac = {'s0': (io - 1)**2, 's1': (io - 1)**2, 'v1': io*(io - 2), 's2': 1, 'v2': 1, 't2': 1}
for name, (l, T2, T1) in types.items():
    NL = matrix(L2, T2)
    detL = sp.factor(NL.det())
    nL = len(T2)
    print(name, 'n_L =', nL, ' det N_L =', detL)
    if name == 't2':
        assert sp.expand(detL - (-(io + l)*(io - l - 2))) == 0
        continue
    NU = matrix(BoxU, T1); NC = matrix(BoxC, T1)
    dU = sp.factor(NU.det()); dC = sp.factor(NC.det())
    print('   det N_Y =', dU, '   det N_C =', dC)
    rhs = (-1)**nL*(io + l)*(io - l - 2)*dU.subs(io, io - 1)*dC.subs(io, io + 1)
    assert sp.expand(detL*Dfac[name] - rhs) == 0
    print('   factorisation eq. iii-f1-2-1 confirmed at', name)
    if name == 'v1':
        assert sp.expand(dC - (-(io - 3)*(io + 1 + 2*gC*vC)).subs(PV)) == 0
        print('   lem. iii-f1-2-2 confirmed')
    if name == 's0':
        z = 4*eY*gY**2
        assert sp.expand(dU - (io*(io - 3)*(io**2 - io - 2 - z)).subs(PV)) == 0
        print('   det N_s0(Box^Y) = iota(iota-3)(iota^2-iota-2-z) confirmed')

# lem. iii-f1-2-5: hbar_s0 = -dtbar^2 + B_Y dx^2 is in the kernel of the gauge and of 2 Lbar exactly when B_Y = (2-e)/(4e)
BY = sp.symbols('B_Y')
hs0 = -dtb*dtb.T + BY*spatial(I4)
gauge = delta2(Gb(hs0)) + EU(Gb(hs0))
sol = sp.solve(sp.simplify(gauge[0]*r), BY)
print('B_Y solving the gauge condition:', sol)
assert sp.simplify(sol[0] - (2 - eY)/(4*eY)) == 0
assert sp.simplify(L2(hs0.subs(BY, sol[0]))) == sp.zeros(5)
print('lem. iii-f1-2-5 (scalar type 0) confirmed')
