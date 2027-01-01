#!/usr/bin/env python3.11
"""gkey_1056: the sums under GKEY-1056.md (item 1056/1057, is the g the key?).
k01..k16 on the g itself, k17..k20 on the table of questions. --selftest, --mutants, --print
Words: pattern = one of 16 sign patterns over the 16 open rooms; share = its part in an amount.
numpy, scipy, sympy; one thread; some seconds."""
import os, sys, csv, itertools
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sympy as sp
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(HERE, "..", "GKEY-1056.tsv")
M = {}                                            # mutant switches
def mu(k, good, bad): return bad if M.get(k) else good
ROOMS = list(itertools.product((1, -1), repeat=4))
PATS = list(itertools.product((0, 1), repeat=4))   # which ways are cut
def chi(p, r):
    o = 1
    for a, s in zip(p, r): o *= s if a else 1
    return o
G = (1, 1, 1, 1)
X = sp.symbols('x1:5', real=True)
def lap(f, v=X): return sp.expand(sum(sp.diff(f, t, 2) for t in v))

def k01():
    "g1 = x1x2x3x4 is a true wave (no source) of degree four, nought on each sheet"
    g = X[0]*X[1]*X[2]*mu('k01', X[3], X[2])
    return lap(g) == 0 and all(g.subs(x, 0) == 0 for x in X) and sp.Poly(g, *X).total_degree() == 4
def k02():
    "at the crossing its value and first three slopes are nought; of the 4th only the one taken once each way is left, 1"
    g = X[0]*X[1]*X[2]*X[3]; z = {x: 0 for x in X}; left = []
    for n in range(0, mu('k02', 5, 4)):
        for c in itertools.combinations_with_replacement(range(4), n):
            d = g
            for i in c: d = sp.diff(d, X[i])
            if d.subs(z) != 0: left.append((c, int(d.subs(z))))
    return left == [((0, 1, 2, 3), 1)]
def k03():
    "sixteen patterns; multiplied with one another they never leave the sixteen; the g is all four p's multiplied"
    prod = {tuple((a+b) % 2 for a, b in zip(p, q)) for p in PATS for q in PATS}
    ps = [tuple(int(i == j) for j in range(4)) for i in range(mu('k03', 4, 3))]
    return prod == set(PATS) and all(np.prod([chi(p, r) for p in ps]) == chi(G, r) for r in ROOMS)
def share(a, p): return sum(chi(p, r)*a[r] for r in ROOMS)
def k04():
    "an amount that is alike on the two sides of even ONE sheet has no share in g1 (symbols, all four sheets)"
    ok = True
    for i in range(4):
        a = {r: sp.Symbol('a'+''.join('+' if s > 0 else '-' for s in r)) for r in ROOMS}
        b = {r: a[tuple((1 if j == i else s) for j, s in enumerate(r))] for r in ROOMS}
        if M.get('k04'): b[ROOMS[0]] = sp.Symbol('odd')
        ok &= sp.expand(share(b, G)) == 0
    return ok
def k05():
    "the other fifteen patterns don't tell the g's share: add any t*g, and only that one share moves, by 16 t"
    rng = np.random.default_rng(5); a = {r: int(rng.integers(-9, 9)) for r in ROOMS}; t = 7
    b = {r: a[r] + t*chi(mu('k05', G, (1, 1, 1, 0)), r) for r in ROOMS}
    return [share(b, p) - share(a, p) for p in PATS if p != G] == [0]*15 and share(b, G) - share(a, G) == 16*t
def k06():
    "no size: g1 and the number have the same sign at x and at any L x; so bulks of l = 0.667 nm and 10.607 um have one and the same g"
    rng = np.random.default_rng(6); pts = rng.normal(size=(200, 4))
    f = lambda p: np.prod(p, axis=1) + mu('k06', 0, 1)*0.05
    return all(np.array_equal(np.sign(f(pts)), np.sign(f(pts*L))) for L in (0.667e-3, 10.607, 15903.))
def k07():
    "no hold: with any round weight h(r), g1 has both signs in every ball round the crossing, so neither a valley nor a top there"
    rng = np.random.default_rng(7)
    def both(h, eps):
        p = rng.normal(size=(500, 4)); p *= eps/np.linalg.norm(p, axis=1)[:, None]
        v = h(eps)*np.prod(p, axis=1) + mu('k07', 0, 1)*eps**2
        return v.min() < 0 < v.max()
    return all(both(h, e) for h in (lambda r: 1., lambda r: np.exp(-r*r), lambda r: -1/(1+r)) for e in (1e-3, .1, 1.))
