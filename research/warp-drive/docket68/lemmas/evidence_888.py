#!/usr/bin/env python3
"""Sums that test the claims for a broken count (item 888).

e1 to e14. Run plain for the numbers, --selftest for the checks, --mutants for the broken copies.
Count = heavies less lights (B - L). Half-lives in years, weights in meV unless named. Inputs are READ from the
sources in EVIDENCE-888.tsv; what is made of them here is computed or an estimate, as the page says.
"""
import math
import sys

MUT = None
NA = 6.02214e26          # per kg-mol
LN2 = math.log(2)
ME = 0.51099895e9        # meV
CLAIM = {"2001": 1.50e25, "2004": 1.19e25, "2006": 2.23e25, "2010 recount": 1.8e25}


def mut(name):
    return MUT == name


def poisson_le(k, mu):
    """chance of k or fewer when mu are expected"""
    return sum(math.exp(-mu + i * math.log(mu) - math.lgamma(i + 1)) for i in range(k + 1))


def poisson_ge(k, mu):
    """chance of k or more; summed upward so that small chances keep their digits"""
    return sum(math.exp(-mu + i * math.log(mu) - math.lgamma(i + 1)) for i in range(k, k + 200))


def sd(p):
    """one-sided chance to standard deviations"""
    lo, hi = 0.0, 40.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 0.5 * math.erfc(m / math.sqrt(2)) > p else (lo, m)
    return lo


def ge_events(kgyr_eff, half):
    """events in germanium: efficiency-weighted exposure (enrichment inside the efficiency)"""
    w = 75.92 if not mut("weight") else 136.0
    return LN2 * NA * kgyr_eff / w / half


# efficiency-weighted exposures, kg yr (READ: 1307.4720 table 1; 2009.06079 table I; 2207.07638 table 1; 2505.10440)
EFF = {
    "GERDA I": (17.9 + 1.3) * 0.619 + 2.4 * 0.663,
    "GERDA II": 28.6 * .462 + 31.5 * .605 + 13.2 * .472 + 21.9 * .611 + 8.5 * .660,
    "MAJORANA": (61.64 * .874 + 2.82 * .880) * 0.78,
    "LEGEND-200": 10.9 * .495 + 4.2 * .561 + 7.8 * .476 + 38.2 * .599,
}


def e1():
    """the claim's own arithmetic: 28.75 events in 71.7 kg yr, 86% enriched, efficiency taken as 1"""
    return LN2 * NA * 71.7 * 0.86 / 75.92 / 28.75


def e2(year="2004"):
    """events the claim asks of each later search in the same metal"""
    out = {k: ge_events(v, CLAIM[year]) for k, v in EFF.items()}
    if mut("drop"):
        out["GERDA II"] = 0.0
    out["all"] = sum(out.values())
    return out


def e3():
    """GERDA I: asked within 2 sd (95.4% of the line), with 2.0 of background; 3 seen (its own sum: 5.9)"""
    s = ge_events(EFF["GERDA I"], CLAIM["2004"]) * 0.954
    return s, poisson_le(3, s + 2.0)


def e4():
    """MAJORANA's narrow window (86.3% of the line): 1 seen, 1.52 expected from background"""
    s = ge_events(EFF["MAJORANA"], CLAIM["2004"]) * 0.863
    return s, poisson_le(1, s + 1.52)


def e5():
    """joint limit 1.9e26: events still allowed in all four; how far each claim lies over it"""
    allowed = sum(ge_events(v, 1.9e26) for v in EFF.values())
    return allowed, {k: 1.9e26 / v for k, v in CLAIM.items()}, sum(ge_events(v, 18.3e25) for v in EFF.values())


def e6():
    """the later claim's strength by plain counting: 13 seen, 2.2 expected (READ: 1210.7432, 5.1)"""
    p = poisson_ge(13, 2.2 if not mut("bkg") else 0.8)
    return p, sd(p)


def e7(half=1.19e25):
    """xenon: worst corner of the nuclear sums (Ge as large, Xe as small as printed), light exchange"""
    g_ge, g_xe = 2.4, 14.6
    m_ge, m_xe = 6.3, 1.1
    if mut("corner"):
        m_ge, m_xe = m_xe, m_ge
    t = half * (g_ge * m_ge ** 2) / (g_xe * m_xe ** 2)
    decays = LN2 * NA * 2097 / 135.907 / t
    limit = LN2 * NA * 2097 / 135.907 / 3.8e26
    return t, decays, limit


def e8():
    """backgrounds: KamLAND-Zen's 59 seen; EXO-200's early surplus and what became of it"""
    klz = 27.60 + 0.08 + 1.35 + 6.61 + 0.04 + 3.57 + 19.39 + 0.0 + 0.56 + 0.72
    early = (39 - 32.3) / math.sqrt(32.3 + 2.3 ** 2)
    both = (39 + 26 - 32.3 - 30.9) / math.sqrt(63.2 + 2.3 ** 2 + 2.4 ** 2)
    if mut("exo"):
        both = early
    return klz, early, both


