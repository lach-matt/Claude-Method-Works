#!/usr/bin/env python3.11
"""Second reader of STAND36-1069 (A) and SHELL36-1069 (C), item 1069. Own code, k01 to k21.
  --selftest : all checks;  --mutants : one broken copy of each, every one has to fail.
numpy, sympy; one process, one thread. k16 and k19 look for the repository above this file or above the start folder."""
import importlib.util, math, os, re, sys
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ.setdefault(_k, "1")
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement as cwr, product
import numpy as np
import sympy as sp

BROKEN, CHECKS = None, []
def V(key, good, bad): return bad if BROKEN == key else good
def check(f): CHECKS.append(f); return f
def repo():
    for start in (os.path.dirname(os.path.abspath(__file__)), os.getcwd()):
        d = start
        while d != "/":
            if os.path.exists(os.path.join(d, "tools", "cypher.py")): return d
            d = os.path.dirname(d)
    raise FileNotFoundError("run from inside the repository")

# ---- A: the four that fell ---------------------------------------------------------------------------
def steps(slopes, gaps):
    "slopes of ln(pace) between sheets that stand `gaps` apart; the log pace at each sheet, 0 at the first"
    h = [Fr(0)]
    for s, g in zip(slopes[1:-1], gaps): h.append(h[-1] + Fr(s) * g)
    outward = all(slopes[i + 1] < slopes[i] for i in range(len(slopes) - 1)); held = slopes[0] > 0 > slopes[-1]
    return outward, held, h
@check
def k01():
    "C19: slopes 2, 1, -2: both sheets push outward, gravity held, the neighbour stronger; slopes 1, 0, -1: two places alike strong"
    a = steps(V("k01", [2, 1, -2], [1, -1, -2]), [1]); b_ = steps([1, 0, -1], [1]); c = steps([1, -1, -2], [1])
    return a[0] and a[1] and a[2][1] > 0 and b_[0] and b_[1] and b_[2] == [0, 0] and c[2][1] < 0, (a[2][1], b_[2])
def ricci(g, X):
    n = len(X); gi = g.inv()
    G = [[[sum(gi[i, l]*(sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l])) for l in range(n))/2
           for k in range(n)] for j in range(n)] for i in range(n)]
    return sp.Matrix(n, n, lambda j, k: sp.simplify(sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) +
           sum(G[i][i][l]*G[l][j][k] - G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n))))
t, x, y, w, r = sp.symbols("t x y w r", positive=True); k, mu, q = sp.symbols("k mu q", positive=True)
@check
def k02():
    "C50: a bent bulk with a hole far inward: weight plus push nought at each spot, light's pace^2 = k^2 - mu/r^4; only its flow r^5 x slope stays, 4 mu"
    f = k**2*r**2 - mu/r**V("k02", 2, 3); g = sp.diag(-f, r**2, r**2, r**2, 1/f); R = ricci(g, [t, x, y, w, r])
    mixed = {sp.simplify(R[i, i]/g[i, i]) for i in range(5)}; p2 = sp.simplify(f/r**2)
    return mixed == {-4*k**2} and sp.simplify(r**5*sp.diff(p2, r) - 4*mu) == 0, (mixed, p2)
@check
def k03():
    "C16: drawn larger keeps the law only where the bulk has no length of its own; a field that sets light's strength is the other case"
    l = sp.symbols("l", positive=True); a, c, phi, F = sp.symbols("a c phi F", positive=True)
    even = k**2*r**2 - mu/r**2; g = sp.diag(-even, r**2, r**2, r**2, 1/even); R = ricci(g, [t, x, y, w, r])
    off = sp.simplify((R + 4*k**2*V("k03", l**2, 1)*g)[0, 0])                 # the law with the same k, shape l^2 g
    light = sp.simplify(sp.exp(-a*(phi + c))*(F*sp.exp(a*c/2))**2 - sp.exp(-a*phi)*F**2)
    return off != 0 and sp.simplify(off.subs(l, 1)) == 0 and light == 0, "strength goes by e^(a c)"
