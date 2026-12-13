# WP-DN0 derive2.py -- exact symbolic forms (sympy) on N0 for the rotation and Killing terms of (4.1) and J4 (D5):
#
#  (i)  |L_K P|_k^2 (and, through Z = nabla-slash P, a bound of |nabla-slash L_K P|_k) for a symmetric 2-tensor P on N0 whose only nonzero chart components are
#       P_vv(x) and P_vx(x) (the class of Pi and S3 by (3.5)-(3.6)), K = K13 = x1 d3 - x3 d1 restricted to S^3 in the
#       chart x = cos 2theta, (x1, x2) = cos theta (cos phi1, sin phi1), (x3, x4) = sin theta (cos phi2, sin phi2);
#       K14, K23, K24 are K13 composed with phi1 -> phi1 + pi/2 and/or phi2 -> phi2 + pi/2, isometries that fix P, the
#       frame (0.1) and the k-norm; so a bound with |cos|, |sin| <= 1 holds for all four.
#  (ii) |nabla-slash DT|_F^2 = sum_A |D_{f_A} DT|_F^2 (Frobenius k-norm) for the seed's Killing field T = d_v + c d_u.
#
# sqrt(1-x^2) is the symbol Y with Y^2 = 1 - x^2 and dY/dx = -x Y/(1-x^2); frame square roots are symbols squared at the
# end.  Writes gen_k.py (LK2, NZ2, Z2, NDT2); asserts that every coefficient is a polynomial in x after cancellation (bounded on [-1, 1]).
import sympy as sp, os, time

t0 = time.time()
u, v, x, p1, p2 = sp.symbols('u v x p1 p2', real=True)
Rs, us = sp.symbols('Rs us', positive=True)
Y = sp.Symbol('Y', positive=True)
X = [u, v, x, p1, p2]
n = 5


def fR(r): return 1 - 1/r**2
def gU(uu): return 1 - 1/uu**2


Rf = sp.Function('R')(u, v)
W2 = fR(Rf)/(2*gU(u))
g = sp.zeros(n)
g[0, 1] = g[1, 0] = -2*W2
g[2, 2] = Rf**2/(4*(1 - x**2))
g[3, 3] = Rf**2*(1 + x)/2
g[4, 4] = Rf**2*(1 - x)/2
gi = sp.zeros(n)
gi[0, 1] = gi[1, 0] = 1/g[0, 1]
for i in (2, 3, 4):
    gi[i, i] = 1/g[i, i]


def at_half(e):
    reps = {}
    for d in e.atoms(sp.Derivative):
        if d.expr == Rf:
            iv = sum(c for (var, c) in d.variable_count if var == v)
            iu = sum(c for (var, c) in d.variable_count if var == u)
            assert iv + iu == 1
            reps[d] = fR(Rs)/2 if iv == 1 else -fR(Rs)/gU(us)
    return e.xreplace(reps).xreplace({Rf: Rs}).subs(u, us)


Gam = [[[0]*n for _ in range(n)] for _ in range(n)]
for l in range(n):
    for a in range(n):
        for b in range(n):
            e = sum(gi[l, s]*(sp.diff(g[s, a], X[b]) + sp.diff(g[s, b], X[a]) - sp.diff(g[a, b], X[s]))
                    for s in range(n) if gi[l, s] != 0)/2
            Gam[l][a][b] = sp.cancel(at_half(e))
gh = g.applyfunc(lambda e: sp.cancel(at_half(e)))


def ddx(e):
    """d/dx with Y = sqrt(1 - x^2)"""
    return sp.diff(e, x) + sp.diff(e, Y)*(-x*Y/(1 - x**2))


def dX(e, a):
    if a == 2:
        return ddx(e)
    if a in (3, 4):
        return sp.diff(e, X[a])
    return 0                      # tangential derivatives on one sphere only; K has no u, v components or dependence


