#!/usr/bin/env python3
"""phonons_704.py -- item 704: every number PHONONS-704.md computes.

COMPUTED here (stdlib only, exact arithmetic where marked):
  A  the two analogue Hawking temperatures from the papers' own m c_out^2 fractions; the pair's shared bits at
     hbar w = k T_H by the record's own J2 formula (JOIN-701); the critic's 90/16.
  B  the mass a sound wave carries, M = -(dlog c_s/dlog rho) E/c_s^2, for the paper's earthquake; (c/c_s)^2; the
     coefficient for a plane whose tension equals its energy (rho + P = 0).
  C  the bits of thermal motion in a body at 310.15 K and in 1 cm^3 of copper at 298.15 K, from measured entropies.
  D  our plane's tension scale f = sigma^(1/4), sigma = 3 c^4/(4 pi G l^2), against the published branon limits.
  E  the phonon index's capture: members, distinct contents, copper's row, contents shared between space groups;
     the levels of one wave on six copies under S3 x Z2 (exact characters).
  F  atoms in a 70 pg aluminium drum.
  G  the single-channel ceiling: a one-way thermal channel meets i^2 = pi P/(3 hbar ln^2 2) exactly; g0/T.
READ (at source, quoted in the page): 0.36 and 0.12 m c_out^2, c_out 0.57 and 0.52 mm/s, 4600/7400/97000 runs;
  S(H2O, l) 70.416 and 75.279 J/(K mol) at 300 and 320 K (JANAF), S(Cu, cr) 33.15 (CODATA); 180 and 410 GeV;
  E = 1e18 J and c_s = 5 km/s; 70 pg; the record's 174 bits, N* = 1.19e24, l = 8.24 um, 6.5/13.2 % and 23/55 %.
ASSUMED (marked in the page): a 70 kg body, 60 % water, its dry part at 1.2 to 1.8 J/(g K); ice's heat
  of melting 6010 J/mol (standard, not READ); that the wall mirrors
  leave the six places where they are (my reading of COPIES-667's table).
    python3 phonons_704.py            the numbers
    python3 phonons_704.py --selftest checks, and mutants that must fail
"""
import math
import os
import sys
from fractions import Fraction as Fr
from itertools import permutations, product

KB, HBAR, H, C, G = 1.380649e-23, 1.054571817e-34, 6.62607015e-34, 299792458.0, 6.67430e-11
NA, U, EV = 6.02214076e23, 1.66053906660e-27, 1.602176634e-19
R = KB * NA
LN2 = math.log(2.0)
CAPTURE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "captures", "PHONON-SITES.tsv")


def hawking(frac, c_out, m=86.909180 * U):
    """T = frac m c_out^2 / k_B, in nK (rubidium 87)"""
    return frac * m * c_out ** 2 / KB * 1e9


def pair_bits(x=1.0):
    """bits one Hawking pair shares at hbar w = x k T (JOIN-701 step 3): (N+1) log2 (N+1) - N log2 N"""
    n = 1.0 / math.expm1(x)
    return (n + 1) * math.log2(n + 1) - n * math.log2(n)


def sound_mass(energy, c_s, slope=1.0):
    """M = -slope E/c_s^2, slope = dlog c_s/dlog rho (1 stands for 'of order one')"""
    return -slope * energy / c_s ** 2


def brane_factor(rho_plus_p_over_e=0.0, dlogc=0.0):
    """<int T00>/E = 1 - (rho+P)/c_s dc_s/dP (the paper's eq. 10); a plane with P = -rho gives exactly 1"""
    return 1.0 - rho_plus_p_over_e * dlogc


def bits_from_entropy(s):
    """bits = S/(k_B ln 2), S in J/K"""
    return s / (KB * LN2)