@check
def k04():
    "C10: what falls has v at time x in/out and v^2 at in/out with itself; a strut that only pushes has nought at the first"
    v = Fr(3, 5); u = (1, v); T = lambda a, b_: u[a]*u[b_]; strut = {(0, 0): 1, (0, 1): 0, (1, 1): V("k04", Fr(1, 2), 0)}
    return (T(0, 1), T(1, 1)) == (v, v*v) and strut[(0, 1)] == 0 and strut[(1, 1)] != 0, (T(0, 1), T(1, 1))
# ---- A: E01 ------------------------------------------------------------------------------------------
@check
def k05():
    "E01 asks for held gravity: a bare bent depth has clocks unlike at every hidden place and yet fifteen moves, five with in/out in them"
    X = [t, x, y, w, r]; eta = [-1, 1, 1, 1]; W = sp.exp(-2*k*r); g = sp.diag(*[e*W for e in eta], 1); n = 0
    def kills(K): return all(sp.simplify(sum(K[m]*sp.diff(g[i, j], X[m]) + g[m, j]*sp.diff(K[m], X[i]) + g[i, m]*sp.diff(K[m], X[j]) for m in range(5))) == 0
                             for i in range(5) for j in range(i, 5))
    n += kills([*X[:4], 1/k])                                                    # all lengths along us, and a step down
    sq = sum(e*z**2 for e, z in zip(eta, X))
    for m in range(4):
        K = [2*eta[m]*X[m]*X[i] - (sq + V("k05", 1, 2)*sp.exp(2*k*r)/k**2)*(eta[i]*eta[i] if i == m else 0) for i in range(4)] + [2*eta[m]*X[m]/k]
        n += kills(K)
    return n == 5 and sp.limit(sp.integrate(W, (r, -w, 0)), w, sp.oo) == sp.oo, 10 + n
@check
def k06():
    "no spot has two turns: two turns of three ways about unlike lines make the third; so 0, 1, 2, 3, 4 or 6, and never 5"
    L = [np.array(m, float) for m in ([[0, 0, 0], [0, 0, -1], [0, 1, 0]], [[0, 0, 1], [0, 0, 0], [-1, 0, 0]], [[0, -1, 0], [1, 0, 0], [0, 0, 0]])]
    rng = np.random.default_rng(6); bad = 0
    for _ in range(200):
        a, b_ = (sum(c*m for c, m in zip(rng.normal(size=3), L)) for _ in range(2)); c = a @ b_ - b_ @ a
        bad += np.linalg.matrix_rank(np.array([a.ravel(), b_.ravel(), c.ravel()])) != 3
    spot = {0: [0], 1: [0], 2: [0, 1], 3: V("k06", [0, 1, 3], [0, 1, 2, 3])}
    got = sorted({10 + p + s for p in spot for s in spot[p]})
    return bad == 0 and got == [10, 11, 12, 13, 14, 16], got
@check
def k07():
    "clocks alike at all hidden places and every hidden way closed: fifteen comes, a ball's skin with two rings (3 + 1 + 1)"
    th, ph, a, b_ = sp.symbols("theta phi a b"); X = [th, ph, a, b_]; g = sp.diag(1, sp.sin(th)**2, 1, 1)
    K = [(0, 1, 0, 0), (sp.sin(ph), sp.cos(ph)*sp.cot(th), 0, 0), (sp.cos(ph), -sp.sin(ph)*sp.cot(th), 0, 0), (0, 0, 1, 0), (0, 0, 0, V("k07", 1, sp.sin(a)))]
    ok = all(sp.simplify(sum(v[m]*sp.diff(g[i, j], X[m]) + g[m, j]*sp.diff(v[m], X[i]) + g[i, m]*sp.diff(v[m], X[j]) for m in range(4))) == 0
             for v in K for i in range(4) for j in range(i, 4))
    return ok and 10 + len(K) == 15, 10 + len(K)