def e9():
    """the tellurium claim of 2014, 5.7e23 yr: decays it asks of CUORE's 567 kg yr, where 3,504 events lie in all"""
    n = LN2 * NA * 567.0 / 129.906 / 5.7e23
    return n, 3.5e25 / 5.7e23


def e10():
    """colliders: like-sign counts"""
    like14 = 0.5 + (14 - 4) / 2
    if mut("like"):
        like14 = 0.5
    p14 = poisson_le(1, like14)
    atlas = (39 - 24.0) / math.sqrt(24.0 + 2.4 ** 2)
    hnl = (44 - 30) / math.sqrt(30 + 5.0 ** 2)
    lhcb = 9.0 / 5.3
    glob = [2.78, 2.28]
    many = [1 - (1 - 0.5 * math.erfc(z / math.sqrt(2))) ** 40 for z in glob]
    return like14, p14, atlas, hnl, lhcb, many


S12, S13 = 0.3039, 0.02240
D21, D31 = 7.451e-5, 2.514e-3            # eV^2, normal
S12I, S13I, D21I, D32I = 0.3034, 0.02245, 7.438e-5, 2.526e-3


def band(light, inverted=False):
    """least and greatest own-opposite weight (meV) for a lightest weight (meV), all phases free"""
    m0 = light * 1e-3
    if inverted:
        a, b = S12I, S13I
        m2 = math.sqrt(m0 ** 2 + D32I)
        m1 = math.sqrt(m2 ** 2 - D21I)
        t = [m1 * (1 - a) * (1 - b), m2 * a * (1 - b), m0 * b]
    else:
        a, b = S12, S13
        m1, m2, m3 = m0, math.sqrt(m0 ** 2 + D21), math.sqrt(m0 ** 2 + D31)
        t = [m1 * (1 - a) * (1 - b), m2 * a * (1 - b), m3 * b]
    hi = sum(t)
    lo = max(0.0, 2 * max(t) - hi)
    if mut("phases"):
        lo = hi
    return lo * 1e3, hi * 1e3


def e11():
    """order by weight: least own-opposite weight, and where it can be nought"""
    n0 = band(0.0)
    i0 = min(band(x / 10, True)[0] for x in range(0, 1000))
    zero = [x / 100 for x in range(0, 2000) if band(x / 100)[0] == 0.0]
    return n0, i0, ((zero[0], zero[-1]) if zero else (0, 0))


def half_life(m, g, nme):
    return (ME / m) ** 2 / (g * 1e-15 * nme ** 2)


def e12():
    """half-lives wanted: the inverted order's least, and the normal order's most with nought for the lightest"""
    i0 = e11()[1]
    n_hi = band(0.0)[1]
    ge = [half_life(i0, 2.4, x) for x in (6.3, 2.7)]
    xe = [half_life(i0, 14.6, x) for x in (4.8, 1.1)]
    ge_n = [half_life(n_hi, 2.4, x) for x in (6.3, 2.7)]
    xe_n = [half_life(n_hi, 14.6, x) for x in (4.8, 1.1)]
    return ge, xe, ge_n, xe_n


def e13():
    """the count's books: change of heavies, of lights, and of heavies less lights"""
    rows = {
        "two neutrons, no neutrino": (0, 2),
        "muon into opposite electron at a nucleus": (0, -2),
        "K+ -> pi- with two like opposites": (0, -2),
        "four electrons, no neutrino": (0, 4),
        "neutron into its opposite": (-2, 0),
        "proton -> e+ pi0": (-1, -1),
        "neutron -> e- pi+": (-1, 1),
        "proton -> mu- pi+ K+": (-1, 1),
        "two protons -> e+ e+": (-2, -2),
        "the hot rule of the first heat": (3, 3),
        "top -> light and two quarks": (-1, -1),
    }
    if mut("books"):
        return {k: b + l for k, (b, l) in rows.items()}
    return {k: b - l for k, (b, l) in rows.items()}


def e14():
    """proton searches: how much better the count-keeping way is tested; the claim beside the sky"""
    ratio = 2.4e34 / 6.5e31, 2.4e34 / 2.45e32
    top = 0.24                                          # eV, the least of the 2004 claim's range
    others = math.sqrt(top ** 2 - D31), math.sqrt(top ** 2 - D31 + D21)
    return ratio, top + sum(others)


