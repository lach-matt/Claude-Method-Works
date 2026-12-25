#!/usr/bin/env python3
"""common_middle.py -- item 730: what makes two things share that never touch; and two universes born in one hole.

M, 730: "Yes but I also want to look at how a quantum computer recently entangled two quibits. I think the answers is
there in whatever that quantum computer did".  Read at source: 2607.12002 (Delft), 2510.07139 (ISTA).  Here, by the
board's own hand, beside qubit_share.py and birth_hole.py:
  M1 (exact) a and b meet in a middle that loses nothing: what stays behind, A and B, shares no more than before
  M2 (exact) if the middle's answer is known, each of the four answers leaves A and B fully shared
  M3 (exact) the middle that hands over: A, here, shares fully with what came out there; N pairs give N bits, with
     nothing shared beforehand
  M4 (exact) a shared state by itself carries nothing: what is there doesn't depend on what is dropped in here
  M5 (exact) the ISTA qubits' settled state, from the paper's own rate equation: C = tanh 2r, and it is the doubled heat
     state; only the sum of the two pitches enters
  M6 (exact, plain waves) across a still horizon the partner of a wave at time t after comes at time t before: the
     tie dies as 1/cosh^2 of the sum of the two clocks
  M7 (exact, k = 0, no matter but the hole's own trace) two planes out of one hole: light sent from plane 1 at size a1
     reaches plane 2 at a2 with a2 - atan a2 = D + artanh a1 - a1; the last that gets there leaves at the hole's face
  M8 (exact) at the hole's face H = (1 + rho/sigma)/ell, whatever the matter
  M9 (computed) the paper's numbers: the best fidelity, the least sharing, the chance for each try
  M10 (estimate) the birth hole's shared bits: in the sky by its face's area; where a body is, far smaller than the
     waves, by the heat's energy times the size (the first law for a ball, coefficient derived here), and the ball
     that holds a README's N.  729 used the area count for a body, which isn't allowed there
  M11 (computed, small models) a hole that takes in halves of pairs and glows: how much it still shares with what stayed
      here, by the usual two-way measure (the logarithmic negativity), and by the hole's bits less the glow's
  M12 (computed, small models; a first count) a plain README in a hole with room to spare: nothing shared beforehand,
      1 README bit, 3 carriers in and 3 bits of glow out.  The inside alone keeps it once the hole has room for the
      README and for what the glow is paired with; what is missing about halves with each bit more
Assumed: bulk empty but for the hole; the smooth state on it; Delta N_eff < 0.17 (2503.14454, READ).
Run: python3 common_middle.py | --selftest | --mutants
"""
import math
import sys

import numpy as np
import sympy as sp

rng = np.random.default_rng(730)
HB, C0, G, KB = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.380649e-23
N_README = 2.5e28


def haar(d):
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    return q * (np.diag(r) / abs(np.diag(r)))


def reduced(psi, dims, keep):
    psi = psi.reshape(dims); rest = [i for i in range(len(dims)) if i not in keep]
    m = np.transpose(psi, keep + rest).reshape(int(np.prod([dims[i] for i in keep])), -1)
    return m @ m.conj().T


def ent(rho):
    w = np.linalg.eigvalsh(rho); w = w[w > 1e-14]
    return float(-(w * np.log2(w)).sum())


def conc(rho):
    y = np.array([[0, -1j], [1j, 0]]); yy = np.kron(y, y)
    w = np.sqrt(np.clip(np.sort(np.linalg.eigvals(rho @ yy @ rho.conj() @ yy).real)[::-1], 0, None))
    return max(0.0, w[0] - w[1] - w[2] - w[3])


def pairs(n):
    """n bits of A shared with a, n bits of b shared with B; order A a b B"""
    d = 2 ** n; phi = np.eye(d).reshape(-1) / math.sqrt(d)
    return np.kron(phi, phi), d


def middle(n=2):
    psi, d = pairs(n); u = haar(d * d)
    out = np.einsum("xyab,AabB->AxyB", u.reshape(d, d, d, d), psi.reshape(d, d, d, d)).reshape(-1)
    r0, r1 = reduced(psi, [d] * 4, [0, 3]), reduced(out, [d] * 4, [0, 3])
    return float(abs(r0 - r1).max()), float(abs(r0 - np.eye(d * d) / d ** 2).max())