def body(mass=70.0, water=0.60, s_dry=(1.2, 1.8), temp=310.15, use_ln2=True):
    """bits of thermal motion in a body: water from JANAF (linear between 300 and 320 K), dry part assumed"""
    s_w = 70.416 + (temp - 300.0) / 20.0 * (75.279 - 70.416)
    mol = mass * water * 1000.0 / 18.01528
    div = KB * (LN2 if use_ln2 else 1.0)
    w_bits = mol * s_w / div
    dry = [mass * (1 - water) * 1000.0 * s / div for s in s_dry]
    melt = mol * (6010.0 / 273.15) / div   # the melting entropy: arrangement, not vibration (standard, not READ)
    return {"S_water": s_w, "bits_per_molecule": s_w / (R * LN2), "water_bits": w_bits, "melt_bits": melt,
            "melt_per_molecule": 6010.0 / 273.15 / (R * LN2), "dry_bits": dry, "total": [w_bits + d for d in dry]}


def copper(cells=27662517, s=33.15):
    """bits of thermal motion in the record's 1 cm^3 block (encode_labels C3), against its 174-bit README and N*"""
    atoms = 4 * cells ** 3
    bits = atoms / NA * s / (KB * LN2)
    return {"atoms": atoms, "bits_per_atom": s / (R * LN2), "bits": bits, "over_readme": bits / 174.0,
            "of_Nstar": bits / 1.19e24}


def copy_sound(denser, stiffer):
    """the copy's sound speed and Debye scale against ours, from position 2's density and stiffness (p2_matter)"""
    v = math.sqrt((1 + stiffer) / (1 + denser))
    return v, v * (1 + denser) ** (1.0 / 3.0)


def tension_scale(ell, power=0.25):
    """f = sigma^(1/4) in GeV, sigma = 3 c^4/(4 pi G l^2)"""
    sigma = 3.0 * C ** 4 / (4.0 * math.pi * G * ell ** 2)
    gev4 = 1e9 * EV / (HBAR * C / (1e9 * EV)) ** 3
    return (sigma / gev4) ** power


def capture():
    rows = [ln.rstrip("\n").split("\t") for ln in open(CAPTURE) if ln.strip() and not ln.startswith("#")]
    rows = [r for r in rows if r[0].isdigit()]
    by = {}
    for r in rows:
        by.setdefault(r[7], set()).add(int(r[0]))
    cu = [r for r in rows if r[0] == "225" and r[3] == "48"]
    shared = sum(1 for r in rows if len(by[r[7]]) > 1)
    return {"members": len(rows), "groups": len({r[0] for r in rows}), "contents": len(by),
            "shared_members": shared, "largest": max(len(v) for v in by.values()), "copper": cu[0][4:8]}


def six_copies():
    """one wave on six places (3 walls x 2 sides) under S3 x Z2: its levels, by exact characters"""
    places = [(w, s) for w in range(3) for s in (0, 1)]
    group = [(p, f) for p in permutations(range(3)) for f in (0, 1)]
    chi_perm = [sum(1 for (w, s) in places if (p[w], s ^ f) == (w, s)) for p, f in group]

    def s3(p):
        fixed = sum(1 for i in range(3) if p[i] == i)
        return {3: (1, 1, 2), 1: (1, -1, 0), 0: (1, 1, -1)}[fixed]
    out = {}
    for k, name in enumerate(("alike", "sign", "pair")):
        for z, zn in ((1, "sides alike"), (-1, "sides opposite")):
            m = Fr(sum(c * s3(p)[k] * (z if f else 1) for c, (p, f) in zip(chi_perm, group)), len(group))
            out[(name, zn)] = m
    return out


def channel():
    """a one-way thermal channel: P = pi k^2 T^2/(12 hbar), i = pi k T/(6 hbar ln 2); ratio to the ceiling; g0/T"""
    t = 1.0
    p = math.pi * KB ** 2 * t ** 2 / (12.0 * HBAR)
    i = math.pi * KB * t / (6.0 * HBAR * LN2)
    return i ** 2 / (math.pi * p / (3.0 * HBAR * LN2 ** 2)), math.pi ** 2 * KB ** 2 / (3.0 * H)


