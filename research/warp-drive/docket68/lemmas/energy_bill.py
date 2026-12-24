#!/usr/bin/env python3
"""energy_bill.py -- item 702, need 5: what our end receives during a trip, and the energy ledger at our end.

For a 70 kg body's README (1.088e29 bits) and the example README (N = 2742570311524972) at both ends of the window
for ell (the Higgs tie 0.667 nm and the top 10.607 um).  Not a register row.  Worked in a helper's scratch folder.

READ from the record, imported and never copied (lemmas/trip_timeline.py, which imports ell_si, hold_small, earth_cap):
  E, r_h, the clock r_h/c, the life and the balance write in seconds, the bulk gravitons' share b = 0.0062.
READ from the record, as formulas (cited, re-typed here because their owners compute other things with them):
  - the balance: the inflow matches the glow, the face static (passage_est Q3); the README's inflow E/2 (Q4);
  - the life of a five-dimensional hole on our plane: P goes as 1/M, so M(t) = E sqrt(1 - t/life), life = E/(2 P0);
  - k T = hbar c/(2 pi r_h) (hold_small L3); the full count g gamma = 99.17 (hold_small GREY_SPIN);
  - heat along the lines of n magnetic charges: (pi/12)(kT)^2/hbar a line, the write E/3 (hold_charge, magnetic_rows).
READ outside the record (at source, 2026-12-24):
  - effective dose per photon fluence, isotropic: 33.8, 66.1, 97.5, 129, 167, 193 pSv cm^2 at 20, 50, 100, 200, 500,
    1000 MeV (the published corrigenda to the reference dose-coefficient tables, Table A.1);
  - acute sickness above 0.7 Gy; half die within 60 days at about 2.5 to 5 Gy (a public-health page for clinicians);
  - a four-dimensional hole emits one quantum per about 100 GM/c^3 = 50 r_s/c, c dt = 20 hbar c/E_peak, and no
    photosphere or chromosphere forms (Phys. Rev. D 78, 064043, eqs 2.8, 2.14, 2.15, section IV.K and conclusions).
ASSUMED / ESTIMATE (each marked where used):
  - which species are light enough to be emitted: the massless spectrum cut at the particle's mass; quarks and gluons
    counted above 0.3 GeV ("parton"), or pions in their place below it ("hadron", as matter_in.glow counts);
  - decay bookkeeping by energy: pi0 -> 2 photons; pi+- -> muon 0.79, neutrino 0.21; muon -> electron 1/3,
    neutrinos 2/3; a jet's energy as pions, one third neutral; tau 0.4 to neutrinos;
  - a charged particle's dose 320 pGy cm^2 (2 MeV cm^2/g, no shower); a quantum's mean energy 3 kT;
  - sunlight 1361 W/m^2; the Moon 3.844e8 m; TNT 4.184e15 J/Mt: general knowledge, not read at source.
COMPUTED: the ledger as a function of the write's length x (in lives): in = out = E (1 + x/2); powers, fluxes,
  distances, doses, the last second, the push, the fast case with magnetic charges.

What this does not show: that any of it can be supplied.  No row of the record names a source for the energy.

python3 energy_bill.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import sys

D68 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEM = os.path.join(D68, "lemmas")
C, HB, G0, EV = 299792458.0, 1.054571817e-34, 9.80665, 1.602176634e-19
GEV = 1e9 * EV
SUN, MOON, MT, AU_LIGHT = 1361.0, 3.844e8, 4.184e15, 1.74e17      # W/m^2, m, J, W of sunlight on the whole Earth
M_BODY = 70.0
ICRP_ISO = ((20, 33.8), (50, 66.1), (100, 97.5), (200, 129.0), (500, 167.0), (1000, 193.0))   # MeV, pSv cm^2 (READ)
CHARGED_PGY = 320.0                                                # pGy cm^2 a particle (estimate)
SICK, LD50 = 0.7, (2.5, 5.0)                                       # Gy (READ)
MUT = {}

# species: (name, states, spin class, mass in GeV, kind)
GREY = {"s": 1.003, "f": 0.999 * 7 / 8, "v": 0.687}                # hold_small GREY_SPIN, per state
LEPT = [("photon", 2, "v", 0.0, "gamma"), ("neutrinos", 6, "f", 0.0, "nu"), ("electron", 4, "f", 0.000511, "e"),
        ("muon", 4, "f", 0.10566, "mu"), ("tau", 4, "f", 1.777, "tau")]
HEAVY = [("W", 4, "v", 80.4, "x"), ("W long.", 2, "s", 80.4, "x"), ("Z", 2, "v", 91.2, "x"),
         ("Z long.", 1, "s", 91.2, "x"), ("Higgs", 1, "s", 125.0, "x"), ("top", 12, "f", 173.0, "x")]
PARTON = [("gluon", 16, "v", 0.3, "jet"), ("u, d", 24, "f", 0.3, "jet"), ("s", 12, "f", 0.5, "jet"),
          ("c", 12, "f", 1.5, "jet"), ("b", 12, "f", 4.7, "jet")]
HADRON = [("pi0", 1, "s", 0.13498, "pi0"), ("pi+-", 2, "s", 0.13957, "pi")]


def _load(name):
    saved = list(sys.path)
    sys.path[:0] = [LEM, D68]
    try:
        spec = importlib.util.spec_from_file_location("eb_" + name[:-3], os.path.join(LEM, name))
        mod = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = mod
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
    finally:
        sys.path[:] = saved
    return mod


def _simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def cut(x, fermion):
    """estimate: the share of a massless thermal power spectrum that lies above the energy x kT"""
    s = 1.0 if fermion else -1.0
    f = lambda u: u ** 3 / (math.exp(u) + s) if u > 0 else 0.0
    return _simpson(f, min(x, 60.0), 60.0) / _simpson(f, 0.0, 60.0)


def weights(t_gev, model):
    """estimate: each species' share of the glow at heat kT = t_gev; the full count is 99.17 (the record's g gamma)"""
    rows = LEPT + HEAVY + (PARTON if model == "parton" else HADRON)
    w = {}
    for name, n, sp, m, kind in rows:
        w[name] = (n * GREY[sp] * cut(m / t_gev, sp == "f"), kind)
    return w


def full_count():
    return sum(n * GREY[sp] for _, n, sp, _, _ in LEPT + HEAVY + PARTON)


def mix(t_gev, model, far=True):
    """estimate: the glow's energy by what arrives -- photons, electrons, muons, neutrinos -- after the decays.
    far: beyond a few km in vacuum, the muons decayed"""
    w = weights(t_gev, model)
    tot = sum(v for v, _ in w.values())
    out = {"gamma": 0.0, "e": 0.0, "mu": 0.0, "nu": 0.0}
    pi0 = pic = 0.0
    for v, kind in w.values():
        s = v / tot
        if kind in out:
            out[kind] += s
        elif kind == "pi0":
            pi0 += s
        elif kind == "pi":
            pic += s
        elif kind == "jet":
            pi0, pic = pi0 + s / 3, pic + 2 * s / 3
        elif kind == "tau":
            out["nu"] += 0.4 * s
            pi0, pic = pi0 + 0.2 * s, pic + 0.4 * s
        elif kind == "x":
            pi0, pic = pi0 + s / 3, pic + 2 * s / 3            # negligible where this is used
    out["gamma"] += pi0
    out["mu"] += 0.79 * pic
    out["nu"] += 0.21 * pic
    if far:
        out["e"] += out["mu"] / 3
        out["nu"] += 2 * out["mu"] / 3
        out["mu"] = 0.0
    return out, tot


def icrp(mev):
    """READ table, interpolated in the logs; held flat outside 20 to 1000 MeV"""
    pts = ICRP_ISO
    if mev <= pts[0][0]:
        return pts[0][1]
    for (a, fa), (b, fb) in zip(pts, pts[1:]):
        if mev <= b:
            return fa * (fb / fa) ** (math.log(mev / a) / math.log(b / a))
    return pts[-1][1]


def dose_per_joule(t_gev, model, far=True):
    """estimate: sieverts for each J/m^2 of the whole glow (neutrinos counted in the J, giving no dose).
    A direct quantum has about 3 kT; below 0.3 GeV that is kept, above it the jets' products are softer and the
    mean taken as 0.5 GeV sqrt(kT/0.3 GeV) (the T^(1/2) scaling READ in the paper; the 0.5 GeV is an assumption)"""
    sh, _ = mix(t_gev, model, far)
    e_mean = 3 * t_gev if model == "hadron" else 0.5 * math.sqrt(t_gev / 0.3)
    joule = e_mean * GEV
    k_gamma = icrp(1e3 * e_mean) * 1e-12 * 1e-4 / joule
    k_ch = CHARGED_PGY * 1e-12 * 1e-4 / joule
    return sh["gamma"] * k_gamma + (sh["e"] + sh["mu"]) * k_ch, sh, e_mean


def record():
    """the record's own figures for the body and the example at the two ends of the window"""
    tt = _load("trip_timeline.py")
    o = tt.compute()
    out = {}
    for who in ("body", "example"):
        for end, key in (("ell_H", "H"), ("top", "F")):
            t = o["t"][who][key]
            out[(who, end)] = dict(E=t["E"], rh=t["rh"], clock=t["clock"], life=t["life_s"], write=t["write_s"],
                                   kT=HB * C / (2 * math.pi * t["rh"]), ell=t["ell"], N=o["readmes"][who])
    return out, o["bud"]["b"], o["rest"]


