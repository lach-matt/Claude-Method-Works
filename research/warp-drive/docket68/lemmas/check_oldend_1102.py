#!/usr/bin/env python3.11
"""check_oldend_1102.py: second reader's own checks on OLDEND-1102.md. Own code; nothing taken from oldend_1102.py.
Run with -B. No word: all checks. --mutants: each check with one thing broken, and it has to fail.
c13 looks for the quotations in src/*.txt (the papers as fetched anew); without that folder it says so and is left out."""
import math, os, re, sys
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
PI, L2, ln = math.pi, math.log(2), math.log
c, hb, G, kB = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.380649e-23
LP2 = hb*G/c**3; ELL = (.667e-9, 10.607e-6); SUN = 1.98841e30; G5 = 106.75; N = 1.4e28
near = lambda a, b, t=.02: abs(a-b) <= t*abs(b)
rad = lambda M, l: (2*M*L2*LP2*l/PI**2)**(1/3)                  # small round hole, room M bits
def star(r, D):                                               # the slowed radius outside, r_h = 1
    return r+ln(r-1) if D == 4 else r+.5*ln((r-1)/(r+1))
def shut(D, a, z=1.):
    """far clock, beats: a share a waits from height z on; light off the face is seen till that share sits at its own new edge"""
    x = a if D == 4 else a/2
    return 2*(star(1+z, D)-(1+x+ln(x) if D == 4 else 1+x+.5*ln(x/(2+x))))
def glow5(S, g=G5): return g/(90*S)                            # share of the weight a beat, by rays, glow on the plane
def glow4(S, g): return g/(5120/9*S)

def c01(m=0):
    """life of an untended white end, by another way than the page's (far clocks and the new edge): 2, 34, 38, 60, 65; a tenth of the seed adds ln 10 beats in five directions, 2 ln 10 in four"""
    o = [shut(4 if m else 5, glow5(M*L2)) for M in (3.3e14, 3.6e16, 1e26, N)]
    ok = all(abs(x-y) < 2.5 for x, y in zip(o, (34, 38, 60, 65)))
    return ok and near(shut(5, 1e-9)-shut(5, 1e-8), ln(10), 1e-6) and near(shut(4, 1e-9)-shut(4, 1e-8), 2*ln(10), 1e-6), str(np.round(o, 1).tolist())
def c02(m=0):
    """a star's hole is 6e-8 K cold: only light and gravity's waves leave it, 4 ways and not 108.75. So 365 beats and 3.6e-3 s by its own glow, not 358 and 3.5e-3"""
    r = 2*G*SUN/c**2; S = PI*r*r/LP2; T = hb*c/(4*PI*kB*r); g = 108.75 if m else 4
    t = 2*ln(1/glow4(S, g)); return near(t, 364.6, .001) and near(t*r/c, 3.59e-3, .005) and T < 1e-7, "%.1f beats, %.2e s, %.1e K" % (t, t*r/c, T)
def cross(a, z):
    """two thin shells of light cross at R^p = 1+z over the old edge: share of the weight that gets out, weight left inside"""
    q = 1+z; left = q*(1-(1-(1+a)/q)/(1-1/q)); return 1+a-left, left
def c03(m=0):
    """«burst»: with less than nought coming in, the sum sends out more than all the weight there is and leaves less than nought behind, at any height; so it shows where known law stops and not how the end looks. With more than nought nothing of the kind"""
    s = 1 if m else -1; o = [cross(s*1e-6, z) for z in (1e-6, 1e-5, 1e-2, 3.)]
    return all(out > 1+s*1e-6 and left < 0 for out, left in o), str(["%.6g, %.1g" % x for x in o])
def c04(m=0):
    """«a black hole of the same weight»: only of what is still in. A star that fell in first comes out first: from a height z = 1 all but 2e-49 of it gets away past the sky's share of 1e-49"""
    out, left = cross(1e-15 if not m else .5, 1.); return left < 1e-14 and out > 1-1e-14, "left %.1e" % left
def c05(m=0):
    """order on a still shape with a throat, another shape and another way than k08: dt along the inside hangs on place only, so a wait of W stays W. Then the main road meets the same: a write at own size takes 0.24 N beats, 5e25 lives of a white end. And white or not matters little: 6e-7 of a body's README gets out while the face is white (RL)"""
    f = lambda x, t: 1-1/(x*x+.09)**.5*(1+(.1*math.sin(t) if m else 0))   # broken: a shape that isn't still
    def out(v0, e=1.3):
        x, v, h = 4., v0, .001
        while x > -4:
            w = math.sqrt(max(0., e*e-f(x, v))); v += h/(w*(e+w)); x -= h      # one-way clock v along a fall with energy e
        return v
    W = out(11.)-out(0.); L = ln(125*N/G5); rl = (8*G5*L/(45*L2))**.25*N**-.25
    return near(W, 11, 1e-9) and near(.24*N/L, 5.2e25, .03) and near(rl, 6e-7, .03), "wait %.9f; %.1e lives; %.1e" % (W, .24*N/L, rl)