def k08():
    "counter-case: times e^(-r^2) it has 8 valleys, off the sheets, at |x_i| = 1/sqrt 2, one in every other room"
    g = -X[0]*X[1]*X[2]*X[3]*sp.exp(-sum(x**2 for x in X)); n = 0
    H = sp.hessian(g, X); gr = [sp.diff(g, x) for x in X]
    for r in ROOMS:
        at = {x: s/sp.sqrt(2) for x, s in zip(X, r)}
        if all(sp.simplify(q.subs(at)) == 0 for q in gr):
            ev = np.linalg.eigvalsh(np.array(H.subs(at).evalf(), float))
            n += ev.min() > 0
    return n == mu('k08', 8, 16)
# ---- the hill  V = -m2/2 r^2 + b r^4 + c (sum f^4 - r^4/2)
P = sp.symbols('f1:5', real=True); m2, b, c, v = sp.symbols('m2 b c v', positive=True); cc = sp.Symbol('cc', real=True)
def g2(n=4): return sum(p**4 for p in P[:n]) - sp.Rational(3, n+2)*sum(p**2 for p in P[:n])**2
def hill(c_, extra=0):
    r2 = sum(p**2 for p in P); return -m2*r2/2 + b*r2**2 + c_*g2() + extra
def k09():
    "g2 = sum f^4 - r^4/2 is a true wave too; 1/2 on the axes, -1/4 on the diagonals; for three fields 3/5 in place of 1/2, a g as well"
    w = mu('k09', g2(4), g2(4) + P[0]**4)
    ax = g2().subs({P[0]: 1, P[1]: 0, P[2]: 0, P[3]: 0}); di = g2().subs({p: sp.Rational(1, 2) for p in P})
    return lap(w, P) == 0 and lap(g2(3), P[:3]) == 0 and (ax, di) == (sp.Rational(1, 2), -sp.Rational(1, 4))
def rests(cv, bv=1.0, mv=1.0, lean=0.0):
    "valleys of the hill by descent from many starts; V has the lean*f1 term as the broken mirror"
    from scipy.optimize import minimize
    def V(f): r2 = f@f; return -mv*r2/2 + bv*r2*r2 + cv*(np.sum(f**4) - r2*r2/2) + lean*f[0]
    def dV(f): r2 = f@f; g = -mv*f + 4*bv*r2*f + cv*(4*f**3 - 2*r2*f); g = g.copy(); g[0] += lean; return g
    out = {}
    for s in itertools.product((-1, -.03, .02, 1.03), repeat=4):
        if s[0]*s[1]*s[2]*s[3] == 0: continue
        q = minimize(V, np.array(s)*.4 + np.array([.011, -.007, .005, .003]), jac=dV, method='BFGS', options=dict(gtol=1e-9))
        H = np.array([(dV(q.x+e) - dV(q.x-e))/2e-4 for e in 1e-4*np.eye(4)])
        if np.linalg.eigvalsh(H).min() > 1e-3: out[tuple(float(x) for x in np.round(q.x, 3) + 0.0)] = V(q.x)
    return out
def k10():
    "the g's sign: c > 0 gives 16 valleys, one in each room; c < 0 gives 8, each with one field awake"
    a, d = rests(mu('k10', .8, -.3)), rests(-.8)
    return len(a) == 16 and all(min(map(abs, k)) > .1 for k in a) and len(d) == 8 and all(sum(abs(x) > .1 for x in k) == 1 for k in d)
def k11():
    "the floor: the hill has one just if -2b < c < 4b"
    lo = lambda cv: min(1 + cv*sp.Rational(1, 2), 1 - cv*sp.Rational(1, 4))
    w = mu('k11', (-2, 4), (-4, 2))
    return lo(w[0]) == 0 and lo(w[1]) == 0 and lo(sp.Rational(-19, 10)) > 0 and lo(sp.Rational(39, 10)) > 0 and lo(sp.Rational(41, 10)) < 0 and lo(sp.Rational(-21, 10)) < 0
