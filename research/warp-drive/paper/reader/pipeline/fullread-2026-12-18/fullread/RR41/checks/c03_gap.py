"""RR41 check c03: thm:is-gap (its table and the full-digit products), lem:is-gap-z (r_*, the products, mu_Z),
cor:is-lower, prop:is-count (a), (c), and cor:is-flat, in 71-explicit-constants.md.
Two independent routes: (1) exact Fractions on the enclosures printed in lem:is-offsets (b), as the text says it
multiplies them; (2) python-flint arb at 400 bits from the closed forms of lem:is-offsets (a).
Run: python3 c03_gap.py /path/to/71-explicit-constants.md /path/to/96-tables.md"""
import sys, re
from fractions import Fraction as F
from math import floor, ceil
import flint
flint.ctx.prec = 400
_A = flint.arb
from fractions import Fraction as _F
def A(v, *a):
    if isinstance(v, _F):
        return _A(v.numerator) / _A(v.denominator)
    return _A(v, *a)

CH = sys.argv[1] if len(sys.argv) > 1 else \
    "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/71-explicit-constants.md"
TB = sys.argv[2] if len(sys.argv) > 2 else \
    "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md"
ok = True
def chk(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

def Fd(s):  # decimal string, possibly with ·10^k superscript, to Fraction
    s = s.replace(",", "").strip()
    m = re.match(r"^([0-9.]+)(?:·10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?$", s)
    sup = str.maketrans("⁻⁰¹²³⁴⁵⁶⁷⁸⁹", "-0123456789")
    v = F(m.group(1))
    if m.group(2):
        v *= F(10) ** int(m.group(2).translate(sup))
    return v

# printed enclosures, lem:is-offsets (b)
d0L, d0U = Fd("1.333332740741267489126658250·10⁻⁶"), Fd("1.333332740741267489126658252·10⁻⁶")
d1L, d1U = Fd("3.333330462964850822194855·10⁻⁷"), Fd("3.333330462964850822194865·10⁻⁷")
p1L, p1U = Fd("6.000000779999062800306505·10⁻⁷"), Fd("6.000000779999062800306515·10⁻⁷")
q2L, q2U = Fd("2.666665339259664223848400·10⁻⁷"), Fd("2.666665339259664223848410·10⁻⁷")
e0L, e0U = Fd("5.55555327160248712250·10⁻¹³"), Fd("5.55555327160248716252·10⁻¹³")
# arb values from the closed forms
z = A(1) / 250000
def d2(l):
    D = 4 * (l + 1) ** 2 * 250000 ** 2 + 1000001
    return ((1 + 4 * (l + 1) ** 2 + 2 * z - A(D).sqrt() / 125000).sqrt() - (2 * l + 1)) / 2
def d1f(l):
    D = 4 * (l + 1) ** 2 * 250000 ** 2 + 1000001
    return ((1 + 4 * (l + 1) ** 2 + 2 * z + A(D).sqrt() / 125000).sqrt() - (2 * l + 3)) / 2
D0 = (A(562501).sqrt() - 750) / 500
D1, P1, Q2 = d2(1), d1f(1), d2(2)
E0 = D0 - 4 * D1
def inF(x, lo, hi):
    return x > A(lo) and x < A(hi)
chk("arb d0, d1, d1', d2, eps0 inside printed enclosures",
    inF(D0, d0L, d0U) and inF(D1, d1L, d1U) and inF(P1, p1L, p1U) and inF(Q2, q2L, q2U) and inF(E0, e0L, e0U))

lam = F(15099, 10000)
# ---------------- thm:is-gap table ----------------
lines = open(CH, encoding="utf-8").read().split("\n")
i0 = next(i for i, t in enumerate(lines) if t.startswith("| y | n⁺ | frac |"))
rows = []
for t in lines[i0 + 2:]:
    if not t.startswith("|"):
        break
    c = [x.strip() for x in t.strip("|").split("|")]
    rows.append(c)
chk("table has 29 lines (28 targets, 1.4901 with two n)", len(rows) == 29)
sig2 = [F(0), F(99, 10**4), F(1, 100), F(198, 10**4), F(199, 10**4), F(2, 100), F(299, 10**4), F(3, 100), F(4, 100)]
sig3 = [F(0), F(99, 10**4), F(1, 100), F(198, 10**4), F(199, 10**4), F(2, 100), F(297, 10**4), F(298, 10**4),
        F(299, 10**4), F(3, 100), F(398, 10**4), F(399, 10**4), F(4, 100), F(499, 10**4), F(5, 100), F(6, 100)]
targets = sorted([1 - c for c in sig2] + [F(1, 2) - c for c in sig3] + [F(14901, 10**4)])
ylab = [r[0] for r in rows if r[0] and "δ" not in r[0]]
chk("the 26 rational targets of the table are 1 - sigma2, 1/2 - sigma3, 1.4901", sorted(F(s) for s in ylab) == targets)

def yint(lab):
    if "δ′₁" in lab:
        return F(4901, 10**4) - p1U, F(4901, 10**4) - p1L, A(4901) / 10**4 - P1
    if "δ₂" in lab:
        return F(4901, 10**4) - q2U, F(4901, 10**4) - q2L, A(4901) / 10**4 - Q2
    v = F(lab); return v, v, A(v.numerator) / v.denominator

cur = None
fracmax_other = F(0)
excess_all = []
for r in rows:
    if r[0]:
        cur = r
        yL, yU, Y = yint(r[0])
        npl = {floor(yL / d1U), floor(yL / d1L), floor(yU / d1U), floor(yU / d1L)}
        nmi = {floor(4 * yL / d0U), floor(4 * yL / d0L), floor(4 * yU / d0U), floor(4 * yU / d0L)}
        good = len(npl) == 1 and len(nmi) == 1
        npl, nmi = npl.pop(), nmi.pop()
        fr_lo, fr_hi = yL / d1U - npl, yU / d1L - npl
        fr4 = round(float((fr_lo + fr_hi) / 2), 4)
        dist1 = min(fr_lo, 1 - fr_hi)
        q4L, q4U = 4 * yL / d0U - nmi, 4 * yU / d0L - nmi
        dist2 = min(q4L, 1 - q4U)
        chk(f"row y={r[0]}: n+={r[1]}, frac={r[2]}, n-={r[3]} determined; distances {float(dist1):.3f}, {float(dist2):.3f} > 0.01",
            good and npl == int(r[1]) and abs(fr4 - float("0" + r[2])) < 1e-9 and nmi == int(r[3])
            and dist1 > F(1, 100) and dist2 > F(1, 100))
        # arb cross-check
        chk(f"   arb: floor(y/d1), floor(4y/d0)", int((Y / D1).floor().unique_fmpz()) == npl
            and int((4 * Y / D0).floor().unique_fmpz()) == nmi)
        ns_expected = [n for n in range(nmi + 1, npl + 1)]
        ns_seen = []
        if r[0] != "1.4901":
            fracmax_other = max(fracmax_other, fr_hi)
    n, p, q = int(r[4]), int(r[5]), int(r[6])
    ns_seen.append(n)
    thL, thU = yL - n * d1U, yU - n * d1L
    tL, tU = thL / e0U, thU / e0L
    pn_ok = (p - 1 < tL) and (tU < p)
    exL = p * d0L + q * d1L - yU
    exU = p * d0U + q * d1U - yL
    lo, hi = [Fd(x) for x in r[7].strip("()").split(",")]
    Ex = p * D0 + q * D1 - Y
    chk(f"   n={n}: p_n={p} (theta/eps0 in ({float(tL):.6f},{float(tU):.6f})), q={q}=n-4p>=0, excess in printed ({r[7]})",
        q == n - 4 * p and q >= 0 and pn_ok and lo < exL and exU < hi and 0 < exL and exU < e0L and inF(Ex, lo, hi))
    excess_all.append((exL, r[0], n))
    if ns_seen == ns_expected or len(ns_seen) == len(ns_expected):
        chk(f"   all n in (n-, n+] listed", ns_seen == ns_expected)
excess_all.sort()
chk("three smallest excesses are the 1.4901, delta'_1, delta_2 rows; 4th > 4.2e-13",
    [e[1] for e in excess_all[:3]] == ["1.4901", "0.4901 − δ′₁", "0.4901 − δ₂"] and excess_all[3][0] > F(42, 10**14))
print("   4th smallest excess lower end:", float(excess_all[3][0]), excess_all[3][1:])
chk("p=0 candidate: (0.99995 - frac) d1 >= 0.1505 d1 > 5.01e-8 (largest frac .8494)",
    F(99995, 10**5) - F(8494, 10**4) >= F(1505, 10**4) and F(1505, 10**4) * d1L > F(501, 10**10))
# full digits for mu_G and the next two
def enc(k, L, U, lo, hi):
    return F(lo) <= k * L and k * U <= F(hi)
chk("1109655 d0 enclosure", enc(1109655, d0L, d0U, "1.47953934242725117564684196040", "1.47953934242725117564684196263"))
chk("31682 d1 enclosure", enc(31682, d1L, d1U, "0.01056065757276524037487773961", "0.01056065757276524037487777130"))
muGL = lam + F("1.47953934242725117564684196040") + F("0.01056065757276524037487773961") - 3
muGU = lam + F("1.47953934242725117564684196263") + F("0.01056065757276524037487777130") - 3
chk("1.6416021719700e-14 < mu_G < 1.6416021719734e-14 from the printed products",
    muGL > F("1.6416021719700e-14") and muGU < F("1.6416021719734e-14"))
MUG = A(15099) / 10000 + 1109655 * D0 + 31682 * D1 - 3
chk("arb mu_G inside eq:is-mu", inF(MUG, F("1.64160217197e-14"), F("1.64160217198e-14")))
print("   arb mu_G =", MUG.str(20, radius=False))
chk("279654 d0, 351683 d1 enclosures",
    enc(279654, d0L, d0U, "0.37287183427925841840422648624", "0.37287183427925841840422648681")
    and enc(351683, d1L, d1U, "0.11722756572068676317019531909", "0.11722756572068676317019567078"))
yl, yu = F(4901, 10**4) - p1U, F(4901, 10**4) - p1L
chk("y = 0.4901 - d1' in printed interval", F("0.49009939999992200009371996934") <= yl and yu <= F("0.49009939999992200009371996935"))
eL = F("0.37287183427925841840422648624") + F("0.11722756572068676317019531909") - F("0.49009939999992200009371996935")
eU = F("0.37287183427925841840422648681") + F("0.11722756572068676317019567078") - F("0.49009939999992200009371996934")
chk("excess in (2.3181480701e-14, 2.3181480703e-14)", eL > F("2.3181480701e-14") and eU < F("2.3181480703e-14"))
chk("279655 d0, 351680 d1 enclosures",
    enc(279655, d0L, d0U, "0.37287316761199915967171561290", "0.37287316761199915967171561347")
    and enc(351680, d1L, d1U, "0.11722656572154787371494866063", "0.11722656572154787371494901233"))
yl, yu = F(4901, 10**4) - q2U, F(4901, 10**4) - q2L
chk("y = 0.4901 - d2 in printed interval", F("0.49009973333346607403357761515") <= yl and yu <= F("0.49009973333346607403357761516"))
eL = F("0.37287316761199915967171561290") + F("0.11722656572154787371494866063") - F("0.49009973333346607403357761516")
eU = F("0.37287316761199915967171561347") + F("0.11722656572154787371494901233") - F("0.49009973333346607403357761515")
chk("excess in (8.0959353086e-14, 8.0959353088e-14)", eL > F("8.0959353086e-14") and eU < F("8.0959353088e-14"))

# ---------------- lem:is-gap-z ----------------
kap = 390 * 392
P390 = [2379096657426967221840, -2546096242636821502034, 944903378469873089619, -127994684740759511215,
        -319994620649555, -255998991, -64]  # ascending
def P(x):
    return sum(c * x ** k for k, c in enumerate(P390))
rs = F("2.152870531513212732616134")
v0, v1 = P(rs), P(rs + F(1, 10**24))
chk("10^144 P(r*), 10^144 P(r*+1e-24) integers", (v0 * 10**144).denominator == 1 and (v1 * 10**144).denominator == 1)
chk("P390(r*) > 2.155e-4 and P390(r*+1e-24) < -4.17e-5", v0 > F(2155, 10**7) and v1 < F(-417, 10**7))
print("   P390(r*) =", float(v0), " P390(r*+1e-24) =", float(v1))
yL, yU = 3 - rs - F(1, 10**24), 3 - rs
chk("y_(iota*) interval as printed", (yL, yU) == (F("0.847129468486787267383865"), F("0.847129468486787267383866")))
npl = {floor(yL / d1U), floor(yU / d1L)}; nmi = {floor(4 * yL / d0U), floor(4 * yU / d0L)}
chk("n+ = 2541390, n- = 2541389", npl == {2541390} and nmi == {2541389})
th = (yL - 2541390 * d1U) / e0U, (yU - 2541390 * d1L) / e0L
chk("theta/eps0 in (356326, 356327); q = 2541390 - 4*356327 = 1116082",
    356326 < th[0] and th[1] < 356327 and 2541390 - 4 * 356327 == 1116082)
chk("2541391 d1 - y > 1.35e-7", 2541391 * d1L - yU > F(135, 10**9))
chk("356327 d0 enclosure", enc(356327, d0L, d0U, "0.4751024555101136205980347542", "0.4751024555101136205980347550"))
chk("1116082 d1 enclosure", enc(1116082, d1L, d1U, "0.3720270129766736635336878158", "0.3720270129766736635336889319"))
sL = F("0.4751024555101136205980347542") + F("0.3720270129766736635336878158")
sU = F("0.4751024555101136205980347550") + F("0.3720270129766736635336889319")
chk("sum enclosure 0.84712946848678728413172257..369", F("0.84712946848678728413172257") <= sL and sU <= F("0.84712946848678728413172369"))
muL = F("0.84712946848678728413172257") - yU; muU = F("0.84712946848678728413172369") - yL
chk("mu_Z in (1.674785657e-17, 1.674785869e-17)", muL == F("1.674785657e-17") and muU == F("1.674785869e-17"))
chk("eq:is-mu-z: 1.6747856e-17 < mu_Z < 1.6747859e-17", muL > F("1.6747856e-17") and muU < F("1.6747859e-17"))
# arb: the root itself
x = A(rs)
for _ in range(8):
    p = sum(A(c) * x ** k for k, c in enumerate(P390)); dp = sum(A(k * c) * x ** (k - 1) for k, c in enumerate(P390) if k)
    x = A(x.mid()) - A((p / dp).mid())
chk("arb Newton root in (r*, r*+1e-24)", x > A(rs) and x < A(rs + F(1, 10**24)))
MUZ = x + 356327 * D0 + 1116082 * D1 - 3
chk("arb mu_Z inside printed bounds", inF(MUZ, F("1.674785657e-17"), F("1.674785869e-17")))
print("   arb mu_Z =", MUZ.str(15, radius=False), "  min excess 1.6747e-17 < mu_Z", MUZ > A(F("1.6747e-17")))
chk("mu_Z < 1.1076e-15 < mu_G", muU < F("1.1076e-15") < muGL)

# ---------------- cor:is-lower ----------------
eK, dh, db = F("1.6747859e-17"), F("1.46214e-10"), F("1.94137057e-8")
chk("3 eK + 2 dhat + dbar < 1e-16 + 2.93e-10 + 1.9414e-8 < 1.98e-8",
    3 * eK < F(1, 10**16) and 2 * dh < F("2.93e-10") and db < F("1.9414e-8") and F(1, 10**16) + F("2.93e-10") + F("1.9414e-8") < F("1.98e-8"))
pr = eK * dh
chk("eK*dhat = 2.448771...e-27 < 2.44878e-27", str(pr.numerator * 10**40 // pr.denominator).startswith("2448771") and pr < F("2.44878e-27"))
Rlb = (1 - F("1.98e-8")) / F("2.44878e-27")
chk("R > 4.0836e26; 3R > 1.2250e27; 21*1.2250e27 = 2.5725e28",
    Rlb > F("4.0836e26") and 3 * F("4.0836e26") > F("1.2250e27") and 21 * F("1.2250e27") == F("2.5725e28"))
# exact form at eps_K: R bound exceeds 4.0836e26 also without the rounding
chk("(1 - 3eK - 2dhat - dbar)/(eK dhat) > 4.0836e26", (1 - 3 * eK - 2 * dh - db) / pr > F("4.0836e26"))

# ---------------- prop:is-count ----------------
rat = [F(14901, 10**4)] + [1 - c for c in sig2] + [F(1, 2) - c for c in sig3]
chk("26 rational 3 - beta", len(rat) == 26)
S2r, S1r = sum(t * t for t in rat), sum(rat)
chk("sum (3-beta)^2 = 14.40589434 exactly, sum = 17.832", S2r == F("14.40589434") and S1r == F("17.832"))
inv = 1 / (2 * D0 * D1)
invL, invU = 1 / (2 * d0U * d1U), 1 / (2 * d0L * d1L)
chk("1/(2 d0 d1) in (1125001468750.4, 1125001468750.5)", invL > F("1125001468750.4") and invU < F("1125001468750.5"))
print("   1/(2 d0 d1) =", inv.str(20, radius=False))
chk("N_B lower: 14.40589434 * 1125001468750.4 > 1.62066e13", F("14.40589434") * F("1125001468750.4") > F("1.62066e13"))
nu0 = F("1.69e-6")
chk("nu0 > dbar + d0 + d1", nu0 > db + d0U + d1U)
ub = (F("14.40589434") + 2 * nu0 * F("17.832") + 26 * nu0 ** 2 + 2 * (F("0.4901") + nu0) ** 2) * F("1125001468750.5") + 1
chk("N_B upper < 1.67472e13", ub < F("1.67472e13"))
print("   N_B upper =", float(ub), " lower =", float(F("14.40589434") * F("1125001468750.4")))
S1, S2 = F("1207.93630800"), F("793.55925810")
oth = (S2 + 2 * nu0 * S1 + 2629 * nu0 ** 2) * F("1125001468750.5")
chk("other elements < 892,759,924,095,312.22", oth < F("892759924095312.22"))
print("   other-elements bound =", float(oth), " exact digits:", oth.numerator * 100 // oth.denominator)
chk("16,747,200,000,000 + 892,759,924,095,312.22 = 909,507,124,095,312.22",
    F("16747200000000") + F("892759924095312.22") == F("909507124095312.22"))
chk("N_Lambda lower: 1.62066e13 + 150.70791670 * 1125001468750.4 > 1.85753e14",
    F("1.62066e13") + F("150.70791670") * F("1125001468750.4") > F("1.85753e14"))
chk("(c) 1/d1 = 3000002.583..., ceil(5/d1) = 15000013", floor(1 / d1U) == 3000002 and int(((1 / D1) * 1000).floor().unique_fmpz()) == 3000002583
    and ceil(5 / d1L) == ceil(5 / d1U) == 15000013)

# ---------------- cor:is-flat ----------------
mbL, mbU = lam + 4470304 * d1L - 3, lam + 4470304 * d1U - 3
chk("mu_flat in (5.0190e-8, 5.0193e-8)", mbL > F("5.0190e-8") and mbU < F("5.0193e-8"))
for k, val in ((1, "1470297.2661"), (2, "1470293.2661")):
    Y = A(4901) / 10**4 - k * D0
    chk(f"y/d1 at 0.4901 - {k} d0 = {val}", abs((Y / D1) - A(F(val))) < A(F(1, 10**4)))
# smallest (1 - frac) d1 among the other targets, including the two new ones
others = []
for lab in ylab + ["0.4901 − δ′₁", "0.4901 − δ₂"]:
    if lab == "1.4901":
        continue
    _, _, Y = yint(lab)
    t = Y / D1
    others.append(((t.floor() + 1 - t) * D1, lab))
for k in (1, 2):
    Y = A(4901) / 10**4 - k * D0; t = Y / D1
    others.append(((t.floor() + 1 - t) * D1, f"0.4901-{k}d0"))
mn = min(others, key=lambda e: float(e[0].mid()))
chk("every other (1 - frac) d1 > 1.3888e-7", all(e[0] > A(F("1.3888e-7")) for e in others))
print("   least other:", mn[1], mn[0].str(10, radius=False))
# mu_flat_Z
yl, yu = F("0.1313982198300303806313"), F("0.1313982198300303806333")
chk("n = floor(y/d1) = 394194", floor(yl / d1U) == floor(yu / d1L) == 394194)
mzL, mzU = 394195 * d1L - yu, 394195 * d1U - yl
chk("3.548125563e-10 < mu_flat_Z < 3.548125564e-10", mzL > F("3.548125563e-10") and mzU < F("3.548125564e-10"))
chk("mu_flat_Z < mu_flat", mzU < mbL)
# the l = 700 complex row: y = 3 - a, a from the table
tb = open(TB, encoding="utf-8").read().split("\n")
row700 = [t for t in tb if re.match(r"^\|\s*700\s*\|", t)]
print("   table rows l=700:", row700)
# B-flat counts
def cnt(Y):
    return int((Y / D1).floor().unique_fmpz()) + 1
base = [A(t.numerator) / t.denominator for t in rat] + [A(4901) / 10**4 - D0, A(4901) / 10**4 - 2 * D0]
s_without = sum(cnt(Y) for Y in base) + 1
s_with = s_without + cnt(A(4901) / 10**4 - P1) + cnt(A(4901) / 10**4 - Q2)
print("   B-flat sums:", s_without, s_with)
chk("B-flat sums 56,436,656 and 59,377,257", (s_without, s_with) == (56_436_656, 59_377_257))
chk("1,283,560,912 and 3,683,190,611", 56_436_656 + 1_227_124_256 == 1_283_560_912 and 59_377_257 + 3_623_813_354 == 3_683_190_611)
print("ALL PASS" if ok else "SOME FAIL")
