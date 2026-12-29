#!/usr/bin/env python3
"""check_law_909.py -- second reader of item 909: the law that a bulk of eight directions is never at rest.
Own code, written before the three pages' scripts were opened.  Own frame: h = e^(t/d) u, t = ln det h (the size's own
clock), u the shape at unit volume.  python3 check_law_909.py [--selftest | --mutants | --words]"""
import math, os, re, sys
import numpy as np

RNG = np.random.default_rng(909)
HB, C, G, KB = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.380649e-23
LP = math.sqrt(HB * G / C**3)
ELL = (0.667e-9, 10.607e-6)
two = lambda v: "; ".join("%.3g" % x for x in v)


def spd(d, s=.6, unit=False):
    a = RNG.normal(size=(d, d)) * s; a = (a + a.T) / 2
    if unit: a -= np.eye(d) * np.trace(a) / d
    w, v = np.linalg.eigh(a); return (v * np.exp(w)) @ v.T


def fun(h, f):
    w, v = np.linalg.eigh(h); return (v * f(w)) @ v.T


def cone(h, p, l=None):
    """the push squared in the tie, for the numbers h and a push p (both square and alike across): tr(hphp) - l
    tr(hp)^2"""
    d = len(h); l = 1 / (d - 1) if l is None else l
    m = h @ p; return np.trace(m @ m) - l * np.trace(m)**2


def k1(bad=False):
    """the tie's push squared: one minus, all else plus; and in (size, unit shape) it is |u-part|^2 - (d/(d-1))
    (size-part)^2, the same cone at every spot of shape space"""
    out = []
    for d in (2, 3, 7):
        n = d * (d + 1) // 2; h = spd(d); B = []
        for i in range(d):
            for j in range(i, d):
                e = np.zeros((d, d)); e[i, j] = e[j, i] = 1 if i == j else .5; B.append(e)
        l = 1 / (d - 1) if not bad else -1 / (d - 1)
        M = np.array([[(cone(h, a + b, l) - cone(h, a, l) - cone(h, b, l)) / 2 for b in B] for a in B])
        w = np.linalg.eigvalsh(M); out.append((int((w > 0).sum()), int((w < 0).sum())) == (n - 1, 1))
        p = RNG.normal(size=(d, d)); p = p + p.T; m = h @ p; tr = np.trace(m); m0 = m - np.eye(d) * tr / d
        out.append(abs(cone(h, p, l) - (np.trace(m0 @ m0) - (d / (d - 1)) * (tr / d)**2)) < 1e-9 * (1 + tr**2))
    return all(out), "d = 2, 3, 7: 2+1, 5+1, 27+1; size's slope at most sqrt(7/6) = %.3f a step of " \
        "shape" % math.sqrt(7 / 6)


def dist(u, q):
    r = fun(q, lambda w: w**-.5); return math.sqrt((np.log(np.linalg.eigvalsh(r @ u @ r))**2).sum())


def k2(bad=False):
    """the lens: every face of {way(u,q) + c phi(t) + M psi(rest) < r} has a push squared above nought, for all the
    unit shapes of seven directions, so no solution can end there (Holmgren, 1901; John, 1949)"""
    c, d, low = (.97 if not bad else 1.4), 7, 9.
    for _ in range(60):
        q, h = spd(d, .8, True), spd(d, .9); eps = 1e-5
        t0 = RNG.normal()
        def F(x):
            t = math.log(np.linalg.det(x)); u = x * math.exp(-t / d)
            return dist(u, q) + c * math.sqrt((d - 1) / d) * math.sqrt(1e-4 + (t - t0)**2)
        g = np.zeros((d, d))
        for i in range(d):
            for j in range(i, d):
                e = np.zeros((d, d)); e[i, j] = e[j, i] = eps
                s = (F(h + e) - F(h - e)) / (2 * eps); g[i, j] = g[j, i] = s if i == j else s / 2
        low = min(low, cone(h, g))
    return low > 1 - .97**2 - 1e-3, "60 random places, least push squared %.3f (theory: 1 - c^2 = %.3f)" % (low, 1 - c
        * c)