def ledger(E, life, x, b):
    """computed: the ledger at our end for a balance write of x lives (the record's x = 1 + b).
    opening E in at once; inflow P0 for x lives; glow P0 out for x lives; then the hole's own E out over one life"""
    p0 = E / (2 * life)
    inflow = p0 * x * life
    if MUT.get("no_throughput"):
        inflow = 0.0
    glow_write = p0 * x * life
    return dict(p0=p0, opening=E, inflow=inflow, total_in=E + inflow, glow_write=glow_write, glow_close=E,
                total_out=glow_write + E, store=E, t_write=x * life, t_all=(x + 1) * life,
                other_cell=0.5 * b / (1 + b) * (glow_write + E), record_inflow=E / 2)


def closing_power(E, life, t):
    """computed: P(t) during the closing, t from its start; P goes as 1/M"""
    p0 = E / (2 * life)
    if MUT.get("flat_closing"):
        return p0
    return p0 / math.sqrt(1 - t / life)


def last(E, life, dt=1.0):
    """computed: the energy that comes out in the last dt seconds, and the heat then (kT over its starting value)"""
    if MUT.get("flat_closing"):
        return E * dt / life, 1.0
    f = math.sqrt(min(dt / life, 1.0))
    return E * f, f ** -0.5


def d_flux(power, flux):
    return math.sqrt(power / (4 * math.pi * flux))


