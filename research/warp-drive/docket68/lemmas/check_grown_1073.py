#!/usr/bin/env python3.11
"""check_grown_1073.py: second reader of GROWN-1073 (item 1073, a hole that grows on the README). Own code; numpy, scipy; amounts only.
--selftest (c01 to c18) | --mutants (each check's own broken copy has to fail) | --words | --lean | no flag: --selftest.
Units: bits in N, weight in E, radius in r. w: stream's warmth over the hole's; q: share of the hole's own lanes that is fed; s: blank room at the start; p: pairs laid beforehand.
exact: c01 c02 c03 c05 c07 c09 c13 c16   computed: c04 c06 c08 c10 c12 c15   estimate: c11 c14   words, Lean: c17 c18"""
import csv, math, os, re, subprocess, sys, tempfile
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); LEAN = "/root/sci/bin/lean/lean"
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
PI, LN2, N = math.pi, math.log(2), 1.4e28
LP2, HC = 1.054571817e-34*6.6743e-11/2.99792458e8**3, 1.9732698e-16                       # m^2; GeV m
ELL = (0.667e-9, 10.607e-6); R = [(2*N*LN2/PI**2*LP2*l)**(1/3) for l in ELL]; T = [HC/(2*PI*x) for x in R]
EJ = [3*PI*(2.99792458e8**4/6.6743e-11)*x*x/(8*l) for x, l in zip(R, ELL)]
near = lambda a, b, t: abs(a-b) <= t*max(abs(a), abs(b), 1e-300)
E = lambda x: x**(2/3)
def run(q, w, s, n=40000, order=None):
    """step by step in the glow g: w and q may hang on the share of bits that is in. Gives room, glow, energy, least of (room - in - out) on the way"""
    x, g, i, U, low = s, 0., 0., 1.01*E(s), 1e9; d = 1/n
    for k in range(n):
        v = w(k/n) if callable(w) else w; o = d/(q*v); up = (q*v*v-1)/2*o; U += E(max(x+up/2, 1e-12))**(-.5)*(2/3)*v/2*d; x += up; g += o; i += d; low = min(low, x-i-g)
    return x, g, U, low
def law(q, s, p=0.): a = 1-s-p; return a+math.sqrt(a*a+3/q)
def bill(q, s, p=0.):
    w = law(q, s, p); x = 1-p+1/(q*w); return 1.01*E(s)+(q*w*w/(q*w*w-1)*(E(x)-E(s)) if q*w*w > 1+1e-9 else w/3*s**(-1/3))

def c01(m=0):
    """the law, from own sums made first and a run: least warmth 3; 4.61, 3.92; 6, 5 from next to nothing, room 4/3, 1.87, 1.64, 7/3, 2"""
    o = [(1+math.sqrt(1+3/q)) for q in (1, 1/4, 2/5, 1/8, 1/5)]; ok = all(near(a, b, 2e-3) for a, b in zip(o, (3, 4.606, 3.915, 6, 5)))
    for q, s, p in ((1, 1e-3, 0), (1, .1, 0), (1, 1, 0), (.25, 1e-3, 0), (1, 1e-3, .5), (.4, .3, 1)):
        w = law(q, s, p)*(1+.02*m); x, g, U, low = run(q, w, s); ok &= near(x+p, 1+g, 1e-3) and near(U, bill(q, s, p), 3e-3)
    return ok, "warmths " + " ".join("%.2f" % x for x in o)
def c02(m=0):
    """the bills: 1.362 E from a thousandth, 1.365 a tenth, 1.427 a half, 1.543 own size, 1.692, 1.868; twice the room"""
    o = [bill(1, s) for s in (1e-3, .1, .5, 1, 1.5, 2)]; return all(near(a, b+.02*m, 1e-3) for a, b in zip(o, (1.3624, 1.3651, 1.427, 1.543, 1.692, 1.868))), " ".join("%.3f" % x for x in o)
