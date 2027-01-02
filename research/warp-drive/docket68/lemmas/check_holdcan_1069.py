#!/usr/bin/env python3
"""Second reader X2 of HOLD36-1069 (B) and CAN36-1069 (D). Own code, k01 to k20.
--selftest (also the plain run), --mutants (one broken copy a check, each must fail), --words (old texts stand once)."""
import json, math, os, sys
from itertools import combinations_with_replacement as cwr
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import kn, k1
D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68/"; HERE = os.path.dirname(os.path.abspath(__file__))
X = math.sqrt(.5); C = 2.99792458e8; G = 6.6743e-11; LP = 1.616255e-35; AL = 1/137.036; BE = 1/1836.15; A0 = 5.29177e-11; RY = 2.17987e-18; MP = 1.67262e-27
near = lambda a, b, t=1e-9: abs(a-b) <= t*max(1, abs(b))

def k01(m=0):
    "a lump's sixteen = its four along times its four off: a slide alone none, a fall one, both two, and the slide lifts the first"
    def six(v, w):
        g = 1/math.sqrt(1-v*v-w*w); U = np.array([g, g*v, 0, 0, g*w, 0, 0, 0]); return np.outer(U[:4], U[4:])
    n = [int((abs(six(*a)) > 1e-12).sum()) for a in ((0, 0), (.5, 0), (0, .5), (.5, .5))]
    r = six(.5, .5); ok = n == [0, 0, 1, 2+m] and near(r[1, 0], .5*r[0, 0]) and r[0, 0] > six(0, .5)[0, 0] and np.linalg.matrix_rank(r) == 1
    return ok, "on at rest, sliding, falling, both: %s" % n

def k02(m=0):
    "a hole, read far off on a shell (five ways, first order): energy and pushes = weight x motion, whatever the shell"
    eta = np.diag([-1., 1, 1, 1, 1]); xs, ws = np.polynomial.legendre.leggauss(10)
    def hb(P, U): s = P@eta@U; return np.outer(U, U)/(P@eta@P+s*s)**(1 if not m else 1.3)
    def shell(U, R):
        t = np.zeros(5)
        for a, wa in zip(xs, ws):
            th = math.pi*(a+1)/2
            for b, wb in zip(xs, ws):
                ph = math.pi*(b+1)/2
                for k in range(12):
                    ps = math.pi*k/6; n = np.array([0, math.sin(th)*math.sin(ph)*math.cos(ps), math.sin(th)*math.sin(ph)*math.sin(ps), math.sin(th)*math.cos(ph), math.cos(th)])
                    d = np.array([(hb(R*n+1e-4*e, U)-hb(R*n-1e-4*e, U))/2e-4 for e in np.eye(5)]); up = (eta@d.reshape(5, -1)).reshape(5, 5, 5); dv = np.einsum('DAD->A', d)
                    w = R**3*math.sin(th)**2*math.sin(ph)*wa*wb
                    for A in range(5): t[A] += w*sum(n[j]*(up[j, A, 0]+eta[A, 0]*dv[j]-up[0, A, j]-eta[A, j]*dv[0]) for j in range(1, 5))
        return t
    n0 = shell(np.array([1., 0, 0, 0, 0]), 3.)[0]; g = 1/math.sqrt(1-.09-.36); U = np.array([g, .3*g, 0, 0, .6*g]); f = [shell(U, R)/n0 for R in (3., 5.)]
    return all(np.allclose(q, U, atol=2e-3) for q in f), "E u: %s" % np.round(f[0], 3)

def k03(m=0):
    "a push with nothing moving: a rope at a slant has in/out x outward on, up to half its pull; so 'just if it doesn't move' is for a free lump"
    t = np.linspace(0, math.pi/2, 91); o = np.sin(t)*np.cos(t); return near(o.max(), .5+m) and o[0] == 0 and abs(o[-1]) < 1e-12, "most %.2f of the pull" % o.max()