def d_dose(energy, k, dose):
    return math.sqrt(energy * k / (4 * math.pi * dose))


def lines_case(E, kT, p_old, n=25000):
    """READ formulas (hold_charge): heat along the lines of n charges, one to nine channels a line; the write E/3.
    The closing with the charges kept: P as 1/M again, E/(2 P)"""
    line = math.pi / 12 * kT ** 2 / HB
    out = []
    for k in (1, 9):
        p = p_old + n * k * line
        out.append(dict(p=p, write=E / 3 / p, close=E / (2 * p), ratio=n * k * line / p_old))
    return out


def one(rec, b, model, stretch_on=True):
    E, life0, kT = rec["E"], rec["life"], rec["kT"]
    t_gev = kT / GEV
    _, tot = mix(t_gev, model)
    stretch = full_count() / tot if stretch_on else 1.0
    life = life0 * stretch
    x = 1 + b
    L = ledger(E, life, x, b)
    k, sh, e_mean = dose_per_joule(t_gev, model, far=True)
    k_near, sh_near, _ = dose_per_joule(t_gev, model, far=False)
    e1, heat1 = last(E, life, 1.0)
    return dict(E=E, kT_gev=t_gev, K=kT / 1.380649e-23, stretch=stretch, life=life, L=L, k=k, k_near=k_near, sh=sh,
                sh_near=sh_near, e_mean=e_mean, last1=e1, heat1=heat1, kg=E / C ** 2,
                per_clock=L["p0"] * rec["clock"] / kT, lines=lines_case(E, kT, E / (2 * life0)),
                round_=2 * G0 * life / C, rest_share=E / (M_BODY * C ** 2))


