"""RR47: numerical constants of the setting (lines 43-80) and of the lens lemma (lines 352-460)
of chapter 83, checked in mpmath at 40 digits, with the worst case of every interval taken.
Run: python3 setting_lens_numbers.py ; prints one line per claim, OK or FAIL."""
from mpmath import mp, mpf, sqrt, log

mp.dps = 40
bad = 0


def claim(name, ok, detail=""):
    global bad
    print(("OK   " if ok else "FAIL ") + name + ("  " + detail if detail else ""))
    if not ok:
        bad += 1


mu3_lo, mu3_hi = mpf("0.8220998"), mpf("0.8221253")
q0 = mpf("0.75")

# setting
claim("q0^4 = 0.3164...", abs(q0**4 - mpf("0.31640625")) == 0, str(q0**4))
claim("mu3^2 >= q0^4 (mu0 >= sqrt72 l5^2)", mu3_lo**2 >= q0**4, str(mu3_lo**2))
# region I before the shell: Tangherlini, mass 3/2; outgoing ray dR/dvhat = f/2, R = 5 + v/2 on C_out
m = mpf(3) / 2
F = lambda R: 2 * R + sqrt(m) * log((R - sqrt(m)) / (R + sqrt(m)))
vh3 = F(mpf("6.5")) - F(mpf(5))
claim("vhat(v=3) > 3.1453", vh3 > mpf("3.1453"), str(vh3))
claim("3.1453 + 0.68 > sqrt(mu3)+1", mpf("3.1453") + mpf("0.68") > sqrt(mu3_hi) + 1)
claim("sqrt(mu3) in (0.9066, 0.9068)", mpf("0.9066") < sqrt(mu3_lo) and sqrt(mu3_hi) < mpf("0.9068"),
      "%s %s" % (sqrt(mu3_lo), sqrt(mu3_hi)))
rq = q0 * (mpf("3.6059") / mu3_lo) ** mpf("0.25")
claim("r_q(3.6059) <= 1.0854 (worst mu3)", rq <= mpf("1.0854"), str(rq))
claim("5 > r_q(3.6059)", 5 > rq)
V = mpf("4.6924") + 1
tau0 = mpf("-0.68")
b = V + 1 + (V - mpf("1.0854")) - 2 * tau0
claim("b(tau0) > 12", b > 12, str(b))
claim("0 < tau0 + 0.70", tau0 + mpf("0.70") > 0)
claim("1.5^2 > 3/2", mpf("2.25") > mpf("1.5"))

# lens lemma
tauL = mpf("0.0011596")
WT1 = mpf("1.015") * tauL / mpf("3.5756")
claim("3.5756 = 3.5*1.0216", abs(mpf("3.5") * mpf("1.0216") - mpf("3.5756")) < mpf("1e-35"))
claim("W t1 <= 3.2918e-4", WT1 <= mpf("3.2918e-4"), str(WT1))
claim("alpha' - W t1 >= alpha - 3.2958e-4", mpf("4e-7") + mpf("3.2918e-4") <= mpf("3.2958e-4"))
claim("3.2958e-4 < 3.3e-4", mpf("3.2958e-4") < mpf("3.3e-4"))
f_lo = 1 - mpf("3.6059") / mpf("3.4399") ** 2
f_hi = 1 - mpf("1.5") / mpf("5.86") ** 2
claim("f > 0.69 on D (R >= 3.4399)", f_lo > mpf("0.69"), str(f_lo))
claim("f <= 0.95632 (R <= 5.86)", f_hi <= mpf("0.95632"), str(f_hi))
claim("5.85 + tauL < 5.86", mpf("5.85") + tauL < mpf("5.86"))
k = mpf("0.002137")
lhs1 = 1 + mpf("1.5") / mpf("5.75") ** 2 - 2 * k * mpf("3.6059") / mpf("3.5") ** 2 - k**2
claim("-g^-1(eta,eta) >= 1.04410 where phi' != 0", lhs1 >= mpf("1.04410"), str(lhs1))
lhs2 = 1 + mpf("1.5") / mpf("5.86") ** 2
claim("2 - f >= 1.04368 elsewhere", lhs2 >= mpf("1.04368"), str(lhs2))
claim("1.0216^2 <= 1.04367", mpf("1.0216") ** 2 <= mpf("1.04367"), str(mpf("1.0216") ** 2))
claim("R>=3.5: 1.015/3.5 >= 1.015/R and (1.015)^2 > 1 + 0.03",
      mpf("1.015") ** 2 - 1 >= mpf("0.03"), str(mpf("1.015") ** 2 - 1))
x = mpf("1.015") * (1 + tauL / mpf("0.01")) / mpf("3.5")
claim("1.015(1+tauL/delta1)/3.5 >= 0.3236 >= 1.1/3.43", x >= mpf("0.3236") and mpf("0.3236") >= mpf("1.1") / mpf("3.43"),
      "%s %s" % (x, mpf("1.1") / mpf("3.43")))
claim("(1.1)^2 - 1 >= 0.03", mpf("1.1") ** 2 - 1 >= mpf("0.03"))
d1 = 2 / (2 - mpf("0.95632"))
claim("dvhat(Y) <= 1.9163 taudot", d1 <= mpf("1.9163"), str(d1))
d2 = mpf("1.9163") / (1 - k)
claim("1.9163 taudot <= 1.9205 eta(Y)", d2 <= mpf("1.9205"), str(d2))
d3 = mpf("0.05") / mpf("0.0111596")
claim("c_v/(delta1 - phi) >= 4.48", d3 >= mpf("4.48"), str(d3))
claim("4.48 - 1.9205 >= 2.5", mpf("4.48") - mpf("1.9205") >= mpf("2.5"))
claim("ray u=5.7: vhat <= tau0 + tauL + 3.4384 < vhat(v=3)",
      tau0 + tauL + mpf("3.4384") < vh3 and mpf("3.43719") + tauL <= mpf("3.4384"))
claim("3.43719 + t delta1 < 3.44 + t(c_v - delta1) since c_v >= 2 delta1", mpf("3.43719") < mpf("3.44"))
print("ALL OK" if bad == 0 else "%d FAIL" % bad)
