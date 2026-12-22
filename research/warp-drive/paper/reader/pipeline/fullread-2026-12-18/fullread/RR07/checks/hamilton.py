"""RR07 check of (eq:ii-a-2-1) and (eq:ii-a-2-2): Hamilton vector fields in 3b and eb fibre coordinates.

Method: take canonical coordinates (q; p) on T*, a generic function P of the rescaled coordinates,
compute H_P = sum dP/dp_i d/dq_i - dP/dq_i d/dp_i in canonical coordinates, express it in the rescaled
coordinates, and compare with the printed formula, by applying both to each rescaled coordinate function.
The sphere is replaced by one angle w with momentum e; the formulas are linear in the angular block.
"""
import sympy as sp

ok_all = True


def check(name, expr):
    global ok_all
    e = sp.simplify(expr)
    good = (e == 0)
    ok_all &= good
    print(("OK  " if good else "FAIL"), name, "" if good else e)


# ---------- (eq:ii-a-2-1): 3b near K+ cap iota+ -------------------------------------------
# base (t_*, r, w); canonical momenta (T, X, E) with covector T dt_* + X dr + E dw.
# 3b covector: s3 dt_*/r + x3 dr/r + e3 dw  =>  s3 = r T, x3 = r X, e3 = E.
ts, r, w, T, X, E = sp.symbols('t_s r w T X E')
q = (ts, r, w)
pp = (T, X, E)
s3, x3, e3 = r * T, r * X, E
S, Xi, Et = sp.symbols('S Xi Et')   # placeholders for the rescaled fibre coordinates
cc = sp.symbols('c0:6')
Pf = lambda *a: sum(ci * ai for ci, ai in zip(cc, a))
Pexpr = Pf(ts, r, w, s3, x3, e3)


def Hcanon(F, G):
    """H_F G in canonical coordinates"""
    return sum(sp.diff(F, pi) * sp.diff(G, qi) - sp.diff(F, qi) * sp.diff(G, pi) for qi, pi in zip(q, pp))


# derivatives of P w.r.t. its slots, evaluated at the rescaled point
args = (ts, r, w, s3, x3, e3)
slot = [sp.Symbol('a%d' % i) for i in range(6)]
Pslot = Pf(*slot)  # linear: dP(i) = c_i


def dP(i):
    return sp.diff(Pslot, slot[i]).subs(dict(zip(slot, args)))


# printed formula as a derivation in rescaled coordinates (t_*, r, w, s3, x3, e3):
# H = (d_s P) r d_t* + (d_x P)(r d_r + s3 d_s3) + (d_e P) d_w
#     - (r d_t* P) d_s3 - ((r d_r + s3 d_s3) P) d_x3 - (d_w P) d_e3
# where r d_r P means r times the partial derivative in slot 1 (rescaled chart).
coef = {
    'ts': dP(3) * r,
    'r': dP(4) * r,
    'w': dP(5),
    's3': dP(4) * s3 - r * dP(0),
    'x3': -(r * dP(1) + s3 * dP(3)),
    'e3': -dP(2),
}
# apply to each rescaled coordinate function and compare with canonical H_P applied to it
targets = {'ts': ts, 'r': r, 'w': w, 's3': s3, 'x3': x3, 'e3': e3}
for k, fn in targets.items():
    lhs = Hcanon(Pexpr, fn)
    rhs = coef[k]
    check("3b H_p applied to " + k, sp.expand(lhs - rhs))

# ---------- (eq:ii-a-2-2): eb near I+ cap iota+ --------------------------------------------
# base (rho, x, w); canonical momenta (Z, C, E): Z drho + C dx + E dw.
# eb covector: se drho/rho + xe dx/x + ee dw/x  => se = rho Z, xe = x C, ee = x E.
rho, x = sp.symbols('rho x', positive=True)
Z, C = sp.symbols('Z C')
q = (rho, x, w)
pp = (Z, C, E)
se, xe, ee = rho * Z, x * C, x * E
args = (rho, x, w, se, xe, ee)
Pexpr = Pf(*args)


def dP2(i):
    return sp.diff(Pslot, slot[i]).subs(dict(zip(slot, args)))


# printed: H = (d_s P) rho d_rho + (d_x P)(x d_x + ee d_ee) + (d_e P) x d_w
#            - (rho d_rho P) d_se - ((x d_x + ee d_ee) P) d_xe - (x d_w P) d_ee
coef = {
    'rho': dP2(3) * rho,
    'x': dP2(4) * x,
    'w': dP2(5) * x,
    'se': -rho * dP2(0),
    'xe': -(x * dP2(1) + ee * dP2(5)),
    'ee': dP2(4) * ee - x * dP2(2),
}
targets = {'rho': rho, 'x': x, 'w': w, 'se': se, 'xe': xe, 'ee': ee}
for k, fn in targets.items():
    lhs = Hcanon(Pexpr, fn)
    check("eb H_p applied to " + k, sp.expand(lhs - coef[k]))

print("ALL OK" if ok_all else "SOME FAILED")