def show():
    print("e1  half-life from 28.75 events, own arithmetic: %.3g" % e1())
    for y in CLAIM:
        d = e2(y)
        print("e2  %-13s T=%.3g asks:" % (y, CLAIM[y]), ", ".join("%s %.1f" % kv for kv in d.items()))
    print("e3  GERDA I asked %.1f in 2 sd; chance of 3 or fewer %.3f" % e3())
    print("e4  MAJORANA asked %.1f; chance of 1 or 0: %.2g" % e4())
    a = e5()
    print("e5  still allowed in all four: %.1f; claims over the limit:" % a[0],
          {k: round(v, 1) for k, v in a[1].items()}, "loosest end of 2001 asks %.1f" % a[2])
    print("e6  13 on 2.2: p %.2g, %.1f sd" % e6())
    for h in (1.19e25, 1.8e25, 2.23e25, 18.3e25):
        print("e7  xenon, worst corner, Ge %.3g -> T %.3g, decays asked %.0f, allowed %.0f" % ((h,) + e7(h)))
    print("e8  KamLAND-Zen sum %.1f (59 seen); EXO early %.1f sd, both %.1f sd" % e8())
    print("e9  tellurium 2014 asks %.0f decays of CUORE; over its limit by %.0f" % e9())
    c = e10()
    print("e10 like-sign asked %.1f, p(1 or 0) %.3f; ATLAS ee %.1f sd; ATLAS HNL %.1f; LHCb %.1f; one in 40 looks %s"
          % (c[0], c[1], c[2], c[3], c[4], [round(x, 2) for x in c[5]]))
    n0, i0, z = e11()
    print("e11 normal, lightest nought: %.1f to %.1f meV; inverted least %.1f; nought possible for lightest %.1f to %.1f"
          % (n0 + (i0,) + z))
    print("e11 least own-opposite weight, normal, lightest 20; 40 meV: %.1f; %.1f" % (band(20)[0], band(40)[0]))
    for name, v in zip(("Ge inverted", "Xe inverted", "Ge normal", "Xe normal"), e12()):
        print("e12 %-12s %.2g to %.2g yr" % ((name,) + tuple(v)))
    for k, v in e13().items():
        print("e13 %-42s %+d" % (k, v))
    r = e14()
    print("e14 e+pi0 over e-pi+ %.0f, over mu-pi+K+ %.0f; sum of weights asked by the claim at least %.2f eV"
          % (r[0][0], r[0][1], r[1]))


def checks():
    d = e2("2004")
    n0, i0, z = e11()
    a, over, loose = e5()
    c = e10()
    b = e13()
    return [
        ("e1", abs(e1() / 1.19e25 - 1) < 0.03),
        ("e2 sum", 65 < d["all"] < 73),
        ("e2 GERDA I", abs(d["GERDA I"] - 6.2) < 0.2),
        ("e3 as printed 5.9", abs(e3()[0] - 5.9) < 0.15 and 0.02 < e3()[1] < 0.08),
        ("e4", 1e-8 < e4()[1] < 1e-6),
        ("e5", 3.5 < a < 5.0 and abs(over["2004"] - 16) < 0.2 and 4 < loose < 5),
        ("e6 as printed 5e-7", 3e-7 < e6()[0] < 7e-7 and 4.8 < e6()[1] < 5.1),
        ("e7", 5.5e25 < e7()[0] < 7.5e25 and e7()[1] > 5 * e7()[2] and e7(2.23e25)[0] < 3.8e26 / 3),
        ("e8", abs(e8()[0] - 59.9) < 0.1 and e8()[1] > 1.0 and abs(e8()[2]) < 0.4),
        ("e9", 3000 < e9()[0] < 3400 and 60 < e9()[1] < 63),
        ("e10", 0.02 < c[1] < 0.04 and 2.6 < c[2] < 2.9 and 1.8 < c[3] < 2.0 and c[4] < 1.75),
        ("e11", abs(n0[0] - 1.5) < 0.15 and abs(n0[1] - 3.7) < 0.15 and abs(i0 - 18.4) < 1.3 and z[0] > 1
         and 5 < band(20)[0] < 7 and 13 < band(40)[0] < 14.5),
        ("e12", e12()[1][0] < 1.35e28 < e12()[1][1] and e12()[2][0] > 1e29 and e12()[3][0] > 1.35e28),
        ("e13", b["proton -> e+ pi0"] == 0 and b["neutron -> e- pi+"] == -2 and b["two neutrons, no neutrino"] == -2
         and b["the hot rule of the first heat"] == 0 and b["two protons -> e+ e+"] == 0
         and b["four electrons, no neutrino"] == -4 and b["neutron into its opposite"] == -2),
        ("e14", 360 < e14()[0][0] < 380 and 0.70 < e14()[1] < 0.73),
    ]


MUTANTS = ["weight", "drop", "bkg", "corner", "exo", "like", "phases", "books"]


def main():
    global MUT
    if "--selftest" in sys.argv:
        bad = [n for n, ok in checks() if not ok]
        print("selftest: %d checks, %d fail %s" % (len(checks()), len(bad), bad))
        return 1 if bad else 0
    if "--mutants" in sys.argv:
        left = []
        for m in MUTANTS:
            MUT = m
            bad = [n for n, ok in checks() if not ok]
            print("%-8s caught by %s" % (m, bad))
            if not bad:
                left.append(m)
        MUT = None
        print("mutants: %d, not caught: %s" % (len(MUTANTS), left))
        return 1 if left else 0
    show()
    return 0


if __name__ == "__main__":
    sys.exit(main())