def k04(m=0):
    "KEEPS: 'within its width' isn't enough. Start in the middle, go 1.5 r and stop: the sum is under 2r, the plane is off. Exact: |start + sum| <= r"
    bad = ok = 0
    for s0 in np.linspace(-1, 1, 21):
        for s in np.linspace(-2.5, 2.5, 51):
            on = abs(s0+s) <= 1+1e-12; page = abs(s) <= 2+1e-12; mine = abs(s0+(s if not m else 0)) <= 1+1e-12; bad += page != on; ok += mine != on
    return bad > 0 and ok == 0, "the page's rule errs in %d of 1071 cases, all on the one side; the other in none" % bad

def k05(m=0):
    "quiet and together, six cases by one and the same cut, n's plane's own: two part; by marks that the plane moves through three"
    # (speed of hole, speed of plane, together, quiet for an instant only)
    c = {"passes": (.7, 0, 0), "turns at the top": (.1, 0, 0), "held beside": (0, 0, 0), "swings on the tie": (.5, 0, 1), "stands": (0, 0, 1), "both drift": (.1, .1, 1)}
    own = [k for k, (h, p, t) in c.items() if (h == (p if not m else 0)) != bool(t)]; out = [k for k, (h, p, t) in c.items() if (h == 0) != bool(t)]
    return own == ["held beside", "swings on the tie"] and len(out) == 3, "%s; %d" % (own, len(out))

def k06(m=0):
    "time's row and in/out's row among the 36: eight each, one in common, 15 together"
    P = list(cwr(range(8), 2)); k = lambda p: (p[0] > 3)+(p[1] > 3); row = lambda a: [p for p in P if a in p]; cnt = lambda a: [sum(k(p) == j for p in row(a)) for j in range(3)]
    u = set(row(0)) | set(row(4)); return cnt(0) == [4, 4, 0] and cnt(4) == [0, 4, 4] and len(u) == 15+m and set(row(0)) & set(row(4)) == {(0, 4)}, "%s %s, %d" % (cnt(0), cnt(4), len(u))

def k07(m=0):
    "the catch: nothing free has more push than energy. 20,000 drawings; the least is a floor at which all of the help flies off; what stays and sticks never stops it"
    r = np.random.default_rng(1); p = math.sqrt(1/X**2-1); least = 1+p-1/X; worst = 9.
    for _ in range(20000):
        n = r.integers(1, 5); d = r.normal(size=(n, 4)); d /= np.linalg.norm(d, axis=1)[:, None]; b = r.random(n)**.2; e = r.random(n); q = (e*b*d[:, 0]).sum()
        if q > 0: worst = min(worst, 1+e.sum()*p/q-1/X)
    at = 1/X+least-1; stick = [p/(1/X+M) for M in (least, 10, 1e3)]
    return near(least, .5857864, 1e-6) and worst >= least-1e-12 and near(at, p) and min(stick) > (0 if not m else .1), "floor %.3f, all %.2f of it goes; sticking: %s" % (least, at, ["%.1g" % s for s in stick])

def k08(m=0):
    "how wide a thing at depth z0 lies on a plane (own ruler, far off): (1+s^2)^(-7/2) by the wave's own sum; half within 0.84 z0; the whole weight the same at any depth"
    z0 = 30.; f = lambda p: (p*z0)**2*kn(2, p*z0)/2; dens = lambda s: quad(lambda p: p*f(p)*math.sin(p*s*z0)/(s*z0), 1e-9, 1.2, limit=800)[0]
    d = [dens(s) for s in (.2, 1., 2.)]; w = [(1+s*s)**(-3.5 if not m else -3) for s in (.2, 1., 2.)]; ok = all(near(a/d[0], b/w[0], 2e-4) for a, b in zip(d, w))
    n = quad(lambda s: s*s*(1+s*s)**-3.5, 0, np.inf)[0]; h = brentq(lambda S: quad(lambda s: s*s*(1+s*s)**-3.5, 0, S)[0]/n-.5, .1, 5)
    with_plane = [(1e-3*z**2/2)*kn(2, 1e-3*z)/k1(1e-3) for z in (1.01, 1.414, 5, 20)]
    return ok and near(h, .84, .01) and all(near(q, 1, 1e-3) for q in with_plane), "half within %.2f z0; weight far off %s" % (h, np.round(with_plane, 4))