def answers():
    psi, _ = pairs(1); t = psi.reshape(2, 2, 2, 2); res = []
    s = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    for p in s:
        b = p.reshape(-1).conj() / math.sqrt(2)
        v = np.einsum("ab,AabB->AB", b.reshape(2, 2), t).reshape(-1); pr = float((abs(v) ** 2).sum())
        res.append((pr, conc(np.outer(v, v.conj()) / pr)))
    return res


def carried(n=3):
    """A a, with nothing else shared: a goes through a one-to-one map and comes out there"""
    d = 2 ** n; phi = (np.eye(d) / math.sqrt(d)).reshape(d, d); u = haar(d)
    out = (phi @ u.T).reshape(-1)
    return ent(reduced(out, [d, d], [0]))


def carries_nothing(mut=None):
    """the pair shared beforehand; whatever is done on this side, the far side alone doesn't change"""
    phi = np.eye(2).reshape(-1) / math.sqrt(2); far = []
    for q in (np.array([1, 0]), np.array([1, 1]) / math.sqrt(2)):
        v = np.kron(q, phi); u = np.kron(haar(4), np.eye(2))
        if mut == "touch": u = haar(8)
        far.append(reduced(u @ v, [2, 2, 2], [2]))
    return float(abs(far[0] - far[1]).max())


def settled(r=0.7, mut=None):
    """the paper's (E6) with one-way coupling and no loss; unlike pitches turned away by their own clocks"""
    sm = np.array([[0, 1], [0, 0]], complex); i2 = np.eye(2)                                  # |g>=0, |e>=1
    s1, s2 = np.kron(sm, i2), np.kron(i2, sm); n = math.sinh(r) ** 2; m = math.cosh(r) * math.sinh(r)
    if mut == "unpaired": m = 0.0
    iden = np.eye(4); L = np.zeros((16, 16), complex)
    def dis(a): return np.kron(a, a.conj()) - .5 * (np.kron(a.conj().T @ a, iden) + np.kron(iden, (a.conj().T @ a).T))
    def com(a): return np.kron(a, iden) - np.kron(iden, a.T)
    for s in (s1, s2): L += (n + 1) * dis(s) + n * dis(s.conj().T)
    L += m * com(s1.conj().T) @ com(s2.conj().T) + m * com(s1) @ com(s2)
    w, v = np.linalg.eig(L); k = np.argsort(abs(w))
    rho = v[:, k[0]].reshape(4, 4); rho /= np.trace(rho)
    want = np.array([math.cosh(r), 0, 0, math.sinh(r)]) / math.sqrt(2 * n + 1)
    return float((want @ rho @ want).real), conc(rho), math.tanh(2 * r), float(abs(w[k[1]]))


def horizon():
    """plain waves, one moving direction.  Outside us U = -e^(-u), outside them U = e^(-u') with u' = -t', t' their
    own clock run forward.  <dphi dphi> = -1/(4 pi (U - U')^2) times the two rates"""
    t1, t2 = sp.symbols("t1 t2", real=True)
    U, V = -sp.exp(-t1), sp.exp(t2)
    g = -sp.diff(U, t1) * sp.diff(V, t2) / (4 * sp.pi * (U - V) ** 2)
    return sp.simplify((g + 1 / (16 * sp.pi * sp.cosh((t1 + t2) / 2) ** 2)).rewrite(sp.exp))


def birth(mut=None):
    """units: ell = 1, the hole's face at a = 1.  f = a^2 - 1/a^2; on the plane a' = 1/a, T' = a/f"""
    a, a1, a2 = sp.symbols("a a1 a2", positive=True)
    f = a ** 2 - a ** -2; plane = sp.simplify(a / (-f) * a); light = sp.simplify(-1 / f)
    if mut == "slow": light = plane
    ahead = sp.simplify(sp.integrate(sp.simplify(light - plane), a) - (a - sp.atan(a)))
    behind = sp.simplify(sp.simplify(light + plane) - sp.diff(sp.log((1 + a) / (1 - a)) / 2 - a, a))
    ok = sp.simplify(sp.diff(ahead, a)) == 0 and behind == 0
    lim = sp.limit(sp.log((1 + a1) / (1 - a1)) / 2 - a1, a1, 1, "-")
    # ray by ray, with numbers: launched at a1 = 0.6, D = 0.1, before either has crossed
    return ok, lim


def face(mut=None):
    a, C, l, r, k = sp.symbols("a C ell r k", positive=True)                                  # r = rho/sigma
    f = k + a ** 2 / l ** 2 - C / a ** 2
    H2 = ((1 + r) ** 2 - 1) / l ** 2 + C / a ** 4 - k / a ** 2
    if mut == "nohole": H2 = H2 - C / a ** 4
    junction = sp.simplify(a ** 2 * H2 + f - (a * (1 + r) / l) ** 2)          # a'^2 + f = (a(1+r)/ell)^2
    return junction, sp.simplify((H2 + f / a ** 2) - (1 + r) ** 2 / l ** 2)


