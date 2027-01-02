#!/usr/bin/env python3.11
"""oldend_1102.py: what becomes of the other end of a hole that is there already, and what that does to our edge (item 1102).
Own code; nothing taken from the record's programs. --selftest (also without any word), --mutants, --table.
exact: k01 k05 k06 k07 k08 k10 k12   computed: k02 k03 k04 k09 k11 k13   estimate: k14"""
import math, os, sys
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
PI, LN2 = math.pi, math.log(2); c, hb, G, kB = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.380649e-23
LP2 = hb*G/c**3; ELL = (0.667e-9, 10.607e-6); N = 1.4e28; YEAR = 3.156e7; AGE = 13.8e9*YEAR; SUN = 1.98841e30; TSKY = 2.7255
near = lambda a, b, t=.01: abs(a-b) <= t*max(abs(a), abs(b), 1e-300)
# small round hole in five directions: room in bits, weight in J; wide one in four
bits5 = lambda r, l: 2*PI**2*r**3/(4*LN2*LP2*l)
rad5 = lambda M, l: (4*M*LN2*LP2*l/(2*PI**2))**(1/3)
E5 = lambda r, l: 3*PI*c**4*r*r/(8*G*l)
bits4 = lambda r: PI*r*r/(LP2*LN2)
E4 = lambda r: r*c**4/(2*G)
G5, G4 = 106.75, 108.75                                       # kinds: on the plane; with gravity's two
# glow per beat as a share of the hole's weight, by rays: thermal flux g/2 pi^2 T^4/60 through 4 x (the caught disc)
def glow(D, S, g):
    """S in natural units; r = 1, so T = (D-3)/(4 pi), E = (D-2)/(D-3)... from dE = T dS with S ~ r^(D-2), E ~ r^(D-3)"""
    T = (D-3)/(4*PI); E = (D-2)/(D-3)*T*S
    R = np.linspace(1.0001, 6, 400001); b2 = (R*R/(1-R**(3.-D))).min()                     # the widest miss that is still caught
    return g/2*PI**2/60*T**4*4*PI*b2/E
def last(D, mu):
    """rays that go out from just over the edge while weight comes in, mu(v) as a share: least height at v = 0 that gets away"""
    p = D-3; f = lambda v, y: .5*(1-(1+mu(v))*(1+y)**(-p))
    def flees(y):
        v, h = 0., .02
        while v < 300:
            k1 = f(v, y); k2 = f(v+h/2, y+h/2*k1); k3 = f(v+h/2, y+h/2*k2); k4 = f(v+h, y+h*k3); y += h/6*(k1+2*k2+2*k3+k4); v += h
            if y > .3: return True
            if (1+mu(v))*(1+y)**(-p) > 1+1e-3 or y < -.01: return False
        return False
    lo, hi = 1e-14, .2
    for _ in range(36):
        m = math.sqrt(lo*hi); lo, hi = (lo, m) if flees(m) else (m, hi)
    return hi
life = lambda D, M, g: {5: math.log(2/glow(5, M*LN2, g)), 4: 2*math.log(1/glow(4, M*LN2, g))}[D]      # in beats, quiet sky

def k01(m=0):
    """two thin shells of light that cross at R (f_past f_future = f_left f_right): of what comes out X/(X + a) gets away, X the height over the edge after a share a fell in; nothing from under that edge. In 4, 5 and 7 directions"""
    ok = True
    for D in (4, 5, 7):
        p = D-3
        for a in (1e-9, 1e-3, .3, -1e-3):                 # under nought: the share has no top
            for z in (1e-9, 1e-4, .5, 9.):                     # z: R^p over the old edge
                q = 1+z; fp, fr = 1-1/q, 1-(1+a)/q; stays = (1-fr/fp)*q; X = z-(0 if m else a)
                ok &= near(1+a-stays, X/(X+a), 1e-5) if X > 0 else stays >= (1+a)*(1-1e-6)
    return ok, "X/(X+a)"
