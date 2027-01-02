#!/usr/bin/env python3
"""can36_1069.py -- item 1069, D: what each of gravity's 36 parts does to the CAN at a place. Own code.
  --selftest  c01 to c24     --mutants  24 broken copies, each caught by its own check     --tables  writes ../CAN36-1069.tsv
The nine relations and the drawn places are the record's (law_1031.py, read only, by path); everything else is made here.
python3.11 -B, one thread. Each sum takes one arrangement, held fixed for it. SI units; 'own' = by clocks and rulers on the spot."""
import importlib.util, math, sys
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
import numpy as np
sys.dont_write_bytecode = True
LAWFILE = "/home/user/Claude-Method-Works/research/warp-drive/docket68/lemmas/law_1031.py"
MUT = ""; OUT = {}; _L = {}
G, C, HB, LP = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 1.616255e-35
AL = 1 / 137.035999; HL = 67.4e3 / 3.0857e22 * math.sqrt(.685); ELLS = (.667e-9, 10.607e-6)
CON = ("al", "me", "K", "q", "strong", "dnp", "weak", "far")          # what the law reads of the constants
FAULT = ("LAST", "LIGHT", "WHOLE")


def m(x): return MUT == x


def L():
    if "L" not in _L:
        s = importlib.util.spec_from_file_location("law1031", LAWFILE); _L["L"] = importlib.util.module_from_spec(s); s.loader.exec_module(_L["L"])
    return _L["L"]


def draw(k):
    if k not in _L: _L[k] = L().draw(k)
    return _L[k]


def verdict(k, nm):
    if (k, nm) not in _L: _L[k, nm] = L().law(nm, draw(k))
    return _L[k, nm]


def copy(P, **kw):
    Q = {k: v.copy() for k, v in P.items()}
    for k, v in kw.items(): Q[k][:] = v
    return Q


def best36(P): return copy(P, g=1e-60, H=0, slow=0, n1=0, n3=0, tl=np.inf)     # nothing pulls, nothing grows, no end
def ourcon(P): return copy(P, al=1, me=1, K=1, q=1, strong=1, dnp=0, weak=1, far=1e9)