def compute():
    b, cu = body(), copper()
    return {
        "T2016_nK": hawking(0.36, 0.57e-3), "T2019_nK": hawking(0.12, 0.52e-3), "pair_bits": pair_bits(),
        "sigma_claim": 90.0 / 16.0, "quake_kg": sound_mass(1e18, 5e3), "c_ratio2": (C / 5e3) ** 2,
        "brane": brane_factor(), "body": b, "copper": cu, "copy_min": copy_sound(0.065, 0.23),
        "copy_max": copy_sound(0.132, 0.55), "f_ex": tension_scale(8.24e-6), "f_top": tension_scale(10.607e-6),
        "f_bot": tension_scale(0.667e-9), "rate": (410.0 / tension_scale(8.24e-6)) ** 8, "cap": capture(),
        "six": six_copies(), "drum_atoms": 70e-15 / (26.9815 * U), "chan": channel(),
        "bf": (0.04 * EV * 8.24e-6 / (HBAR * C)) ** 2,
    }


def near(a, b, rel):
    return abs(a - b) <= rel * abs(b)


def checks(o):
    six = sorted(int(v) for v in o["six"].values())
    return [
        ("A1 1.2 nK from 0.36 m c_out^2 (2016)", near(o["T2016_nK"], 1.2, 0.03)),
        ("A2 0.35 nK from 0.12 m c_out^2 (2019)", near(o["T2019_nK"], 0.35, 0.04)),
        ("A3 a pair at hbar w = k T shares 1.50 bits", near(o["pair_bits"], 1.501, 1e-3)),
        ("B1 the earthquake carries -4e10 kg times a slope of order one", near(o["quake_kg"], -4e10, 1e-9)),
        ("B2 a plane with P = -rho: the wave weighs its own energy, no more", o["brane"] == 1.0),
        ("C1 water at 310.15 K: 72.88 J/(K mol), 12.65 bits a molecule",
         near(o["body"]["S_water"], 72.884, 1e-4) and near(o["body"]["bits_per_molecule"], 12.65, 1e-3)),
        ("C2 the body: 2.1e28 to 2.3e28 bits", 2.1e28 < o["body"]["total"][0] < o["body"]["total"][1] < 2.32e28),
        ("C2b water's arrangement: 3.82 bits a molecule, 5.4e27 bits of the body's",
         near(o["body"]["melt_per_molecule"], 3.818, 1e-3) and near(o["body"]["melt_bits"], 5.36e27, 5e-3)),
        ("C3 copper: 5.75 bits an atom, 4.9e23 bits, 0.41 of N*",
         near(o["copper"]["bits_per_atom"], 5.752, 1e-3) and near(o["copper"]["bits"], 4.87e23, 5e-3)
         and near(o["copper"]["of_Nstar"], 0.409, 5e-3)),
        ("C4 the copy's sound is 7 % to 17 % faster", near(o["copy_min"][0], 1.0747, 1e-3)
         and near(o["copy_max"][0], 1.1702, 1e-3)),
        ("D1 f = 12 TeV at 8.24 um, 10.5 TeV at the top", near(o["f_ex"], 1.195e4, 5e-3)
         and near(o["f_top"], 1.053e4, 5e-3)),
        ("D2 the rate is 2e-12 of the limit's", near(o["rate"], 1.9e-12, 0.05)),
        ("E1 1,120 members, 230 groups, 115 contents; copper 1 site, 3 modes, 1 level, 1x3",
         o["cap"]["members"] == 1120 and o["cap"]["groups"] == 230 and o["cap"]["contents"] == 115
         and o["cap"]["copper"] == ["1", "3", "1", "1x3"]),
        ("E2 six copies: levels of 1, 1, 2, 2 and two kinds absent", six == [0, 0, 1, 1, 1, 1]
         and sum(int(v) * d for (k, _), v in o["six"].items() for d in [2 if k == "pair" else 1]) == 6),
        ("F1 a 70 pg drum is 1.6e12 atoms", near(o["drum_atoms"], 1.56e12, 0.01)),
        ("G1 the thermal channel meets the ceiling exactly; g0/T = 9.46e-13 W/K^2",
         near(o["chan"][0], 1.0, 1e-12) and near(o["chan"][1], 9.464e-13, 1e-3)),
        ("H1 the separate field: m^2 l^2 = -2.8, above -4", near(o["bf"], 2.79, 0.01) and o["bf"] < 4.0),
    ]