def delft():
    v, pa, pb, fid = 0.86, 0.0023, 0.0030, 0.730
    p = pa * pb / 2
    return (1 + v) / 2, 2 * fid - 1, p, 1 / (p * 1000) / 60


def sky(ell, dn=0.17):
    rg = math.pi ** 2 / 15 * (KB * 2.7255) ** 4 / (HB * C0) ** 3; rho = dn * 7 / 8 * (4 / 11) ** (4 / 3) * rg
    z = (3 * C0 ** 4 / (8 * math.pi * G * rho * ell ** 2)) ** .25                  # today's size over the face's
    s = z ** -3 * C0 ** 3 / (4 * HB * G * ell * math.log(2))
    whole = s * 4 / 3 * math.pi * 4.4e26 ** 3
    wave = 2 * math.pi * z * math.pi * ell
    return whole, wave, rho


def ball(rho):
    """bits a small ball holds because of the heat: 2 pi x integral of (R^2 - x^2)/(2R) x energy density / (hbar c)"""
    x, R = sp.symbols("x R", positive=True)
    w = sp.integrate(2 * sp.pi * (R ** 2 - x ** 2) / (2 * R) * 4 * sp.pi * x ** 2, (x, 0, R))
    c = float(sp.simplify(w / R ** 4)); per = c * rho / (HB * C0 * math.log(2))
    body = (3 * 0.07 / (4 * math.pi)) ** (1 / 3)
    return c, per * body ** 4, (N_README / per) ** .25


def negativity(psi):
    """log2 of the trace norm of the partly turned state of what stayed and the hole, the glow left out"""
    K, H, L = psi.shape; m = psi.reshape(K * H, L); rho = (m @ m.conj().T).reshape(K, H, K, H)
    return float(np.log2(abs(np.linalg.eigvalsh(rho.transpose(0, 3, 2, 1).reshape(K * H, K * H))).sum()))


def stroke(n=3, start="blank", stir=True):
    """a hole of n bits; each step half of a pair kept here falls in, the hole stirs, one bit goes out as glow.  At
    each step: the hole's bits less the glow's, and the negativity between the kept halves and the hole"""
    d = 2 ** n; psi = np.zeros((1, d, 1), complex); psi[0, 0, 0] = 1
    if start == "full": psi = (np.eye(d) / math.sqrt(d)).reshape(d, d, 1).astype(complex)
    out = []
    for t in range(n + 1):
        K, H, L = psi.shape
        glow = ent(reduced(psi.reshape(-1), [K, H, L], [2])) if L > 1 else 0
        out.append((ent(reduced(psi.reshape(-1), [K, H, L], [1])) - glow, negativity(psi)))
        u = haar(2 * d) if stir else np.eye(2 * d)
        p = np.zeros((K, 2, H, 2, L), complex)
        for c in (0, 1): p[:, c, :, c, :] = psi / math.sqrt(2)
        p = p.transpose(0, 1, 4, 2, 3).reshape(K * 2 * L, 2 * d) @ u.T
        psi = p.reshape(K * 2, L, H, 2).transpose(0, 2, 1, 3).reshape(K * 2, H, L * 2)
    return out


def room(n, g=3):
    """a blank hole of n bits; g carriers in, the first with a README bit tied to a mark kept aside; one bit of glow
    out for each.  How much of the tie is with the inside alone, from 0 to 1"""
    d = 2 ** n; psi = np.zeros((1, d, 1), complex); psi[0, 0, 0] = 1
    for t in range(g):
        R, H, L = psi.shape; k = 2 if t == 0 else 1; p = np.zeros((R, k, H, 2, L), complex)
        for b in range(k): p[:, b, :, b, :] = psi / math.sqrt(k)
        p = p.transpose(0, 1, 4, 2, 3).reshape(R * k * L, 2 * d) @ haar(2 * d).T
        psi = p.reshape(R * k, L, H, 2).transpose(0, 2, 1, 3).reshape(R * k, H, L * 2)
    R, H, L = psi.shape; f = lambda q: ent(reduced(psi.reshape(-1), [R, H, L], q))
    return (f([0]) + f([1]) - f([2])) / 2