@check
def k08():
    "a step that climbs: along e^2A grad f, f grows by the constant e^2A|grad f|^2, so the paths never close and a held room has none (flat example)"
    # pace alike along s, falling along v: the tip of our four into s is a move of the empty room; the room's sum over s is endless
    s, v = sp.symbols("s v"); A = -v**2; f = s; grow = sp.exp(0)*sp.diff(f, s)**2
    endless = sp.integrate(sp.integrate(sp.exp(2*A), (v, -sp.oo, sp.oo)), (s, -w, w))
    return grow == 1 and sp.limit(endless, w, sp.oo) == V("k08", sp.oo, 1), endless
# ---- C: two of the 36 --------------------------------------------------------------------------------
def times(a, b_): return Counter((p, s) for p in range(abs(a[0]-b_[0]), a[0]+b_[0]+1, 2) for s in range(abs(a[1]-b_[1]), a[1]+b_[1]+1, 2))
@check
def k09():
    "11 s, 4 p, 1 d; only d with d holds a g, once"
    K = {"s": (0, 0), "p": (1, 1), "d": (2, 2)}; got = {a + b_: times(K[a], K[b_])[V("k09", (4, 4), (2, 2))] for a, b_ in cwr("spd", 2)}
    return 11 + 4*4 + 9 == 36 and got == dict(ss=0, sp=0, sd=0, pp=0, pd=0, dd=1), got
def law(g, g1, g2):
    "the bend with two marks left, one up and one down, from the shape and its first and second slopes (g1[c,a,b], g2[c,d,a,b])"
    gi = np.linalg.inv(g); n = len(g)
    low = .5*(np.einsum("cbx->bcx", g1) + np.einsum("bcx->bcx", g1) - np.einsum("xbc->bcx", g1)); up = np.einsum("bcx,xy->bcy", low, gi)
    R = .5*(np.einsum("bcad->abcd", g2) + np.einsum("adbc->abcd", g2) - np.einsum("acbd->abcd", g2) - np.einsum("bdac->abcd", g2))
    R = R + np.einsum("bcx,adx->abcd", low, up) - np.einsum("bdx,acx->abcd", low, up)
    return gi @ np.einsum("ac,abcd->bd", gi, R)
def jets(rng): a = rng.normal(size=(8, 8)); return rng.normal(), rng.normal(size=8), a + a.T
def second(parts, bg=None, e2=None):
    "second order of the law in a sum of waves F zz; bg: second slopes of a crooked ground at the spot; e2: how the marks turn there"
    d = np.diag([-1.] + [1.]*7) if bg is None else np.eye(8)
    def at(s):
        g, g1, g2 = d.astype(complex), np.zeros((8,)*3, complex), np.zeros((8,)*4, complex) if bg is None else bg.astype(complex)
        for (F, F1, F2), z in parts:
            zz = np.outer(z, z); g = g + s*F*zz; g1 = g1 + s*np.einsum("c,ab->cab", F1, zz); g2 = g2 + s*np.einsum("cd,ab->cdab", F2, zz)
            if e2 is not None: m = np.einsum("cdab,b,e->cdae", e2, z, z); g2 = g2 + s*F*(m + np.einsum("cdae->cdea", m))
        return law(g, g1, g2)
    h = .05; return (at(h) + at(-h) - 2*at(0))/h**2/2
def null(rng):
    a, b_, c, d = rng.normal(size=4) + 1j*rng.normal(size=4); z = np.zeros(8, complex)
    z[4:] = a*c + b_*d, 1j*(a*c - b_*d), a*d - b_*c, 1j*(a*d + b_*c); return z/np.linalg.norm(z)
@check
def k10():
    "two waves of any run with one null mark z: Einstein's law has no second order; the same two as real waves do act on each other"
    rng = np.random.default_rng(10); z = null(rng); J, K = jets(rng), jets(rng)
    g_part = np.abs(second([(J, z), (K, z)])).max()
    real = np.abs(second([(J, z), (J, V("k10", z.conj(), z))])).max()              # F zz + its mirror = a real wave, as all real waves are
    return abs(z @ z) < 1e-12 and g_part < 1e-9 and real > 1e-2, (g_part, real)