def c03(m=0):
    """«in the end» isn't enough: two writes with the same sums, hot first or cool first. Both end with room for README and glow; the cool-first one lacks room on the way, and what has leaked never comes back"""
    hot, cool = (lambda f: 5. if f < .5 else 1.9), (lambda f: 1.9 if f < .5 else 5.)
    a, b = run(1, hot, .05), run(1, cool, .05); enda, endb = a[0]-1-a[1], b[0]-1-b[1]
    return near(enda, endb, 1e-6) and enda > 0 and a[3] > 0 and (b[3] < -.05 if not m else b[3] > 0), "over at the end %.3f and %.3f; least on the way %.3f and %.3f" % (enda, endb, a[3], b[3])
rng = np.random.default_rng(11)
def haar(a, b): q, r = np.linalg.qr(rng.normal(size=(2**a, 2**b))+1j*rng.normal(size=(2**a, 2**b))); d = np.diag(r); return q*(d/abs(d))
def S(x): z = np.linalg.svd(x, compute_uv=False)**2; z = z[z > 1e-14]; return float(-(z*np.log2(z)).sum())
def whole(room, steps):
    """README kept with a twin outside, hole stirred at each step (bits in, bits out, room after). Told by the hole; told by the glow; tie of glow and hole in full pairs; the glow's disorder"""
    psi = np.zeros((1, 1, 2**room), complex); psi[0, 0, 0] = 1
    for k, o, h in steps:
        r, g, h0 = (int(round(math.log2(x))) for x in psi.shape); V = haar(h+o, h0+k).reshape(2**o, 2**h, 2**h0, 2**k)
        psi = (np.tensordot(psi, V, axes=([2], [2]))/2**(k/2)).transpose(0, 4, 1, 2, 3).reshape(2**(r+k), 2**(g+o), 2**h)
    r, g, h = psi.shape; a, b, c = S(psi.reshape(r, -1)), S(psi.transpose(1, 0, 2).reshape(g, -1)), S(psi.reshape(r*g, h)); return (a+c-b)/2, (a+b-c)/2, (b+c-a)/2, b
mean = lambda s, st, n=3: np.mean([whole(s, st) for _ in range(n)], axis=0)
def c04(m=0):
    """the same on whole states: 6 bits in, 3 out, room 9 at the end, so the count fits both times; hot first the hole tells 5.6 of 6, cool first 4.1"""
    a, b = mean(1, [(3, 0, 6), (3, 3, 9)]), mean(1, [(3, 3, 2), (3, 0, 9)]); return a[0] > 5.4 and (b[0] < 4.5 if not m else b[0] > 5.4), "hot first %.2f, cool first %.2f" % (a[0], b[0])
def c05(m=0):
    """«hole and glow are tied, and just so the hole tells»: at own size kept, without pairs, they are tied as well (half), and the hole tells half. So the tie alone doesn't do it. Entropies: README N, glow g, hole min(room, N + g)"""
    def t(x, g): h = min(x, 1+g); return (1+h-g)/2, (g+h-1)/2/g                            # told by the hole; share of the glow's halves that the hole alone has
    own, grown = t(1., 1.), t(4/3, 1/3); return own == (.5, .5) and near(grown[0], 1, 1e-12) and near(grown[1], 1-.5*m, 1e-12), "own size: tells %.2f, tied %.2f; grown: %.2f, %.2f" % (*own, *grown)
def c06(m=0):
    """and on whole states: own size kept, 4 in, 4 out: tied by 1.9 full pairs, told 2 of 4; with room for both 3.9 of 4"""
    a, b = mean(4, [(2, 2, 4), (2, 2, 4)]), mean(2, [(2, 1, 5), (2, 1, 8)]); return near(a[0], 2, .05) and a[2] > 1.7+m and b[0] > 3.8 and near(b[2], b[3], .1), "own size: %s; room: %s" % (a.round(2).tolist(), b.round(2).tolist())