def c06(m=0):
    """O1cs and O1c: by its own watch what falls in from rest at the edge is at the middle after 1 beat in five directions, pi/2 in four. So by TURN an old hole's first matter has turned long ago: under the givens it is kind B, not A"""
    th = (np.arange(200000)+.5)*(PI/2)/200000; h = PI/2/200000                    # r = sin th (five), sin^2 th (four)
    five = float((np.sin(th)*h).sum()); four = float((2*np.sin(th)**2*h).sum())
    return near(five, 1+m, 1e-6) and near(four, PI/2, 1e-6), "%.6f; %.6f" % (five, four)
# whole states
rng = np.random.default_rng(1102)
def orth(a, b): return np.linalg.qr(rng.normal(size=(a, b))+1j*rng.normal(size=(a, b)))[0]
def H(t, keep):
    r = [i for i in range(t.ndim) if i not in keep]; M = t.transpose(keep+r).reshape(math.prod(t.shape[i] for i in keep), -1)
    p = np.linalg.svd(M, compute_uv=False)**2; p = p[p > 1e-15]; return float(-(p*np.log2(p)).sum())
def tie(h, k, d, stirred=True):
    """hole of h bits' room, all tied outside; k known bits go in; then d bits glow out: what these share with the outside ties"""
    if stirred: t = (orth(2**(h+k), 2**h)/2**(h/2)).reshape(2**d, -1, 2**h)
    else:                                                    # glow still comes from the old part, the known bits lie beside it
        t = (orth(2**h, 2**h)/2**(h/2)).reshape(2**d, -1, 2**h); z = np.zeros(2**k); z[0] = 1; t = np.einsum('dbo,k->dbko', t, z).reshape(2**d, -1, 2**h)
    return H(t, [0])+H(t, [2])-H(t, [1])
def c07(m=0):
    """any act or loss at the far halves (random, with parts thrown away) leaves our side's state, its ties and the next bit's share inside the same"""
    t = (orth(64, 8)/8**.5).reshape(2, 32, 8); V = orth(8*4, 8).reshape(8, 4, 8)
    if m: V = V*np.linspace(.5, 1.5, 8)[:, None, None]; V /= np.linalg.norm(np.einsum('dbo,wxo->dbwx', t, V))   # broken: only some outcomes kept, and we are told
    u = np.einsum('dbo,wxo->dbwx', t, V); a = t.reshape(64, -1); b = u.reshape(64, -1)
    same = np.abs(a@a.conj().T-b@b.conj().T).max(); s0 = H(t, [0])+H(t, [1])-H(t, [2]); s1 = H(u, [0])+H(u, [1])-H(u, [2, 3])
    return same < 1e-12 and abs(s0-s1) < 1e-9 and near(H(u, [0, 1]), 3, 1e-9), "%.1e; share %.4f, %.4f" % (same, s0, s1)
def c08(m=0):
    """a full hole, k known bits stirred in, the next d bits of glow: tied outside by 2^(2d-k)/(2 ln 2). So k >= 2 d + 9 for a thousandth: two known bits for each bit of glow"""
    o = [(d, k, np.mean([tie(4, k, d) for _ in range(6)]), 2**((1 if m else 2)*d-k)/(2*L2)) for d, k in ((1, 4), (1, 6), (2, 6), (2, 7))]
    return all(near(a, b, .3) for _, _, a, b in o), str(["d%d k%d %.3f %.3f" % x for x in o])
def need(M, perbeat): return 2*ln(M*L2)*perbeat+9                            # glow of one stirring time (ln S beats), by c08
def c09(m=0):
    """a hundred isn't enough for what one who falls in meets at the edge, if that is the glow of one stirring time (estimate): 45 ln 2 N/g beats a write by rays, 0.24 N by waves, so 3.4 to 4.2 bits a beat. 235 to 285 known bits at 3.3e14, 267 to 324 at 3.6e16, 416 to 505 at 1e26, 450 to 546 at N"""
    lo, hi = G5/(45*L2), 1/.24
    if m: lo, hi = lo/10, hi/10
    o = [(need(M, lo), need(M, hi)) for M in (3.3e14, 3.6e16, 1e26, N)]
    return min(x for x, _ in o) > 200 and max(y for _, y in o) < 600 and near(o[0][0], 235) and near(o[3][1], 546), str([(round(a), round(b)) for a, b in o])
def c10(m=0):
    """what a hundred do: the next 45 bits of glow, that is 11 to 13 beats"""
    d = int((100-9)/(2 if not m else 1)); return d == 45 and near(d*.24, 10.8, .02) and near(d*45*L2/G5, 13.1, .02), "%d bits, %.0f to %.0f beats" % (d, d*.24, d*45*L2/G5)