def k02(m=0):
    """own run of rays at the white edge: with a thin shell a the least height that gets away is a/2 (five), a (four); with a steady stream L a beat L/2 and 2L. So the face shuts after ln(2/a); 2 ln(1/a) beats, by far clocks at that place"""
    a = 1e-6; o = [last(5, lambda v: a*(1+m))/a, last(4, lambda v: a)/a, last(5, lambda v: a*v)/a, last(4, lambda v: a*v)/a]
    return all(near(x, y, .01) for x, y in zip(o, (.5, 1, .5, 2))), str(np.round(o, 3).tolist())
def k03(m=0):
    """what a hole glows a beat, by rays: weight over glow is 90 S/g in five directions (glow on the plane), 569 S/g in four"""
    o = (1/glow(5, 1., 1+m), 1/glow(4, 1., 1)); return near(o[0], 90, 1e-3) and near(o[1], 5120/9, 1e-3), "%.2f; %.2f" % o
SIZES = (7.1, 3.3e14, 3.6e16, 1e26, N)
def k04(m=0):
    """lives of a white face in a quiet sky: 2, 34, 38, 60, 65 beats; the record's 65 (own size) and 87 (room N^(4/3)) again; a star's 357"""
    o = [life(5, M*(1+99*m), G5) for M in SIZES+(N**(4/3),)]+[life(4, bits4(2*G*SUN/c**2), G4)]
    return all(abs(x-y) < .6 for x, y in zip(o, (2.1, 33.6, 38.3, 60., 65., 87., 358.))), str(np.round(o, 1).tolist())
def sky(r):
    """what the sky's cold light brings a wide hole a beat, as a share of its weight"""
    u = PI**2/15*(kB*TSKY)**4/(hb*c)**3; return u*PI*27/4*r*r*r/E4(r)
def k05(m=0):
    """which end: what comes in at the face is the sky's rain less the hole's own glow (equal warmth: nought). A warmer sky turns it black, a colder one ends it in a burst. In a sky like ours the line lies at 0.13 mm width: every small one bursts, every star's turns black"""
    d = 2*hb*c/(4*PI*kB*TSKY)*(1+m); S = 2*G*SUN/c**2; own = glow(4, bits4(S)*LN2, G4); small = hb*c/(2*PI*kB*rad5(1e26, ELL[1]))
    return near(d, 1.34e-4, .01) and sky(S) > 1e20*own and small > 1e6*TSKY, "%.3g m; star: rain over glow %.1e; 1e26 bits: %.1e K" % (d, sky(S)/own, small)
def k06(m=0):
    """a star's white end: the sky's cold light shuts it after some 224 beats, 2.2 ms; its own glow would after 357, 3.5 ms. What is left is a black hole of the same weight"""
    r = 2*G*SUN/c**2; t = 2*math.log(1/(2*sky(r)))*(1+m); q = life(4, bits4(r), G4); b = r/c
    return 215 < t < 230 and 350 < q < 362 and near(t*b, 2.2e-3, .03) and near(q*b, 3.5e-3, .03), "%.0f beats, %.2e s; %.0f, %.2e s" % (t, t*b, q, q*b)
def k07(m=0):
    """a hole made by falling together has no white part: run back from late and far, a ray sinks toward the edge by e a beat (five; two beats in four) and never gets there; so it comes to what fell in (a shell, 20 beats back) while that is still outside. In the full formula no shell is in the way, and it comes from the white edge"""
    o = []
    for D in (4, 5):
        y, v, h = .5, 0., .005
        while v > -20: g = lambda y: .5*(1-(1+y)**(3.-D)); y -= h*g(y-h/2*g(y)); v -= h
        o.append(y); ok = y > 0
    return ok and near(-math.log(o[1]), 20*(1+m), .1) and near(-math.log(o[0]), 10*(1+m), .15), "heights %.1e; %.1e" % tuple(o)
def k08(m=0):
    """still one-way shape with a throat (five directions, throat 0.6): what goes in D beats later comes out behind the white face D beats later, slow or light-like. So after ln(...) beats nothing new finds the old face white"""
    def through(v0, e, a=.6):
        x, v, t = 3., v0, 0.; h = .0005                         # ingoing clock v; e: energy by weight, e = 0 for light
        f = lambda x: 1-1/(x*x+a*a)
        for _ in range(200000):
            g = f(x); w = math.sqrt(max(0, e*e-g)) if e else 1.; vd = (1/(e+w)) if e else 0.
            x -= h*w; v += h*vd
            if x < -3: break
        return v
    o = [through(7+m, e)-through(0, e) for e in (0, 1.2, 3.)]; return all(abs(z-7) < 1e-9 for z in o), str(o)