def compute():
    rec, b, rest = record()
    out = {"b": b, "rest": rest, "rec": rec, "full": full_count()}
    out["body"] = {("ell_H", "parton"): one(rec[("body", "ell_H")], b, "parton"),
                   ("top", "parton"): one(rec[("body", "top")], b, "parton"),
                   ("top", "hadron"): one(rec[("body", "top")], b, "hadron")}
    out["asrec"] = {e: one(rec[("body", e)], b, "parton", stretch_on=False) for e in ("ell_H", "top")}
    out["example"] = {e: one(rec[("example", e)], b, "parton") for e in ("ell_H", "top")}
    return out


def hms(s):
    if s < 1e-3:
        return "%.2e s" % s
    if s < 120:
        return "%.1f s" % s
    if s < 7200:
        return "%.1f min" % (s / 60)
    if s < 172800:
        return "%.1f h" % (s / 3600)
    return "%.1f d" % (s / 86400)


def report(o):
    print("energy_bill.py -- item 702, need 5.  b = %.5f; the full count %.2f; m c^2 of 70 kg %.3e J\n" % (
        o["b"], o["full"], o["rest"]))
    for (end, model), q in o["body"].items():
        L, r = q["L"], o["rec"][("body", end)]
        print("BODY at %s (ell %.4g m), species by the %s count  [estimate where marked]" % (end, r["ell"], model))
        print("  hole: E %.3e J = %.1f kg = %.0f Mt = %.2f of the body's m c^2; r_h %.3e m; kT %.3f GeV (%.2e K)" % (
            q["E"], q["kg"], q["E"] / MT, q["rest_share"], r["rh"], q["kT_gev"], q["K"]))
        print("  times: the record's life %s, write %s; species light enough %.1f of %.1f, so x %.2f [estimate]: "
              "life %s" % (hms(r["life"]), hms(r["write"]), o["full"] / q["stretch"], o["full"], q["stretch"],
                           hms(q["life"])))
        print("  ledger (x = 1 + b lives): in %.3e at the opening + %.3e over the write = %.3e J; out %.3e + %.3e; "
              "store %.3e J; other cell <= %.2e J" % (L["opening"], L["inflow"], L["total_in"], L["glow_write"],
                                                     L["glow_close"], L["store"], L["other_cell"]))
        print("  the record's inflow E/2 = %.4e J; a full match of the glow %.4e J (x %.4f)" % (
            L["record_inflow"], L["inflow"], L["inflow"] / L["record_inflow"]))
        print("  write and start of closing: P %.3e W for %s, then rising; all over after %s; quanta per clock %.2f"
              % (L["p0"], hms(L["t_write"]), hms(L["t_all"]), q["per_clock"] / 3))
        print("  flux W/m^2 at 1 km %.3e, 1000 km %.3e, the Moon %.3e; as bright as sunlight at %.0f km" % (
            L["p0"] / (4 * math.pi * 1e6), L["p0"] / (4 * math.pi * 1e12), L["p0"] / (4 * math.pi * MOON ** 2),
            d_flux(L["p0"], SUN) / 1e3))
        print("  what arrives far off [estimate]: photons %.2f, electrons %.2f, neutrinos %.2f of the energy; mean "
              "quantum %.2f GeV; near (muons alive): photons %.2f, electrons %.2f, muons %.2f" % (
                  q["sh"]["gamma"], q["sh"]["e"], q["sh"]["nu"], q["e_mean"], q["sh_near"]["gamma"],
                  q["sh_near"]["e"], q["sh_near"]["mu"]))
        tot = L["total_out"]
        print("  dose in vacuum, unshielded [estimate], %.2e Sv per J/m^2: whole trip %.1f Sv at 1000 km, %.2e Sv at "
              "the Moon; 0.7 Sv at %.0f km; 2.5 to 5 Sv at %.0f to %.0f km; 1 mSv at %.2e km" % (
                  q["k"], tot * q["k"] / (4 * math.pi * 1e12), tot * q["k"] / (4 * math.pi * MOON ** 2),
                  d_dose(tot, q["k"], SICK) / 1e3, d_dose(tot, q["k"], LD50[1]) / 1e3,
                  d_dose(tot, q["k"], LD50[0]) / 1e3, d_dose(tot, q["k"], 1e-3) / 1e3))
        print("  dose rate at 1000 km during the write %.2e Sv/s: 0.7 Sv in %s" % (
            L["p0"] * q["k"] / (4 * math.pi * 1e12), hms(SICK / (L["p0"] * q["k"] / (4 * math.pi * 1e12)))))
        print("  last second: %.3e J = %.1f Mt, kT x %.1f; as bright as sunlight at %.0f km" % (
            q["last1"], q["last1"] / MT, q["heat1"], d_flux(q["last1"], SUN) / 1e3))
        print("  push: light pressure at 1 km %.2e Pa; P/c %.2e N against the hole's weight %.0f N: an inflow lopsided "
              "by %.1e carries or throws it" % (L["p0"] / (4 * math.pi * 1e6 * C), L["p0"] / C, q["kg"] * G0,
                                                q["round_"]))
        ln = q["lines"]
        print("  with 25,000 charges (record's formula, record's life): write %.2f to %.1f s, closing %.2f to %.1f s, "
              "P %.2e to %.2e W, %.0f to %.0f times as dense as the plain glow\n" % (
                  ln[1]["write"], ln[0]["write"], ln[1]["close"], ln[0]["close"], ln[0]["p"], ln[1]["p"],
                  ln[0]["ratio"], ln[1]["ratio"]))
    print("the bill against the write's length x (lives): in = out = E (1 + x/2)")
    for x in (0.5, 1 + o["b"], 2.0, 4.0, 10.0):
        row = []
        for end in ("ell_H", "top"):
            q = o["body"][(end, "parton")]
            L = ledger(q["E"], q["life"], x, o["b"])
            row.append("%s: in %.2e J, lasts %s" % (end, L["total_in"], hms(L["t_all"])))
        print("  x = %-6.4g %s" % (x, "; ".join(row)))
    print("\nthe example README (full count holds, kT in TeV):")
    for end, q in o["example"].items():
        L = q["L"]
        print("  %s: E %.3e J (%.2f t of TNT), kT %.0f GeV, all out within %s, P %.2e W" % (
            end, q["E"], q["E"] / 4.184e9, q["kT_gev"], hms(L["t_all"]), L["p0"]))
    a = o["rec"][("body", "top")]
    print("\nwhere E = m c^2 for the 70 kg body: ell = %.3g m; where 1.5 E = m c^2: ell = %.3g m" % (
        a["ell"] * (a["E"] / o["rest"]) ** 3, a["ell"] * (1.5 * a["E"] / o["rest"]) ** 3))
    print("world comparisons (general knowledge): 1 Mt = 4.184e15 J; sunlight on the Earth 1.74e17 W")