def shell(t, r, z=1.):
    v = 2*t*r/(z*z+t*t+r*r); return (4/(1-v*v)-1)/3/((z*z+(t-r)**2)*(z*z+(t+r)**2))**2
def k09(m=0):
    "a loose thing seen from the plane, own road (an even ball's energy carried over): share within half of light's way after 3, 10, 100; the sum is kept"
    o = []; s = []
    for t in (3., 10., 100.):
        f = lambda r: r*r*shell(t, r); tot = quad(f, 0, t, limit=400, points=[max(0, t-5), t-1])[0]+quad(f, t, t+50, limit=400, points=[t+1, t+5])[0]+quad(f, t+50, 40*t+500, limit=200)[0]; s.append(tot); o.append(quad(f, 0, t/2, limit=200)[0]/tot)
    return near(max(s), min(s), 1e-6) and all(abs(a/b-1) < (.25 if not m else .001) for a, b in zip(o, (.003, 2e-5, 2e-10))), "%s" % ["%.1e" % a for a in o]

def k10(m=0):
    "weight at the spot by our clocks: lost 0; caught 0.71 to 1.00 E, for the hole may swallow part of its own fall; never let go 1.00 E"
    s = np.linspace(0, 1, 11); stay = X*(1+s*(1/X-1)); stay = stay+(.1 if m else 0); return near(stay[0], X) and near(stay[-1], 1), "%.2f to %.2f E; by n's clocks %.2f to %.2f" % (stay[0], stay[-1], stay[0]/X, stay[-1]/X)

def k11(m=0):
    "what it does to a free thing 1 m off while the README leaves (G's times)"
    o = [.5*G*X*w*t*t for w, t in ((117, 9.3e-7), (4.6, 9.4e-4), (117, 3e-7), (4.6, 3.1e-4))]; want = (2.4e-21, 9.6e-17, 2.5e-22, 1.1e-17)
    return all(abs(a/b-1) < (.07 if not m else .001) for a, b in zip(o, want)), "%s m" % ["%.1e" % a for a in o]

def k12(m=0):
    "the count by rank: 1,620; on the plane 150 less 130 = 20; slopes of all 288: with the plane kept 40 stay (its own bend in the bulk), none of them in its ruler; held: 6"
    S8 = list(cwr(range(8), 2)); ix = {(s, c): i for i, (s, c) in enumerate((s, c) for s in S8 for c in range(8))}; rows = []
    for a in range(8):
        for b, c in cwr(range(8), 2):
            if a > 3 and b < 4 and c < 4: continue                 # would bend the plane
            v = np.zeros(288)
            for p, q in ((b, c), (c, b)):                          # x^a += x^b x^c : g_(a p),q
                s = tuple(sorted((a, p))); v[ix[s, q]] += 2 if a == p else 1
                if b == c: break
            rows.append(v)
    R = np.array(rows); rk = np.linalg.matrix_rank(R); own = [ix[s, c] for s in S8 if s[1] < 4 for c in range(4)]; left = 288-rk
    n4 = 10*10-4*20; free_own = np.linalg.matrix_rank(R[:, own])
    return (len(rows), rk, left, free_own, n4, 36*45, 1620-10*15) == (248, 248, 40, 40, 20, 1620, 1470+m), "marks %d reach %d; left %d; own slopes reached %d of 40; 20; unread 1470" % (len(rows), rk, left, free_own)