def ground(rng, empty):
    n = 8; A = rng.normal(size=(n,)*4); A = A - A.transpose(1, 0, 2, 3); A = A - A.transpose(0, 1, 3, 2); A = A + A.transpose(2, 3, 0, 1)
    A = (2*A - A.transpose(0, 2, 3, 1) - A.transpose(0, 3, 1, 2))/12; d = np.eye(n); Rc = np.einsum("abad->bd", A)
    if empty:
        kn = lambda h: np.einsum("ac,bd->abcd", h, d) + np.einsum("bd,ac->abcd", h, d) - np.einsum("ad,bc->abcd", h, d) - np.einsum("bc,ad->abcd", h, d)
        A = A - kn(Rc)/(n - 2) + np.trace(Rc)/2/((n - 1)*(n - 2))*kn(d) + .3*kn(d); Rc = np.einsum("abad->bd", A)
    s = np.einsum("acbd->cdab", A) + np.einsum("adbc->cdab", A)
    return -s/3, -s/6, Rc
@check
def k11():
    "the same at a spot of a crooked ground: nought where it is empty, -1/4 F^2 x (stuff's part along z z) where stuff lies: so «never» is «where the bulk is empty»"
    rng = np.random.default_rng(11); z = null(rng); J = jets(rng); bg, e2, Rc = ground(rng, True); a = np.abs(second([(J, z)], bg, e2)).max()
    bg, e2, Rs = ground(rng, False); got = second([(J, z)], bg, e2); want = -V("k11", .25, .5)*J[0]**2*(z @ Rs @ z)*np.outer(z, z)
    return a < 1e-9 and np.abs(Rc - Rc[0, 0]*np.eye(8)).max() < 1e-9 and np.abs(got - want).max() < 1e-9 < np.abs(want).max(), (a, np.abs(want).max())