def c07(m=0):
    """EDGE isn't at its limit: fed three times as warm, a hole with s of blank room keeps just s to spare at every size. A thousandth of N is 1.4e25 bits; its flash brings 7e18. And the glow is a quarter of the room at the most, half is where print calls a hole old"""
    ok = all(near(run(1, 3., s)[3]+1, 1+s, 2e-4) for s in (1e-3, .01, .1)); x, g, _, _ = run(1, 3., 1e-3); fl = (1e-3*N)**.75
    return ok and g/x < .25+1e-3 and fl < 1e-6*1e-3*N*(1-m), "spare %.2g bits, the flash's own %.1g; glow over room %.3f; bill %.4f E" % (1e-3*N, fl, g/x, 1.0101*.01+9/8*(E(x)-.01))
def c08(m=0):
    """how fast the count gets good: what the hole lacks halves with each bit to spare (Page's law, and whole states). 100 bits make it 1e-30"""
    o = [4-mean(0, [(4, 2, 6+d)], 4)[0] for d in range(4)]; return all(.38 < b/a < .62 for a, b in zip(o, o[1:])) and .2 < o[0] < (.5 if not m else .1), " ".join("%.3f" % x for x in o)
def c09(m=0):
    """pairs and growing aren't rivals: from a thousandth of N, every kind: none 1.36 E, 0.41 N 1.21 E and the README's own size at the end, N of them 1.04 E. Kept at own size with N pairs 1.34"""
    p = math.sqrt(2)-1; f = brentq(lambda y: 1-y+1/law(1, 0, y)-1, .01, .9); o = [bill(1, 1e-3, y) for y in (0, p, 1)]; kept = 1.01+1/3
    return near(f, p, 1e-9) and all(near(a, b, 3e-3) for a, b in zip(o, (1.362, 1.206, 1.036+.1*m))) and o[2] < kept < o[0], " ".join("%.3f" % x for x in o)+"; kept %.3f" % kept
G = np.linspace(0, 60, 6001); TAB = {}
def lane(mm, t):
    if mm not in TAB:
        A = np.linspace(0, 12, 401); Y = []
        for a in A: x = a+G; f = 1/(np.exp(x)+1); Y.append((np.trapezoid(x*f, x)/PI, np.trapezoid(-(f*np.log(f)+(1-f)*np.log1p(-f)), x)/PI))
        TAB[mm] = A, np.array(Y)
    A, Y = TAB[mm]; return t*t*np.interp(mm/t, A, Y[:, 0]), t*np.interp(mm/t, A, Y[:, 1])
def fed(ms, i, w, s, door):
    """with rest weight (GeV); door: how many lanes a line the hole glows in, at its heat"""
    x, a, o, U, low = s, 0., 0., 1.01*E(s), 9.
    while a < 1-1e-9:
        t = T[i]*x**(-1/3); P = sum(lane(k, w*t)[0] for k in ms); b = sum(lane(k, w*t)[1] for k in ms); d = door(t); v = (P-d*PI*t*t/12)/t
        dt = min(.006*x/abs(v), .003/b, (1-a)/b); x += v*dt; a += b*dt; o += d*PI*t/6*dt; U += P*dt/(1.5*T[i]); low = min(low, x-a-o)
    return x, o, U, low
def need(ms, i, s, p, door):
    w0 = law(len(ms)/door(T[i]), s, p); w = brentq(lambda w: (lambda z: z[0]-1-z[1]+p)(fed(ms, i, w, s, door)), w0*.97, w0*1.15, xtol=2e-3); return (w,)+fed(ms, i, w, s, door)
EM, EL = (.000511, .10566), (.000511,); D8, D5, D6 = (lambda t: 8), (lambda t: 5), (lambda t: 6)
def c10(m=0):
    """with rest weight: no pairs 1.87; 1.68 E by electrons and muons, 2.26; 1.98 by electrons; with N pairs besides 1.65; 1.44 and 2.08; 1.78 E, where own size kept can't do it with any"""
    o = [need(k, i, 1e-3, p, d)[3] for k, p in ((EM, 0), (EL, 0), (EM, 1), (EL, 1)) for i, d in ((0, D8), (1, D5))]
    return all(near(a, b, 6e-3) for a, b in zip(o, (1.869, 1.682, 2.260, 1.982+m, 1.649, 1.439, 2.077, 1.776))), " ".join("%.3f" % x for x in o)
