"""Recompute the tables sec:tab-bg-nprime (S-hat ends), sec:tab-bg-nprime-chain and the
outer rows of sec:tab-bg-nprime-defects, and the R-hat'_max column of sec:tab-bg-ray-chain,
from the printed coefficients of R-hat. Exact rationals for polynomial data, mpmath (60 digits)
for exp/cosh/sinh."""
import sys, re
sys.path.insert(0, __import__("os").path.dirname(__file__))
from fractions import Fraction as Fr
import mpmath as mp
from bgcommon import *
mp.mp.dps = 60
probs = []
segs = rhat_segments()
assert len(segs) == 12

def val(q, x):
    return sum(qn * x ** n for n, qn in enumerate(q))
def dval(q, x, h):
    return sum(n * qn * x ** (n - 1) for n, qn in enumerate(q) if n) / h

# S-hat at the ends
S = Fr("2.067575")
Sends = [S]
for a, b, d, q in segs:
    h = (b - a) / 2
    S = S - (h / 2) * sum(2 * qn / (n + 1) for n, qn in enumerate(q) if n % 2 == 0)
    Sends.append(S)
i = section("sec:tab-bg-nprime")
txt = " ".join(LINES[i:i + 80])
printed = re.findall(r"Ŝ\(([0-9.]+)\) = ([0-9.]+)", txt)
ends = [segs[0][0]] + [s[1] for s in segs]
assert len(printed) == 13
for (u, v), U, Sx in zip(printed, ends, Sends):
    assert Fr(u) == U
    if abs(Fr(v) - Sx) > Fr(5, 10**11):
        probs.append(("Shat", u, v, float(Sx)))
print("S-hat(u2) =", mp.mpf(Sends[-1].numerator) / Sends[-1].denominator)

# chain table
rows, _ = table_rows(section("sec:tab-bg-nprime-chain"))
dr, _ = table_rows(section("sec:tab-bg-nprime-defects"))
delta = [num(r[5]) for r in dr]
prevq = None
E0p = E1p = Ip = Fr(0)
for (a, b, d, q), r, dl in zip(segs, rows, delta):
    h = (b - a) / 2
    lo = q[0] - sum(abs(x) for x in q[1:]); hi = q[0] + sum(abs(x) for x in q[1:])
    plo, phi = [Fr(t) for t in r[1].strip("[]").split(",")]
    if not (plo <= lo and lo - plo < Fr(1, 10**5)): probs.append(("Rmin", r[0], r[1], float(lo)))
    if not (phi >= hi and phi - hi < Fr(1, 10**5)): probs.append(("Rmax", r[0], r[1], float(hi)))
    # B_max: beta increasing on (-1,0], decreasing on [0,1); 6.45 is the centre
    if a <= Fr("6.45") <= b: Bm = mp.mpf("1.7")
    elif b < Fr("6.45"): Bm = Bfun(mp.mpf(b.numerator) / b.denominator)
    else: Bm = Bfun(mp.mpf(a.numerator) / a.denominator)
    pB = num(r[2])
    if not (mp.mpf(pB.numerator) / pB.denominator >= Bm and mp.mpf(pB.numerator) / pB.denominator <= Bm * mp.mpf("1.01")):
        probs.append(("Bmax", r[0], r[2], Bm))
    f = lambda x: mp.mpf(x.numerator) / x.denominator
    Lam_u = Bm * (2 * f(hi) + mp.mpf(10) ** -6) / (3 * (f(lo) - mp.mpf(10) ** -6) ** 2 * f(lo) ** 2)
    Lam_p = f(pB) * (2 * f(phi) + mp.mpf(10) ** -6) / (3 * (f(plo) - mp.mpf(10) ** -6) ** 2 * f(plo) ** 2)
    pL = f(num(r[3]))
    if not (pL >= Lam_u and pL <= Lam_u * mp.mpf("1.02")):
        probs.append(("Lambda", r[0], r[3], Lam_u, Lam_p))
    # jumps
    if prevq is None:
        j0 = j1 = Fr(0)
    else:
        (pa, pb, pd, pq) = prevq
        ph = (pb - pa) / 2
        j0 = abs(val(pq, Fr(1)) - val(q, Fr(-1)))
        j1 = abs(dval(pq, Fr(1), ph) - dval(q, Fr(-1), h))
    pj = [num(t) for t in r[4].split(",")]
    for jj, pp, nm in ((j0, pj[0], "j0"), (j1, pj[1], "j1")):
        if not (pp >= jj and (jj == 0 and pp == 0 or pp <= jj * Fr(11, 10) + Fr(1, 10**30))):
            probs.append((nm, r[0], str(pp), float(jj)))
    # comparison
    k = mp.sqrt(pL); t = f(b - a)
    E0a = f(E0p) + f(pj[0]); E1a = f(E1p) + f(pj[1])
    E0 = E0a * mp.cosh(k * t) + E1a * mp.sinh(k * t) / k + f(dl) * (mp.cosh(k * t) - 1) / pL
    E1 = E0a * k * mp.sinh(k * t) + E1a * mp.cosh(k * t) + f(dl) * mp.sinh(k * t) / k
    pE0, pE1, pI = num(r[5]), num(r[6]), num(r[7])
    I = f(Ip) + t * E0          # uses the unrounded E0 of the row
    I2 = f(Ip) + t * f(pE0)
    for v, pv, nm in ((E0, pE0, "E0"), (E1, pE1, "E1"), (I, pI, "I")):
        if not (f(pv) >= v and f(pv) <= v * mp.mpf("1.01")):
            probs.append((nm, r[0], str(float(pv)), v))
    print(r[0], "E0=%.4g E1=%.4g I=%.4g(%.4g) Lam=%.4g j=%.2g,%.2g lo=%.6f hi=%.6f Bm=%.4g" % (E0, E1, I, I2, Lam_u, float(j0), float(j1), float(lo), float(hi), Bm))
    E0p, E1p, Ip = pE0, pE1, pI
    prevq = (a, b, d, q)