def k13(m=0):
    "gravity's strength is read off no spot: two hidden ways alike at the plane (value, slope, bend), other room farther in, other strength"
    a = lambda y: math.exp(-y); b = lambda y: math.exp(-y) if y < 1 else math.exp(-1-(2 if not m else 1)*(y-1)); room = [2*quad(lambda y: f(y)**2, 0, 1)[0]+2*quad(lambda y: f(y)**2, 1, 60)[0] for f in (a, b)]
    return all(near(a(y), b(y)) for y in (0, .1, .5)) and room[0]/room[1] > 1.05, "strength there %.3f times as great" % (room[0]/room[1])

def k14(m=0):
    "one number, by my own two lines: gravity goes by the grains' weight squared, growth by one over it; the product has none. Edge over least length; ours"
    def T(firm, w1=.511, w2=1.7):
        d = 1e3*A0**3/MP; y = firm/(RY/A0**3); return math.sqrt(math.pi*d**3*(w1/A0)**2*(w2/A0)**2/(12*AL**5*BE**3*y*y))
    v = [T(f) for f in (3e3, 1e4, 1e3)]; ours = C/(67.4e3/3.0857e22*math.sqrt(.685))/LP
    return all(abs(a/b-1) < (.06 if not m else .001) for a, b in zip(v, (3.4e38, 1.1e38, 1.1e39))) and abs(ours/1.0e61-1) < .05, "%s; ours %.2g" % (["%.2g" % a for a in v], ours)

def k15(m=0):
    "the way down: with growth's SQUARE, weight and warmth by one factor a yes stays a yes; with growth itself a balanced ball turns to a no on the way"
    bad = slip = 0; r = np.random.default_rng(2)
    for _ in range(4000):
        th = r.random(); a = 10**r.uniform(-2, 3); b = a+r.uniform(-1, 1)*(1-th)
        if b < 0 or th+abs(a-b) > 1: continue
        for s in np.linspace(1, 0, 21): bad += s*th+abs(s*a-(s if not m else s*s)*b) > 1+1e-9; slip += s*th+abs(s*a-s*s*b) > 1+1e-9
    return bad == 0 and slip > 0, "noes met: by the root rule %d; by growth itself %d" % (bad, slip)

def k16(m=0):
    "what pulls apart needn't be growth: a wave or a neighbour. Same wall as a length, light's pace over the root of pull per length: 8.7 a second squared is"
    L = C/math.sqrt(8.68); tide = 2*G*1.4*1.989e30/(8.68 if not m else 1); r = tide**(1/3); return abs(L/1.02e8-1) < .01 and abs(r/3.5e6-1) < .03, "%.3g m; a dead star of 1.4 Suns does it from %.2g m" % (L, r)

def k17(m=0):
    "light as a row of the sixteen with a rolled-up way: its value goes by marks, its field doesn't; the ring is 2 least lengths over the root of light's strength"
    S = [(p, c) for p in range(4) for c in range(4)]; rows = []
    for b, c in cwr(range(4), 2): rows.append([float((p, q) in ((b, c), (c, b))) for p, q in S])     # y += x^b x^c : A_p,q
    left = 16-np.linalg.matrix_rank(np.array(rows)); R = 2/math.sqrt(AL); return left == 6+m and near(R, 23.4, 2e-3), "%d numbers of it stay; ring %.1f" % (left, R)

