#!/usr/bin/env python3
"""lit_731.py: checks the arithmetic of the numbers quoted in LITERATURE-731.md (item 731).

Computed: every check below, from numbers READ in the papers named in the page (quoted there with page numbers).
Read: the inputs (paper values). Assumed: CODATA-level constants typed in here; H0 = 70 km/s/Mpc for one check.
Nothing here tests the physics of a paper. It tests that the quoted numbers agree with each other.
Usage: lit_731.py [--selftest] [--mutants]. Standard library only. Runs in well under a second.
"""
import math
import sys

C = 299792458.0
H = 6.62607015e-34
KB = 1.380649e-23
ALPHA = 1 / 137.035999
MP_ME = 1836.15267


def close(a, b, rel):
    return abs(a - b) <= rel * abs(b)


def checks(m=None):
    """Return a list of (name, ok). m names a mutation: a wrong input that must make some check fail."""
    out = []

    def add(name, ok):
        out.append((name, bool(ok)))

    # A. Sorensen and Molmer quant-ph/9810039: the two paths give (n+1) and n with opposite signs.
    sign = +1 if m == "same_sign" else -1
    dep = [(n + 1) + sign * n for n in range(0, 60)]
    add("A1 path sum is the same for every n (0..59)", len(set(dep)) == 1 and dep[0] == 1)
    nu = 2 * math.pi * 200e3
    eta, om, delta = 0.1, 0.1 * nu, 0.9 * nu
    rabi = (om * eta) ** 2 / (2 * (nu - delta))
    add("A2 gg to ee takes pi/Rabi = 5 ms (paper: 5 ms)", close(math.pi / rabi, 5e-3, 0.02))
    # Molmer and Sorensen quant-ph/9810040: chi and the time nu*t = pi/(8 chi) ~ 1500.
    chi = eta ** 2 * 0.1 ** 2 / (2 * (1 - 0.9 ** 2))
    add("A3 nu*t = pi/(8 chi) is near 1500 (paper: ~1500)", close(math.pi / (8 * chi), 1500, 0.02))
    # 2611.31534: n = 50(5) against a Doppler limit of 19.7; temperature 1.2 mK at 499.63 kHz.
    nbar = 5.0 if m == "cold_ions" else 50.0
    add("A4 50/19.7 is about 2.5", close(nbar / 19.7, 2.5, 0.03))
    add("A5 n = 50 at 499.63 kHz is 1.2 mK", close((nbar + 0.5) * H * 499.63e3 / KB, 1.2e-3, 0.03))
    # B. Bienfait et al 1903.05672.
    v_saw = C if m == "sound_is_light" else 4034.0
    add("B1 2029.6 um at 4.034 km/s is about 0.5 us", close(2029.6e-6 / v_saw, 0.5e-6, 0.02))
    add("B2 1/508 ns = 1.97 MHz", close(1 / 508e-9, 1.97e6, 0.002))
    add("B3 exp(-508/1200) is about 0.65", close(math.exp(-508 / 1200), 0.65, 0.01))
    add("B4 sound there is 74,300 times slower than light", close(C / v_saw, 74300, 0.01))
    add("B5 508 ns of light in vacuum is 152 m (paper: cable ~100 m)", close(508e-9 * C, 152.3, 0.01))
    # Qiao et al 2302.07791: beam splitter reflectivity 0.61.
    r = 0.5 if m == "even_splitter" else 0.61
    p_far, p_zero = 1 - 2 * r + 2 * r * r, (1 - 2 * r) ** 2
    add("B6 P11 far = 0.524", close(p_far, 0.524, 0.001))
    add("B7 P11 at zero delay = 0.048", close(p_zero, 0.048, 0.01))
    add("B8 visibility from theory = 0.908", close((p_far - p_zero) / p_far, 0.908, 0.001))
    add("B9 visibility measured (0.139, 0.0125) = 0.910", close((0.139 - 0.0125) / 0.139, 0.910, 0.001))
    # C. Riedinger et al 1710.11147: counts at the best phase.
    n_tr, cp1, cr1, cr2 = 1.114e9, 111134, 108723, 167427
    g11, g21 = 9 * n_tr / (cr1 * cp1), 130 * n_tr / (cr2 * cp1)
    rm = 4 * (g11 + g21 - 1) / (g11 - g21) ** 2
    add("C1 witness from raw counts is below 1 and near 0.61", rm < 1 and close(rm, 0.612, 0.05))
    add("C2 45 MHz apart gives a 22 ns fringe", close(1 / 45e6, 22e-9, 0.02))
    add("C3 (5.4 + 10.6) dB at 0.17 dB/km is 94 km", close((5.4 + 10.6) / 0.17, 94, 0.005))
    # D. Trachenko et al 2004.04818.
    vu = ALPHA * math.sqrt(1 / (2 * MP_ME)) * C
    add("D1 upper bound of sound in matter is 36,100 m/s", close(vu, 36100, 0.002))
    add("D2 that is c/8300", close(C / vu, 8300, 0.002))
    # E. Policastro, Son, Starinets hep-th/0210220 and hep-th/0205052.
    vs = 1 / math.sqrt(2 if m == "stiff_fluid" else 3)
    add("E1 sound pole at q = 1/10 sits at 0.0577", close(0.1 * vs, 0.0577, 0.002))
    add("E2 damping (2/3)/(4 pi T) = 1/(6 pi T)", close((2 / 3) / (4 * math.pi), 1 / (6 * math.pi), 1e-12))
    add("E3 shear 1/(4 pi T) is half of charge 1/(2 pi T)", close((1 / (4 * math.pi)) / (1 / (2 * math.pi)), 0.5, 1e-12))
    # Caldwell and Langlois gr-qc/0103070, equation (19) with constant H: r_g = r_gamma exactly.
    for lh in (0.0, 0.3, 7.0):
        i = 1.0
        rg = math.sqrt((i * math.sqrt(1 + lh * lh)) ** 2 - (i * lh) ** 2)
        add("E4 constant l*H = %g: no shortcut" % lh, close(rg, i, 1e-12))
    # the same formula with H that changes: two epochs with weights 1 and 1, l*H = 0 and 2 -> r_g > r_gamma.
    a, b = (1.0, 1.0)
    rg2 = math.sqrt((a * 1.0 + b * math.sqrt(5.0)) ** 2 - (b * 2.0) ** 2)
    add("E5 changing H: bulk path reaches farther (ratio > 1)", rg2 / (a + b) > 1.0)
    lh0 = 1e-3 * (70e3 / 3.0857e22) / C
    add("E6 l = 1 mm gives l*H0 below 1e-29", 5e-30 < lh0 < 1e-29)
    add("E7 low-energy excess at z = 1000 is below 1e-50", 0.1 * lh0 ** 2 * 1001 ** 2.5 < 1e-50)
    mpl = 1.22e19
    m5 = (mpl ** 2 / (1e-3 / 1.9733e-16)) ** (1 / 3)
    add("E8 M5 for 1 mm is of order 1e8 GeV", 1e8 < m5 < 1e9)
    add("E9 (Mpl/1e8)^(1/4) is of order 1e3", 3e2 < (mpl / 1e8) ** 0.25 < 1e3)
    add("E10 (Mpl/1e4)^(1/4) is of order 1e4", 3e3 < (mpl / 1e4) ** 0.25 < 1e4)
    add("E11 Chung-Freese: k*L = ln(1e5) is of order 10", close(math.log(1e5), 11.5, 0.01))
    # F. Crispino, Higuchi, Matsas 0710.5373, eqs (2.70), (2.76): weights of the two-wedge state.
    x = 2 * math.pi * 0.37           # 2 pi omega / a at omega/a = 0.37
    damp = math.exp(-x / (4 if m == "half_temperature" else 2))
    c2 = 1 - math.exp(-x)
    probs = [c2 * damp ** (2 * n) for n in range(400)]
    add("F1 weights C^2 exp(-2 pi n w/a) sum to 1", close(sum(probs), 1.0, 1e-9))
    mean = sum(n * p for n, p in enumerate(probs))
    add("F2 mean number is 1/(exp(2 pi w/a) - 1)", close(mean, 1 / (math.exp(x) - 1), 1e-9))
    return out


MUTANTS = ["same_sign", "cold_ions", "sound_is_light", "even_splitter", "stiff_fluid", "half_temperature"]


def main():
    res = checks()
    bad = [n for n, ok in res if not ok]
    for n, ok in res:
        print(("ok   " if ok else "FAIL ") + n)
    print("%d checks, %d failed" % (len(res), len(bad)))
    code = 1 if bad else 0
    if "--mutants" in sys.argv or "--selftest" in sys.argv:
        for mu in MUTANTS:
            killed = any(not ok for _, ok in checks(mu))
            print("mutant %-16s %s" % (mu, "killed" if killed else "SURVIVED"))
            if not killed:
                code = 1
    return code


if __name__ == "__main__":
    sys.exit(main())