def c11(m=0):
    """known bits that aren't stirred in yet do nothing for the edge: the next bit is tied outside by 2, however many wait. So they have to go in one stirring time ahead; the proposed words don't say it"""
    o = [tie(4, k, 1, stirred=bool(m)) for k in (0, 2, 5)]; return all(near(x, 2, 1e-9) for x in o), str(np.round(o, 3).tolist())
def c12(m=0):
    """the sums that hold: 2.2e-29; 3.1e-27 s, 2.7e-25; 6.8e-24 s; the sky's light shuts a Sun's after 224 beats; the line between warmer and colder lies at 0.13 mm; the two proposals have 24 and 31 words"""
    t = lambda M, l: ln(2/glow5(M*L2))*rad(M, l)/c*(1+.1*m); r = 2*G*SUN/c**2; T = 2.7255
    a = PI**2/15*(kB*T)**4/(hb*c)**3*27/4*PI*r**3/(SUN*c*c); w = 2*hb*c/(4*PI*kB*T)
    A = "This holds as well for what falls in later, whatever fell in and turned before; it stands behind a white face of its own."
    B = "Where the hole was there before, a hundred bits known beforehand go in ahead of the README; then its edge looks empty to who falls in, as a new hole's does."
    o = (t(3.3e14, ELL[0]), t(3.6e16, ELL[1]), t(1e26, ELL[0]), t(1e26, ELL[1]), 2*ln(1/(2*a)), w)
    return all(near(x, y, .03) for x, y in zip(o, (2.2e-29, 3.1e-27, 2.7e-25, 6.8e-24, 224, 1.34e-4))) and (len(A.split()), len(B.split())) == (24, 31), str(["%.3g" % x for x in o])
QUOTES = (("1802.04264", 7, "lived remnant"), ("1511.00633", 1, "rapidly turned into black holes"), ("1512.04566", 11, "the lifetime of the white hole"),
  ("1512.04566", 10, "The death of a white hole"), ("1805.03872", 1, "superposition of black and white holes"), ("1207.3123", 5, "it is enough that it is possible"),
  ("1207.3123", 5, "emitted half of its initial"), ("1207.3123", 7, "already separated from the streched horizon"), ("1301.4504", 4, "cannot rigorously prove"),
  ("1306.0533", 4, "we do not have an independent argument"), ("1306.0533", 44, "depend on what we do with the radiation"), ("2003.05451", 11, "would still be protected"),
  ("gr-qc_0107102", 3, "unique asymptotic region"), ("gr-qc_0107102", 5, "bounces and re-expands"), ("2208.01625", 1, "can tunnel to a white hole"),
  ("2610.02423", 6, "no appreciable distinction"), ("1902.09763", 1, "cannot influence the experience of the infalling observer"),
  ("1902.09763", 26, "becomes nearly maximal when"), ("1701.01107", 57, "throw in one thermal photon and wait a scrambling time"), ("1905.08255", 3, "after waiting for the scrambling time"))
def c13(m=0):
    """the quotations, each on the page named (pdf pages), in the papers fetched anew"""
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"); bad = []
    if not os.path.isdir(d): return (not m), "LEFT OUT: no src folder"
    for f, p, q in QUOTES:
        t = open(os.path.join(d, f+".txt"), errors="replace").read().split("\f"); x = re.sub(r"\s+", " ", t[p-1+2*m].replace("-\n", "") if p-1+2*m < len(t) else "")
        if q not in x and q.replace("-", "") not in x: bad.append((f, p))
    return not bad, "%d of %d found %s" % (len(QUOTES)-len(bad), len(QUOTES), bad if not m else "")
def c14(m=0):
    """the leftover: ties squared times hbar over the least weight, 8e-7; 0.2 s, is the least that print allows (1802.04264, p. 7, «lower bound»). A later sum has one power of the hole's weight more (2504.05492, p. 4): 1e7 to 2e8 times as long in a hole with one line's room"""
    lw = [3*PI*hb*c/(8*(LP2*l)**(1/3)) for l in ELL]; S = (3.3e14*L2, 3.6e16*L2); o = [s*s*hb/w for s, w in zip(S, lw)]; more = [s**.5*(1+m) for s in S]
    return near(o[0], 8.3e-7) and near(o[1], .25, .05) and near(more[0], 1.5e7, .02), "%.1e; %.2f s; %.1e; %.1e times" % (*o, *more)
K = [f for n, f in sorted(globals().items()) if re.fullmatch(r"c\d\d", n)]
if __name__ == "__main__":
    mut = "--mutants" in sys.argv; bad = 0
    for f in K:
        ok, say = f(1 if mut else 0); good = ok != mut; bad += not good; print(f.__name__, "ok  " if good else "BAD ", say)
    print("%d of %d %s" % (len(K)-bad, len(K), "broken copies caught" if mut else "hold")); sys.exit(bad > 0)