def red(e):
    """reduce Y^2 -> 1 - x^2 and cancel"""
    e = sp.expand(sp.cancel(sp.together(e)))
    num, den = sp.fraction(sp.together(e))
    num = sp.Poly(sp.expand(num), Y)
    acc = 0
    for (k,), c in num.terms():
        acc += c*(1 - x**2)**(k//2)*Y**(k % 2)
    return sp.cancel(acc/den)


C1, S1, C2, S2 = sp.cos(p1), sp.sin(p1), sp.cos(p2), sp.sin(p2)
Kv = [0, 0, -2*Y*C1*C2, Y/(1 + x)*S1*C2, -Y/(1 - x)*C1*S2]
gam = sp.diag(1/(4*(1 - x**2)), (1 + x)/2, (1 - x)/2)
KY = Kv[2:]
for a in range(3):
    for b in range(3):
        e = sum(KY[c]*dX(gam[a, b], c + 2) + gam[c, b]*dX(KY[c], a + 2) + gam[a, c]*dX(KY[c], b + 2) for c in range(3))
        assert sp.simplify(red(e)) == 0, ('K not Killing', a, b, red(e))
print('K13 Killing on S^3: True', flush=True)
# K13 is the restriction of x1 d3 - x3 d1: check on the embedding x1 = sqrt((1+x)/2) cos p1, x3 = sqrt((1-x)/2) cos p2
emb = [sp.sqrt((1 + x)/2)*C1, sp.sqrt((1 + x)/2)*S1, sp.sqrt((1 - x)/2)*C2, sp.sqrt((1 - x)/2)*S2]
Ysq = sp.sqrt(1 - x**2)
for i, want in enumerate([-emb[2], 0, emb[0], 0]):
    got = sum(Kv[c].subs(Y, Ysq)*sp.diff(emb[i], X[c]) for c in (2, 3, 4))
    for pt in ((sp.Rational(1, 3), sp.Rational(7, 10), sp.Rational(-2, 5)), (sp.Rational(-5, 7), sp.Rational(2, 1), sp.Rational(3, 11))):
        val = (got - want).subs({x: pt[0], p1: pt[1], p2: pt[2]}).evalf(50)
        assert abs(val) < sp.Float('1e-45'), ('K13 embedding', i, val)
print('K13 = x1 d3 - x3 d1 on the embedding: True', flush=True)

Pvv, Pvx = sp.Function('Pvv')(x), sp.Function('Pvx')(x)
P = sp.zeros(n)
P[1, 1] = Pvv
P[1, 2] = P[2, 1] = Pvx
L = sp.zeros(n)
for a in range(n):
    for b in range(a, n):
        e = sum(Kv[c]*dX(P[a, b], c) for c in range(n))
        e += sum(P[c, b]*dX(Kv[c], a) + P[a, c]*dX(Kv[c], b) for c in range(n))
        L[a, b] = L[b, a] = e
DL = {}
for A in (2, 3, 4):
    M = sp.zeros(n)
    for a in range(n):
        for b in range(a, n):
            e = dX(L[a, b], A)
            e -= sum(Gam[c][A][a]*L[c, b] + Gam[c][A][b]*L[a, c] for c in range(n))
            M[a, b] = M[b, a] = e
    DL[A] = M
print('L_K P and D_A L_K P built (%.0f s)' % (time.time() - t0), flush=True)

sc, Om, s1f, s2f = sp.symbols('sc Om s1f s2f', positive=True)
FR = {'E0': {0: sc/(2*Om), 1: 1/(2*sc*Om)}, 'E1': {0: -sc/(2*Om), 1: 1/(2*sc*Om)},
      'fx': {2: 2*Y/Rs}, 'f1': {3: s1f/Rs}, 'f2': {4: s2f/Rs}}
fA = {2: FR['fx'][2], 3: FR['f1'][3], 4: FR['f2'][4]}
QS = {}
for nm in ('Pvv', 'Pvx'):
    for j in range(3):
        QS[(nm, j)] = sp.Symbol('%s_x%d' % (nm, j))
c1s, s1s, c2s, s2s = sp.symbols('c1 s1 c2 s2', real=True)


def to_symbols(e):
    reps = {}
    for d in e.atoms(sp.Derivative):
        reps[d] = QS[(d.expr.func.__name__, d.derivative_count)]
    e = e.xreplace(reps).xreplace({Pvv: QS[('Pvv', 0)], Pvx: QS[('Pvx', 0)]})
    return e.subs({C1: c1s, S1: s1s, C2: c2s, S2: s2s})


def norm2(T):
    tot = 0
    for M_ in FR:
        for N_ in FR:
            val = sum(FR[M_][a]*FR[N_][b]*T[a, b] for a in FR[M_] for b in FR[N_])
            tot += val**2
    return tot


def reduce_form(expr, name):
    """canonical form: {(qa, qb, (eY, ec1, es1, ec2, es2)): coefficient, polynomial in x, rational in (Rs, us)}"""
    expr = sp.expand(to_symbols(sp.together(expr)))
    num, den = sp.fraction(sp.together(expr))
    cU = gU(us)/2
    O2 = fR(Rs)/(2*gU(us))
    poly = sp.Poly(sp.expand(num), sc, Om, s1f, s2f, Y, c1s, s1s, c2s, s2s)
    dpoly = sp.Poly(sp.expand(den), sc, Om, s1f, s2f, Y, c1s, s1s, c2s, s2s)
    assert len(dpoly.terms()) == 1, ('denominator not a monomial', name)
    (dmon, dco), = dpoly.terms()
    acc = {}
    for mon, co in poly.terms():
        e = [m_ - d_ for m_, d_ in zip(mon, dmon)]
        esc, eom, e1, e2, eY, ec1, es1, ec2, es2 = e
        assert esc % 2 == 0 and eom % 2 == 0 and e1 % 2 == 0 and e2 % 2 == 0, (name, e)
        co = co/dco*cU**(esc//2)*O2**(eom//2)*(2/(1 + x))**(e1//2)*(2/(1 - x))**(e2//2)*(1 - x**2)**(eY//2)
        key = (eY % 2, ec1, es1, ec2, es2)
        acc[key] = acc.get(key, 0) + co
    res = {}
    QL = sorted(set(QS.values()), key=lambda q: q.name)
    for key, co in acc.items():
        co = sp.expand(co)
        for ia, qa in enumerate(QL):
            for qb in QL[ia:]:
                cq = co.coeff(qa, 1).coeff(qb, 1) if qa != qb else co.coeff(qa, 2)
                if cq == 0:
                    continue
                cq = sp.factor(sp.cancel(sp.together(cq)))
                if cq == 0:
                    continue
                num_, den_ = sp.fraction(cq)
                assert not den_.has(x), ('%s: x-denominator' % name, qa, qb, key, den_)
                res[(qa.name, qb.name, key)] = cq
    return res


QL6 = sorted(set(QS.values()), key=lambda q: q.name)


def lin_forms(T, fac=1):
    """frame components of fac*T as linear forms {(M, N): {q: coefficient}} (T linear in the inputs P, d_x P, d_x^2 P)"""
    Ts = {}
    for a in range(n):
        for b in range(a, n):
            e = to_symbols(T[a, b]) if T[a, b] != 0 else 0
            co = {q: sp.diff(e, q) for q in QL6 if e != 0 and e.has(q)}
            if e != 0:
                assert sp.simplify(e.xreplace({q: 0 for q in QL6})) == 0
            Ts[(a, b)] = Ts[(b, a)] = co
    out = {}
    for M_ in FR:
        for N_ in FR:
            lin = {}
            for a in FR[M_]:
                for b in FR[N_]:
                    for q, cq in Ts[(a, b)].items():
                        lin[q] = lin.get(q, 0) + FR[M_][a]*FR[N_][b]*fac*cq
            out[(M_, N_)] = lin
    return out


def quad_form(forms_list, name):
    """sum over the given linear forms of |form|^2, reduced pair by pair by reduce_form"""
    res = {}
    pairs = {}
    for forms in forms_list:
        for lin in forms.values():
            ql = sorted(lin, key=lambda q: q.name)
            for ia, qa in enumerate(ql):
                for qb in ql[ia:]:
                    mult = 1 if qa == qb else 2
                    pairs[(qa, qb)] = pairs.get((qa, qb), 0) + mult*lin[qa]*lin[qb]
    for (qa, qb), co in pairs.items():
        part = reduce_form(co*qa*qb, '%s %s %s' % (name, qa, qb))
        for k_, v_ in part.items():
            res[k_] = res.get(k_, 0) + v_
    return {k_: sp.factor(sp.cancel(v_)) for k_, v_ in res.items() if sp.cancel(v_) != 0}


LK2 = quad_form([lin_forms(L)], 'LK2')
print('LK2 terms', len(LK2), '(%.0f s)' % (time.time() - t0), flush=True)
# (i') |nabla-slash L_K Pi| without the trigonometric form (run 1 squared it and did not finish in 95 minutes).
# K is Killing for the seed, so L_K commutes with nabla and with the projection onto the spheres' tangent spaces (K
# preserves the splitting span(d_u, d_v) + TS^3): nabla-slash L_K Pi = L_K Z with Z := nabla Pi restricted to angular
# first slots (chart components Z_{A mn}, Z_{u mn} = Z_{v mn} = 0).  For a covariant tensor,
#   L_K Z = nabla_K Z + Z(nabla K, ., .) + Z(., nabla K, .) + Z(., ., nabla K),
# so |L_K Z|_k <= |K| |nabla-slash Z|_k + 3 ||nabla K|| |Z|_k with |K| <= R_s (K13 = x1 d3 - x3 d1 on the sphere of
# radius R_s) and ||nabla K|| <= 1 + 2 sqrt(c) Om (E0 -> 0; E1 -> (2 sqrt(c) Om/R) K; angular f -> its sphere part,
# norm <= 1, plus -(2 sqrt(c) Om g(f, K)/R) E1).  |Z|_k = |nabla-slash Pi|_k (NABLA2 of gen_n0.py, cross-checked here),
# and |nabla-slash Z|_k^2 is the T^2-invariant quadratic form NZ2 in Pvv_xj, Pvx_xj (j <= 2) written below.
FRS = (sc, Om, s1f, s2f, Y)


def frame_split(e):
    mon, rest = [], e
    for fs in FRS:
        c_, e_ = rest.as_coeff_exponent(fs)
        mon.append(int(e_))
        rest = c_
    assert not rest.has(*FRS), e
    return tuple(mon), rest


def frame_value(mon):
    esc, eom, e1, e2, eY = mon
    assert esc % 2 == 0 and eom % 2 == 0 and e1 % 2 == 0 and e2 % 2 == 0 and eY % 2 == 0, mon
    return (gU(us)/2)**(esc//2)*(fR(Rs)/(2*gU(us)))**(eom//2)*(2/(1 + x))**(e1//2)*(2/(1 - x))**(e2//2)*(1 - x**2)**(eY//2)


Zc = {}
for A in (2, 3, 4):
    for a in range(n):
        for b in range(n):
            e = dX(P[a, b], A)
            e -= sum(Gam[c][A][a]*P[c, b] + Gam[c][A][b]*P[a, c] for c in range(n))
            Zc[(A, a, b)] = e


def Zf(c, a, b):
    return Zc[(c, a, b)] if c in (2, 3, 4) else 0


WZ = {}
for B in (2, 3, 4):
    for A in range(n):
        for a in range(n):
            for b in range(n):
                e = dX(Zf(A, a, b), B) if A in (2, 3, 4) else 0
                e -= sum(Gam[c][B][A]*Zf(c, a, b) + Gam[c][B][a]*Zf(A, c, b) + Gam[c][B][b]*Zf(A, a, c) for c in range(n))
                WZ[(B, A, a, b)] = e


def tensor_quad(get, slots, first_dirs, name):
    """sum over first_dirs B (angular, weight fA[B]) and frame tuples of (fA[B] T(B; e_M1..e_Mslots))^2 -> {(qa, qb): coeff}"""
    QUAD = {}
    frames = list(FR)
    import itertools
    cache = {}
    for B in first_dirs:
        for tup in itertools.product(frames, repeat=slots):
            lin = {}
            for idx in itertools.product(*[list(FR[M_]) for M_ in tup]):
                key = (B,) + idx
                if key not in cache:
                    e = get(B, idx)
                    e = to_symbols(e) if e != 0 else 0
                    co = {q: sp.diff(e, q) for q in QL6 if e != 0 and e.has(q)}
                    if e != 0:
                        assert sp.cancel(e.xreplace({q: 0 for q in QL6})) == 0
                    cache[key] = co
                fm = fA[B] if B is not None else 1
                for M_, i_ in zip(tup, idx):
                    fm = fm*FR[M_][i_]
                mon, fac = frame_split(fm)
                for q, cq in cache[key].items():
                    lin.setdefault(q, {})
                    lin[q][mon] = lin[q].get(mon, 0) + fac*cq
            ql = sorted(lin, key=lambda q: q.name)
            for ia, qa in enumerate(ql):
                for qb in ql[ia:]:
                    mult = 1 if qa == qb else 2
                    acc = QUAD.get((qa.name, qb.name), 0)
                    for ma, ca in lin[qa].items():
                        for mb, cb in lin[qb].items():
                            acc += mult*ca*cb*frame_value(tuple(p_ + r_ for p_, r_ in zip(ma, mb)))
                    QUAD[(qa.name, qb.name)] = acc
        print('  %s direction %s done (%.0f s)' % (name, B, time.time() - t0), flush=True)
    out = {}
    for k_, v_ in QUAD.items():
        co = sp.cancel(sp.together(v_))
        if co == 0:
            continue
        num_, den_ = sp.fraction(co)
        assert not den_.has(x), ('%s: x-denominator' % name, k_, den_)
        out[k_] = co
    return out


Z2 = tensor_quad(lambda B, idx: Zc[(B,) + idx], 2, (2, 3, 4), 'Z2')
print('|Z|^2 = |nabla-slash Pi|^2: %d pairs, all polynomial in x (%.0f s)' % (len(Z2), time.time() - t0), flush=True)
NZ2 = tensor_quad(lambda B, idx: WZ[(B,) + idx], 3, (2, 3, 4), 'NZ2')
print('NZ2 = |nabla-slash Z|^2: %d pairs, all polynomial in x (%.0f s)' % (len(NZ2), time.time() - t0), flush=True)
# cross-check |Z|^2 against gen_n0.py's NABLA2 (derive.py, built independently) on the inputs vv, vx
import importlib.util
_spec = importlib.util.spec_from_file_location('gen_n0', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_n0.py'))
GN = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(GN)
ref = {}
for (qa, qb, q, ex) in GN.NABLA2:
    ca, cb = qa.split('_')[1], qb.split('_')[1]
    if ca not in ('vv', 'vx') or cb not in ('vv', 'vx'):
        continue
    assert q is not None
    key = tuple(sorted(('P' + ca + '_' + qa.split('_')[2], 'P' + cb + '_' + qb.split('_')[2])))
    ref[key] = ref.get(key, 0) + sp.sympify(ex, locals={'Rs': Rs, 'us': us, 'x': x})*x**q
bad = 0
for k_ in set(ref) | set(tuple(sorted(k)) for k in Z2):
    mine = Z2.get(k_, Z2.get((k_[1], k_[0]), 0))
    if sp.simplify(sp.cancel(mine - ref.get(k_, 0))) != 0:
        bad += 1
        print('MISMATCH |Z|^2 vs NABLA2', k_)
print('|Z|^2 against NABLA2 on the inputs vv, vx: %d pairs, %d mismatches' % (len(ref), bad), flush=True)
assert bad == 0

# (ii) D T on N0 and nabla-slash D T
Tvec = [gU(u)/2, sp.Integer(1), sp.Integer(0), sp.Integer(0), sp.Integer(0)]
DT = sp.zeros(n)                     # DT[a, b] = (D_a T)^b on N0
for a in range(n):
    for b in range(n):
        DT[a, b] = sp.cancel(sp.diff(Tvec[b], X[a]).subs(u, us) + sum(Gam[b][a][c]*Tvec[c].subs(u, us) for c in range(n)))
nDT = 0
for A in (2, 3, 4):
    # (D_A DT)^b_a = Gam^b_{A c} DT^c_a - Gam^c_{A a} DT^b_c   (DT depends on u only on N0: d_A DT = 0)
    B = sp.zeros(n)
    for a in range(n):
        for b in range(n):
            B[a, b] = sp.cancel(sum(Gam[b][A][c]*DT[a, c] - Gam[c][A][a]*DT[c, b] for c in range(n)))
    for M_ in FR:
        for N_ in FR:
            val = 0
            for a in FR[M_]:
                for b in range(n):
                    for cc in FR[N_]:
                        val += FR[M_][a]*B[a, b]*gh[b, cc]*FR[N_][cc]
            nDT += (fA[A]*val)**2
nDT = sp.expand(sp.together(nDT))
num, den = sp.fraction(sp.together(nDT))
poly = sp.Poly(sp.expand(num), sc, Om, s1f, s2f, Y)
dpoly = sp.Poly(sp.expand(den), sc, Om, s1f, s2f, Y)
(dmon, dco), = dpoly.terms()
tot = 0
for mon, co in poly.terms():
    e = [m_ - d_ for m_, d_ in zip(mon, dmon)]
    esc, eom, e1, e2, eY = e
    assert esc % 2 == 0 and eom % 2 == 0 and e1 % 2 == 0 and e2 % 2 == 0 and eY % 2 == 0, e
    tot += co/dco*(gU(us)/2)**(esc//2)*(fR(Rs)/(2*gU(us)))**(eom//2)*(2/(1 + x))**(e1//2)*(2/(1 - x))**(e2//2)*(1 - x**2)**(eY//2)
tot = sp.factor(sp.cancel(sp.together(tot)))
assert not sp.fraction(tot)[1].has(x)
print('|nabla-slash DT|_F^2 =', tot, flush=True)
cc_ = gU(us)/2
O2 = fR(Rs)/(2*gU(us))
Ru = -fR(Rs)/gU(us)
lam = (2/Rs**3*Ru)/fR(Rs) - (2/us**3)/gU(us)
kap = 1/us**3 + lam*cc_
beta2 = kap**2*cc_*Ru**2/(O2*Rs**2)
for k in (1, 2, 3, 4, 6, 8, 12):
    if sp.simplify(tot - k*beta2) == 0:
        print('|nabla-slash DT|_F^2 = %d beta^2, beta = kappa sqrt(c) R_u/(Om R)' % k, flush=True)

lines = ['# GENERATED by derive2.py -- do not edit.  On N0, for P with chart components P_vv(x), P_vx(x) only, and K = K13:',
         '# |L_K P|_k^2 = sum coeff * Y^eY * c1^. s1^. c2^. s2^. * qa * qb  (Y = sqrt(1-x^2), coeff polynomial in x over (Rs, us));',
         '# entries (qa, qb, (eY, ec1, es1, ec2, es2), coeff); symbols P<vv|vx>_x<j> = d_x^j P_<..>.',
         '# The bound with |trig| <= 1 and 0 <= Y <= 1 holds for K13, K14, K23, K24.']
lines.append('LK2 = [')
for (a, b, key), co in sorted(LK2.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2])):
    lines.append('  (%r, %r, %r, %r),' % (a, b, key, sp.sstr(co)))
lines.append(']')
lines.append('# NZ2: |nabla-slash Z|_k^2, Z = nabla-slash Pi (first slot angular), entries (qa, qb, x-power, coeff); Z2 = |Z|_k^2.')
lines.append('# |nabla-slash L_K Pi|_k <= R_s sqrt(NZ2) + 3 (1 + 2 sqrt(c) Om) sqrt(Z2).')
for nm, T in (('NZ2', NZ2), ('Z2', Z2)):
    lines.append('%s = [' % nm)
    for (a, b), co in sorted(T.items()):
        num_, den_ = sp.fraction(co)
        for (q,), cq in sp.Poly(sp.expand(num_), x).terms():
            lines.append('  (%r, %r, %d, %r),' % (a, b, q, sp.sstr(sp.cancel(cq/den_))))
    lines.append(']')
lines.append('NDT2 = %r  # |nabla-slash DT|_F^2 (Frobenius k-norm), a function of (Rs, us)' % sp.sstr(tot))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_k.py'), 'w').write('\n'.join(lines) + '\n')
print('wrote gen_k.py (%.0f s)' % (time.time() - t0))
print([l.strip() for l in open('/proc/self/status') if l.startswith('VmHWM')])
