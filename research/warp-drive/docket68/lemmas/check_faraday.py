#!/usr/bin/env python3
"""Second reader of the three pages of item 1038 (FARADAY-1038, MAGOPEN-1038, INDUCTION-1038).  Own code, nothing taken from theirs.

Units where none are told: the hole's radius 1, light's pace 1; a beat is light's time over the radius.  Along our plane
f = 1 - 1/r^2.  Pairs: l = 0.667 nm (an example); 10.607 um; a body of 2.5e28 bits.
exact: k01, k02 (first order), k05, k09      computed: k02 (the push), k08      estimate: k03, k04, k06, k07
--selftest   --mutants   --words   --lean      (no argument: all four; seconds)
"""
import csv, glob, math, os, subprocess, sys, tempfile
from fractions import Fraction as Fr

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = os.path.dirname(HERE)
REC = next((p for p in [os.path.dirname(HERE)] + glob.glob("/home/user/*/research/warp-drive/docket68") if os.path.isfile(os.path.join(p, "PREMISES-998.tsv"))), TOP)
PI = math.pi
BASE = dict(c=299792458.0, G=6.6743e-11, hb=1.054571817e-34, e=1.602176634e-19, ell=(0.667e-9, 10.607e-6), bits=2.5e28,
            least=((52400, 75600), (10500, 15100)), most=(3.5e9, 1.3e8), write=(14e-3, 2.8), glow=4.0, f=2, ia=(92.0, 126.0),
            coul=0.25, edge=2.0, fade=3.15, stress=1.0, inner=1.0, push=2.0)
# least, most, write: READ EMLINES-1020.md, CHARGEREADME-1033.md.   ia: one over light's strength at the field's own scale:
# 0.667 nm hypercharge's, run with the known kinds from 98.4 at 91 GeV; 10.607 um light's own, for 7.5e19 to 1.1e20 T lie at or
# under 1.1e20 T, where the weak force begins to let go (READ 1203.5963, p. 1).


def near(a, b, t):
    return abs(a - b) <= t * abs(b)


def body(C, i):
    l = C["ell"][i]
    r = (2 * C["bits"] * math.log(2) / PI**2 * C["hb"] * C["G"] / C["c"]**3 * l) ** (1 / 3)
    E = 3 * PI * C["c"]**4 * r * r / (8 * C["G"] * l)
    return dict(l=l, r=r, E=E, beat=r / C["c"], T=C["hb"] * C["c"] / (2 * PI * r))


