#!/usr/bin/env python3
"""lit_730.py -- item 730, the arithmetic of LITERATURE-730.md, and a look-up of its quotations.

READ     : published numbers and formulas, each with its source beside it (arXiv number, or a news tag).
exact    : X1 (the settled two-qubit state is dark, and its sharing is tanh 2r), X2 (the swapping identity; the
           unsorted pair is unshared; an unlabelled mixture of two Bell states is unshared), X3 (the plane in the hole:
           hep-th/0102042 eqs. 10, 11, 20, 24), X4 (the two logs of hep-ph/0103214 eqs. 29, 38 are one), X5 (the white
           hole's lifetime, 1802.04264 eq. 28), X6 (bits go as the 3/4 power of the dark heat).
computed : A1 to A4 (the experiments' own numbers), B1 (the 2012 experiment's numbers), K1, K2 (quant-ph/0307158:
           0.92 and 0.638 got again from its equations), V1 (local acts on a random state don't raise the shared
           entropy on average), C1 (2111.04392 eq. 7: the reach of two still detectors), E1 to E6 (dark radiation).
estimate : E7 (how hot the plane was when it left the hole, if it did).
assumed  : standard-model count 106.75 and 10.75; one neutrino kind is 7/4 of 10.75 at helium time; reduced Planck mass
           2.435e18 GeV; hbar c = 197.327 eV nm; ell = 0.667 nm to 10.607 um (the record's window); Gaussian errors.
Q        : every "quotation" [source] of the page is looked up in src/ (my own extracts of what the readers printed,
           so it shows the words were printed to me, and no more). 86 of 86 were found. The papers' text isn't kept in
           the repository, so it runs only where src/ is there.

python3 lit_730.py [--selftest | --mutants]      one process, well under a minute
"""
import math
import os
import re
import sys

import numpy as np
import sympy as sp
from mpmath import mp, mpf, workdps, erfc, erfi, exp as mexp, sqrt as msqrt, pi as mpi, findroot, quad
from scipy.linalg import null_space

HERE = os.path.dirname(os.path.abspath(__file__))
MUT = None                                   # name of the mutant in force
M4_EV, HBARC_EVNM = 2.435e27, 197.327        # reduced Planck mass in eV; hbar c in eV nm
ELL_NM = (0.667, 10607.0)                    # the record's window for ell, in nm
GSM, GN = 106.75, 10.75                      # standard-model counts: early, and at helium time
ROWS = []


def chk(name, ok, note):
    ROWS.append((name, bool(ok), note))


def close(a, b, tol):
    return abs(a - b) <= tol


# ---------------------------------------------------------------- A: the experiments
def part_a():
    q = [0.95, 1.09, 0.86, 0.86]                                     # 2610.29986 p3, cable modes, in 1e6
    chk("A1a", close(sum(q) / 4, 0.94, 0.005), "mean of the four cable Q = %.3f e6 (paper 0.94)" % (sum(q) / 4))
    lo, hi = 8 / 150, 9 / 150
    chk("A1b", 0.05 <= round(lo, 2) and round(hi, 2) <= 0.06, "g/FSR = %.3f to %.3f (paper 0.05-0.06)" % (lo, hi))
    v = 2 * 0.80 * 150e6
    chk("A1c", close(v / 2.998e8, 0.80, 0.01), "by us: wave speed in the cable 2 L FSR = %.2e m/s = %.2f c"
        % (v, v / 2.998e8))
    f = [61.1, 63.0, 67.1, 64.7]                                     # 2510.26860 Fig. 4
    chk("A2a", close(sum(f) / 4, 64.0, 0.05), "mean raw Bell fidelity %.3f %% (paper 64.0)" % (sum(f) / 4))
    d = 2 * 15.08 * 1.43
    chk("A2b", close(d, 43, 0.5), "effective distance 2 N d = %.2f um (paper about 43)" % d)
    pa, pb = 0.0023, 0.0030                                          # 2607.12002 (READ)
    p = pa * pb / 2
    chk("A3a", close(p, 3.45e-6, 1e-8), "success per try (pA pB)/2 = %.3e; one pair per %.0f s at 1000 tries/s"
        % (p, 1 / (p * 1000)))
    chk("A3b", 0.730 <= (1 + 0.795) / 2, "F = 0.730 is under (1+V)/2 = %.4f at V = 0.795" % ((1 + 0.795) / 2))
    chk("A4", close(6.761 + 10.044, 16.805, 1e-9), "sum of the two unlike qubits' tones = %.3f GHz" % (6.761 + 10.044))