def k3(bad=False):
    """on a net, exact in whole numbers: a wave with any hill at all, begun at one shape only, is found in every column
    n steps off within n steps of the size's clock, earlier or later"""
    N, ok, one = 24, True, None
    for run in range(20):
        V = lambda t, x: (hash((run, t, x)) % 7) - 3
        a = {0: {0: 1}, 1: {0: int(RNG.integers(-2, 3))}}
        def step(now, old, t):
            new = {}
            for x in range(-N - 2, N + 3):
                l, r = now.get(x - 1, 0), now.get(x + 1, 0)
                if bad and x == 6: l = 0                                      # one tie between neighbours cut
                v = l + r + V(t, x) * now.get(x, 0) - old.get(x, 0)
                if v: new[x] = v
            return new
        for t in range(1, N + 1): a[t + 1] = step(a[t], a[t - 1], t)
        for t in range(0, -N - 1, -1): a[t - 1] = step(a[t], a[t + 1], t)
        ok &= all(any(a[t].get(x) for t in a if abs(t) <= abs(x) + 1) for x in range(-N, N + 1))
        one = [len(a[t]) for t in range(-3, 1)]
    return ok, "20 hills, 49 columns each: all met; shapes there at readings -3 to 0: %s" % one


def k4(bad=False):
    """across a face that isn't null, nought height and slope leave nothing, order by order; across a null one a free
    function stays: the one way out, and it hangs only the size on the rest"""
    import sympy as sp
    t, x, y = sp.symbols("t x y"); V = 1 + t * x + 2 * y * y - x * t * t
    s = 0 if not bad else 1
    # Psi = sum X^k f_k(T, y), X = x - s t, T = t : P = -(dT - s dX)^2 + dX^2 + dy^2 - V
    f = [sp.Integer(0), sp.Integer(0)]; free = []
    for k in range(5):
        lead = (k + 2) * (k + 1) * (1 - s * s)                                # what stands before f_(k+2)
        free.append(lead == 0)
        if lead == 0: break
        src = sp.diff(f[k], t, 2) - sp.diff(f[k], y, 2) - 2 * s * (k + 1) * sp.diff(f[k + 1], t) + sum(
            sp.Poly(V, x).coeff_monomial(x**j) * f[k - j] for j in range(0, k + 1))
        f.append(sp.expand(src / lead))
    return not any(free) and all(v == 0 for v in f), "seven orders nought across x = 0; across x = t the next is free"


def room(D):
    d = D - 1; n = d * (d + 1) // 2; return n - 1, D, d, n - 1 - d          # open, one history's, marks, unlike


