#!/usr/bin/env python3
"""one_surface_lit.py -- item 726, the arithmetic of ONE-SURFACE-LITERATURE-726.md ("by us" there).

READ     : the published numbers named in the comments (arXiv numbers beside them).
exact    : N1, N2, N3 (the null shell on an Einstein-Rosen bridge, any dimension), B1 (E r_h = 3S/4 pi).
estimate : B2 to B5 (how long a white face stands), G1 (the published growing mode), K1 to K3 (charge).
assumed  : the record's numbers (N, E, r_h, l, clocks, writes); the crossing rule f_N f_S = f_E f_W for thin
           shells of light; one stray quantum has the energy hbar c / r_h; a white face without surface gravity has
           f = 2/T^2 a time T (in clocks) after it was set up, as in the four-dimensional member r0 = 2m
           (rho = 8 m^2 / v, f = rho^2 / 8 m^2, clock = 2m); the same power is used in five dimensions.
Q        : every quotation of the page is looked up in the papers' own text, if a folder src/ with it is beside this
           file.  The repository doesn't keep that text, so here Q isn't run; it passed 41 of 41 on 2026-12-24.

python3 one_surface_lit.py [--selftest | --mutants]
"""
import math, os, re, sys
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
HBARC = 3.16152677e-26            # J m
LP = 1.616255e-35                 # m
ALPHA = 1 / 137.035999
G_C4 = 8.2627e-45                 # m/J
N_BITS = 2.5e28
S = N_BITS * math.log(2)
ENDS = {                          # name: l [m], r_h [m], E [J], clock [s]
    "small": (0.667e-9, 8.5e-18, 1.5e19, 2.8e-26),
    "large": (10.607e-6, 2.1e-16, 6e17, 7.1e-25)}
WRITES = {"small": (600., 840.), "large, magnetic": (26., 210.), "large, none": (46800., 64800.)}

QUOTES = {
 "1007.2934": ["black and white holes must be indistinguishable", "their properties are radically different",
               "There do not seem to be isolated white holes which are indistinguishable from isolated black holes"],
 "2103.10954": ["BH and WH are physically different systems, with different entropies and temperatures"],
 "2304.10692": ["the distinction between black and white horizons depends only on near-horizon physics",
                "the extremal case is again likely to be problematic"],
 "1805.03872": ["a white hole cannot be distinguished from a black hole"],
 "gr-qc_9607022": ["In our view, white holes are nothing but quantum super positions of black holes"],
 "gr-qc_9805019": ["black holes and wormholes are locally identical except for the causal nature of the horizons",
                   "only one-way traversible, we can call it a black-hole or white-hole horizon"],
 "1812.07114": ["A one-way wormhole geometry with an extremal null throat"],
 "0902.1994": ["regular and physically equivalent to the asymptotically flat exterior of a white hole",
               "for distant observers, both solutions are indistinguishable"],
 "0904.3198": ["does not satisfy the vacuum Einstein equations at the wormhole throat"],
 "2110.05938": ["coupling the ingoing Eddington-Finkelstein metric", "to the outgoing version of this metric"],
 "2409.02951": ["works as a one-way membrane"],
 "2511.14811": ["a lightlike membrane of exotic matter with negative surface energy density and positive tangential "
                "pressure"],
 "1512.08029": ["is identified with past horizon in"],
 "2611.08322": ["cannot describe long-lived astrophysical objects", "remains to be established"],
 "2608.02771": ["cannot change in result of any physical process", "impossible to"],
 "2405.08048": ["the inclusion of exotic matter in the bulk is necessary"],
 "2112.13198": ["cannot create an SV black bounce space-time"],
 "1912.05315": ["oscillations of BHs have a maximum quality factor in the extremal state"],
 "2310.01560": ["the event horizon and the transition surface coincide, while the surface gravity vanishes"],
 "1910.07975": ["much milder blueshift effect when viewed in the backwards direction"],
 "2409.04528": ["unless perturbations are fine-tuned to every order in the expansion, extremal horizons are unstable"],
 "2102.03544": ["transforms it into a curvature singularity"],
 "gr-qc_0002019": ["stress-energy-momentum tensor is zero and its variance vanishes as a power law at late times"],
 "2609.26875": ["it is impossible to prepare the shell so that the final-state probability distribution is peaked at "
                "extremality"],
 "2611.33264": ["then it will bounce rather than forming an extremal black hole"],
 "2510.18839": ["the matter re-emerges as a null shell that expands to infinity"],
 "2004.12977": ["the shell always bounces in an untrapped region or precisely on a trapping horizon"],
 "1407.0989": ["at a macroscopic distance from the Schwarzschild radius"],
 "1712.09914": ["is not a horizon but a tiny throat of a wormhole"],
 "2108.12823": ["the presence of a charge opens up a classical throat"],
 "0901.4236": ["the black hole behaves like a 5d black hole of radius"],
 "1103.4758": ["In contrast, extremal black holes are more likely to exist on the brane",
               "evidence for the nonexistence of static, nonextremal charged black holes on the brane"],
}