def mutants():
    """each must FAIL its check: returns the list of mutants that were wrongly accepted"""
    bad = []
    if near(body(use_ln2=False)["total"][0], body()["total"][0], 0.05):
        bad.append("M1 nats counted as bits")
    if near(sound_mass(1e18, C), -4e10, 0.5):
        bad.append("M2 light's speed in place of sound's")
    if near(tension_scale(8.24e-6, power=0.5), 1.195e4, 0.5):
        bad.append("M3 sigma^(1/2) in place of sigma^(1/4)")
    if near(hawking(0.36, 0.52e-3), 1.2, 0.03):
        bad.append("M4 the 2019 sound speed in the 2016 temperature")
    if brane_factor(1.0, 1.0) == 1.0:
        bad.append("M5 an ordinary medium given the plane's answer")
    return bad


def selftest():
    o = compute()
    res = checks(o)
    for name, ok in res:
        print("  %s  %s" % ("PASS" if ok else "FAIL", name))
    bad = mutants()
    print("  mutants killed %d of 5%s" % (5 - len(bad), "" if not bad else ": SURVIVED " + "; ".join(bad)))
    good = all(ok for _, ok in res) and not bad
    print("selftest %d/%d, %s" % (sum(ok for _, ok in res), len(res), "OK" if good else "FAILED"))
    return 0 if good else 1


def report():
    o = compute()
    b, cu, cap = o["body"], o["copper"], o["cap"]
    print("A  T_H 2016 %.3f nK; 2019 %.3f nK; pair at hbar w = kT %.3f bits; claimed %.1f sigma"
          % (o["T2016_nK"], o["T2019_nK"], o["pair_bits"], o["sigma_claim"]))
    print("B  earthquake mass %.2e kg x slope; (c/c_s)^2 = %.2e; plane factor %.1f"
          % (o["quake_kg"], o["c_ratio2"], o["brane"]))
    print("C  water %.2f J/(K mol) = %.2f bits/molecule; body water %.3e bits; dry %.2e to %.2e; total %.2e to %.2e"
          % (b["S_water"], b["bits_per_molecule"], b["water_bits"], b["dry_bits"][0], b["dry_bits"][1],
             b["total"][0], b["total"][1]))
    print("   of the water's, arrangement (melting) %.2f bits/molecule = %.3e bits"
          % (b["melt_per_molecule"], b["melt_bits"]))
    print("   copper %.3e atoms, %.3f bits/atom, %.3e bits = %.2e x 174 = %.3f N*"
          % (cu["atoms"], cu["bits_per_atom"], cu["bits"], cu["over_readme"], cu["of_Nstar"]))
    print("   copy's sound x%.4f to x%.4f; Debye scale x%.4f to x%.4f"
          % (o["copy_min"][0], o["copy_max"][0], o["copy_min"][1], o["copy_max"][1]))
    print("D  f = %.4g GeV at 8.24 um, %.4g at 10.607 um, %.4g at 0.667 nm; f/410 = %.1f; rate %.2e"
          % (o["f_ex"], o["f_top"], o["f_bot"], o["f_ex"] / 410.0, o["rate"]))
    print("E  members %d, groups %d, contents %d, largest class spans %d groups, members whose content recurs in "
          "another group %d; copper %s" % (cap["members"], cap["groups"], cap["contents"], cap["largest"],
                                           cap["shared_members"], cap["copper"]))
    print("   six copies:", ", ".join("%s/%s x%d" % (k[0], k[1], int(v)) for k, v in o["six"].items()))
    print("F  drum atoms %.3e" % o["drum_atoms"])
    print("G  thermal channel / ceiling = %.12f; g0/T = %.4e W/K^2" % o["chan"])
    print("H  separate field m^2 l^2 = -%.2f" % o["bf"])
    return 0


if __name__ == "__main__":
    sys.exit(selftest() if "--selftest" in sys.argv else report())