# ---------------------------------------------------------------- X1, K: the settled state (quant-ph/0307158)
SM = np.array([[0, 0], [1, 0]], complex)      # basis (e, g): lowers e to g
A_ = np.kron(SM, np.eye(2))
B_ = np.kron(np.eye(2), SM)


def diss(L, r):
    Ld = L.conj().T
    return L @ r @ Ld - 0.5 * (Ld @ L @ r + r @ Ld @ L)


def steady(n, m):
    """steady state of two atoms in a bath of pairs: counts n, pairing m (the paper's eq. 9, in Lindblad form)."""
    Ad, Bd = A_.conj().T, B_.conj().T
    K = A_ @ B_ + Ad @ Bd

    def gen(r):
        out = (n + 1) * (diss(A_, r) + diss(B_, r)) + n * (diss(Ad, r) + diss(Bd, r))
        return out + m * (A_ @ r @ B_ + B_ @ r @ A_ + Bd @ r @ Ad + Ad @ r @ Bd - K @ r - r @ K)
    M = np.zeros((16, 16), complex)
    for k in range(16):
        e = np.zeros(16, complex)
        e[k] = 1
        M[:, k] = gen(e.reshape(4, 4)).reshape(16)
    r = null_space(M)[:, 0].reshape(4, 4)
    r = r / np.trace(r)
    return (r + r.conj().T) / 2


def concurrence(r):
    sy = np.array([[0, -1j], [1j, 0]])
    Y = np.kron(sy, sy)
    ev = np.sort(np.sqrt(np.abs(np.linalg.eigvals(r @ Y @ r.conj() @ Y))))[::-1]
    return max(0.0, ev[0] - ev[1] - ev[2] - ev[3])


def h2(x):
    return 0.0 if x <= 0 or x >= 1 else -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def eof(c):
    return h2((1 + math.sqrt(max(0.0, 1 - c * c))) / 2)


def part_x1k():
    r = sp.symbols("r", positive=True)
    N = sp.sinh(r) ** 2
    conc = 2 * sp.sqrt(N * (N + 1)) / (2 * N + 1)
    target = sp.tanh(r) if MUT == "tanh" else sp.tanh(2 * r)
    gap = sp.simplify(sp.expand((conc ** 2 - target ** 2).rewrite(sp.exp)))
    chk("X1a", gap == 0, "sharing of the settled state = tanh 2r, exact (squares compared; both are positive)")
    Nn = 0.37
    psi = np.zeros(4, complex)                       # basis ee, eg, ge, gg
    psi[3], psi[0] = math.sqrt((Nn + 1) / (2 * Nn + 1)), math.sqrt(Nn / (2 * Nn + 1))
    ta = math.sqrt(Nn + 1) * A_ - math.sqrt(Nn) * B_.conj().T
    tb = math.sqrt(Nn + 1) * B_ - math.sqrt(Nn) * A_.conj().T
    chk("X1b", np.abs(ta @ psi).max() < 1e-14 and np.abs(tb @ psi).max() < 1e-14,
        "both paired lowering acts give nought on it: emission here cancels absorption there")
    chk("K1", close(h2(1 / 3), 0.92, 0.005), "shared bits at N = 1: h(1/3) = %.4f (paper about 0.92)" % h2(1 / 3))
    rr = math.atanh(0.10) / 2
    chk("K1b", True, "by us: sharing 0.10 needs r = %.4f, N = %.5f pairs; %.4f bits" % (rr, math.sinh(rr) ** 2,
                                                                                    eof(0.10)))
    best = None
    for Nv in (0.4, 0.5, 0.6, 0.7, 0.8, 1.0, 2.0):
        e = eof(concurrence(steady(Nv / 1.05, -math.sqrt(Nv * (Nv + 1)) / 1.05)))
        if best is None or e > best[1]:
            best = (Nv, e)
        if Nv == 0.6:
            e06 = e
    chk("K2a", close(e06, 0.638, 0.001), "loss 0.1, N = 0.6: %.4f bits (paper 0.638), got from its eq. 9" % e06)
    chk("K2b", best[0] == 0.6, "more pairs don't help: best N on the grid is %.1f (paper: around 0.6)" % best[0])
    e0 = eof(concurrence(steady(1.0, -math.sqrt(2.0))))
    chk("K2c", close(e0, h2(1 / 3), 1e-6), "no loss, N = 1: the solver gives %.4f, the pure state's value" % e0)