def norm(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def null_shell(D, kind="neutral", side2=+1, kill2=-1):
    """Barrabes-Israel shell on r = r_h joining a future horizon (sheet 1, ds2 = -f dv2 + 2 dv dr) to a past horizon
    (sheet 2, ds2 = -f du2 - 2 du dr).  Transverse curvature C_ab = (1/2) L_N g_ab, N = -d_r on sheet 1, +d_r on 2."""
    r, rh, G = sp.symbols("r r_h G", positive=True)
    f = 1 - (rh / r) ** (D - 3)
    if kind == "extremal":
        f = f ** 2
    kap = (sp.diff(f, r) / 2).subs(r, rh)
    C_ang = lambda s: s * r                       # (1/2) N^r d_r (r^2) per unit-sphere metric
    C_kk = lambda s: s * sp.diff(-f, r) / 2       # (1/2) N^r d_r g_kk, g_kk = -f on both sheets
    jump_ang = (C_ang(side2) - C_ang(-1)) / r ** 2 * (D - 2)
    jump_kk = (C_kk(-kill2) - C_kk(-1)).subs(r, rh)
    mu = sp.simplify(-jump_ang.subs(r, rh) / (8 * sp.pi * G))
    p = sp.simplify(-jump_kk / (8 * sp.pi * G))
    Om = 2 * sp.pi ** sp.Rational(D - 1, 2) / sp.gamma(sp.Rational(D - 1, 2))
    lead = 1 if kind == "neutral" else 2          # f = 1 - lead (r_h/r)^(D-3) + ...
    M = (D - 2) * Om * lead * rh ** (D - 3) / (16 * sp.pi * G)
    E = mu * Om * rh ** (D - 2)
    return dict(ratio=sp.simplify(E / M), mu=mu, p=p, kap=sp.simplify(kap),
                p_ok=sp.simplify(p - kap / (4 * sp.pi * G)) == 0)


def ratio_E(name):
    l, rh, E, ck = ENDS[name]
    return E * rh / HBARC


Q1 = 4 * math.pi / (3 * S)                        # one quantum hbar c / r_h over E, by E r_h = 3 S hbar c / 4 pi


def stands_kappa(dm):                             # f = exp(-T): the crossing traps the outgoing light at f = dm
    return math.log(1 / dm)


def stands_cold(dm):                              # f = 2/T^2
    return math.sqrt(2 / dm)


def jitter_cold(q=Q1):                            # quanta of length t carry q/t; trapped when q/t = 2/t^2
    return 2 / q


def f_after(dm, f0):                              # f_N = f_E f_W / f_S with f_W = 1, f_S = f0, f_E = f0 - dm
    return (f0 - dm) / f0


def growth():                                     # 2611.08322: M kappa = 0.10121 at a -> 2M; clock = r_h/c = 2M
    rate = 2 * 0.10121
    return 1 / rate, 0.5 * math.log(S) / rate, rate / math.log(10)


def t_star():                                     # 2611.33264 eq. (1): E* = hbar^2 / 32 pi^2 Q^3; hbar/E* in clocks Q
    return 32 * math.pi * S                       # S = pi Q^2 / hbar


def charge(name):                                 # 0901.4236: L2 = 0.66 (l Q^2)^(1/3), S5 = 0.14 S4, S4 = pi Q^2/G4
    l, rh, E, ck = ENDS[name]
    Q = LP * math.sqrt(S / (0.14 * math.pi))
    L2 = 0.66 * (l * Q * Q) ** (1 / 3)
    n_e = Q / (LP * math.sqrt(ALPHA))
    n_D = Q * 2 * math.sqrt(ALPHA) / LP
    field = Q * Q / (2 * L2) / (G_C4 * E)
    e2 = ALPHA * HBARC                            # e^2/(4 pi eps0)
    schw = (n_e * e2 / L2 ** 2) / ((0.51099895e6 * 1.602177e-19) ** 2 / HBARC)
    return dict(Q=Q, L2=L2, n_e=n_e, n_D=n_D, field=field, schw=schw, L2_rh=L2 / rh)


def checks(mut=None):
    out = []
    add = lambda n, ok, msg: out.append((n, bool(ok), msg))
    s2 = -1 if mut == "same_way" else +1
    k2 = +1 if mut == "no_flip" else -1
    sh = {D: null_shell(D, side2=s2, kill2=k2) for D in (4, 5, 6)}
    add("N1", all(sh[D]["ratio"] == -4 for D in sh), "a neutral bridge's shell carries -4 times the hole's mass, in 4, "
        "5 and 6 dimensions: %s" % [str(sh[D]["ratio"]) for D in sh])
    add("N2", all(sh[D]["p_ok"] for D in sh) and sh[5]["kap"].subs(sp.Symbol("r_h", positive=True), 1) == 1,
        "its pressure is kappa/4 pi G, above zero; kappa = 1/r_h in five dimensions")
    a, G = sp.Symbol("r_h", positive=True), sp.Symbol("G", positive=True)
    add("N4", sp.simplify(sh[4]["p"] - 1 / (8 * sp.pi * G * a)) == 0, "in 4 dimensions the pressure is 1/(8 pi G r_h) "
        "as printed in 2511.14811 (S_theta theta = alpha/8 pi)")
    ex = {D: null_shell(D, "extremal") for D in (4, 5)}
    add("N3", all(ex[D]["ratio"] == -2 and ex[D]["p"] == 0 for D in ex),
        "an extremal bridge joined the same way: -2 times the mass, no pressure")
    r = [ratio_E(n) / (3 * S / (4 * math.pi)) for n in ENDS]
    add("B1", all(abs(x - 1) < 0.05 for x in r), "E r_h = 3 S hbar c/4 pi at both ends, ratios %.3f %.3f" % tuple(r))
    q = Q1
    tk = stands_kappa(q)
    add("B2", 55 < tk < 75, "one quantum hbar c/r_h ends a glowing white face in %.0f clocks (the record's: 66)" % tk)
    tc = tk if mut == "kappa_cold" else stands_cold(q)
    add("B3", 1e13 < tc < 1e15, "the same quantum ends a cold white face in %.1e clocks: %s s" %
        (tc, ", ".join("%.1e" % (tc * ENDS[n][3]) for n in ENDS)))
    add("B3x", abs(f_after(q, 2 / stands_cold(q) ** 2)) < 1e-9 and f_after(q, 4 * q) > 0 > f_after(q, q / 2),
        "crossing rule: out if f > dm/M, trapped if f < dm/M")
    tj = jitter_cold() if mut != "jitter" else jitter_cold(1.0)
    add("B4", abs(tj / (3 * S / (2 * math.pi)) - 1) < 1e-9, "a cold face's own jitter ends it in about 3S/2 pi = %.1e "
        "clocks: %s s" % (tj, ", ".join("%.0f" % (tj * ENDS[n][3]) for n in ENDS)))
    w = {k: tuple(t / ENDS[k.split(",")[0]][3] for t in v) for k, v in WRITES.items()}
    add("B5", w["large, magnetic"][1] < tj < w["small"][0] and w["large, none"][0] > tj,
        "write over that jitter time: " + "; ".join("%s %.2g to %.2g" % (k, v[0] / tj, v[1] / tj) for k, v in w.items()))
    longest = max(v[1] for v in w.values())
    add("B6", t_star() > longest, "the published quantum time of an extremal hole of four dimensions, 32 pi S = %.1e "
        "clocks, is over the longest write %.1e" % (t_star(), longest))
    ef, tg, dec = growth()
    add("G1", 4.9 < ef < 5.0 and 150 < tg < 170, "published growing mode at a -> 2M: e-fold %.2f clocks; from the "
        "jitter 1/sqrt(S) to order one %.0f clocks" % (ef, tg))
    c = {n: charge(n) for n in ENDS}
    if mut == "charge":
        c = {n: dict(c[n], n_D=15500.) for n in c}
    add("K1", all(1e13 < c[n]["n_D"] < 1e14 for n in c), "charge that makes a hole of this N extremal: %.1e e, or %.1e "
        "Dirac units, the same at both ends; 15,500 is short by %.0e" % (c["small"]["n_e"], c["small"]["n_D"],
        c["small"]["n_D"] / 15500))
    add("K2", all(1 < c[n]["field"] < 10 for n in c), "its field's energy outside, over the README's E: " +
        ", ".join("%s %.1f" % (n, c[n]["field"]) for n in c) + "; hole's radius on the plane over r_h: " +
        ", ".join("%.2f" % c[n]["L2_rh"] for n in c))
    add("K3", all(c[n]["schw"] > 1e15 for n in c), "as an electric charge the field is " +
        ", ".join("%.0e" % c[n]["schw"] for n in c) + " times the one that makes pairs")
    if not os.path.isdir(os.path.join(HERE, "src")):
        return out
    bad, tot = [], 0
    for k, qs in QUOTES.items():
        t = norm(open(os.path.join(HERE, "src", k + ".txt")).read())
        for s in qs:
            tot += 1
            s = s.replace("radically", "slightly") if mut == "quote" else s
            if norm(s) not in t:
                bad.append((k, s))
    add("Q", not bad, "%d quotations found in the reader's text of %d papers%s" % (tot - len(bad), len(QUOTES),
        "" if not bad else "; NOT FOUND " + str(bad)))
    return out


MUTANTS = ["same_way", "no_flip", "kappa_cold", "jitter", "charge"]


def main():
    if "--mutants" in sys.argv:
        ok = True
        for m in MUTANTS:
            f = [n for n, o, _ in checks(m) if not o]
            ok &= bool(f)
            print("%-11s %s" % (m, "caught by " + ", ".join(f) if f else "SURVIVED"))
        sys.exit(0 if ok else 1)
    res = checks()
    for n, o, msg in res:
        print("%-4s %-4s %s" % (n, "ok" if o else "FAIL", msg))
    print("%d of %d" % (sum(o for _, o, _ in res), len(res)))
    sys.exit(0 if all(o for _, o, _ in res) else 1)


if __name__ == "__main__":
    main()