# ---- 1. what marks can do --------------------------------------------------------------------------------------------------
def table(r, n=8, p=4):
    """a ruler of eight directions in whole numbers over 1: E^T D E with E near one; D one time, seven rooms"""
    E = [[F(int(r.integers(-3, 4)), 7) + (i == j) for j in range(n)] for i in range(n)]; D = [-1] + [1] * 7
    return [[sum(E[k][i] * D[k] * E[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def signs(A):
    """signs of a symmetric table by steps of squares (exact); None if a step is nought"""
    A = [row[:] for row in A]; s = []
    for k in range(len(A)):
        if A[k][k] == 0: return None
        s.append(1 if A[k][k] > 0 else -1)
        for i in range(k + 1, len(A)):
            f = A[i][k] / A[k][k]
            for j in range(k, len(A)): A[i][j] -= f * A[k][j]
    return s


def solve(A, B):
    """A X = B, exact"""
    n = len(A); M = [A[i][:] + B[i][:] for i in range(n)]
    for k in range(n):
        p = next(i for i in range(k, n) if M[i][k] != 0); M[k], M[p] = M[p], M[k]; M[k] = [x / M[k][k] for x in M[k]]
        for i in range(n):
            if i != k: f = M[i][k]; M[i] = [x - f * y for x, y in zip(M[i], M[k])]
    return [row[n:] for row in M]


def c01():
    """all 36 values go to one form by marks that leave the plane where it is, if its own ten have one time and three rooms"""
    r = np.random.default_rng(3); done = tried = bad = 0
    while done < 200 and tried < 4000:
        tried += 1; g = table(r); h = [row[:4] for row in g[:4]]; b = [row[4:] for row in g[:4]]; d = [row[4:] for row in g[4:]]; s = signs(h)
        if s is None or sorted(s) != [-1, 1, 1, 1]: continue
        done += 1; c = solve(h, b)                                              # slide x -> x - c y: off the plane only
        if m("c01"): c = [[2 * x for x in row] for row in c]
        mixed = [[b[i][j] - sum(h[i][k] * c[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
        rest = [[d[i][j] - 2 * sum(c[k][i] * b[k][j] for k in range(4)) + sum(c[k][i] * h[k][l] * c[l][j] for k in range(4) for l in range(4)) for j in range(4)] for i in range(4)]
        t = signs(rest); bad += any(x != 0 for row in mixed for x in row) or t != [1, 1, 1, 1]
    return done == 200 and bad == 0, "%d tables: the sixteen nought, the hidden ten all plus, the plane's own ten untouched; bad %d" % (done, bad)


def rank(rows): return int(np.linalg.matrix_rank(np.array(rows, float), tol=1e-9))


def c02():
    """how many of the 36 values each set of marks reaches"""
    et = np.diag([-1.] + [1.] * 7); iu = np.triu_indices(8)
    def reach(ok):
        R = []
        for i in range(8):
            for j in range(8):
                if ok(i, j): a = np.zeros((8, 8)); a[i, j] = 1; R.append((a.T @ et + et @ a)[iu])
        return len(R), rank(R)
    allm = reach(lambda i, j: True); keep = reach(lambda i, j: not (i >= 4 and j < 4)); point = reach(lambda i, j: j >= 4 if not m("c02") else (j >= 4 and i >= 4))
    OUT["reach"] = (allm, keep, point)
    return (allm, keep, point) == ((64, 36), (48, 36), (32, 26)) , "marks, values reached: all %s; plane kept %s; plane's own clocks and rulers kept, too %s" % (allm, keep, point)


def sym(n): return list(cwr(range(n), 2))


def c03():
    """what is left when values, slopes and second slopes are counted: 1620, 336, 20, 6"""
    def second(n):                                                             # x -> x + q xxx/6: what it puts into d_c d_d g_ab at the spot
        S = sym(n); pos = {s: i for i, s in enumerate(S)}; R = []
        for a in range(n):
            for t in cwr(range(n), 3):
                v = np.zeros(len(S) ** 2)
                for (p, q) in S:
                    for (c, d) in S:
                        x = (a == p) * (tuple(sorted((q, c, d))) == t) + (a == q) * (tuple(sorted((p, c, d))) == t)
                        v[pos[(p, q)] * len(S) + pos[(c, d)]] = x
                R.append(v)
        return len(S) ** 2, len(R), rank(R)
    def first(n, ok=lambda a, t: True):
        S = sym(n); R = []
        for a in range(n):
            for t in S:
                if ok(a, t): R.append([(a == p) * (tuple(sorted((q, c))) == t) + (a == q) * (tuple(sorted((p, c))) == t) for (p, q) in S for c in range(n)])
        return len(S) * n, rank(R)
    f4 = first(4); s4 = second(4); s3 = second(3)
    # held: its line stays the line of its marks (no q^i_00), its rulers don't turn (no odd part of q^i_0j)
    S = sym(4); R = []
    for a in range(4):
        for t in S:
            if a > 0 and t == (0, 0) and not m("c03"): continue
            if a > 0 and t[0] == 0 and t[1] > 0: continue
            R.append([(a == p) * (tuple(sorted((q, c))) == t) + (a == q) * (tuple(sorted((p, c))) == t) for (p, q) in S for c in range(4)])
    for i in range(1, 4):
        for j in range(i, 4):
            v = np.zeros(40)
            for a, t in ((i, (0, j)), (j, (0, i))): v += np.array([(a == p) * (tuple(sorted((q, c))) == t) + (a == q) * (tuple(sorted((p, c))) == t) for (p, q) in S for c in range(4)], float)
            R.append(v)
    held = 40 - rank(R); tot = 36 * (1 + 8 + 36); bends8 = 36 * 36 - 8 * 120
    OUT["left"] = (tot, bends8, s4[0] - s4[2], held)
    return f4 == (40, 40) and s4 == (100, 80, 80) and s3[0] - s3[2] == 6 and held == 6 and tot == 1620 and bends8 == 8 * 8 * 63 // 12, \
        "of %d numbers what falls on the plane feels %d, what is held %d more; in the bulk %d bends" % (tot, s4[0] - s4[2], held, bends8)


def c04():
    """the plane's tilt shows nothing in its own ruler, its bending only by products: R1212 = k11 k22 - k12^2"""
    import sympy as sp
    x, y, k11, k22, k12, a, b = sp.symbols("x y k11 k22 k12 a b"); f = a * x + b * y + (k11 * x * x + k22 * y * y) / 2 + k12 * x * y
    X = (x, y); q = sp.Matrix(2, 2, lambda i, j: int(i == j) + sp.diff(f, X[i]) * sp.diff(f, X[j])); qi = q.inv()
    Ga = lambda l, i, j: sum(qi[l, s] * (sp.diff(q[s, i], X[j]) + sp.diff(q[s, j], X[i]) - sp.diff(q[i, j], X[s])) for s in range(2)) / 2
    R = sum(q[0, l] * (sp.diff(Ga(l, 1, 1), X[0]) - sp.diff(Ga(l, 1, 0), X[1]) + sum(Ga(l, 0, s) * Ga(s, 1, 1) - Ga(l, 1, s) * Ga(s, 1, 0) for s in range(2))) for l in range(2))
    R0 = sp.simplify(R.subs({x: 0, y: 0})); want = (k11 * k22 - k12 ** 2) / (1 + a * a + b * b) * (1 if not m("c04") else 2)
    return sp.simplify(R0 - want) == 0 and sp.simplify(R0.subs({k11: 0, k22: 0, k12: 0})) == 0, "bend %s; a tilt by itself 0" % sp.factor(R0)


def c05():
    """two charges' worth times their distance, both own, for any pace and any three rulers: e^2/4 pi, and no part of the ten in it"""
    import sympy as sp
    N, a1, a2, a3, x, y, z, e, r5 = sp.symbols("N a1 a2 a3 x y z e r5", positive=True); rg = N * a1 * a2 * a3; ci = [rg / (N ** 2 * a ** 2) for a in (a1, a2, a3)]
    A0 = e / (4 * sp.pi * sp.sqrt(ci[0] * ci[1] * ci[2]) * sp.sqrt(x ** 2 / ci[0] + y ** 2 / ci[1] + z ** 2 / ci[2]))
    eq = sp.simplify(sum(c * sp.diff(A0, v, 2) for c, v in zip(ci, (x, y, z)))); r = sp.sqrt(a1 ** 2 * x ** 2 + a2 ** 2 * y ** 2 + a3 ** 2 * z ** 2)
    w = sp.simplify(e * A0 / (N if not m("c05") else 1) * r)
    return eq == 0 and sp.simplify(w - e ** 2 / (4 * sp.pi)) == 0, "own worth x own distance = %s" % w


def c06():
    """steps of a common stretch: light D-4 (none in four), a weight's pull 2, all weights one; so only gravity hears the pace"""
    import sympy as sp
    O = sp.symbols("O", positive=True); out = {}
    for D in (3, 4, 5, 6, 8):
        rg = O ** D; out[D] = sp.simplify(rg * O ** -2 * O ** -2) if not m("c06") else sp.simplify(rg * O ** -2)
    bend = sp.simplify(O ** 4 * O ** -2)
    return out[4] == 1 and out[5] == O and out[3] == 1 / O and bend == O ** 2, "light in 3, 4, 5, 6, 8 directions: %s; gravity %s" % (", ".join(str(v) for v in out.values()), bend)


def c07():
    """gravity from the outside ten: 1/G4 = 1/G8 x room x pace^6 = 2/15 over the four slopes, so G4 = 15/2 G8 k1 k2 k3 k4"""
    k = [F(1), F(2), F(1, 3), F(5)]; prod = math.prod(k); f = math.factorial
    exact = F(16) / prod * F(f(3) * f(1), f(5)) / f(3)                            # s = sum k y; density s^3/3!; integral s^3 (1+s)^-6 = B(4,2)
    s = np.linspace(0, 1, 200001)[:-1]; t = s / (1 - s); num = np.trapezoid(t ** 3 / 6 * (1 + t) ** -(6.0 if not m("c07") else 5.0) / (1 - s) ** 2, s) * 16 / float(prod)
    return exact == F(2, 15) / prod and abs(num / float(exact) - 1) < 1e-4, "room weighed by pace^6 x slopes = %s, by sum %.5f" % (exact * prod, num * float(prod))


def c08():
    """of the hidden ten one number reaches the strength of gravity at first order, the other nine none; of a universe's ten numbers likewise"""
    r = np.random.default_rng(5); A = r.normal(size=(4, 4)); g = A @ A.T + np.eye(4); e = 1e-6; S = sym(4)
    def grad(f): 
        o = []
        for (i, j) in S:
            h = np.zeros((4, 4)); h[i, j] = h[j, i] = e; o.append((f(g + h) - f(g - h)) / 2 / e)
        return np.array(o)
    room = lambda q: math.sqrt(np.linalg.det(q)); d = grad(room); want = np.array([(1 if i == j else 2) * .5 * room(g) * np.linalg.inv(g)[i, j] for i, j in S])
    def strength(t):                                                               # the ten: four slopes k, six cosines between the sheets' arrows; G = 15/2 G8 x slopes x root of the cosines' table
        ks, an = np.exp(t[:4]), t[4:]; c = np.eye(4); c[np.triu_indices(4, 1)] = an; c = c + c.T - np.eye(4)
        return math.prod(ks) * math.sqrt(np.linalg.det(c))
    k1, k2, ph = 1.3, .4, 1.1; th = np.linspace(0, 2 * math.pi, 400001)[:-1]; two = (1 / (k1 * abs(np.cos(th)) + k2 * abs(np.cos(th - ph))) ** 2).mean() * 2 * math.pi     # two sheets at a slant, by plain sum
    t0 = np.zeros(10); dd = np.array([(strength(t0 + 1e-5 * np.eye(10)[i]) - strength(t0 - 1e-5 * np.eye(10)[i])) / 2e-5 for i in range(10)])
    if m("c08"): dd = dd + 1
    OUT["ten"] = dd; free = rank([dd]) == 1 and np.allclose(dd[4:], 0, atol=1e-6) and np.allclose(dd[:4], 1, atol=1e-6) and abs(two * k1 * k2 * math.sin(ph) / 4 - 1) < 1e-6
    return np.allclose(d, want, rtol=1e-5) and free, "gradient one direction of ten; slopes each %.3f, angles %.0e at first order; two slanted sheets by plain sum %.6f" % (dd[0], abs(dd[4:]).max(), two * k1 * k2 * math.sin(ph) / 4)


def c09():
    """where it can fail: light that fills hidden ways goes as 1 over their room; light that is four of the sixteen; 729's tie"""
    lo, hi, blo, bhi = .094, 1.30, .73, 1.21; form = (1 / hi, 1 / lo); act = (1 / bhi, 1 / blo); R = 2 / math.sqrt(AL)
    if m("c09"): R = 1 / math.sqrt(AL)
    import sympy as sp                                                              # light as four of the sixteen: canonical field asks kk^2 phi^2 = 16 pi G; a round's push n/R
    GN, rad = sp.symbols("GN rad", positive=True); e = sp.sqrt(16 * sp.pi * GN) / rad; a = sp.simplify(e ** 2 / (4 * sp.pi))
    OUT["room"] = (form, act, R)
    return sp.simplify(a - 4 * GN / rad ** 2) == 0 and abs(R - 23.41) < .01 and abs(form[0] - .769) < .001 and abs(form[1] - 10.6) < .1, \
        "room of light's ways %.2f to %.1f of ours to stand, %.2f to %.2f to behave; as four of the sixteen its ring is %.1f Planck lengths in radius" % (*form, *act, R)


# ---- 2. windows in the 36's own terms --------------------------------------------------------------------------------------
BODY = dict(w=1.7, wb=.51, rho=1e3, Y=math.sqrt(1e3 * 1e4), Ts=333., T=2.7)


def body_walls(Y=BODY["Y"]):
    left = 1 - BODY["T"] / BODY["Ts"]; tide = 8 * Y * left / (BODY["rho"] * BODY["w"] ** 2)        # half the body, pulled as far as its middle: rho tau L^2/8 = Y
    return tide, Y * left / (math.pi / 6 * G * BODY["rho"] ** 2 * BODY["wb"] ** 2)


def c10():
    """walls by my own two lines against the record's program"""
    tide, g = body_walls(); H = math.sqrt(tide if not m("c10") else 4 * tide); l = L(); rg = l.wall("body", "g", np.geomspace(1, 1e12, 24001))[1]; rh = l.wall("body", "H", np.geomspace(1e-20, 1e6, 52001))[1]
    OUT["walls"] = dict(tide=tide, bend=tide / C ** 2, g=g, glo=body_walls(1e3)[1], ghi=body_walls(1e4)[1], H=H, rg=rg, rh=rh)
    return abs(g / rg - 1) < .02 and abs(H / rh - 1) < .01, "tide %.2f a second squared, bend %.1e a square metre; gravity %.1e (%.1e to %.1e) of ours; growth %.2f, theirs %.2f; gravity theirs %.1e" % (tide, tide / C ** 2, g, body_walls(1e3)[1], body_walls(1e4)[1], H, rh, rg)


def edge_least(Y): t, g = (x / (1 - BODY["T"] / BODY["Ts"]) for x in body_walls(Y)); return C / (math.sqrt(t * g) * LP)


def c11():
    """grains of any weight: gravity and growth count by one number only, the sky's edge in its own least lengths; against the record's program"""
    l = L(); r = np.random.default_rng(11); n = 300; H = 10 ** r.uniform(-2, 7, n); R = edge_least(BODY["Y"]) * 10 ** r.uniform(-1, 1, n); g = (C / (H * LP * R)) ** 2; K = np.geomspace(1e-9, 1e9, 1801); got = np.zeros(n, bool)
    for i in range(n):
        P = l.place(len(K), g=g[i] if not m("c11") else g[i] ** .9, H=H[i], K=K, T=0.); c, a, b = l.shares("body", P, l.numbers(P)); c = 0 * c; got[i] = (l.both_pulls("body", P, a, b) <= 1).any()
    want = R >= edge_least(BODY["Y"]); near = abs(np.log10(R / edge_least(BODY["Y"]))) < .01; OUT["edge"] = (edge_least(1e4), edge_least(BODY["Y"]), edge_least(1e3), C / (HL * LP))
    return (got == want)[~near].all() and (~near).sum() > 250, "edge over least length at least %.1e (firm %.1e, soft %.1e); ours %.1e; %d of %d agree" % (edge_least(BODY["Y"]), edge_least(1e4), edge_least(1e3), C / (HL * LP), (got == want)[~near].sum(), (~near).sum())


def c12():
    """the push has to fit the slopes: how nearly, told by the growth that a body bears; waves; what is held"""
    H2 = body_walls()[0]; fit = [H2 * l * l / (2 * C * C) * (1 if not m("c12") else 1e3) for l in ELLS]; wave = 2 * H2 / (2 * math.pi) ** 2; sl = [x * 9.81 / C ** 2 for x in (.09, 12)]
    OUT["fit"] = fit; OUT["wave"] = wave; OUT["slope"] = sl; heat = 310 * 2 * math.pi * 1.380649e-23 * C / HB; OUT["heat push"] = heat
    return abs(fit[0] / 2.14e-35 - 1) < .02 and abs(fit[1] / 5.4e-27 - 1) < .02 and 7e22 < heat < 8e22, "misfit under %.1e; %.1e of the push; a wave's height x pitch^2 under %.2f; clocks' slope where one stands %.0e to %.0e a metre" % (*fit, wave, *sl)


def c13():
    """how deep plane and grains feel the bulk's bend across a plane's own thickness, and light a bend at all"""
    t = HB * C / (3.4e12 * 1.602176634e-19); d = [t / l for l in ELLS]; least = t / math.log(1.2); bend = body_walls()[0] / C ** 2; comp = 3.8615927e-13
    lit = AL / (90 * math.pi) * 11 * bend * comp ** 2 * (1 if not m("c13") else 1e20); OUT["thick"] = (t, d, least, lit)
    return d[0] < 1e-9 and least < ELLS[0] / 1e8 and lit < 1e-40, "thickness %.1e m: ratios of weights off by %.0e; %.0e at most; bulk's bend radius over %.0e m keeps them within 1.2; light feels the body's greatest bend by %.0e" % (t, *d, least, lit)


# ---- 3. the nine relations, the 24, the drawn ones -------------------------------------------------------------------------
KINDS = ("far", "near", "own"); NM = ("body", "water", "grain", "iron")


def c14():
    """no choice of the 36 mends what the constants forbid, nor what stock or a missing plane forbid; exact by the law, run on 72,000"""
    l = L(); moved = tot = 0; T = {}
    for k in KINDS:
        P = draw(k); B = best36(P) if not m("c14") else copy(best36(P), al=1)
        for nm in NM:
            ok, y, b, _ = verdict(k, nm); ob, yb, bb, _ = l.law(nm, B)
            for c in ("LAST", "LIGHT", "WHOLE", "JOIN", "WAYS", "STOCK"): moved += int((ok[c] != ob[c]).sum()); tot += len(y)
            con = np.all([ok[c] for c in FAULT], 0) & (P["far"] > .84); laid = P["bare"] == 0
            T[k, nm] = dict(yes=int(y.sum()), no=int((~y).sum()), const=int((~y & ~con).sum()), mend=int((yb & ~y).sum()), bare=int((~y & con & ~laid).sum()), fill=int((~yb & con & laid).sum()))
    OUT["tally"] = T; s = all(v["no"] == v["const"] + v["mend"] + v["bare"] + v["fill"] for v in T.values())
    return moved == 0 and s, "%d of %d answers of six relations move; body near: %s" % (moved, tot, T["near", "body"])


def c15():
    """the yeses hang together: shrink weight, growth and warmth together, and a yes never turns to a no; to our own amounts and on"""
    l = L(); bad = n = 0
    for k in KINDS:
        P = draw(k)
        for nm in NM:
            i = np.where(verdict(k, nm)[1])[0]; Q0 = {a: b[i] for a, b in P.items()}
            for s in np.linspace(1, 0, 9)[1:]:
                Q = {a: b.copy() for a, b in Q0.items()}; heat = HB * Q["H"] / (2 * math.pi * 1.380649e-23); T0 = np.maximum(Q["T"], heat)
                Q["g"] = Q["g"] * s + 1e-60; Q["H"] = Q["H"] * math.sqrt(s); Q["n3"] = Q["n3"] / max(s, 1e-30); Q["T"] = T0 * s
                x = Q0["n1"].copy(); Q["n1"] = x * s; Q["n3"] = Q0["n3"] * s
                if m("c15"): Q["T"] = T0 / max(s, .1)
                y = l.law(nm, Q)[0]; good = y["STAND"]; bad += int((~good).sum()); n += len(i)
    return bad == 0, "%d steps, %d noes met" % (n, bad)


def c16():
    """our own yes can be carried to each yes that has our constants by changing only the 36 and the filling; how many there are"""
    l = L(); tot = bad = 0
    for k in ("far", "near"):
        P = ourcon(draw(k))
        for nm in ("body",):
            y = l.law(nm, P)[1]; i = np.where(y)[0]; tot += len(i); free = np.ones(len(i), bool)
            for s in list(np.linspace(0, 1, 25)):                                         # out from ours to none of the three, then up to theirs by one scale
                Q = {a: b[i].copy() for a, b in P.items()}; Q["g"] = Q["g"] * s + 1e-60; Q["H"] = Q["H"] * math.sqrt(s); Q["T"] = np.maximum(Q["T"], HB * P["H"][i] / (2 * math.pi * 1.380649e-23)) * s; Q["n1"] *= s; Q["n3"] *= s
                Q["tl"] = Q["tl"] if not m("c16") else Q["tl"] * 0
                free &= l.law(nm, Q)[1]
            bad += int((~free).sum())
    H = l.place(40, T=2.7 * np.linspace(1, 0, 40), g=np.linspace(1, 1e-9, 40), H=HL * np.sqrt(np.linspace(1, 0, 40))); home = l.law("body", H)[1].all(); OUT["reach yes"] = tot
    return bad == 0 and home, "%d places with our constants where a body stands, %d not reached" % (tot, bad)


def c17():
    """the 24, a body that looks and behaves so, sheets kept: what decides"""
    l = L(); P = l.the24(0); ok, y, b, _ = l.law("body", P); bb = l.law("body", best36(P))[2]; cc = l.law("body", ourcon(P))[2]; names = list(l.P24)
    six = [k for i, k in enumerate(names) if not b[i] and bb[i]]; con = [k for i, k in enumerate(names) if not b[i] and cc[i]]; rest = [k for i, k in enumerate(names) if b[i]]; late = l.law("body", l.the24(2))[2]; lifted = [k for i, k in enumerate(names) if k in six and late[i]]
    if m("c17"): con = con[:2]
    OUT["24"] = (six, con, rest, lifted)
    return six == ["1.2", "2.3", "3.3", "4.3", "6.3", "7.3", "8.3"] and con == ["2.1", "5.1", "7.1"] and len(rest) == 14 and lifted == six[1:], "by the 36: %s; by the constants: %s; neither: %d; a sheet laid later lifts %d" % (" ".join(six), " ".join(con), len(rest), len(lifted))


def c18():
    """down the depth with our constants and nothing else changed: where the yes ends; and with grains chosen as one goes"""
    l = L(); e = np.linspace(.01, 70, 7000); P = l.by_place(l.place(len(e), reg=2, e=e, hist=0, T=.001)); y = l.law("body", P)[1]; end = e[y][-1]; whole = y[:int(y.sum())].all(); top = 0
    for x in np.linspace(40, 60, 401):
        K = np.geomspace(1e-2, 1e8, 600); Q = l.by_place(l.place(len(K), reg=2, e=x, hist=0, T=.001, K=K)); Q["g"][:] = 4 / 3; Q["n1"][:] = 0; Q["n3"][:] = 0      # held softly: bodies draw each other with 4/3 (record)
        if l.law("body", Q)[1].any(): top = x
    if m("c18"): end += 3
    OUT["folds"] = (end, top)
    return whole and 41.4 < end < 42.5 and 50.5 < top < 52.8, "one piece, to %.1f folds; with grains chosen to %.1f" % (end, top)


def c19():
    """two places with the same 36 and the same filling, one yes and one no; two with unlike 36, both yes"""
    l = L(); P = l.place(4, T=.1, q=[1, 2, 1, 1], al=[1, .25, .12, 1], g=[1, 1, 1, 3.7e-44], H=[HL, HL, HL, 0]); y = l.law("body", P)[2]; f = l.law("body", P)[1]
    if m("c19"): f = ~f
    return list(f) == [True, False, True, True] and list(y) == [True, False, False, True], "stands at ours; a(n); light at 0.12; 1.3: %s; behaves, too: %s" % (list(map(bool, f)), list(map(bool, y)))


def c20():
    """if every field comes home: our constants all over. What is left to say no, on the drawn places"""
    l = L(); T = {}
    for k in ("far", "near"):
        P = ourcon(draw(k))
        for nm in ("body", "grain"):
            ok, y, b, _ = l.law(nm, P); laid = P["bare"] == 0; B = l.law(nm, best36(P))[1]
            T[k, nm] = dict(yes=int(y.sum()), no=int((~y).sum()), const=int(sum((~ok[c]).sum() for c in FAULT)), bare=int((~laid).sum()), by36=int((~y & B).sum()), fill=int((~B & laid).sum()))
            T[k, nm]["join"] = int((~ok["JOIN"] & laid).sum())
    if m("c20"): T["near", "body"]["const"] = 1
    OUT["home"] = T
    return all(v["const"] == 0 and v["join"] == 0 and v["no"] == v["bare"] + v["by36"] + v["fill"] for v in T.values()), str({" ".join(k): v for k, v in T.items()})


def c21():
    """the other way round: can the constants mend what the 36 forbid? heavier or lighter grains, all in step, 36 held"""
    l = L(); P = ourcon(draw("near")); ok, y, _, _ = l.law("body", P); i = np.where(~ok["STAND"] & (P["bare"] == 0))[0]; got = np.zeros(len(i), bool)
    for K in np.geomspace(1e-6, 1e14, 81) if not m("c21") else (1.,):
        Q = {a: b[i].copy() for a, b in P.items()}; Q["K"][:] = K; got |= l.law("body", Q)[1]
    OUT["mend"] = (int(got.sum()), len(i))
    return 0 < got.sum() < len(i), "%d of %d" % (got.sum(), len(i))


def c23():
    """PACE and the 36: the warmth that a growing sky has by itself, at each thing's own wall; and what is measured of light's strength and clocks' pace"""
    T = {}
    for nm, H, Ts in (("body", 2.9, 310.), ("water", 8e12, 570.), ("quartz", 5e5, 1500.), ("iron", 2e4, 1043.)): T[nm] = HB * H / (2 * math.pi * 1.380649e-23) / Ts
    ka, kb = 14e-9 + 2 * 11e-9, 7e-8 + 2 * 45e-8; e = 52.8 if not m("c23") else 5e7        # READ, 2010.06620, abstract: (c2/a) da/dPhi = 14(11)e-9, proton over electron 7(45)e-8
    OUT["floor"] = T; OUT["clocks"] = (ka * e, kb * e)
    return max(T.values()) < .02 and ka * e < 3e-6 and kb * e < 6e-5, "floor over the wall's warmth: %s; over 52.8 folds light's strength moves by %.0e at most, the weights' ratio by %.0e" % (", ".join("%s %.0e" % v for v in T.items()), ka * e, kb * e)


def c24():
    """which of the 36 do the forbidding, where the 36 do: the strength of gravity (the outside ten's one number), growth (our ten's bends), or time used up"""
    l = L(); T = {}
    for k in KINDS:
        P = draw(k); ok, y, _, _ = verdict(k, "body"); mend = l.law("body", best36(P))[1] & ~y
        g = l.law("body", copy(P, g=1e-60, n1=0, n3=0))[1]; h = l.law("body", copy(P, H=0, slow=0))[1]; s = l.law("body", copy(P, tl=np.inf))[1]; T[k] = (int((g & mend).sum()), int((h & mend).sum()), int((s & mend).sum()), int((mend & ~g & ~h & ~s).sum()), int(mend.sum()))
    OUT["which"] = T
    if m("c24"): T["near"] = (0,) * 5
    return all(sum(v[:4]) == v[4] and v[4] > 0 for v in T.values()), "strength; growth; time; more than one; all: %s" % T


READS = {"STOCK": ("fill",), "JOIN": ("const",), "WAYS": ("sheet",), "WHOLE": ("const",), "LAST": ("const",), "LIGHT": ("const",), "STAND": ("36", "const", "fill"), "TIME": ("36", "const"), "PACE": ("const", "fill", "36")}


def c22():
    """which relation reads what: shake one kind at a time and see which answers can move"""
    l = L(); P = draw("far"); r = np.random.default_rng(9); n = len(P["al"]); seen = {c: set() for c in READS}; perm = r.permutation(n)
    groups = {"36": ("g", "H", "slow", "n1", "n3", "tl"), "const": CON, "fill": ("T", "N"), "sheet": ("ways", "chg")}
    for nm in ("body", "water"):
        ok, y, b, _ = l.law(nm, P); pc = pace(nm, P)
        for gname, ks in groups.items():
            Q = copy(P)
            for a in ks: Q[a] = P[a][perm]
            ob = l.law(nm, Q)[0]; qc = pace(nm, Q)
            for c in l.CONDS:
                if (ob[c] != ok[c]).any(): seen[c].add(gname)
            if (pc != qc).any(): seen["PACE"].add(gname)
    want = {c: set(v) for c, v in READS.items()}; want["JOIN"] = {"const", "sheet"}; want["STAND"] = {"36", "const", "fill"}
    if m("c22"): want["LAST"].add("36")
    OUT["reads"] = {c: sorted(v) for c, v in seen.items()}
    return seen == want, str({c: "+".join(sorted(v)) for c, v in seen.items()})


def pace(nm, P):
    """PACE's three relations by themselves: light's strength, the electron beside the lightest core, warmth beside a join"""
    l = L(); Q = l.numbers(P); r = l.RM[nm]; return (P["al"] >= r["al"][0]) & (P["al"] <= r["al"][1]) & (P["me"] >= r["me"][0]) & (P["me"] <= r["me"][1]) & (Q["theta"] <= l.pure_readme(r)["td"])


CHECKS = {k: v for k, v in sorted(globals().items()) if len(k) == 3 and k[0] == "c" and k[1:].isdigit()}


def run(names, show=True):
    good = True
    for k in names:
        try: ok, say = CHECKS[k]()
        except Exception as e: ok, say = False, "%s: %s" % (type(e).__name__, e)
        good &= bool(ok)
        if show: print("%-4s %s  %s\n       %s" % (k, "ok " if ok else "BAD", CHECKS[k].__doc__.split("\n")[0], say))
    return good


def tables():
    """the page's table: one row a number"""
    import os
    run(CHECKS, False); o = OUT; W = o["walls"]; R = [("what", "value", "unit", "how sure", "check")]; add = lambda *x: R.append(tuple(str(v) for v in x))
    add("values of the 36 that marks reach: any marks; plane kept; plane's own clocks and rulers kept, too", "; ".join(str(v[1]) for v in o["reach"]), "of 36", "exact", "c01, c02")
    add("numbers up to second slopes; bends in eight directions; felt by what falls on the plane; more felt by what is held", "; ".join(map(str, o["left"])), "numbers", "exact", "c03")
    add("strength of gravity by the outside ten", "15/2 x G8 x four slopes x root of the determinant of the table of six cosines (four thin sheets)", "-", "exact", "c07, c08")
    add("light's strength, own worth x own distance, for any pace and rulers", "e^2/4 pi", "-", "exact", "c05, c06")
    add("a body, grains as ours: pull along its length", "%.2f" % W["tide"], "1/s2, own", "computed", "c10"); add("the same as a bend", "%.1e" % W["bend"], "1/m2, own", "computed", "c10")
    add("a body: gravity at the most; soft, firm flesh", "%.1e; %.1e; %.1e" % (W["g"], W["glo"], W["ghi"]), "of ours", "computed", "c10"); add("a body: misfit of the push at the most", "%.1e; %.1e" % tuple(o["fit"]), "of the push, l = 0.667 nm; 10.607 um", "computed", "c12")
    add("a body of grains of any weight: its sky's edge at the least; firm; soft; ours", "%.1e; %.1e; %.1e; %.1e" % (o["edge"][1], o["edge"][0], o["edge"][2], o["edge"][3]), "own Planck lengths", "computed; the record has 1e38 to 1e39", "c11")
    add("a slow wave: height x pitch squared at the most", "%.2f" % o["wave"], "1/s2", "computed", "c12"); add("slope of clocks where one stands, 0.09 to 12 of our gravity (record)", "%.0e to %.0e" % tuple(o["slope"]), "1/m", "estimate", "c12")
    add("light that fills hidden ways: their room, to stand; to behave", "%.2f to %.1f; %.2f to %.2f" % (*o["room"][0], *o["room"][1]), "of ours", "computed", "c09"); add("light as four of the sixteen: radius of the ring", "%.1f" % o["room"][2], "Planck lengths", "exact, by hand", "c09")
    add("grains across our plane's thickness: ratio of weights moved by the depth's bend", "%.0e; %.0e" % tuple(o["thick"][1]), "l = 0.667 nm; 10.607 um; thickness from 3.4 TeV (record)", "estimate", "c13")
    add("light's strength; weights' ratio, moved at the most over 52.8 folds if our clocks' limit goes on", "%.0e; %.0e" % o["clocks"], "-", "READ 2010.06620, abstract; deduced", "c23")
    for k in KINDS:
        for nm in NM: v = o["tally"][k, nm]; add("drawn, %s, %s: yes; no; no by the constants; a no that the best 36 mend; no plane; warmth or stock" % (k, nm), "%(yes)d; %(no)d; %(const)d; %(mend)d; %(bare)d; %(fill)d" % v, "of 24,000", "exact on the sample", "c14")
    for (k, nm), v in o["home"].items(): add("the same with our constants all over, %s, %s: yes; no; no plane; by the 36; warmth or stock" % (k, nm), "%(yes)d; %(no)d; %(bare)d; %(by36)d; %(fill)d" % v, "of 24,000", "exact on the sample", "c20")
    for k, v in o["which"].items(): add("noes that the best 36 mend, body, %s: by gravity's strength alone; by growth alone; by time alone; more than one; all" % k, "%d; %d; %d; %d; %d" % v, "of 24,000", "exact on the sample", "c24")
    add("noes by the 36 that grains of another weight mend (near, our constants)", "%d; %d" % o["mend"], "of", "computed", "c21"); add("places with our constants where a body stands; not reached from ours by the 36 and the filling alone", "%d; 0" % o["reach yes"], "places", "computed", "c16")
    add("down the depth, kept: our grains; grains chosen, flesh 3e3 Pa", "%.1f; %.1f" % o["folds"], "folds", "computed", "c18")
    for lab, i in (("the 24, body, look and behaviour, kept: no by the 36", 0), ("no by the constants", 1), ("neither", 2), ("noes of the 36 that a sheet laid later lifts", 3)): add(lab, " ".join(o["24"][i]), "positions", "computed", "c17")
    for c, v in o["reads"].items(): add("relation %s reads" % c, "+".join(v), "kinds", "exact on the record's program", "c22")
    f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "CAN36-1069.tsv"); open(f, "w", encoding="utf-8").write("\n".join("\t".join(r) for r in R) + "\n"); print(len(R) - 1, "rows")


def main():
    global MUT
    a = sys.argv[1:]
    if "--tables" in a: tables(); return
    if "--mutants" in a:
        caught = 0
        for k in CHECKS:
            MUT = k; c = not run([k], False); caught += c; print(k, "caught" if c else "NOT CAUGHT")
        MUT = ""; print("%d of %d broken copies caught" % (caught, len(CHECKS))); sys.exit(caught != len(CHECKS))
    if a and a[0] in CHECKS: sys.exit(not run(a))
    g = run(CHECKS); print("all well" if g else "SOMETHING IS WRONG")
    if "--dump" in a: import pprint; pprint.pprint(OUT, width=180)
    sys.exit(not g)


if __name__ == "__main__": main()