# ---------------------------------------------------------------- X2, B, V: swapping, and local acts
def bell():
    s = 1 / math.sqrt(2)
    return {"P+": np.array([s, 0, 0, s]), "P-": np.array([s, 0, 0, -s]),
            "S+": np.array([0, s, s, 0]), "S-": np.array([0, s, -s, 0])}


def min_pt_eig(rho):
    r = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    return np.linalg.eigvalsh((r + r.conj().T) / 2).min()


def part_x2bv():
    b = bell()
    # order of the four particles: A-kept, A-sent, B-sent, B-kept; regroup to (sent pair) x (kept pair)
    lhs = np.kron(b["S-"], b["S-"]).reshape(2, 2, 2, 2).transpose(1, 2, 0, 3).reshape(16)
    sg = {"S+": 1, "S-": -1, "P+": -1, "P-": 1}
    if MUT == "signs":
        sg = {k: 1 for k in sg}
    rhs = sum(sg[k] * np.kron(b[k], b[k]) for k in b) / 2
    chk("X2a", np.abs(lhs - rhs).max() < 1e-14, "quant-ph/9904042 eq. 6 holds: two singlets = four paired Bell terms")
    kept = sum(0.25 * np.outer(b[k], b[k]) for k in b)
    chk("X2b", np.abs(kept - np.eye(4) / 4).max() < 1e-14 and min_pt_eig(kept) > 0,
        "unsorted, the kept pair is the even mixture: no sharing at all; each sorted quarter is a Bell state")
    mix = 0.5 * np.outer(b["P+"], b["P+"]) + 0.5 * np.outer(b["P-"], b["P-"])
    chk("X2c", min_pt_eig(mix) > -1e-14, "an unlabelled half-half mix of two Bell states is unshared (1203.4834 p14)")
    chk("B1a", close(0.5 - 0.681, -0.181, 1e-9), "witness = 1/2 - F = %.3f (1203.4834: -0.181)" % (0.5 - 0.681))
    prod = 0.674 * 0.964 * 0.94 * 0.99
    chk("B1b", close(prod, 0.605, 0.001), "expected correlation, product of the four = %.4f (paper 0.605)" % prod)
    frac = 0.21 ** 2 * 0.25 * 0.5 * 0.6
    chk("B1c", close(frac, 0.0033, 0.00005) and close(4.9 * 0.0033, 0.016, 0.0005),
        "kept fraction %.5f (paper 0.0033); rate %.4f Hz (paper 0.016)" % (frac, 4.9 * 0.0033))
    rng = np.random.default_rng(730)
    worst = -1.0
    for _ in range(300):
        v = rng.normal(size=4) + 1j * rng.normal(size=4)
        v = v / np.linalg.norm(v)
        g = rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2))
        q, _r = np.linalg.qr(g)                      # two Kraus acts on one side, K1'K1 + K2'K2 = 1
        tot = 0.0
        for K in (q[:2, :], q[2:, :]):
            w = np.kron(np.eye(2), K) @ v
            p = float(np.vdot(w, w).real)
            if p > 1e-12:
                tot += p * ent(w / math.sqrt(p))
        worst = max(worst, tot - ent(v))
    chk("V1", worst < 1e-10, "300 random local measurements: the shared entropy never rose on average (most %+.1e)"
        % worst)


def ent(v):
    s = np.linalg.svd(v.reshape(2, 2), compute_uv=False) ** 2
    return float(sum(-x * math.log2(x) for x in s if x > 1e-15))