# outer defects delta = B_max/(3 R_min^2): use printed B_max and R_min of the chain rows
for idx in (0, 11):
    r = rows[idx]
    plo = Fr(r[1].strip("[]").split(",")[0]); pB = num(r[2])
    v = pB / (3 * plo ** 2)
    if not (delta[idx] >= v and delta[idx] <= v * Fr(101, 100)):
        probs.append(("delta-outer", r[0], float(delta[idx]), float(v)))
    print("outer delta", r[0], float(v), float(delta[idx]))
# R-hat'_max column
rc, _ = table_rows(section("sec:tab-bg-ray-chain"))
for (a, b, d, q), r in zip(segs, rc):
    h = (b - a) / 2
    v = sum(n * abs(x) for n, x in enumerate(q)) / h
    pv = Fr(r[1])
    if not (pv >= v and pv - v < Fr(1, 10**4)):
        probs.append(("Rp_max", r[0], r[1], float(v)))
# prop:bg-nprime statements
a, b, d, q = segs[-1]; h = (b - a) / 2
Ru2 = val(q, Fr(1)); Rpu2 = dval(q, Fr(1), h); Su2 = Sends[-1]
mu3t = Ru2 ** 2 + 4 * Rpu2 * Su2
print("R(u2) =", float(Ru2), Ru2 == Fr("1.5193579823987569"))
print("R'(u2) = %.14f" % float(Rpu2), " mu3~ = %.14f" % float(mu3t))
E0, E1, I = [num(x) for x in rows[-1][5:8]]
f = lambda x: mp.mpf(x.numerator) / x.denominator
dmu = (2 * f(Ru2) + f(E0)) * f(E0) + 4 * (abs(f(Rpu2)) * f(I) / 2 + f(Su2) * f(E1) + f(E1) * f(I) / 2)
print("|mu3 - mu3~| <= %.6g" % dmu)
lv = 2 * (f(Su2) - f(I) / 2) / (f(Ru2) + f(E0)) ** 2
print("l_v(u2) >= %.8f" % lv)
print("mu3 range: [%.9f, %.9f]" % (f(mu3t) - dmu, f(mu3t) + dmu))
print("R(u2) range: [%.9f, %.9f]" % (f(Ru2) - f(E0), f(Ru2) + f(E0)))
# (iv) maxima per segment
mx1 = mx2 = 0
for (a, b, d, q), r, Sa in zip(segs, rows, Sends[:-1]):
    plo, phi = [f(Fr(t)) for t in r[1].strip("[]").split(",")]
    E0, E1, I = [f(num(x)) for x in r[5:8]]
    Rp = f(Fr(rc[segs.index((a, b, d, q)) if False else 0][1]))
for idx, ((a, b, d, q), r) in enumerate(zip(segs, rows)):
    plo, phi = [f(Fr(t)) for t in r[1].strip("[]").split(",")]
    E0, E1, I = [f(num(x)) for x in r[5:8]]
    Rp = f(Fr(rc[idx][1])); Sa = f(Sends[idx])
    m1 = (2 * phi + E0) * E0 + 4 * (Rp * I / 2 + Sa * E1 + E1 * I / 2)
    m2 = (I + 2 * Sa * (2 * phi + E0) * E0 / plo ** 2) / (plo - E0) ** 2
    print(r[0], "(iv) %.4g %.4g" % (m1, m2))
    mx1 = max(mx1, m1); mx2 = max(mx2, m2)
print("max (iv): %.5g %.5g" % (mx1, mx2))
print("PROBLEMS:", len(probs))
for p in probs: print(p)