def k5(bad=False):
    """27 open a spot against 8 that one history has: from four directions up it is shut out, in three it isn't; the
    27 are 7 marks and the 20 kinds of wave: 5 = 3 + 2 in ours, 2 = 2 + 0 in three"""
    lim = 4 if not bad else 3
    ok = all((room(D)[0] > room(D)[1]) == (D >= lim) for D in range(3, 40))
    ok &= all(room(D)[3] == D * (D - 3) // 2 for D in range(3, 40)) and room(8) == (27, 8, 7, 20)
    return ok, "three %s, four %s, eight %s (open, one history's, marks, unlike)" % (room(3), room(4), room(8))


def slopeR(h, dh):
    """the bend of h with first slopes dh[k,i,j], second slopes nought, straight from the turning numbers"""
    hi = np.linalg.inv(h)
    low = .5 * (np.einsum("kij->ijk", dh) + np.einsum("jik->ijk", dh) - dh)
    g = np.einsum("ia,ajk->ijk", hi, low); dhi = -np.einsum("ia,kab,bj->kij", hi, dh, hi)
    dg = np.einsum("lia,ajk->lijk", dhi, low)
    return (np.einsum("jl,iijl->", hi, dg) - np.einsum("jl,liij->", hi, dg) + np.einsum("jl,iim,mjl->", hi, g, g)
            - np.einsum("jl,ilm,mij->", hi, g, g))


def k6(bad=False):
    """B, a push next door: what is left of the tie is q(pq - x^2)/2 for a stretch, never nought; for a shear a cubic
    in the shape at x, blind to size, nought for some shapes only; so A forbids both"""
    d, least, sh = 7, 9e9, []
    for _ in range(300):
        h = spd(d); m = np.linalg.inv(h); dh = np.zeros((d, d, d)); k = 1 if not bad else 0; dh[k, 0, 0] = 1
        v = slopeR(h, dh); p, q, x = m[k, k], m[0, 0], m[k, 0]
        if not bad and abs(v - q * (p * q - x * x) / 2) > 1e-8 * (1 + abs(v)): return False, "form"
        least = min(least, v)
        dh = np.zeros((d, d, d)); dh[2, 0, 1] = dh[2, 1, 0] = 1
        a, b = slopeR(h, dh), slopeR(3 * h, dh); sh.append(abs(b * 27 - a) < 1e-8 * (1 + abs(a)))
    m = np.eye(d); m[2, 0] = m[0, 2] = m[2, 1] = m[1, 2] = .83; m[0, 1] = m[1, 0] = .4   # a shape where it turns sign
    neg = slopeR(np.linalg.inv(m), dh)
    return least > 1e-6 and all(sh) and neg < 0, "stretch: least of 300 is %.3g; shear: scales as size^-3, and is " \
        "%.2f at one shape" % (least, neg)


def bend(f, x0=None):
    """the bend at the middle of a 3^d block of a net, f(steps) the shape there: middle slopes, second slopes"""
    d = len(f(())); e = lambda *k: f(tuple(sorted(k)))
    h = f(()); dh = np.array([(e((k, 1)) - e((k, -1))) / 2 for k in range(d)])
    dd = np.zeros((d,) * 4)
    for i in range(d):
        for j in range(d):
            if i == j: dd[i, i] = e((i, 1)) - 2 * h + e((i, -1))
            else: dd[i, j] = sum(s * t * e((i, s), (j, t)) for s in (1, -1) for t in (1, -1)) / 4
    m = np.linalg.inv(h)
    return slopeR(h, dh) + np.einsum("ia,jb,ijab->", m, m, dd) - np.einsum("ij,ab,ijab->", m, m, dd)


def k7(bad=False):
    """the total push of the size, in a closed bulk: settled, it would pin the bend at every spot, (d-1)(bend part) +
    d(constant part) = 0; the slopes of two such ties at one spot are not both one null way, and A forbids that.  So a
    closed flat bulk's size is without push only if its waves are left out"""
    d = 7; h = spd(d); dh = RNG.normal(size=(d, d, d)); dh = dh + dh.transpose(0, 2, 1); s = 1.7
    p = RNG.normal(size=(d, d)); p = p + p.T
    vR = lambda s_: math.sqrt(np.linalg.det(s_ * h)) * slopeR(s_ * h, s_ * dh)
    kin = lambda s_: cone(s_ * h, p / s_) / math.sqrt(np.linalg.det(s_ * h))
    e = [math.log(abs(f(s) / f(1))) / math.log(s) for f in (kin, vR, lambda s_: math.sqrt(np.linalg.det(s_ * h)))]
    ok = np.allclose(e, (-d / 2, (d - 2) / 2, d / 2)); d, least = 3, 9e9
    for _ in range(25):                                                       # three ways of space, uneven nets
        net = {}
        def at(p_): return net.setdefault(p_, spd(3, .3))
        def R_at(c, x):                                                        # bend at spot c, with x put at spot 0
            def f(k):
                q = list(c)
                for i, s_ in k: q[i] += s_
                q = tuple(q); return x if q == (0, 0, 0) else at(q)
            return bend(f)
        x0 = at((0, 0, 0)); G_ = []
        for c in ((0, 0, 0), (1, 0, 0)):
            g = np.zeros((3, 3))
            for i in range(3):
                for j in range(i, 3):
                    E = np.zeros((3, 3)); E[i, j] = E[j, i] = 1e-5
                    v = (R_at(c, x0 + E) - R_at(c, x0 - E)) / 2e-5; g[i, j] = g[j, i] = v if i == j else v / 2
            G_.append(g / np.abs(g).max())
        if bad: G_ = [np.outer(*[np.linalg.cholesky(np.linalg.inv(x0))[:, 0]] * 2) * 0] * 2
        cc = [abs(cone(x0, G_[0])), abs(cone(x0, G_[1])), abs(cone(x0, G_[0] + G_[1]))]; least = min(least, max(cc))
    return bool(ok and least >
        1e-3), "degrees of push part, bend, constant: %s; the two slopes, least of 25 nets: %.2f, " \
        "never both null" % (two(e), least)


def k8(bad=False):
    """BREAK's floor: over a time T the mean push squared is at least sqrt(1 - (sin wT/wT)^2) of the least motion's"""
    worst, ok = 1., True
    for th in (.01732, .3, 1., math.pi, 4.4934, 9.):
        n = 4001; s = (np.arange(n) + .5) / n * th; c, z = np.cos(s), np.sin(s)
        M = np.array([[(c * c).mean(), -(c * z).mean()], [-(c * z).mean(), (z * z).mean()]])
        low = 2 * math.sqrt(np.linalg.det(M)) / (1 if not bad else 2); th_ = math.sqrt(1 - (math.sin(th) / th)**2)
        ok &= abs(low - th_) < 2e-3 * th_ + 1e-6; worst = min(worst, th_ if th >= math.pi else 1)
    return ok and abs(worst - .976) < 1e-3, "0.976 from half a swing on; a hundredth for 1/%.0f of a swing, at %.0f " \
        "times the least energy" % (2 * math.pi / .01732, (100 + .01) / 2)


def k9(bad=False):
    """springs: no patch up to half the ring has a sure answer in the least motion: each of its own swings is above
    the least one; a spring by itself has"""
    import mpmath as mp
    mp.mp.dps = 60; n = 14; low = []
    A = mp.matrix(n)
    for i in range(n):
        A[i, i] = mp.mpf(2) + mp.mpf(1) / 10
        if not bad: A[i, (i + 1) % n] = A[(i + 1) % n, i] = -1
    w, v = mp.eigsy(A)
    f = lambda e: v * mp.diag([x**e for x in w]) * v.T / 2
    X, P = f(mp.mpf(-1) / 2), f(mp.mpf(1) / 2)
    for k in range(1, 8):
        x, p = X[:k, :k], P[:k, :k]; L = mp.cholesky(x); m = L.T * p * L
        low.append(mp.sqrt(mp.eigsy(m, eigvals_only=True)[0]) - mp.mpf(1) / 2)
    return all(q > mp.mpf(10)**-40 for q in low), "above the least by " + ", ".join(mp.nstr(q, 2) for q in low)


def rms(D, kinds, G_l, s):
    """root mean square of a D-direction wave's height over a soft ball of width s; G_l^(D-2) is gravity's strength"""
    d = D - 1; ball = 2 * math.pi**(d / 2) / math.gamma(d / 2)
    return math.sqrt(kinds * 32 * math.pi * ball / (2 * math.pi)**d / 2 * math.gamma((d - 1) / 2) / 2) * (G_l /
        s)**((D - 2) / 2)


def k10(bad=False):
    """how much: 0.293 (l8/s)^3 for all 20 kinds, 1.6 l_P/s for our two; one kind, at a wall's a/sqrt 3, 0.07; 0.008.
    The three pages agree once the ruler and the kinds are the same"""
    K = 32 if not bad else 16
    a, b = rms(8, 20, 1, 1) * math.sqrt(K / 32), rms(4, 2, 1, 1) * math.sqrt(K / 32)
    l5 = [(LP**2 * x)**(1 / 3) for x in ELL]; w = []
    for m in (1.53, 6.):
        w.append((2 * m**3 / 15)**(1 / 6) / m)                                # l8/a: G8 = G 2 l a^3/15 (753), l5^3 = G l
    all20, one = [a * r**3 for r in w], [a / math.sqrt(20) * (r * math.sqrt(3))**3 for r in w]
    hole = [rms(5, 5, l, r) for l, r in zip(l5, (8.5e-18, 2.1e-16))]
    ok = abs(a - .293) < 1e-3 and abs(b - 1.596) < 2e-3 and abs(hole[0] / 2e-14 - 1) < .05 and abs(one[0] - .07) < .01
    return ok, "%.3f, %.2f; at s = a %s (20 kinds); at a/sqrt 3, one kind %s, all %s; the hole %s" % (
        a, b, two(all20), two(one), two([5.196 * q for q in all20]), two(hole))


def k11(bad=False):
    """our sky: along no way in time do its plain numbers stay: bend^2 parts and warmth fall with the size; so no move
    in time leaves plane and bulk as they are.  In a sky of dark energy only the bend would stay, and nothing is shown"""
    m, r, L = (.31, 9e-5, .69) if not bad else (0., 0., 1.)
    H2 = lambda a: m / a**3 + r / a**4 + L
    R = lambda a: 3 * m / a**3 + 12 * L                                        # bend in units of H0^2
    q = lambda a: L - m / (2 * a**3) - r / a**4                                 # how fast the growth grows
    S = lambda a: 9 * q(a)**2 + 3 * (q(a) + 2 * H2(a))**2                      # the bend's parts, squared and summed
    a = np.linspace(.05, 40, 400); dR, dS = np.diff(R(a)), np.diff(S(a))
    sig = (4.50 - 2.725) / .17
    return bool((dR < 0).all() and (dS <
        0).all()) and sig > 10, "falls at every size from 0.05 to 40; warmth unlike by " \
        "%.0f sigma; growth now %.0f km/s a megaparsec is a push" % (sig, 72)


def k12(bad=False):
    """if gravity is plain and answers thing by thing: what stays of a thing in two places at once is at most the
    overlap of the two answers.  No clock, no kind of law, no number of directions is asked"""
    ok = True
    for _ in range(300):
        n = int(RNG.integers(2, 7)); K = [RNG.normal(size=(3, 2)) + 1j * RNG.normal(size=(3, 2)) for _ in range(n)]
        S = sum(k.conj().T @ k for k in K); W = fun_c(S); K = [k @ W for k in K]          # chances add to one
        psi = np.ones((2, 2)) / 2 if not bad else np.array([[.5, .9], [.9, .5]])
        rho = [np.array([[k[:, i].conj() @ k[:, j] for j in range(2)] for i in range(2)]) * psi for k in K]
        c = sum(abs(r[0, 1]) for r in rho); p = [np.array([r[i, i].real for r in rho]) for i in range(2)]
        ok &= c <= np.sqrt(p[0] * p[1]).sum() + 1e-12
    r = np.zeros((2, 2)); sharp = np.sqrt(np.array([.5, 0]) * np.array([0, .5])).sum()
    s = 1.; d = np.linspace(0, 6, 4); g = np.exp(-d**2 / (8 * s * s))
    return ok and sharp == 0, "300 random answers; two sharp, unlike ones leave %g; two blurred by s, set d apart, at " \
        "most e^(-d^2/8s^2): %s" % (sharp, two(g))


def fun_c(S):
    w, v = np.linalg.eigh(S); return (v * w**-.5) @ v.conj().T


def k13(bad=False):
    """'that is why the whole shows no change' falls: a whole in which nothing moves shows none either; and with an
    outer end of its own energy a whole does change"""
    H = np.diag([1., 2., 3.]); T = np.kron(H, np.eye(3)) - np.kron(np.eye(3), H)
    plain = np.kron(np.eye(3)[0], np.eye(3)[0]); moving = np.eye(3).reshape(-1) / math.sqrt(3)
    other = np.kron(np.ones(3), np.eye(3)[0]) / math.sqrt(3)
    if bad: plain = other
    spread = lambda s: (s @ (np.kron(H, np.eye(3))**2 @ s)) - (s @ (np.kron(H, np.eye(3)) @ s))**2
    still = [bool(np.linalg.norm(T @ s) < 1e-12) for s in (plain, moving, other)]
    return still == [True, True,
        False] and spread(plain) < 1e-12 < spread(moving), "no change: %s; energies inside: one; " \
        "three; three" % still


def k14(bad=False):
    """a list of histories, even an endless one, can't be the whole: each fills at most 8 of 27 ways a spot, so it has
    no share of the room, and the endless sum of noughts is nought; shown on 2 of 3 ways, share against grain"""
    out = []
    for g in (8, 16, 32, 64):
        seen = set()
        for j in range(6):                                                     # six bent sheets in a room of three ways
            for a in range(2 * g):
                for b in range(2 * g):
                    u, v = a / (2 * g), b / (2 * g)
                    if not bad: p = (u, v, (.5 + .4 * math.sin(3 * u + j) * math.cos(2 * v + 2 * j)))
                    else: p = (u, v, (a * 7 + b * 13 + j * 5) % g / g)
                    seen.add(tuple(int(q * g) for q in p))
        out.append(len(seen) / g**3)
    return all(b < .65 * a for a, b in zip(out, out[1:])), "share of the room by finer grain: %s" % two(out)


def k15(bad=False):
    """a turn's total push and a count may be settled for ever, by the whole law: every tie is blind to them; at one
    spot the push of the same angle can't be"""
    th = RNG.normal(size=6); c = .7; w = 1 + RNG.random(6)
    V = lambda t: sum(w[i] * (t[i] - t[(i + 1) % 6])**2 for i in range(6))
    same = abs(V(th + c) - V(th)) < 1e-12; e = np.eye(6)[2] * 1e-3
    here = (V(th + e) + V(th - e) - 2 * V(th)) / 1e-6 if not bad else 0
    return same and here > 1, "total: nothing in the tie feels it; one spot: second slope %.2f, never nought" % here


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15]