def checks(o):
    res = []
    add = lambda n, ok: res.append((n, bool(ok)))
    r, b = o["rec"], o["b"]
    add("S1 the record's figures arrive unchanged: body E 4.11e19 / 1.63e18 J, write 1582 / 39786 s, b 0.0062",
        ["%.3g" % r[("body", e)]["E"] for e in ("ell_H", "top")] == ["4.11e+19", "1.63e+18"]
        and ["%.0f" % r[("body", e)]["write"] for e in ("ell_H", "top")] == ["1582", "39786"] and "%.4f" % b == "0.0062")
    add("S2 the full species count is the record's g gamma, 99.17", abs(o["full"] - 106.75 * 0.929) < 0.02)
    q = o["asrec"]["top"]
    L = q["L"]
    add("S3 the ledger closes: in = out = E (1 + x/2), and the write's throughput is counted",
        abs(L["total_in"] / L["total_out"] - 1) < 1e-12 and abs(L["total_in"] / (q["E"] * (1.5 + b / 2)) - 1) < 1e-12)
    add("S4 the record's inflow E/2 is short of the glow by b: full match / record = 1 + b",
        abs(L["inflow"] / L["record_inflow"] - (1 + b)) < 1e-12)
    n = 200000
    life, E = q["life"], q["E"]
    integ = sum(closing_power(E, life, (i + 0.5) * life / n) for i in range(n)) * life / n
    add("S5 the closing's power integrates to E (midpoint rule, to 0.3 %) and P0 = E/(2 life)",
        abs(integ / E - 1) < 3e-3 and abs(L["p0"] * 2 * r[("body", "top")]["life"] / E - 1) < 1e-12)
    e1, _ = last(E, life, 1.0)
    add("S6 the last second holds E sqrt(1 s/life): more than 100 times the mean second's share",
        abs(e1 / (E * math.sqrt(1 / life)) - 1) < 1e-12 and e1 > 100 * E / life)
    add("S7 with every species the record counts the life is the record's (stretch 1 when switched off), and the "
        "estimate only lengthens it", q["stretch"] == 1.0 and all(v["stretch"] >= 1 for v in o["body"].values())
        and all(abs(v["stretch"] - 1) < 0.02 for v in o["example"].values()))
    add("S8 the hadron count at the top's heat gives light about an eighth of the glow, as the record has (0.08 to "
        "0.16)", 0.08 < weights(o["body"][("top", "hadron")]["kT_gev"], "hadron")["photon"][0]
        / mix(o["body"][("top", "hadron")]["kT_gev"], "hadron")[1] < 0.16)
    add("S9 the shares after decay add to one", all(abs(sum(v["sh"].values()) - 1) < 1e-9 and
        abs(sum(v["sh_near"].values()) - 1) < 1e-9 for v in o["body"].values()))
    ln = o["body"][("top", "parton")]["lines"]
    add("S10 25,000 charges at the top: the write 4 to 40 s as the record says (4.2 to 46 allowed)",
        4.2 < ln[1]["write"] < 5.2 and 36 < ln[0]["write"] < 46)
    ln = o["body"][("ell_H", "parton")]["lines"]
    add("S11 the same at ell_H: under 2 s, so '4 to 40 s' is the top's figure only", ln[0]["write"] < 2.0)
    add("S12 the table read at source is in order and interpolates between its points",
        icrp(100) == 97.5 and 97.5 < icrp(150) < 129 and icrp(5000) == 193.0)
    add("S13 the glow is denser than a four-dimensional hole's: under 5 clocks a quantum against 50 (READ)",
        all(0.2 < v["per_clock"] / 3 < 1.0 for v in o["asrec"].values()))
    return res


MUTANTS = {"no_throughput": "the write's inflow left out of the bill",
           "flat_closing": "the closing at constant power, as if the hole did not heat up"}


def selftest():
    r_ = checks(compute())
    for n, ok in r_:
        print("  [%s] %s" % ("ok" if ok else "FAIL", n))
    k = sum(ok for _, ok in r_)
    print("selftest: %d/%d" % (k, len(r_)))
    return k == len(r_)


def mutants():
    caught = 0
    for kk, desc in MUTANTS.items():
        MUT.clear()
        MUT[kk] = True
        try:
            failed = sorted({n.split()[0] for n, ok in checks(compute()) if not ok})
        except Exception as ex_:
            failed = ["raised %s" % type(ex_).__name__]
        MUT.clear()
        caught += bool(failed)
        print("  mutant %-14s %-56s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    if "--selftest" in sys.argv:
        ok_ = selftest()
        sys.exit(0 if (ok_ and mutants()) else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