# ---- whole states
def iso(n, rng): return np.linalg.qr(rng.normal(size=(2**n,)*2)+1j*rng.normal(size=(2**n,)*2))[0]
def ent(M):
    z = np.linalg.eigvalsh(M@M.conj().T if M.shape[0] <= M.shape[1] else M.T@M.conj()); z = z[z > 1e-14]; return float(-(z*np.log2(z)).sum())
def S(t, keep):
    r = [i for i in range(t.ndim) if i not in keep]; return ent(t.transpose(list(keep)+r).reshape(math.prod(t.shape[i] for i in keep), -1))
def hole(n, s, rng):
    """legs: old halves elsewhere O (s bits), next bit to come out b, rest of the hole h. Room n, s of it tied, the rest known"""
    U = iso(n, rng); return (U[:, :2**s].T/2**(s/2)).reshape(2**s, 2, 2**(n-1))
both = lambda t, A, B: S(t, A)+S(t, B)-S(t, A+B)
def fate(t, how, rng):
    """what befalls the old halves; a new leg W is the rest of the world"""
    s = int(math.log2(t.shape[0])); d = 2**s; x = t[:, None]
    if how == "stirred into the world": U = iso(s+2, rng)[:, [i*4 for i in range(d)]].reshape(d, 4, d); return np.einsum('xwo,obh->xwbh', U, t)
    if how == "read out": V = np.zeros((d, d, d)); V[range(d), range(d), range(d)] = 1; return np.einsum('xwo,obh->xwbh', V, t)
    if how == "all lost": return t[None]
    if how == "half lost": a = 2**(s//2); return t.reshape(a, d//a, 2, -1)
    return x
FATES = ("nothing", "stirred into the world", "read out", "half lost", "all lost")
def k09(m=0):
    """the old halves stirred into the world, read out, half or all lost: our hole's own state, its ties, and what its next bit shares with the rest of the hole don't change (1e-9). What the old halves by themselves hold does"""
    rng = np.random.default_rng(1102); o, rho, part = [], [], []
    for how in FATES:
        r2 = np.random.default_rng(5); t = fate(hole(6, 4, r2), how, rng)
        if m and how == "all lost": t = hole(6, 2, r2)[None]
        M = t.transpose(2, 3, 0, 1).reshape(64, -1); rho.append(M@M.conj().T); o.append((S(t, [2, 3]), both(t, [2], [3]))); part.append(both(t, [0], [2, 3]))
    return all(abs(a[0]-4) < 1e-9 and abs(a[1]-o[0][1]) < 1e-9 for a in o) and all(np.allclose(r, rho[0], atol=1e-9) for r in rho) and part[0] > 7.9 and part[4] < .1, \
        "ties %s; old halves alone share %s" % (np.round([a[0] for a in o], 3).tolist(), np.round(part, 2).tolist())
def k10(m=0):
    """the law behind k09: S(hole) is a number of the hole's own state, and no act elsewhere changes that state; so what the hole shares with all the rest together is 2 S before and after. Only word that comes here does: each tie read out there and told here (one bit) leaves one tie less"""
    rng = np.random.default_rng(3); n, s = 6, 4; t = hole(n, s, rng); o = []
    for k in range(s+1):                                       # k ties read and told: the state that we then give the hole
        q = t.reshape(2**k, 2**(s-k), 2, -1); o.append(np.mean([S(q[i]*2**(k/2), [1, 2]) for i in range(2**k)])+m)
    return all(abs(x-(s-k)) < 1e-9 for k, x in enumerate(o)), str(np.round(o, 6).tolist())
def k11(m=0):
    """old is a hole whose whole room is tied, and not one that is half tied: with room 9, the next bit's share in the old halves is 2 bits if all is tied, then 1.2, 0.6, 0.3, 0.15 with 1 to 4 blank, and under 0.01 at half"""
    rng = np.random.default_rng(11); o = [np.mean([both(hole(9, 9-x+(m if x else 0), rng), [1], [0]) for _ in range(4)]) for x in (0, 1, 2, 3, 4, 5)]
    return near(o[0], 2, 1e-6) and all(abs(a-b) < .09 for a, b in zip(o[1:5], (1.2, .6, .29, .145))) and o[5] < .09 and abs(both(hole(9, 9, rng), [1], [2])) < 1e-9, str(np.round(o, 3).tolist())
def k12(m=0):
    """feeding known bits at three times the hole's warmth: three in, one out, four more room, so each bit that comes in is one bit of blank room. A hundred of them leave under 2^-98 of a bit in doubt, whatever s. (Half tied, TIES' old rule, would ask 1.5 s.)"""
    ok = True
    for s in (7, 3.3e14, 1e26, N):
        s = int(s); i, g, room = 0, 0, s
        while i < 102: i, g, room = i+3, g+1, room+4
        ok &= room-(s+g) == i+m and 2.**-(i-2) < 2**-98.
    return ok, "102 in, blank 102"
def k13(m=0):
    """in seconds by far clocks at that place; and beside how long the same hole lives unfed (80 S^2.. by the same glow): the white end takes 3e-13 of it and less"""
    o = []
    for M, l in ((3.3e14, ELL[0]), (3.6e16, ELL[1]), (1e26, ELL[0]), (1e26, ELL[1])):
        b = rad5(M, l)/c; t = life(5, M, G5)*b*(1+m); whole = b/glow(5, M*LN2, G5)/2; o.append((t, t/whole))
    return near(o[0][0], 2.2e-29, .03) and near(o[1][0], 3.1e-27, .03) and near(o[2][0], 2.7e-25, .03) and near(o[3][0], 6.8e-24, .03) and all(x[1] < 5e-13 for x in o), str(["%.1e s, %.0e" % x for x in o])
def white_rest(M, l):
    """print's rule for a leftover that lets its ties out one by one: s of them on a weight E ask s^2 hbar/E (Preskill's count, in 2504.05492), here with the least hole of a bulk like ours"""
    return (M*LN2)**2*hb/E5((LP2*l)**(1/3), l)
def k14(m=0):
    """against it: a white leftover as print guesses it lasts 8e-7; 0.2 s if the hole began with one line's room, and longer than the world's age if it began with over 2.4e26; 4.8e25 bits"""
    a = (white_rest(3.3e14, ELL[0]), white_rest(3.6e16, ELL[1])); M = [math.sqrt(AGE/white_rest(1, l))*(1+m) for l in ELL]
    return near(a[0], 8.2e-7, .05) and near(a[1], .24, .08) and near(M[0], 2.4e26, .05) and near(M[1], 4.8e25, .05), "%.1e; %.2f s; from %.1e; %.1e bits on" % (*a, *M)
K = [v for k, v in sorted(globals().items()) if k[0] == "k" and k[1:].isdigit()]
def table():
    print("room | radius, m | beat, s | beats | seconds")
    for M in SIZES:
        for l in ELL: r = rad5(M, l); t = life(5, M, G5); print("%.1e | %.2e | %.1e | %.1f | %.1e" % (M, r, r/c, t, t*r/c))
    for w in (1, 10, 4.3e6):
        r = 2*G*SUN*w/c**2; t = 2*math.log(1/(2*sky(r))); q = life(4, bits4(r), G4); print("%g Suns, %.1e bits | %.2e | %.1e | sky %.0f, own glow %.0f | %.1e, %.1e" % (w, bits4(r), r, r/c, t, q, t*r/c, q*r/c))
if __name__ == "__main__":
    a = sys.argv[1:]; bad = 0
    if "--table" in a: table(); sys.exit()
    for f in K:
        ok, say = f(1 if "--mutants" in a else 0); good = (not ok) if "--mutants" in a else ok; bad += not good; print(f.__name__, "ok  " if good else "BAD ", say)
    print("%d of %d %s" % (len(K)-bad, len(K), "broken copies caught" if "--mutants" in a else "hold")); sys.exit(bad > 0)