def simpson(g, a, b, n=4000):
    h = (b - a) / n
    return h / 3 * (g(a) + g(b) + 4 * sum(g(a + (2 * k + 1) * h) for k in range(n // 2)) + 2 * sum(g(a + 2 * k * h) for k in range(1, n // 2)))


# ---- 1. lines that run through, against net ones
def holds(C):
    """pull back for a small shift z of the plane, by the field's own weight on the bent plane psi = z/r; u = 1/r"""
    # the bent plane changes the field's weight by (p psi'^2 + q psi^2)/2; multiplied out with psi = 1/r and integrated by parts
    def dens(p, q):
        def g(u):
            r, h = 1 / u, 1e-5
            P = lambda s: p(s) * (-1 / s**2)
            return (1 / r) * (-(P(r * (1 + h)) - P(r * (1 - h))) / (2 * h * r) + q(r) / r) * r * r
        return simpson(g, 1e-3, 1.0, 2000) + 1e-3 * g(1e-3)
    f = lambda r: 1 - 1 / r ** C["f"]
    g, dg = (lambda r: r * r + 1), (lambda r: 2 * r)
    th = dens(lambda r: 2 * PI / 3 * (f(r) * g(r)**2 - r * r * dg(r)**2 * f(r)**2 / 2), lambda r: 2 * PI / 3 * 2 * g(r)**2 / r**2)
    net = dens(lambda r: 2 * PI * f(r), lambda r: 4 * PI / r**2)
    return th, net


def k01(C):
    th, net = holds(C)
    q = math.sqrt(th / net)
    ok = near(th, 224 * PI / 45, 1e-3) and near(net, 8 * PI / 5, 1e-3) and near(q, 1.7638, 1e-3)
    return ok, "through: %.3f b0^2 (224 pi/45 = %.3f), net: %.3f b^2 (8 pi/5); as strong as net lines %.3f times as dense; crossings %.3f" % (
        th, 224 * PI / 45, net, q, 1 / q)


# ---- 2. kept up, then taken away
def bare(ph, C, R=200.0):
    """a bare thin plane across the hole, smooth at the edge at angle ph: far height A and the push B off it (Z = A + B/distance)"""
    n = C["f"]
    def rhs(r, y):
        p, P = y
        K, ff = r * r * math.cos(p)**2, (1 - 1 / r**n) * r * r
        q = P / math.sqrt(max(K * K * ff * ff - P * P * ff, 1e-300))
        return [q, -2 * r * r * math.cos(p) * math.sin(p) * math.sqrt(1 + ff * q * q)]
    e, s2 = 1e-6, math.sin(2 * ph)
    s = solve_ivp(rhs, (1 + e, R), [ph - e * s2 / (n * math.cos(ph)**2), -s2 * e], rtol=1e-11, atol=1e-14, method="DOP853", dense_output=True)
    r = np.array([R / 8, R / 4, R / 2, R])
    p = s.sol(r)[0]
    Z, rho = r * np.sin(p), r * np.cos(p)
    return np.linalg.lstsq(np.array([rho**0, 1 / rho, 1 / rho**3]).T, Z, rcond=None)[0][:2]


def k02(C):
    a, b = zip(*[bare(x, C) for x in (0.05, 0.1)])
    c3 = (b[0] / a[0]**3 * a[1]**2 - b[1] / a[1]**3 * a[0]**2) / (a[1]**2 - a[0]**2)
    lin = b[0] / a[0]
    hill = (8 * PI / 5)**2 / (4 * 4 * PI * c3)                       # height of the rim of the hollow, over b^4
    ok = abs(lin) < 2e-3 and near(c3, 4 / 15, 5e-3) and near(hill, 3 * PI / 5, 5e-3)
    return ok, "no push at first order (%.1e of the shift), then %.4f z^3 (4/15 = %.4f); hollow %.3f b^4 (the record's 12 pi/5 e^2 = %.3f)" % (
        lin, c3, 4 / 15, hill, 3 * PI / 5)


def slip(C, i):
    h = body(C, i)
    v = math.sqrt(h["T"] / h["E"])
    kap = 8 / PI * 4 / 15 * h["r"] / h["l"]                          # the bare plane's push on the hole's weight, per beat^2
    run = quad(lambda u: 1 / math.sqrt(1 + u**4), 0, np.inf)[0]
    return h, v, run / (math.sqrt(v) * (kap / C["push"])**0.25), 1 / v


def k03(C):
    say, got = [], []
    for i in (0, 1):
        h, v, n, free = slip(C, i)
        lines = C["fade"] * math.log(C["least"][i][1])
        bits = C["glow"] * n
        got.append((n * h["beat"], free * h["beat"], lines, bits / C["bits"], n * h["beat"] / C["write"][i]))
        say.append("lines gone in %.0f beats; off our plane after %.0e beats = %.0e s (if nothing pushed %.0e s); %.0e bits glow out meanwhile, %.0e of the README" % (
            lines, n, got[i][0], got[i][1], bits, got[i][3]))
    ok = near(got[0][0], 8e-17, 0.2) and near(got[1][0], 1e-14, 0.2) and got[0][1] < 1e-11 and 20 < got[0][2] < 60 and max(g[3] for g in got) < 1e-16 \
        and max(g[4] for g in got) < 1e-12
    return ok, " | ".join(say)


def k04(C):
    say, ok = [], True
    for i in (0, 1):
        h = body(C, i)
        lb = h["l"] / C["c"]
        t = lambda k: lb * math.sqrt(math.exp(2 * k) - 1)
        own = lambda k: quad(lambda s: 1 / (1 + s * s), 0, math.sqrt(math.exp(2 * k) - 1), limit=400)[0] * lb
        lost = C["glow"] * PI / 2 * lb / h["beat"] / C["bits"]       # as if it glowed along a plane all the way: far too much
        ok &= own(8) < PI / 2 * lb * 1.0001 and lost < 1e-16 and near(t(1), math.sqrt(math.e**2 - 1) * lb, 1e-12)
        ok &= near(PI / 2 * lb, (3.5e-18, 5.6e-14)[i], 0.02)
        say.append("1, 10, 35, 50 folds deep after %.0e, %.0e, %.0e, %.0e s of ours; never over %.1e s of its own; %.0e of the README lost on the way; "
                   "it meets a plane at rest there e^k times as heavy as at rest" % (t(1), t(10), t(35), t(50), PI / 2 * lb, lost))
    return ok, " | ".join(say)


# ---- 3. the hole's answer
def row(L, n=2, light=0):
    """powers of r in the still field of L lobes, top one first; ends (True) before the answer's own power or not"""
    top = L + 1
    s, a, out = top, Fr(1), [(top, Fr(1))]
    for _ in range(60):
        b = a * s * (s - 1 - n) if light == 0 else a * s * (s - n)   # what the hole's pull hands down
        if b == 0:
            return out, True
        s -= n
        d = s * (s - 1) - L * (L + 1) if light == 0 else s * s - top * top
        if d == 0:
            return out + [(s, b)], False                             # it falls on the answer's own power: a logarithm
        a = b / d
        out.append((s, a))
    return out, False


def k05(C):
    n = C["f"]
    plane = [row(L, n) for L in range(1, 61)]
    ok = all(e and p[-1][0] in (0, 3) and p[-1][0] > -L for L, (p, e) in enumerate(plane, 1))
    other = row(1, 3)[1]                                             # a hole of another law: the row doesn't end
    bulk = [row(L, n, 1) for L in range(1, 9)]
    ok &= not other and [e for _, e in bulk] == [L % 2 == 1 for L in range(1, 9)]
    a = bulk[1][0][-1][1] / (2 * 3)                                  # two lobes: weight of the logarithm
    return ok and abs(a) == Fr(3, 128), "1 to 60 lobes: each row ends at r^0 or r^3; light of the bulk: ends for 1, 3, 5, 7 lobes, not for 2, 4, 6, 8; two lobes %s ln r" % a


# ---- 4. held by the field's weight
def k06(C):
    ct, w = np.polynomial.legendre.leggauss(64)
    ph = (np.arange(96) + .5) * PI / 48
    X, P = np.meshgrid(ct, ph, indexing="ij")
    def V(s, rho, ax, z):
        d2 = s * s + z * z - 2 * s * z * (X if ax == 0 else np.sqrt(1 - X * X) * np.cos(P))
        return -np.sum(w[:, None] * rho(X) / d2) * PI / 48 / 2
    def curv(g):
        h = 0.05
        return (16 * (g(h) - g(0.0)) - (g(2 * h) - g(0.0))) / (6 * h * h)
    ball = lambda z: -0.75 * quad(lambda s: s / z * math.log((s + z) / abs(s - z)), 0, 1, points=[z], limit=300)[0]
    kin = (ball(0.1) - ball(0.05)) / (1.5 * 0.05**2)
    dip = lambda c: 1 + 3 * c * c
    out = [sum(quad(lambda s: curv(lambda z: V(s, dip, ax, z)) * 3 / (16 * PI) / s**4, a, b, limit=80)[0] for a, b in ((1.02, 1.35), (1.35, 12))) for ax in (0, 1)]
    got = {}
    for nm, rho in (("even", np.ones_like), ("as the current", lambda c: np.sqrt(1 - c * c))):
        for ax in (0, 1):
            k = curv(lambda z: V(1.0, rho, ax, z)) / (np.sum(w * rho(ct)) * 2 * PI)
            if k > -1e-3:
                continue
            got[nm, ax] = ((C["inner"] * kin + out[ax]) / -k + C["stress"] * 0.5) / (2 / 3) / 1.5
    long_ = (2 + C["stress"] * 2 / 3) / (2 / 3)                       # a long round bundle with its makers on the rim, by the same law
    ok = near(got["even", 0], 3.0, 0.03) and near(got["even", 1], 3.5, 0.03) and near(got["as the current", 1], 2.5, 0.03) and near(long_, 4, 1e-9)
    return ok, "makers' weight over the field's where the hold is gone: a ball, even makers %.2f along, %.2f across; makers as their current %.2f across; a long bundle %.1f" % (
        got["even", 0], got["even", 1], got["as the current", 1], long_)


# ---- 5. a hair
def k07(C):
    say, sh = [], []
    for i in (0, 1):
        h = body(C, i)
        need = 2 * h["E"] / h["r"]                                    # pull along a still round way of five directions as wide as the hole
        ell3 = (C["hb"] * C["G"] / C["c"]**3 * h["l"]) ** (1 / 3)
        for N in (C["least"][i][0], C["most"][i]):
            B = N * 2 * PI * C["hb"] / C["e"] / (4 * PI * h["r"]**2)
            sh.append(B * B / (8e-7 * PI) * 4 * PI * h["r"]**2 / need)
        own = [N * math.sqrt(C["hb"] * C["G"] / C["c"]**3) / (2 * math.sqrt(1 / 137.036)) / ell3 for N in (C["least"][i][0], C["most"][i])]
        say.append("lines give %.0e to %.0e of the pull %.0e N; the way they'd hold by themselves is %.0e to %.0e least lengths wide" % (sh[-2], sh[-1], need, *own))
    ok = max(sh) < 1e-7 and min(sh) > 1e-20 and C["stress"] == 1.0
    return ok, " | ".join(say)


# ---- 6. HEAVY with few lines
def torn(C, i, N, kept=False, steps=1, ia=None, T=None):
    """least weight (TeV) of an end of `steps` lines so that none is torn out in time T, by print's law for points"""
    h, ia = body(C, i), ia or C["ia"][i]
    gB = steps * PI * ia * N / (4 * PI * h["r"]**2) * (1.9732698e-7)**2 * (C["edge"] / 1.76383 if kept else 1)      # eV^2: N lines over the edge
    V, T = 4 * PI / 3 * (h["r"] / 1.9732698e-7)**3 * (27 if kept else 1), (T or C["write"][i]) / 6.582e-16
    return math.sqrt(gB / PI * (math.log(gB**2 / (8 * PI**3) * V * T) + C["coul"] * PI * ia * steps**2)) / 1e12


def k08(C):
    net = [[torn(C, i, N) for N in C["least"][i]] for i in (0, 1)]
    kept = [[torn(C, i, N, True, T=1.76 * C["write"][i]) for N in C["least"][i]] for i in (0, 1)]
    charge = [torn(C, 1, N, k, ia=q) for N, k, q in ((25000, False, 97.0), (37000, True, 126.0))]
    two = [[torn(C, i, N, steps=2) for N in C["least"][i]] for i in (0, 1)]
    full = [torn(C, i, F * 4 * PI * body(C, i)["r"]**2 * C["e"] / (2 * PI * C["hb"]), ia=q, T=t) for i, F, q, t in ((0, 7.9e27, 90.0, 198), (1, 4.8e23, 95.0, 4990))]
    ok = near(net[0][0], 180, .03) and near(net[0][1], 218, .03) and near(net[1][0], 4.0, .03) and near(net[1][1], 4.85, .03) and net[1][0] > 3.92 \
        and near(full[0], 32000, .1) and near(full[1], 260, .1)
    return ok, "net lines, the fewest: %.0f to %.0f; %.1f to %.1f TeV; lines that run through: %.0f to %.0f; %.1f to %.1f; to let charge ride at the largest l %.1f to %.1f; two steps %.0f to %.0f; " \
        "%.1f to %.1f; check at b = 1, 7.9e27; 4.8e23 T: %.0f; %.0f (the record 32,000; 260)" % (*net[0], *net[1], *kept[0], *kept[1], *charge, *two[0], *two[1], *full)


# ---- 7. the turning hole in lines that run through
def k09(C):
    net = simpson(lambda t: math.sin(t), 0, PI, 400) / 2
    b0 = 1 / 1.76383
    thr = simpson(lambda t: C["edge"] * b0 * math.cos(t) * math.sin(t), 0, PI, 400) / 2
    half = simpson(lambda t: C["edge"] * b0 * math.cos(t) * math.sin(t), 0, PI / 2, 400) / 2
    ok = near(net, 1, 1e-6) and abs(thr) < 1e-9 and near(half, 0.2835, 1e-3)
    return ok, "volts over N hbar Omega/e: net lines %.3f from end to end; lines that run through %.3f from end to end, %.4f from end to rim" % (net, abs(thr), half)


ALL = [k01, k02, k03, k04, k05, k06, k07, k08, k09]
MUT = [("another hole's law in the hold", k01, dict(f=1)), ("another hole's law under the bare plane", k02, dict(f=3)),
       ("a push a thousand times as strong", k03, dict(push=2e-3)), ("lines that fade ten times as slowly", k03, dict(fade=31.5)),
       ("a hole of fewer bits", k03, dict(bits=2.5e20)), ("glow a million times as quick", k04, dict(glow=4e12)), ("a depth bent otherwise", k04, dict(ell=(6.67e-9, 1e-4))),
       ("another hole's answer", k05, dict(f=3)), ("our four directions' own law in the bulk", k05, dict(f=1)), ("makers without stress", k06, dict(stress=0.0)),
       ("a field that weighs as plain stuff", k06, dict(inner=2 / 3)), ("a million times the lines", k07, dict(most=(3.5e15, 1.3e14))),
       ("the ends' own draw left out", k08, dict(coul=0.0)), ("light's strength as far off", k08, dict(ia=(137.0, 137.0))),
       ("hypercharge at the largest l", k08, dict(ia=(92.0, 97.0))), ("the edge's field halved", k09, dict(edge=1.0))]


def selftest():
    n = 0
    for f in ALL:
        ok, say = f(dict(BASE))
        n += ok
        print("ok  " if ok else "FAIL", f.__name__, say)
    print("%d of %d" % (n, len(ALL)))
    return n == len(ALL)


def mutants():
    n = 0
    for nm, f, d in MUT:
        try:
            bad = not f(dict(BASE, **d))[0]
        except Exception:
            bad = True
        n += bad
        print("caught" if bad else "MISSED", f.__name__, nm)
    print("%d of %d broken copies caught" % (n, len(MUT)))
    return n == len(MUT)


def where(name):
    for p in (os.path.join(TOP, "..", q, name) for q in ("A", "B", "C")):
        if os.path.isfile(p):
            return p
    p = os.path.join(REC, name)
    return p if os.path.isfile(p) else None


def even(s):
    return " ".join(s.replace("\n> ", "\n").split())


def words():
    """page: 110 lines of 121 signs at most, tables apart; every old text of the table stands once in its file"""
    good = True
    t = open(os.path.join(TOP, "CHECK-FARADAY-1038.md"), encoding="utf8").read()
    L = t.rstrip("\n").split("\n")
    long_ = [i + 1 for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    last = t[t.index("**For M, in plain words.**") + 26:]
    n = len([x for x in L if not x.startswith("|")])
    print("lines without tables", n, "too long", long_, "words for M", len(last.split()))
    good &= n <= 110 and not long_ and len(last.split()) <= 130 and "?" not in last
    R = [r for r in csv.DictReader(open(os.path.join(TOP, "CHECK-FARADAY-1038.tsv"), encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE) if r["became"] != "worked into the page"]
    for r in R: r["old"] = r["new"] if r["became"].startswith("carried") else r["old"]
    n = 0
    for r in R:
        p = where(r["file"])
        k = even(open(p, encoding="utf8").read()).count(even(r["old"])) if p else -1
        n += k == 1
        if k != 1:
            print("  row %s: old text stands %d times in %s" % (r["n"], k, r["file"]))
    print("%d of %d texts stand once, the old or, where carried, the new" % (n, len(R)))
    return good and n == len(R)


def lean():
    exe = "/root/sci/bin/lean/lean"
    src = os.path.join(HERE, "CheckFaraday1038.lean")
    own = open(src, encoding="utf8").read()
    st = open(os.path.join(REC, "lemmas", "Statement998.lean"), encoding="utf8").read()
    def run(t):
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, encoding="utf8") as q:
            q.write(t)
        p = subprocess.run([exe, q.name], capture_output=True, text=True)
        os.unlink(q.name)
        return p.returncode == 0 and "sorry" not in p.stdout, p.stdout[:400]
    ok, say = run(own)
    join = own[own.index("/- JOIN"):].replace("/- JOIN", "").replace("JOIN -/", "")
    ok2, say2 = run(st + "\n" + own[:own.index("/- JOIN")] + join)
    print("Lean:", "good" if ok else "BAD " + say, "| with the theorem's own file before it:", "good" if ok2 else "BAD " + say2, "|", own.count("\ntheorem "), "theorems")
    n, bad = 0, [("t ≤ T → least ≤ cross t", "least ≤ cross t ∧ t ≤ T"), ("(few : t1 < need)", "(few : t1 ≤ need)"), ("(off : ∀ t, T < t → through t = 0)", "(off : ∀ t, T ≤ t → through t = 0)")]
    for a, b in bad:
        n += a in own and not run(own.replace(a, b))[0]
    print("%d of %d false copies refused" % (n, len(bad)))
    return ok and ok2 and n == len(bad)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest", "--mutants", "--words", "--lean"]
    res = [dict([("--selftest", selftest), ("--mutants", mutants), ("--words", words), ("--lean", lean)])[x]() for x in a]
    sys.exit(0 if all(res) else 1)