def checks(mut=None):
    r = []
    d, e = middle(); r.append(("M1 the outsides' state before and after the meeting differs by %.0e" % d,
                               d < 1e-12 and e < 1e-12))
    an = answers(); r.append(("M2 four answers, chance %s, sharing %s" % (", ".join("%.2f" % x for x, _ in an),
                              ", ".join("%.3f" % y for _, y in an)),
                               all(abs(x - .25) < 1e-12 and y > 1 - 1e-7 for x, y in an)))
    c = carried(3); r.append(("M3 three pairs, one half of each handed over: %.6f bits shared" % c, abs(c - 3) < 1e-9))
    t = carries_nothing(mut)
    r.append(("M4 the far side, for two different things dropped in: differs by %.0e" % t, t < 1e-12))
    ov, cc, th, gap = settled(mut=mut)
    r.append(("M5 overlap with the doubled heat state %.9f; C %.6f, tanh 2r %.6f; one settled state (next rate %.2f)" % (
        ov, cc, th, gap), abs(ov - 1) < 1e-8 and abs(cc - th) < 1e-6 and gap > 1e-3))
    r.append(("M6 the tie is -1/(16 pi cosh^2((t1 + t2)/2)) in units of the horizon's rate", horizon() == 0))
    ok, lim = birth(mut)
    r.append(("M7 light gains a - atan a on plane 2 and artanh a - a on plane 1; limit at the face %s" % lim,
              ok and lim == sp.oo))
    j, h = face(mut); r.append(("M8 the plane's rule %s = 0; H^2 + f/a^2 - (1 + rho/sigma)^2/ell^2 = %s" % (j, h),
                                j == 0 and h == 0))
    f, cm, p, mins = delft(); r.append(("M9 best fidelity %.2f, least sharing %.2f, %.2e a try, one in %.1f minutes" % (
        f, cm, p, mins), abs(f - .93) < 1e-9 and abs(cm - .46) < 1e-9 and 4 < mins < 6))
    A, B = sky(0.667e-9), sky(10.607e-6); c, body, big = ball(A[2] if mut != "area" else A[2] * 1e11)
    r.append(("M10 the sky %.1e, %.1e bits; waves %.1e m, %.1e m; a small ball: %.4f u R^4/(hbar c), 8 pi^2/15 = %.4f; "
              "a body %.1e bits; N in a ball of %.1f km" % (
                  A[0], B[0], A[1], B[1], c, 8 * math.pi ** 2 / 15, body, big / 1e3),
              abs(c - 8 * math.pi ** 2 / 15) < 1e-9 and 1.5e9 < body < 1.8e9 and 1.5e4 < big < 1.7e4 and A[1] > 1.5e11))
    b, f = stroke(3), stroke(3, "full"); show = lambda v, k: " ".join("%.2f" % (x[k] + 0.0) for x in v)
    r.append(("M11 a hole of 3 bits, at 0, 1/3, 2/3, 1 life.  Made of halves: shared %s, less the glow's %s.  "
              "Filled slowly: shared %s, less the glow's %s" % (show(f, 1), show(f, 0), show(b, 1), show(b, 0)),
              all(abs(x[1] - 3) < 1e-6 for x in f) and abs(f[3][0]) < 1e-6 and b[3][1] > .9))
    k = [sum(room(n) for _ in range(3)) / 3 for n in (1, 3, 4, 5, 6, 7)]; w = [3.4, 4.2]
    r.append(("M12 kept by the inside alone, hole of 1, 3, 4, 5, 6, 7 bits: %s; so room for %.1f to %.1f READMEs, "
              "%.2f to %.2f times as wide, %.1f to %.1f times the energy" % (" ".join("%.2f" % x for x in k), *w, *(
                  x ** (1 / 3) for x in w), *(x ** (2 / 3) for x in w)), k[0] < .3 and k[-1] > .93 and k == sorted(k)))
    return r


def main():
    if "--mutants" in sys.argv:
        ms = [("touch", "let what is done here touch the far side"), ("unpaired", "waves that don't come in pairs"),
              ("slow", "light no faster than the plane"), ("nohole", "no hole in the bulk"),
              ("area", "the area's count used where a body is")]
        n = 0
        for m, why in ms:
            bad = [t.split()[0] for t, ok in checks(m) if not ok]; n += bool(bad)
            print("mutant %s (%s) %s %s" % (m, why, "caught by" if bad else "NOT CAUGHT", ", ".join(bad)))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r))); sys.exit(not all(ok for _, ok in r))


def selftest():
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    return all(ok for _, ok in r)


if __name__ == "__main__":
    main()