# ---------------------------------------------------------------- C: two still detectors (2111.04392 eq. 7)
def part_c():
    with workdps(30):
        def P(om):
            return (mexp(-om ** 2) - msqrt(mpi) * om * erfc(om)) / (4 * mpi)

        def X(om, L):
            return mexp(-om ** 2 - L ** 2 / 4) / (4 * msqrt(mpi) * L) * msqrt(1 + erfi(L / 2) ** 2)
        lm = findroot(lambda L: X(mpf("0.19"), L) - P(mpf("0.19")), mpf(2))
        c_small = 2 * (X(mpf("0.01"), mpf("0.5")) - P(mpf("0.01")))
        c_big = 2 * (X(mpf(2), mpf("0.5")) - P(mpf(2)))
        l2 = findroot(lambda L: X(mpf(2), L) - P(mpf(2)), mpf(5))
    chk("C1a", 1.828 <= lm <= 1.831, "reach at gap 0.19: L = %.4f widths (the paper's inset: 1.828 to 1.831)"
        % float(lm))
    chk("C1b", 0 < c_big < c_small < 0.5, "sharing got, in units of coupling squared: %.3f (small gap), %.4f (gap 2)"
        % (float(c_small), float(c_big)))
    chk("C1c", l2 > lm, "a wider gap reaches farther (%.2f widths at gap 2) but gets less" % float(l2))


# ---------------------------------------------------------------- X3: the plane in the hole (hep-th/0102042)
def part_x3():
    a, L, n, wM, GB = sp.symbols("a L n wM G_bulk", positive=True)
    h = a ** 2 / L ** 2 + 1 - wM / a ** (n - 1)
    H2 = 1 / L ** 2 - h / a ** 2                                         # from eqs. 7 and 9 with kappa = 1/L
    chk("X3a", sp.simplify(H2 - (-1 / a ** 2 + wM / a ** (n + 1))) == 0, "eq. 10: the plane's law is Friedmann's")
    Hdot = sp.diff(H2, a) * a / 2                                        # dH/dtau = (a/2) d(H^2)/da
    chk("X3b", sp.simplify(Hdot - (1 / a ** 2 - sp.Rational(1, 2) * (n + 1) * wM / a ** (n + 1))) == 0, "eq. 11")
    wMh = sp.solve(sp.Eq(h, 0), wM)[0]                                   # the horizon: h = 0
    chk("X3c", sp.simplify(H2.subs(wM, wMh) - 1 / L ** 2) == 0, "at the horizon the rate is exactly 1/L")
    T = (1 / (4 * sp.pi * a)) * ((n + 1) * a / L + (n - 1) * L / a)      # eq. 23 at a = a_H
    chk("X3d", sp.simplify(T - (-Hdot.subs(wM, wMh) / (2 * sp.pi / L))) == 0, "eq. 24: T = -Hdot/(2 pi H) there")
    Gbrane = (n - 1) * GB / L                                            # eq. 12
    chk("X3e", sp.simplify(1 / (4 * GB) - (n - 1) * (1 / L) / (4 * Gbrane)) == 0,
        "eq. 20: there the plane holds 1/(4 G_bulk) per unit volume = (n-1) H / 4G: the hole's own count")
    for nm in ELL_NM:
        t = nm * 1e-9 / 2.998e8
        chk("X3f", True, "by us: with L = ell = %g nm the plane is at the horizon when its age is about %.2e s"
            % (nm, t))


# ---------------------------------------------------------------- E: dark radiation
def hmr_c():
    cs, cv, cf = 1 / 12, 1 / 4, 1 / 16
    af = (1 - 2 ** -2.5) * (1 - 2 ** -3.5)
    if MUT == "fermi":
        af = 1.0
    return 0.574 * (4 * cs + 2 * 24 * cv + 2 * 90 * af * cf) / (4 + 24 + 7 / 8 * 90), af


def dneff(om):
    """dark share om of all radiation at helium time, as a number of neutrino kinds."""
    return om / (1 - om) / (1.75 / GN)


def share(dn):
    x = dn * 1.75 / GN
    return x / (1 + x)