def k12():
    "in a room one wave weighs (squared) 2 m2 and three weigh 8 c v^2; ratio (4b - c)/c; for c < 0 those three run away"
    at = {p: v for p in P}; V = hill(cc); s = sp.solve(sp.diff(V, P[0]).subs(at), m2)[0]
    H = sp.hessian(V, P).subs(at).subs(m2, s)
    ev = {sp.factor(k): n for k, n in H.eigenvals().items()}
    want = {sp.factor(8*cc*v**2): mu('k12', 3, 2), sp.factor(8*(4*b - cc)*v**2): 1}
    return ev == want and sp.simplify(2*s - 8*(4*b-cc)*v**2) == 0
def k13():
    "with every mirror kept all 16 valleys are equally high, whatever c; a lean (a p in the hill) parts them in two sets of 8"
    a = list(rests(.8).values()); d = list(rests(.8, lean=.01).values()) if not M.get('k13') else a
    return np.ptp(a) < 1e-9 and len(d) == 16 and len({round(x, 6) for x in d}) == 2
def sheet(cv, bv=1.0, n=161, L=14.):
    "push of one sheet (field 1 turns, the other three free but alike), v = 1: least of int 1/2 f'^2 + V"
    from scipy.optimize import minimize
    mm = 16*bv - 4*cv
    def V(x, u):
        r2 = x*x + 3*u*u; return -mm*r2/2 + bv*r2*r2 + cv*(x**4 + 3*u**4 - r2*r2/2)
    V0 = V(1., 1.); s = np.linspace(-L/2, L/2, n)*(1/np.sqrt(8*min(cv, 4*bv-cv, 2))); h = s[1]-s[0]
    def E(z):
        x = np.concatenate(([-1], z[:n-2], [1])); u = np.concatenate(([1], z[n-2:], [1]))
        dx, du = np.diff(x)/h, np.diff(u)/h
        e = h*np.sum(.5*dx**2 + 1.5*du**2) + h*np.sum(V(x, u) - V0)
        r2 = x*x+3*u*u
        vx = -mm*x + 4*bv*r2*x + cv*(4*x**3 - 2*r2*x); vu = 3*(-mm*u + 4*bv*r2*u + cv*(4*u**3 - 2*r2*u))
        gx = h*vx; gu = h*vu
        gx[1:-1] += (dx[:-1]-dx[1:]); gu[1:-1] += 3*(du[:-1]-du[1:])
        return e, np.concatenate((gx[1:-1], gu[1:-1]))
    z0 = np.concatenate((np.tanh(s*2)[1:-1], np.ones(n-2)))
    q = minimize(E, z0, jac=True, method='L-BFGS-B', options=dict(maxiter=8000, maxfun=20000, ftol=1e-14, gtol=1e-8))
    return q.fun, q.x[n-2:].max()
def k14():
    "the g's amount sets the sheet's push, and l goes as one over it: push from 0.70 to 2.72 (v = b = 1, the other three moving alike) as c runs 0.1 to 3; at c = 2b the fields don't touch: 4 sqrt(2 c)/3 * v^3"
    t = {cv: sheet(cv)[0] for cv in (.1, .5, 1., 2., 3.)}; k14.t = t
    exact = mu('k14', 4*np.sqrt(4.)/3, 4.)
    return abs(t[2.] - exact) < .01*exact and t[.1] < t[.5] < t[1.] < t[2.] and max(t.values())/min(t.values()) > 2
# ---- the number and the hand
def k15():
    "one turn by itself counts -1, 0 or 1, so four single turns never make 3; two fields that go round three times together do"
    singles = {a*b_*c_*d for a, b_, c_, d in itertools.product((-1, 0, 1), repeat=4)}
    w = np.exp(.7j)*.8                                            # preimages of w under z -> z^3, with the sign of each
    z = [abs(w)**(1/3)*np.exp(1j*(np.angle(w)+2*np.pi*k)/3) for k in range(mu('k15', 3, 2))]
    deg = sum(int(np.sign(abs(3*q*q)**2)) for q in z if abs(q**3-w) < 1e-9)
    return singles == {-1, 0, 1} and deg == 3