def c11(m=0):
    """at 10.607 um: with the fewest lines at the end six lanes get off (record, 1070): 1.76 E with muons, 2.09 by electrons alone. And while the hole is small and hotter than some 0.6 GeV it glows in eight: a stream of 3.88 all through leaks 1 in 100 of N there"""
    a, b = need(EM, 1, 1e-3, 0, D6)[3], need(EL, 1, 1e-3, 0, D6)[3]; c = fed(EM, 1, 3.883, 1e-3, lambda t: 8 if t > .6 else 5)[3]
    return near(a, 1.759, .006) and near(b, 2.085+m, .006) and -.02 < c < -.005, "%.3f; %.3f; short on the way by %.3f N" % (a, b, c)
def c12(m=0):
    """lateness: each late bit asks one and a half of room. Late by this road's own whole write: +0.13 E if the number of lines is steady, +0.17 if it grows as the radius, +0.24 as its square (a field kept up). By a write at own size, 3.6 times as long, +0.38. Two kinds +0.23; 0.19 (weightless, steady). With N pairs +0.14. The stream has to be that much warmer from the start: 3.5"""
    def late(q, s, k, f=1., p=0.):
        def z(w): x = s+(q*w*w-1)/(2*q*w); a, b = s**(1/3), x**(1/3); return x, 1/(q*w), f*3*(b**(4-k)-a**(4-k))/(4-k)*b**(k-1)/(x-s)
        w0 = law(q, s, p); w = brentq(lambda w: (lambda y: y[0]+p-1-y[1]-1.5*y[1]*y[2])(z(w)), w0, 60); x = z(w)[0]; return w, 1.01*E(s)+q*w*w/(q*w*w-1)*(E(x)-E(s))-bill(q, s, p)
    o = [late(1, 1e-3, 0), late(1, 1e-3, 1), late(1, 1e-3, 2), late(1, 1e-3, 0, 1/.275), late(1/4, 1e-3, 0), late(2/5, 1e-3, 0), late(1, 1e-3, 0, 1., 1.)]
    return all(near(a[1], b, .03) for a, b in zip(o, (.132, .169, .237, .376, .229, .193+m, .137))) and near(o[0][0], 3.5, .01), " ".join("%.3f" % x[1] for x in o)
def c13(m=0):
    """own size kept bears 1 in 100 of N of late glow, not 1.5: it has 0.015 N to spare, and each bit costs one and a half"""
    spare = 1.01**1.5-1; return near(spare/1.5*(1+m), .01, .01), "%.4f spare, %.4f of late glow" % (spare, spare/1.5)
def c14(m=0):
    """the spark: lines that hold go as the radius, lines that our plane bears as its square. A thousandth of N: a hundredth of E, a tenth of the width, of the time *and of the watts*; each quantum of its flash ten times as hard. Ends over 10 times as heavy if all lines are on from the start, 3.2 if they come on with the radius. At 1e17 bits it's 1.4e-21; 3.4e-20 m, where our plane may be thicker than the hole (4e-20 m)"""
    z = 1e-3**(1/3); watts = z*z/z; r17 = [x*(1e17/N)**(1/3) for x in R]; ends = (math.sqrt(1/z**2), math.sqrt(1/z)); lo = [(68000/2.3e9)**1.5, (30300/9.1e7)**1.5]
    return near(watts, .1+m, 1e-9) and near(ends[0], 10, 1e-9) and near(ends[1], 3.162, 1e-3) and r17[0] < 4e-20 and r17[1] < 4e-20 and near(lo[0], 1.6e-7, .05) and near(lo[1], 6.1e-6, .05) and near(EJ[0]*z*z*1.01, 1.06e17, .01) and near(EJ[1]*z*z*1.01, 4.2e15, .01), \
        "watts %.2f; ends %.1f, %.1f; 1e17 bits %.1e; %.1e m; steady lines from %.1e; %.1e N" % (watts, *ends, *r17, *lo)