def part_e():
    C, af = hmr_c()
    chk("E1a", close(af, 0.750, 0.001) and close(C, 0.112, 0.0005), "hep-ph/0103214: a_f = %.4f, C = %.4f (0.112)"
        % (af, C))
    red = (GN / GSM) ** (1 / 3)
    om_rho = 90 * C / (GSM * math.pi ** 2) * red
    chk("E1b", close(om_rho, 0.0044, 0.0001), "share made in the plain period = %.5f (paper 0.0044)" % om_rho)
    with workdps(20):
        num = quad(lambda c: msqrt((1 + c) / 2) * (1 - c) ** mpf("1.5"), [-1, 1])
        den = quad(lambda c: (1 - c) ** mpf("1.5"), [-1, 1])
        chk("E1c", abs(num / den - 5 * mpi / 32) < mpf("1e-12"), "eq. 37: the kept part is at least 5 pi/32 = %.4f"
            % float(5 * mpi / 32))
    inv_mm = HBARC_EVNM / 1e6                                            # 1/(1 mm) in eV
    mc = math.sqrt(M4_EV * inv_mm) / 1e12
    m5 = (M4_EV ** 2 * inv_mm) ** (1 / 3) / 1e12
    chk("E2", close(mc, 0.7, 0.02) and close(m5, 1.1e5, 0.06e5), "at 1 mm: Mc = %.2f TeV, M5 = %.3g TeV (0.7, 1.1e5)"
        % (mc, m5))
    M4, ell = sp.symbols("M4 ell", positive=True)
    lhs = sp.log((M4 ** 2 / ell) ** sp.Rational(4, 3) / (12 * M4 ** 2 / ell ** 2)) / 2
    rhs = sp.log(M4 * ell / 12 ** sp.Rational(3, 2)) / 3
    chk("X4", sp.simplify(sp.expand_log(lhs - rhs, force=True)) == 0, "eqs. 29 and 38: the two logs are one, exact")

    def om_sq(inv_ell_ev, alpha):
        return om_rho * alpha / 3 * math.log(M4_EV / inv_ell_ev / 12 ** 1.5)
    o1 = om_sq(2e-4, 0.5)
    chk("E3", close(o1, 0.05, 0.003), "squared period at 1 mm = 1/(0.2 meV), kept half: %.4f (paper about 0.05)" % o1)
    chk("E4a", close(dneff(0.0044), 0.027, 0.001) and close(dneff(0.05), 0.32, 0.01),
        "by us, as neutrino kinds: 0.0044 is %.3f, 0.05 is %.2f" % (dneff(0.0044), dneff(0.05)))
    hot = []
    for nm in ELL_NM:
        ie = HBARC_EVNM / nm
        a, b = om_sq(ie, 0.5), om_sq(ie, 1.0)
        hot += [dneff(a + om_rho), dneff(b + om_rho)]
        chk("E4b", True, "by us: ell = %g nm, hottest start: share %.3f to %.3f, that is %.2f to %.2f kinds"
            % (nm, a, b, dneff(a + om_rho), dneff(b + om_rho)))
    top = 2.86 + 1.645 * 0.13
    chk("E5a", close(top, 3.08, 0.01), "2503.14454: 2.86 + 1.645 x 0.13 = %.3f (paper: under 3.08 at 95 %%)" % top)
    chk("E5b", close((3.044 - 2.82) / 0.12, 1.87, 0.01), "2506.20707: the standard 3.044 lies %.2f errors above 2.82"
        % ((3.044 - 2.82) / 0.12))
    lim = share(0.17)
    room = 2 * (lim / om_rho - 1)
    chk("E6", room > 0 and min(hot) > 0.17, "by us: under 0.17 kinds the squared period may last ln(rho0/rho1) = "
        "%.1f / kept part; the hottest start, %.2f to %.2f kinds, is ruled out" % (room, min(hot), max(hot)))
    ex = sp.Rational(1) if MUT == "linear" else sp.Rational(3, 4)
    aH, R = sp.symbols("a_H R", positive=True)
    chk("X6", sp.simplify((aH ** 4) ** ex / aH ** 3) == 1, "bits in a hole go as (dark heat)^(3/4): r_h^3 to r_h^4")
    f = (0.17 / 0.3) ** float(ex)
    chk("E6b", close(f, 0.653, 0.001), "by us: 729's counts at 0.3 kinds shrink by %.3f at the read limit 0.17: "
        "%.1e to %.1e where a body is" % (f, 1.3e20 * f, 1.7e22 * f))
    early = lim / (1 - lim) / red                                        # dark over plain, before the counts fell
    rho_x = 3 / early                                                    # in Mc^4, when the plane is at the horizon
    t_x = (30 * rho_x / (GSM * math.pi ** 2)) ** 0.25
    for nm in ELL_NM:
        mcx = math.sqrt(M4_EV * HBARC_EVNM / nm) / 1e12
        chk("E7", rho_x > 12, "estimate: if our plane left the hole, it was then at %.0f Mc^4 or more, hotter than "
            "%.2f Mc = %.0f TeV (ell = %g nm)" % (rho_x, t_x, t_x * mcx, nm))