def words():
    here = os.path.dirname(os.path.abspath(__file__)); good = n = 0
    for line in open(os.path.join(here, "..", "CHECK-LAW-909.md"), encoding="utf-8"):
        m = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", line.rstrip("\n"))
        if not m: continue
        raw = open(os.path.join(here, "..", m[1]), encoding="utf-8").read()
        text = " ".join(raw.split()); k = 0
        for part in re.findall(r"«([^«»]*)» → «([^«»]*)»", m[2]):
            old, new = [" ".join(q.replace("¦", "|").split()) for q in part]
            n += 1; k += 1; ok = text.count(old) <= 1 and old != new; good += ok     # worked in: gone, or once
            if not ok: print("  stands %d times in %s: %s" % (text.count(old), m[1], old[:90]))
        print("  %s: %d changes" % (m[1], k))
    print("words: %d of %d old texts stand once" % (good, n)); return good == n > 0


def main():
    a = sys.argv[1:] or ["--selftest"]
    if "--words" in a: return 0 if words() else 1
    bad, n = "--mutants" in a, 0
    for f in CHECKS:
        ok, say = f(bad); good = bool(ok) != bad; n += good
        print("%-4s %s  %s | %s" % (f.__name__, "ok " if good else "NO ", f.__doc__.split("\n")[0], say))
    print("%d of %d %s" % (n, len(CHECKS), "broken copies caught" if bad else "checks hold"))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__": sys.exit(main())