def k18(m=0):
    "the 24 by the record's own table, kept: 1.1 is ours; beside it 1 yes, 1 yes-if, 11 open; 3 noes by light's strength, 7 by pull; and what was laid there"
    R = [l.split("\t") for l in open(D68+"THE24-1031.tsv", encoding="utf8").read().strip().split("\n")][1:]; v = {r[0]: r[5] for r in R}; why = {r[0]: r[14] for r in R}
    late = [p for p in v if "only if laid later" in v[p]]; light = [p for p in v if v[p] == "no" and "STAND" not in why[p]]; pull = [p for p in v if "STAND" in why[p]]; rest = [p for p in v if p not in light+pull]
    P = open(D68+"POSITIONS-1031.tsv", encoding="utf8").read().strip().split("\n"); H = P[0].split("\t"); j = H.index("what is laid there (b)"); bare = [l.split("\t")[0] for l in P[1:] if l.split("\t")[j].startswith("nothing to lay")]
    yes = [p for p in rest if v[p] == "yes"]; cond = [p for p in rest if v[p] == "yes, if"]; op = [p for p in rest if v[p] == "open"]
    return (light == ["2.1", "5.1", "7.1"] and sorted(pull) == ["1.2"]+late and len(late) == 6 and yes == ["1.1", "1.3"] and cond == ["2.2"] and len(op) == 11+m and bare == ["1.1", "1.2", "1.3"]), "light %s; pull %s; open %d; nothing laid at %s" % (light, sorted(pull), len(op), bare)

def k19(m=0):
    "pairs: one move rules a cut, not two skies with a gap. Forty weights on springs: cut, the rule leaves them one state; with a gap the two outsides still hold something in common"
    N = 40; K = np.diag([2.01]*N)-np.diag([1.]*(N-1), 1)-np.diag([1.]*(N-1), -1); w, V = np.linalg.eigh(K); Q = V@np.diag(.5/np.sqrt(w))@V.T; Pp = V@np.diag(.5*np.sqrt(w))@V.T
    def S(I):
        I = np.array(I); n = np.sqrt(np.linalg.eigvals(Q[np.ix_(I, I)]@Pp[np.ix_(I, I)]).real); n = n[n > .5+1e-12]; return float(((n+.5)*np.log2(n+.5)-(n-.5)*np.log2(n-.5)).sum())
    A, B = list(range(18)), list(range(22, 40)); I = (S(A)+S(B)-S(A+B))/2
    return I > (.005 if not m else 5) and abs(S(range(20))-S(range(20, 40))) < 1e-6, "in common over the gap %.3f bit: were each ruled by its own move alone it would be nought" % I

def k20(m=0):
    "the drawer: the eight new moments parse, name only parts that are there, light in and out in three, and say that the hold is asked and not shown"
    t = open(D68+"bulkmap.html", encoding="utf8").read(); j = t.find('"dir":['); dirs, _ = json.JSONDecoder().raw_decode(t[j+6:]); T = json.load(open(os.path.join(HERE, "trip_holdcan_1069.json"), encoding="utf8"))
    lit = [i+1 for i, s in enumerate(T) if any("depth" in k for k in s["on"])]; ok = len(T) == 8 and all(set(k.split(" x ")) <= set(dirs) for s in T for k in s["on"]) and lit == [4, 5, 6+m] and "if " in T[5]["m"]
    return ok, "lit in %s" % lit

CHECKS = [globals()["k%02d" % i] for i in range(1, 21)]
def words():
    f = os.path.join(HERE, "..", "CHECK-HOLDCAN-1069.tsv"); bad = n = 0
    for l in open(f, encoding="utf8").read().strip().split("\n")[1:]:
        c = l.split("\t"); n += 1; p = c[1] if c[1].startswith("/") else D68+c[1]; k = open(p, encoding="utf8").read().count(c[3]); w = len(c) == 6 and k == 1; bad += not w
        if not w: print("row", c[0], c[1], "fields", len(c), "stands", k)
    print("%d rows, %d bad" % (n, bad)); return bad
def main():
    a = sys.argv[1:]; bad = 0
    if "--words" in a: return words()
    for f in CHECKS:
        if "--mutants" in a:
            try: r = f(1)[0]
            except Exception: r = False
            bad += bool(r); print(f.__name__, "SLIPPED" if r else "caught")
        else: r, s = f(); bad += not r; print(f.__name__, "ok   " if r else "FAILS", f.__doc__, "|", s)
    print("%d of %d" % (len(CHECKS)-bad, len(CHECKS))); return bad
if __name__ == "__main__": sys.exit(1 if main() else 0)