# ---------------------------------------------------------------- X5: the white hole's time (1802.04264)
def part_x5():
    m, hb, tw = sp.symbols("m hbar tau_wh", positive=True)
    v_bh = sp.sqrt(hb) * m * (m ** 3 / hb)
    sol = sp.solve(sp.Eq(hb * tw, v_bh), tw)[0]
    chk("X5", sp.simplify(sol - m ** 4 / hb ** sp.Rational(3, 2)) == 0,
        "equal inside volumes give the white hole m^4/hbar^(3/2) to hand back m^2/hbar partners")


# ---------------------------------------------------------------- Q: the quotations
def norm(s):
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u2212", "-"), ("\u00b1", "+-"),
                 ("\u2013", "-"), ("\u2014", "-")):
        s = s.replace(a, b)
    return re.sub(r"[\s\-*_\\]+", "", s).lower()


def part_q():
    page, src = os.path.join(HERE, "..", "LITERATURE-730.md"), os.path.join(HERE, "src")
    if not (os.path.exists(page) and os.path.isdir(src)):
        chk("Q", True, "page or src/ not here: quotations not looked up")
        return
    text = re.sub(r"\s+", " ", open(page, encoding="utf-8").read())
    pool = norm(" ".join(open(os.path.join(src, f), encoding="utf-8").read() for f in sorted(os.listdir(src))))
    qs = re.findall(r'"([^"]{12,}?)"\s*\[([^\]]+)\]', text)
    miss = [q for q, _t in qs if norm(q.replace("...", "")) not in pool]
    chk("Q", len(qs) > 0 and not miss, "%d of %d quotations found in src/%s" % (len(qs) - len(miss), len(qs),
                                                                               "" if not miss else "; first miss: "
                                                                               + miss[0][:60]))


def run():
    del ROWS[:]
    with workdps(30):
        part_a()
        part_x1k()
        part_x2bv()
        part_c()
        part_x3()
        part_e()
        part_x5()
        part_q()
    return ROWS


MUTANTS = {"tanh": "the settled state's sharing taken as tanh r",
           "signs": "the swapping identity with all four signs plus",
           "fermi": "the plane's own dark radiation with the fermions' factor left out",
           "linear": "bits in a hole taken to go as the dark heat itself"}


def main():
    global MUT
    if "--mutants" in sys.argv:
        bad = 0
        for name, what in MUTANTS.items():
            MUT = name
            fails = [r[0] for r in run() if not r[1]]
            print("mutant %-7s (%s): %s" % (name, what, "caught by " + ", ".join(fails) if fails else "NOT caught"))
            bad += 0 if fails else 1
        MUT = None
        print("mutants: %d of %d caught" % (len(MUTANTS) - bad, len(MUTANTS)))
        return 1 if bad else 0
    rows = run()
    quiet = "--selftest" in sys.argv
    for name, ok, note in rows:
        if not quiet or not ok:
            print("%-4s %-4s %s" % (name, "ok" if ok else "FAIL", note))
    nbad = sum(1 for r in rows if not r[1])
    print("%d checks, %d failed" % (len(rows), nbad))
    return 1 if nbad else 0


if __name__ == "__main__":
    sys.exit(main())