def k16():
    "held matter (32 parts, 16 in the hidden ways): for each of the 16 sets of turns just one state is held, its hand is the product of the four signs; the g tells it, no three p's do"
    s0, sx, sy, sz = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])
    def kr(*a):
        o = np.eye(1)
        for q in a: o = np.kron(o, q)
        return o
    gam = []
    for i in range(4): gam += [kr(*[sz]*i, sx, *[s0]*(3-i)), kr(*[sz]*i, sy, *[s0]*(3-i))]
    D, W = gam[0::2], gam[1::2]                                    # 4 slopes, 4 ties; all eight anticommute
    hand = D[0]@D[1]@D[2]@D[3]; hand0 = None; seen = {}
    for s in ROOMS:
        Pj = np.eye(16, dtype=complex)
        for i in range(4): Pj = Pj@(np.eye(16) + s[i]*1j*D[i]@W[i])/2
        if round(np.trace(Pj).real, 9) != 1: return False
        allh = hand@(W[0]@W[1]@W[2]@W[3]); h = np.trace(Pj@allh).real
        seen[s] = round(h, 9)
    sg = seen[ROOMS[0]]
    full = all(seen[s] == sg*np.prod(s[:mu('k16', 4, 3)]) for s in ROOMS) and abs(sg) == 1
    three = any(len({seen[s] for s in ROOMS if tuple(s[j] for j in range(4) if j != i) == q}) == 1 for i in range(4) for q in itertools.product((1, -1), repeat=3))
    return full and not three
def k17():
    "how many numbers a hill of degree four has: 3 if the four are alike (s 2, d 0, g 1); 6 with three alike and ours its own (d 1, g 2); 14 if all unlike (d 3, g 6)"
    out = []
    for grp in (mu('k17', 4, 3), 3, 1):
        perms = [p+tuple(range(grp, 4)) for p in itertools.permutations(range(grp))]
        def inv(d):                                               # even monomials of degree 2d up to the swaps
            ms = [e for e in itertools.product(range(d+1), repeat=4) if sum(e) == d]
            return len({max(tuple(e[i] for i in p) for p in perms) for e in ms})
        out.append((inv(1)+inv(2), inv(1)-1, inv(2)-inv(1)))
    return out == [(3, 0, 1), (6, 1, 2), (14, 3, 6)]
def k18():
    "made in pairs: what is even under a mirror never turns into one single wave that is odd under it, be it a p or the g; two it can"
    ev = (0, 0, 0, 0); add = lambda *p: tuple(sum(q) % 2 for q in zip(*p))
    return all(add(ev, p) != ev for p in PATS if p != ev) and all(add(p, p) == ev for p in PATS) and add(G, mu('k18', G, PATS[1])) == ev