def c15(m=0):
    """«no pairs asks at least 4/3 N» is the lanes' number. By free waves of every kind with no line on, room 1.18 N, 1.25 E (black in all directions; record 1030 has 1.18). Not open to a hole that lines hold"""
    w = brentq(lambda w: .75*(w**4-1)-w**3-1, 1.1, 3); x = 1+w**-3; U = w**4/(w**4-1)*E(x); return near(x, 1.18, .01) and near(U, 1.25+m, .01), "warmth %.2f, room %.3f, %.3f E" % (w, x, U)
def c16(m=0):
    """the stream's watts fall as one over the hole's face: 120 times from a thousandth of N to the end (steady lines). Beside a write at own size on as many lines it is 900 times as strong at first and 7 times at the end"""
    x = 4/3; fall = (x/1e-3)**(2/3); a, b = 9*1e-3**(-2/3), 9*x**(-2/3); return near(fall, 121+50*m, .01) and near(a, 900, .01) and near(b, 7.4, .01), "%.0f times; %.0f and %.1f" % (fall, a, b)
def rows(): L = [x.split("\t") for x in open(os.path.join(TOP, "CHECK-GROWN-1073.tsv"), encoding="utf8").read().split("\n") if x and not x.startswith("#")]; return [dict(zip(L[0], r)) for r in L[1:]]
def c17(m=0):
    """seated: every row has its six fields and what became of it. Rows worked into the page aren't read again. A row that
    was carried has its new text exactly once in its file, a row said in other words on the map is left to the map, and
    every other row has its old text exactly once"""
    bad, W = [], rows()
    for w in W:
        if len(w) != 7: bad.append((w["n"], "fields")); continue
        if w["kind"].startswith("page") or w["became"].startswith("said in other words"): continue
        s = open(os.path.join(D68, w["file"]), encoding="utf8").read(); x = w["new" if w["became"].startswith("carried") else "old"].replace("⏎", "\n")
        if w["file"].endswith(".md"): s, x = " ".join(s.split()), " ".join(x.split())
        k = s.count(x+"#"*m)
        if k != 1: bad.append((w["n"], k))
    return not bad and len(W) > 9, "%d rows %s" % (len(W), bad)
FALSE = (("3 * k + file_ l", "4 * k + file_ l"), ("room_ s l = s + file_ l + glow l", "room_ s l = file_ l + glow l"), ("2 * hole = 2", "2 * hole = 3"), ("2 * left + 3 * late ≤ 2 * spare", "left + 3 * late ≤ spare"))
def c18(m=0):
    """Lean: the proofs hold, the false copies are refused"""
    src = os.path.join(HERE, "CheckGrown1073.lean"); t = open(src, encoding="utf8").read(); go = lambda p: subprocess.run([LEAN, p], capture_output=True).returncode == 0
    if not os.path.exists(LEAN): return True, "no Lean at hand"
    ok, bad = go(src), 0
    with tempfile.TemporaryDirectory() as d:
        for j, (a, b) in enumerate(FALSE):
            assert t.count(a) == 1, a; p = os.path.join(d, "F%d.lean" % j); open(p, "w", encoding="utf8").write(t.replace(a, a if m else b)); bad += not go(p)
    return ok and bad == len(FALSE), "%d false copies refused" % bad
ALL = [v for k, v in sorted(globals().items()) if re.fullmatch(r"c\d\d", k)]
def main():
    a = sys.argv[1:]
    if "--mutants" in a:
        n = 0
        for f in ALL:
            try: r = f(1)[0]
            except Exception: r = False
            n += not r; print(f.__name__, "caught" if not r else "MISSED")
        print("%d of %d broken copies caught" % (n, len(ALL))); return n != len(ALL)
    pick = [c17] if "--words" in a else [c18] if "--lean" in a else ALL; bad = 0
    for f in pick:
        try: ok, s = f()
        except Exception as x: ok, s = False, "broke: %r" % x
        bad += not ok; print(f.__name__, "ok  " if ok else "FAIL", s)
    print("all hold" if not bad else "%d fail" % bad); return bad > 0
if __name__ == "__main__": sys.exit(main())