# ---- C: the pace of four alike sheets ----------------------------------------------------------------
def U(n): a = [[1], [0, 2]]; [a.append([2*(a[-1][i-1] if i else 0) - (a[-2][i] if i < len(a[-2]) else 0) for i in range(len(a[-1]) + 1)]) for _ in range(n)]; return a[n]
def I_(m): return Fr(math.prod(range(m + 1, 1, -2)[1:]) if m > 1 else 1, math.prod(range(m + 2, 0, -2)))   # odd m: int_0^1 x^m sqrt(1-x^2)
def share(n): return sum(Fr(c)*I_(m + 1) for m, c in enumerate(U(n)) if m % 2 == 0)/I_(1)                       # of |cos| in U_n, beside the round part
val = lambda n, c2: sum(Fr(c)*c2**(m//2) for m, c in enumerate(U(n)) if m % 2 == 0)
def part(n, off): return share(n)*(off*val(n, Fr(1, off)) + (4 - off)*val(n, Fr(0)))/4                           # four alike sheets, `off` of them left behind
@check
def k12():
    "pace beside four alike sheets: g over round -2/7, 0, 2/21, 1/7; the d cancels; but finer sets stand beside it: with two sheets left behind they are all there is"
    g = [part(V("k12", 4, 6), o) for o in (1, 2, 3, 4)]; d = [part(2, o) for o in (1, 2, 3, 4)]
    fine = [math.sqrt(o)/(16/(3*math.pi)) - 1 - float(part(4, o)) for o in (1, 2, 3, 4)]
    return g == [Fr(-2, 7), 0, Fr(2, 21), Fr(1, 7)] and not any(d) and abs(fine[1]) > .15 and abs(fine[0]) > .1 and abs(fine[2]) > .07, [round(x_, 3) for x_ in fine]
@check
def k13():
    "the depth alone beside three walls: d -3/5, g -1/7"
    return (share(2)*val(2, Fr(0)), share(4)*val(V("k13", 4, 6), Fr(0))) == (Fr(-3, 5), Fr(-1, 7)), (share(2), share(4))
# ---- C: an atom's dial, and the moves ----------------------------------------------------------------
def three(y_): a, b_, c, d = y_; return np.array([2*(a*c + b_*d), 2*(a*d - b_*c), a*a + b_*b_ - c*c - d*d])            # the atom's three ways
def turn(y_, s): a, b_, c, d = y_; C, S = math.cos(s), math.sin(s); return np.array([C*a - S*b_, S*a + C*b_, C*c - S*d, S*c + C*d])
@check
def k14():
    "«a hill that keeps the dial has no sheet» is too much: (x3^2 - 1)^2 + x1^2 + x2^2 keeps it, and has two low places with a sheet between, each a ring of spots"
    hill = lambda y_: (lambda q_: (q_[2]**2 - V("k14", 1, 0))**2 + q_[0]**2 + q_[1]**2)(three(y_)); rng = np.random.default_rng(14)
    keeps = max(abs(hill(turn(y_, s)) - hill(y_)) for y_ in rng.normal(size=(50, 4)) for s in (.3, 1.1))
    low = hill((1, 0, 0, 0)) + hill((0, 0, 1, 0)) + hill((0, 1, 0, 0)); ways = [[math.cos(s)*np.array([1, 0, 0, 0]) + math.sin(s)*np.array([0, 0, math.cos(p), math.sin(p)]) for s in np.linspace(0, math.pi/2, 91)] for p in np.linspace(0, 6.28, 25)]
    return keeps < 1e-9 and low < 1e-12 and min(max(hill(y_) for y_ in way) for way in ways) >= .999, (keeps, low)
@check
def k15():
    "our sixteen lone low spots can't keep it: a quarter turn of the dial moves each, and ties them in four rings of four"
    spots = list(product((1, -1), repeat=4)); f = lambda a: (-a[1], a[0], -a[3], a[2]) if BROKEN != "k15" else a
    rings = {frozenset((a, f(a), f(f(a)), f(f(f(a))))) for a in spots}
    return all(f(a) != a for a in spots) and sorted(map(len, rings)) == [4]*4, len(rings)
def cypher():
    p = os.path.join(repo(), "tools", "cypher.py"); s = importlib.util.spec_from_file_location("cypher_x1", p); m = importlib.util.module_from_spec(s); sys.modules["cypher_x1"] = m; s.loader.exec_module(m); return m
def span(W, b_): top = {"s": 2, "p": W, "d": W - 6, "f": W - 16, "g": W - 30}[b_]; n = {"s": 2, "p": 6, "d": 10, "f": 14, "g": 18}[b_]; return range(top - n + 1, top + 1)
def chart(W, rows): return [(i + 1, c) for i, bl in enumerate(rows) for b_ in bl for c in (span(W, b_) if b_ != "h" else (1, W))]
@check
def k16():
    "gaps by cypher.py's closure: 18 columns 36 (to 120: 52); 32: 106, 136; 50: 232, 280"
    m = cypher(); a = ["h", "sp", "sp", "sdp", "sdp", "sdp", "sdp"]; f = a[:5] + ["sfdp"]*2; E = lambda W, rows: len(m.op_order(m.Index("t", ["period", "column"], chart(W, rows)), {})[0]) - len(chart(W, rows))
    got = [E(18, a), E(18, a + ["s"]), E(32, f), E(32, f + ["s"]), E(50, f + ["sgfdp"]), E(50, f + ["sgfdp", V("k16", "s", "sp")])]
    return got == [36, 52, 106, 136, 232, 280], got
@check
def k17():
    "«none comes» overlooks one: 25 of the table's 36 gaps are shut and 11 not, and gravity's 36 are 11 that don't turn and 25 that do; made unlike: 5 + 10 + 10 against 16 + 9"
    shut = [6 - 1, 10, 10]; turning = [V("k17", 16, 15), 9]
    return sum(shut) == sum(turning) == 25 and 36 - 25 == 10 + 1 == 11 and sorted(shut) != sorted(turning), (shut, turning)
@check
def k18():
    "36 moves: in an atom's letters 4 up a shell, 4 down, 8 stay, 20 off; as turns of four ways 9 stay, 27 go by two or stay; the nine sums: 36 - 27"
    L = [(1, 1)]*2 + [(1, -1)]*2 + [(-1, -1)]*2 + [(-1, 1)]*2; c = Counter((a[0] + b_[0], a[1] + b_[1]) for a, b_ in cwr(L, 2))
    rng = np.random.default_rng(18); p = rng.normal(size=(4, 8)); rows = [np.eye(8).ravel()]
    for i in range(4):
        for a in range(8): d = np.zeros((4, 8)); d[i, a] = 1; rows.append((p.T @ d + d.T @ p).ravel())
    fill = np.linalg.matrix_rank(np.array(rows)) - V("k18", 0, 1)
    return (c[(2, 0)], c[(-2, 0)], c[(0, 0)], 36 - c[(2, 0)] - c[(-2, 0)] - c[(0, 0)]) == (4, 4, 8, 20) and 36 - fill == 9 and 3*9 + 3 + 6 == 36, (dict(c), fill)
# ---- A: does the theorem speak of the 36? ------------------------------------------------------------
@check
def k19():
    "the statement, its givens, its rows and signs: no word of the 36 or the sixteen; one row, B9, stands in eight directions; the signs know 4 or 5; WORLD says «more axes … One of them»"
    d = os.path.join(repo(), "research", "warp-drive", "docket68"); T = {n: open(os.path.join(d, n), encoding="utf8").read() for n in ("STATEMENT-998.md", "PREMISES-998.tsv", "ROWS-998.tsv", "SIGNS-998.md")}
    pat = re.compile(r"\b(36|thirty-six) (parts|moves|numbers)|sixteen (parts|passages)|eight directions|outside four|hidden four" + V("k19", "", "|Space has more axes")); hits = {n: len(pat.findall(s)) for n, s in T.items()}
    flat = " ".join(T["PREMISES-998.tsv"].split()); b9 = [l.split("\t")[0] for l in T["ROWS-998.tsv"].split("\n") if pat.search(l)]
    return b9 == ["B9"] and sum(hits.values()) == 1 and "number of directions (4 or 5)" in T["SIGNS-998.md"] and "Space has more axes than those we walk along. One of them, in and out," in flat, hits
@check
def k20():
    "parts with m hidden ways: 1: 15 and 4; 2: 21 and 8; 4: 36 and 16: what the givens *use* is the first, what they *say* is «more», what M set (610) is the last"
    f = lambda m: ((4 + m)*(5 + m)//2, 4*m); return [f(m) for m in (1, 2, V("k20", 4, 3))] == [(15, 4), (21, 8), (36, 16)], [f(m) for m in range(5)]

@check
def k21():
    "where stuff lies: its push along z z is a sum of z_a^2 over the sheets there; four alike give z.z = 0, none give 0; so the law reads the g at the 64 places with one to three sheets at the most, never at ours"
    rng = np.random.default_rng(21); z = null(rng)[4:]; on = Counter()
    for p in product((-1, 0, 1), repeat=4):
        push = sum(z[a]**2 for a in range(4) if p[a] == V("k21", 0, 1)) + 0j; on[(sum(c == 0 for c in p), bool(abs(push) > 1e-9))] += 1
    return on == {(0, False): 16, (1, True): 32, (2, True): 24, (3, True): 8, (4, False): 1}, dict(on)

def run(quiet=False):
    bad = []
    for f in CHECKS:
        try: ok, got = f()
        except Exception as ex: ok, got = False, repr(ex)[:100]
        if not quiet: print("ok  " if ok else "FAIL", f.__name__, f.__doc__, "|", got)
        if not ok: bad.append(f.__name__)
    return bad
if __name__ == "__main__":
    if "--mutants" in sys.argv:
        caught = 0
        for f in CHECKS:
            BROKEN = f.__name__
            try: ok = f()[0]
            except Exception: ok = False
            caught += not ok; print(f.__name__, "NOT CAUGHT" if ok else "caught")
        print(f"{caught} of {len(CHECKS)} broken copies caught"); sys.exit(caught != len(CHECKS))
    bad = run(); print(f"{len(CHECKS) - len(bad)} of {len(CHECKS)}"); sys.exit(bool(bad))