# ---- the table
MARKS = ("answers", "shuts out", "bears", "nothing", "can't tell yet")
def table():
    with open(TSV, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def tally(rows, col): return {m: sum(r[col] == m for r in rows) for m in MARKS}
def k19():
    "the table: one row a question, each mark one of five, a law named wherever the g isn't 'nothing', no double id, kinds of five"
    t = table(); ids = [r['id'] for r in t]
    if M.get('k19'): t[0]['g'] = 'yes'
    return len(ids) == len(set(ids)) and all(r[k] in MARKS for r in t for k in 'gsp') and all((r['which g'] != '-') == (r['g'] != 'nothing') for r in t) \
        and all(r['kind'] in ('yes/no', 'sign or hand', 'count', 'amount', 'doer') for r in t) and all(r['why'] for r in t)
def k20():
    "all 15 givens, 20 other premises, 8 names + PAIRS and 10 demands are met in the table"
    t = table(); got = set()
    for r in t: got |= {x.strip() for x in r['covers'].split(',')}
    want = set("WORLD LAW ROOM GLOW NOLOSS SIDES TURN END THIN LOADED EDGE HEAVY PAIRS TAKER GATHER".split()) \
        | set("THERE NPLANE WEIGHT MATTER STATE QUANT CUT BLANK BEND BELL HIDDEN CARRIERS TIE NMATTER FLASH ASONE FLAT DARK CLASS STEADY".split()) \
        | {"LANDS", "SHARES", "NEAR"} | {f"D{i}" for i in range(1, 11)} | {f"Q{i}" for i in range(1, 12)} | set(mu('k20', [], ['NOTHERE']))
    k20.miss = want - got
    return not k20.miss
def k21():
    "the control: questions where the g speaks and neither s nor p does; where s or p speaks and the g doesn't; and with the readings 1 to 3 alone"
    t = table(); on = lambda r, k: r[k] != 'nothing'
    k21.only = [r['id'] for r in t if on(r, 'g') and not on(r, 's') and not on(r, 'p')]
    k21.not_g = sum((on(r, 's') or on(r, 'p')) and not on(r, 'g') for r in t)
    nr = lambda r, k: any(w[-1] in '123' for w in r['which '+k].split() if w != '-')
    k21.near = {k: sum(nr(r, k) for r in t) for k in 'gsp'}
    k21.near_only = [r['id'] for r in t if nr(r, 'g') and not nr(r, 's') and not nr(r, 'p')]
    return all((r['which '+k] != '-') == on(r, k) for r in t for k in 'gsp') and k21.only == mu('k21', ['3', '41'], ['3']) and k21.near == {'g': 21, 's': 11, 'p': 16} and k21.near_only == ['41', '51', '53']
def k22():
    "the theorem's 31 rows that lean: 23 name a given that the g bears on, 12 without LAW; none has a given that the g answers, so none moves"
    D = '/home/user/Claude-Method-Works/research/warp-drive/docket68/ROWS-998.tsv'
    rows = [r for r in csv.DictReader(open(D, encoding='utf-8'), delimiter='\t') if r['stands'] in ('on named premises', 'computed and theorized')]
    t = table(); m = {}
    for r in t:
        for x in r['covers'].split(','): m.setdefault(x.strip(), set()).add(r['g'])
    b_ = lambda skip: sum(any('bears' in m[p] and p not in skip for p in r['premises'].split()) for r in rows)
    return (len(rows), b_(()), b_(('LAW',))) == mu('k22', (31, 23, 12), (31, 23, 23)) and not any('answers' in m[p] for r in rows for p in r['premises'].split())
def k23():
    "spin over two: a next term as long as the hole's radius asks for such a kind at some hbar c / r: 47; 1.8 GeV"
    r = mu('k23', (4.2e-18, 1.1e-16), (4.2e-17, 1.1e-16)); e = [1.97327e-16/x for x in r]
    return abs(e[0]-47) < .5 and abs(e[1]-1.8) < .05
def k24():
    "swap two fields' names (each now turns along the other's way): the hand of what is held turns, the bare product of the fields doesn't; so the hand goes by the number"
    s0, sx, sy, sz = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])
    def kr(a):
        o = np.eye(1)
        for q in a: o = np.kron(o, q)
        return o
    D = [kr([sz]*i+[sx]+[s0]*(3-i)) for i in range(4)]; W = [kr([sz]*i+[sy]+[s0]*(3-i)) for i in range(4)]
    allh = D[0]@D[1]@D[2]@D[3]@W[0]@W[1]@W[2]@W[3]; out = []
    for pm in itertools.permutations(range(4)):
        Pj = np.eye(16, dtype=complex)
        for i in range(4): Pj = Pj@(np.eye(16) + 1j*D[i]@W[pm[i]])/2
        h = np.trace(Pj@allh).real/np.trace(Pj).real
        out.append((round(h), round(np.linalg.det(np.eye(4)[list(pm)]))))
    return len({a*b_ for a, b_ in out}) == 1 and len({a for a, _ in out}) == mu('k24', 2, 1)
CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20, k21, k22, k23, k24]
def run():
    bad = []
    for f in CHECKS:
        if not f(): bad.append(f.__name__)
    return bad
if __name__ == "__main__":
    if "--mutants" in sys.argv:
        n = 0
        for f in CHECKS:
            M.clear(); M[f.__name__] = 1
            try: caught = not f()
            except Exception: caught = True
            n += caught; print(f.__name__, "caught" if caught else "MISSED")
        M.clear(); print(n, "of", len(CHECKS), "caught"); sys.exit(n != len(CHECKS))
    bad = run()
    for f in CHECKS: print(f.__name__, "FAIL" if f.__name__ in bad else "ok  ", f.__doc__)
    if "--print" in sys.argv:
        print("push of a sheet by c:", {k: round(float(x), 3) for k, x in k14.t.items()})
    if not any(x in bad for x in ('k19',)):
        t = table(); print(len(t), "rows", *[(k, tally(t, k)) for k in 'gsp'], sep='\n'); print('g alone', k21.only, '| s or p and no g', k21.not_g, '| readings 1 to 3', k21.near, 'g alone there', k21.near_only)
    sys.exit(bool(bad))
