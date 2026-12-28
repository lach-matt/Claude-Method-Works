#!/usr/bin/env python3
"""check_gravity_853.py -- second reader of GRAVITY-853.md (item 853, brief A).  Page: CHECK-GRAVITY-853.md.

Own code from the laws; nothing imported, nothing written in the record.  Lengths um for the law, mm for the balances.
READ: the 95 runs of the 2020 Seattle balance, typed anew from the dissertation (Univ. of Washington 2020, app. A), with
its tables 4.1 to 4.5, 11.3, 11.4; Wuhan's four means (2212.06032, app. C, table III) and its four printed power laws
(PRL 124, 051301, as reprinted in 2312.01422, table 13.1); 2406.13020's design; the timing of 2025 (ApJ, add925).
h1 the 285 torques against Newton | h2 table 11.4 | h3 what a moved gap does | h4 the law by two roads | h5 c, and the
twin at t 0 | h6 a small far pull without leaning | h7 a summit of our own that passes for a leaning plane | h8 Wuhan's
four power laws and its balancing plates | h9 the rooms | h10 the rooms by hand from the printed limits | h11 two
distances | h12 a perfectly known gap | h13 the short cut and the micro-resonator | h14 holes that shrink | h15 the longest way up
Run: python3 check_gravity_853.py [--selftest | --mutants]
"""
import math
import sys
import warnings

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, least_squares
from scipy.special import gamma, ive, jv, kve
from scipy.stats import norm

sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
PI, G, MUT, MEMO, X = math.pi, 6.6743e-11, set(), {}, math.sqrt(2) - 1
RUNS = """164.7 0.7 0.808 0.0107 0.9441 0.0079 0.1072 0.0055|75.2 0.7 1.4199 0.0188 1.0772 0.0109 0.1171 0.0085
60.2 0.7 1.5532 0.0642 1.0429 0.0199 0.1265 0.0175|60.4 0.7 1.5560 0.0472 1.0441 0.0366 0.1173 0.0253
49.6 0.7 1.7514 0.3756 1.0262 0.0744 0.1230 0.0484|58.8 0.7 1.5411 0.0403 1.0625 0.0328 0.1158 0.0202
52.1 0.7 1.7113 0.0395 1.1013 0.0722 0.1376 0.0380|366.4 0.8 0.2317 0.0099 0.7785 0.0098 0.0503 0.0076
366.5 0.8 0.2162 0.0129 0.7672 0.0092 0.0679 0.0074|983.7 1.2 0.0068 0.0211 0.4335 0.0119 0.0093 0.0075
60.5 0.7 1.5182 0.0571 1.0577 0.0257 0.1031 0.0213|54.4 0.8 1.6398 0.0263 1.1285 0.0184 0.1324 0.0124
215.7 0.7 0.5787 0.0149 0.9234 0.0085 0.0799 0.0103|417.1 0.9 0.1606 0.0167 0.7546 0.0102 0.0504 0.0080
571.5 1.0 0.0722 0.0179 0.6563 0.0087 0.0495 0.0053|55.6 0.7 1.6482 0.0318 1.0497 0.0197 0.1448 0.0146
68.3 0.7 1.4937 0.0234 1.0770 0.0244 0.1103 0.0175|64.8 0.7 1.5267 0.0193 1.0726 0.0239 0.1267 0.0163
131.7 0.7 1.0081 0.0238 0.9799 0.0148 0.1127 0.0118|1231.8 1.2 0.0222 0.0146 0.3701 0.0113 0.0072 0.0078
55.1 0.7 1.6572 0.0507 1.0712 0.0423 0.1317 0.0227|50.7 0.7 1.6995 0.1410 1.0855 0.1313 0.1510 0.0453
54.2 0.7 1.8585 0.3398 0.9612 0.1386 0.0658 0.1765|68.0 0.7 1.4493 0.0676 1.1072 0.0520 0.0781 0.0262
65.9 0.7 1.4680 0.0644 1.1073 0.0488 0.1111 0.0212|81.4 0.7 1.3822 0.0160 1.0422 0.0129 0.1195 0.0068
63.4 0.7 1.5076 0.1289 0.6521 0.3337 0.1899 0.1476|63.4 0.7 1.6170 0.0839 0.9817 0.0810 0.2021 0.0318
80.3 0.7 1.3517 0.0249 1.0372 0.0282 0.1314 0.0084|58.0 0.7 1.0456 0.7213 1.1348 0.2625 0.8082 1.4227
2109.1 1.2 -0.0011 0.0179 0.1571 0.0145 -0.0054 0.0134|57.4 0.7 1.6987 0.3914 1.1043 0.1183 -0.0457 0.7364
2548.0 1.2 -0.0347 0.0228 0.1128 0.0064 0.0143 0.0291|118.7 0.7 1.0796 0.0112 0.9864 0.0071 0.1017 0.0046
318.5 0.8 0.2978 0.0162 0.8081 0.0088 0.0732 0.0066|483.7 0.9 0.1194 0.0097 0.7098 0.0082 0.0568 0.0055
57.0 0.7 1.7391 0.1253 1.0487 0.0428 -0.1969 0.2556|56.9 0.7 1.5757 0.1361 1.0888 0.0441 -0.0176 0.2660
56.8 0.7 1.4780 0.1174 1.0726 0.0423 0.2556 0.2336|1521.5 1.2 -0.0031 0.0249 0.2710 0.0066 0.0295 0.0260
122.0 0.7 1.0502 0.0147 0.9995 0.0080 0.1020 0.0077|104.0 0.7 1.1883 0.0182 1.0228 0.0084 0.1276 0.0050
66.0 0.7 1.5099 0.0715 1.0480 0.0295 0.0841 0.1436|65.9 0.7 1.4597 0.0690 1.0946 0.0285 0.1834 0.1385
95.0 0.7 1.2486 0.0116 0.9949 0.0092 0.1107 0.0068|87.8 0.7 1.3341 0.0229 1.0057 0.0171 0.1175 0.0079
777.2 1.1 0.0252 0.0136 0.5366 0.0051 0.0194 0.0050|57.2 0.7 1.5581 0.5668 1.3034 0.2158 0.2110 1.1629
56.8 0.7 1.6372 0.4425 1.0123 0.1539 0.2065 0.8819|56.9 0.7 0.4630 0.7242 0.9849 0.3068 2.5640 1.4624
56.9 0.7 1.9210 0.8081 1.2076 0.3710 -0.4850 1.6146|688.3 1.0 0.0320 0.0112 0.5840 0.0063 0.0249 0.0053
257.1 0.8 0.4515 0.0094 0.8738 0.0065 0.0764 0.0049|295.4 0.8 0.3592 0.0235 0.8362 0.0084 0.0744 0.0068
102.4 0.7 1.2008 0.0140 1.0008 0.0077 0.1050 0.0051|3036.3 1.2 0.0287 0.0359 0.0785 0.0090 0.0299 0.0434
87.4 0.7 1.3307 0.0204 1.0471 0.0082 0.1194 0.0055|75.2 0.9 1.4302 0.0174 1.0507 0.0099 0.1280 0.0064
67.6 0.7 1.5115 0.0344 1.0304 0.0388 0.1303 0.0151|57.6 0.7 2.2715 0.3312 0.8031 0.1156 -1.2174 0.6814
57.1 0.7 1.2657 0.2310 1.0658 0.0991 0.7375 0.4840|51.0 0.7 1.5668 0.4052 1.0119 0.1263 0.2242 0.8101
875.4 1.1 0.0372 0.0248 0.4852 0.0064 0.0290 0.0314|69.3 0.7 1.4645 0.1421 0.9998 0.0529 -0.1326 0.2846
69.1 0.7 1.4253 0.0734 1.0064 0.0257 0.0585 0.1519|69.1 0.7 1.4639 0.0827 0.9903 0.0296 0.0303 0.1676
68.4 0.7 1.4318 0.0454 1.0169 0.0158 0.0521 0.0901|68.4 0.8 1.4596 0.0487 1.0322 0.0160 0.0341 0.0975
68.2 0.7 1.4004 0.0299 1.0441 0.0113 0.1136 0.0543|68.4 0.7 1.4514 0.0324 1.0554 0.0106 0.0417 0.0615
55.6 0.7 1.6077 0.0494 1.0526 0.0161 0.0600 0.0969|127.7 0.7 0.9978 0.0079 0.9854 0.0091 0.1064 0.0033
57.6 0.7 1.6681 0.0542 1.0453 0.0188 -0.0371 0.1051|57.3 0.7 1.5854 0.0233 1.0554 0.0082 0.1568 0.0422
52.3 0.7 1.6953 0.2311 0.9938 0.0789 0.0204 0.4701|160.6 0.7 0.8113 0.0097 0.9498 0.0105 0.0943 0.0063
47.4 0.7 1.5608 0.1670 0.8399 0.1862 0.2146 0.0740|60.3 0.7 1.5722 0.0148 1.0643 0.0136 0.1248 0.0062
56.0 0.7 1.6227 0.0224 1.0693 0.0138 0.1288 0.0098|55.1 0.7 1.6080 0.0220 1.0881 0.0200 0.1270 0.0147
51.7 0.7 1.5424 0.2430 1.0287 0.2856 0.1677 0.1207|46.2 0.7 0.3094 1.9489 -0.5496 1.4108 0.1669 0.6626
46.2 0.7 0.6858 1.5099 2.5817 1.1516 -0.4934 0.5075|51.3 0.7 1.6392 0.1455 1.0644 0.1905 0.1543 0.0793
51.1 0.7 1.7563 0.1510 1.1928 0.1017 0.1670 0.0339|55.4 0.7 1.6325 0.0581 1.1230 0.0320 0.1233 0.0157
55.0 0.7 1.5736 0.0578 0.9570 0.0499 0.1264 0.0147|53.9 0.7 1.6328 0.0264 1.0555 0.0259 0.1531 0.0125
194.4 0.7 0.6406 0.0154 0.9224 0.0079 0.0815 0.0070|69.0 0.7 1.4837 0.0278 1.0610 0.0146 0.1123 0.0063
68.9 0.7 1.4697 0.0322 1.0857 0.0250 0.1412 0.0118|70.2 0.7 1.4605 0.0250 1.0661 0.0246 0.1230 0.0090
69.9 0.7 1.4850 0.0418 1.0849 0.0218 0.1331 0.0111|196.1 0.7 0.6572 0.0118 0.9328 0.0058 0.0857 0.0041
69.8 0.7 1.4653 0.0168 1.0453 0.0156 0.1428 0.0112"""


# --------------------------------------------------------------------- the law: a side is [(bend, thickness), ..., (bend, None)]
def fall(p, side):
    """-h'/h on our plane for a wave of size p that dies away down one side; its scale is 1 on our plane"""
    a, seg = 1.0, []
    for k, d in side[:-1]:
        seg.append((k, a, a * math.exp(-k * d)))
        a *= math.exp(-k * d)
    k = side[-1][0]
    y = p / a * kve(1, p / k / a) / kve(2, p / k / a)
    for k, a0, a1 in reversed(seg):
        q, sg = abs(k), 1 if k > 0 else -1
        w1, w0 = p / (q * a1), p / (q * a0)
        g = -y / (sg * q * w1)
        A, B = g * ive(2, w1) - ive(1, w1), -(kve(1, w1) + g * kve(2, w1))
        d = w0 - w1
        big = np.abs(np.real(d))
        fk, fi = np.exp(-d - big), np.exp(np.real(d) - big)
        y = -sg * q * w0 * (B * ive(1, w0) * fi - A * kve(1, w0) * fk) / (A * kve(2, w0) * fk + B * ive(2, w0) * fi)
    return y


def room(sides):
    v = 0.0
    for side in sides:
        a2 = 1.0
        for k, d in side[:-1]:
            e = math.exp(-2 * k * d)
            v, a2 = v + a2 * (1 - e) / 2 / k, a2 * e
        v += a2 / 2 / side[-1][0]
    return v


def full(p, sides, own=0.0):
    return (room(sides) + own) * p * p / (fall(p, sides[0]) + fall(p, sides[1]) + own * p * p)


def weight(mu, sides, own=0.0):
    """extra pull over Newton's = int weight exp(-mu r) dmu; 4/3 for a heavy wave of gravity"""
    return 4 / 3 * 2 / PI * np.imag(full(1j * mu + 1e-9 * mu, sides, own)) / mu


def extra(r, sides, own=0.0, n=4000):
    m = np.geomspace(1e-6 / room(sides), 80 / r, n)
    return float(np.trapezoid(weight(m, sides, own) * np.exp(-m * r) * m, np.log(m)))


def other_road(r, sides):
    """the same by a sine sum along ordinary waves, without heavy ones"""
    v, c = room(sides), 3 * room(sides) * sum(s[0][0] for s in sides) / 8
    b = 1 / v
    f = lambda p: (full(p, sides).real - v * p / 2 - (c * p * p + b * b) / (p * p + b * b)) / p
    s, _ = quad(f, 1e-9, np.inf, weight="sin", wvar=r, limlst=300, limit=400)
    e = math.exp(-b * r)
    return (4 / 3 if "h4" not in MUT else 1.0) * (v / PI / r + c * e - e + 2 / PI * s)


def far(sides, own=0.0):
    """far off the extra pull is this times 2 v^2 / 3 r^2: only the last bend of each side counts"""
    return sum(1 / s[-1][0] ** 3 for s in sides) / 2 / (room(sides) + own) ** 3


def fit_to(sides, v):
    s = room(sides) / v
    return [[(k * s, d / s if d else None) for k, d in side] for side in sides]


def lone(t, v):
    return fit_to([[(1.0, None)], [(t, None)]], v)


def lean(k0, k1, k2, R, v):
    return fit_to([[(k2, None)], [(-k1, math.log(R) / 2 / k1), (k0, None)]], v)


def below(t, r, k3, v):
    """a summit of our own, sides 1 and t; on the t side a weaker plane of r times our gravity, and bend k3 beyond it"""
    return fit_to([[(1.0, None)], [(t, -math.log(r) / 2 / t), (k3, None)]], v)


SHAPE = {"1": lambda v: lone(1, v), "1/2": lambda v: lone(.5, v), "1/3": lambda v: lone(1 / 3, v),
         "0.1": lambda v: lone(.1, v), "0": lambda v: lone(1e-4, v), "example": lambda v: lean(1, X, 1, 2, v),
         "reader's": lambda v: lean(.5, .5, 1, 2, v)}

# ----------------------------------------------------------------------------------- the Seattle balance (tables 4.1 to 4.5)
FOIL = {"P": {120: (13.0032, 22.9971, 1.4915, .65749, .05434), 18: (23.5052, 25.9983, 9.9809, .22402, .05413)},
        "A": {120: (13.0046, 22.9980, 1.4895, 1.19856, .09860), 18: (23.5062, 25.9997, 9.9837, .40955, .09863)}}
TURN, SG = ((120, 120), (18, 18), (54, 18)), np.geomspace(.04, 3.2, 120)
_x, _w = np.polynomial.legendre.leggauss(24)
_e = np.concatenate([np.linspace(.05, 30, 26), np.linspace(30, 260, 33)[1:]])
K = np.concatenate([(b + a) / 2 + (b - a) / 2 * _x for a, b in zip(_e, _e[1:])])
WK = np.concatenate([(b - a) / 2 * _w for a, b in zip(_e, _e[1:])])
_r, _q = np.polynomial.legendre.leggauss(150)


def ring(who, m, b, cut):
    r0, r1, w, M, T = FOIL[who][b]
    rho = M / (math.radians(w) / 2 * (r1 ** 2 - r0 ** 2) * b) / T - 1.162e-3                 # platinum out, glue in, g/mm^3
    r0, r1, w = r0 - cut, r1 + cut, math.radians(w) + 4 * cut / (r0 + r1)
    r = (r1 + r0) / 2 + (r1 - r0) / 2 * _r
    return rho * 2 * b / PI / m * math.sin(m * w / 2) * ((jv(m, K[:, None] * r) * r) @ _q) * (r1 - r0) / 2


def torque(m, b, z, mu, A):
    k = np.sqrt(K * K + mu * mu)
    f = A[m] * K / k ** 3 * (1 - np.exp(-k * FOIL["P"][b][4])) * (1 - np.exp(-k * FOIL["A"][b][4])) * WK
    return 2 * PI ** 2 * m * G * 1e12 * (np.exp(-np.outer(z, k)) @ f)


def sea():
    if "sea" in MEMO:
        return MEMO["sea"]
    d = np.array([[float(q) for q in c.split()] for ln in RUNS.splitlines() for c in ln.split("|")])
    s, ds, y, e = d[:, 0] / 1e3, d[:, 1] / 1e3, d[:, 2::2].T, d[:, 3::2].T
    A = [{m: ring("P", m, b, c) * ring("A", m, b, c) for m, b in TURN} for c in (0.0, 1e-3)]
    N = [{m: CubicSpline(SG, torque(m, b, SG, 0.0, q)) for m, b in TURN} for q in A]

    def model(p):
        x = s + p[0] / 1e3
        return np.concatenate([p[2] * (N[0][m](x) + (N[1][m](x) - N[0][m](x)) * p[1]) for m, _ in TURN])

    def err(p):
        x = s + p[0] / 1e3
        return np.concatenate([np.hypot(e[i], N[0][m](x, 1) * ds) for i, (m, _) in enumerate(TURN)])
    Y = np.concatenate(y)
    f = least_squares(lambda p: np.append((Y - model(p)) / err(p), (p[1] - .2) / .4), [5, .2, 1.0], x_scale=[1, .4, .002])
    w, base = err(f.x), model(f.x)
    J = np.stack([(model(f.x + np.eye(3)[i] * h) - base) / h / w for i, h in enumerate((1e-2, 1e-2, 1e-4))], 1)
    mu = np.geomspace(2e-3, 900, 170)

    def seen(mu, gap):
        x = s + gap / 1e3
        return np.array([np.concatenate([np.exp(np.interp(np.log(x), np.log(SG), np.log(torque(m, b, SG, q, A[0]) + 1e-300)))
                                         for m, b in TURN]) for q in mu]) / w
    MEMO["sea"] = dict(p=f.x, sd=np.sqrt(np.diag(np.linalg.inv(f.jac.T @ f.jac))), chi=2 * f.cost, n=len(s), J=J, r=(Y - base) / w,
                       seen=seen, mu=mu, M=seen(mu, f.x[0]))
    return MEMO["sea"]


def clean(M, gap, width=1.4, scale=.005):
    """signals M (rows) and residuals after gap, cut and scale are fitted; the gap was measured as gap +- width"""
    o = sea()
    J = np.vstack([o["J"], np.diag([1 / width, 1 / .4, 1 / scale])])
    r = np.concatenate([o["r"], [(gap - o["p"][0]) / width, (.2 - o["p"][1]) / .4, (.002 if scale > 1e-4 else 0) / scale]])
    Q, _ = np.linalg.qr(J)
    M = np.hstack([M, np.zeros((len(M), 3))])
    return M - (M @ Q) @ Q.T, r - Q @ (Q.T @ r)


def one(S, r):
    return float(S @ r / (S @ S)), float((S @ S) ** -.5)


def cube(M, mu):
    """a pull (1 mm / r)^2 as a sum of waves"""
    return np.trapezoid(mu[:, None] ** 2 * M, np.log(mu), axis=0)


def upto(b, e, p=.95):
    return b + e * norm.ppf(norm.cdf(-b / e) + p * norm.cdf(b / e))


def h1():
    o = sea()
    p, sd = o["p"], o["sd"]
    foil = 9.2 if "h1" not in MUT else 5.0
    return o["n"] == 95 and o["chi"] < 290 and abs(p[2] - 1) < .005 and abs(p[0] - foil) < 1.0, \
        "285 torques, chi^2 %.0f; scale %.4f +- %.4f; my gaps %.1f +- %.1f um wider than printed; the shield's foil is " \
        "9.2 +- 0.5 um thick" % (o["chi"], p[2], sd[2], p[0], sd[0])


T114 = {.02: (10.1, 6.47), .04: (.394, .286), .05: (.179, .142), .1: (.021, .0326), .2: (-.00235, .0157), 1.0: (-.00569, .00796)}


def h2():
    o, ok, out = sea(), True, []
    for lam, (a, s) in T114.items():
        S, r = clean(o["seen"]([1 / lam], o["p"][0]), o["p"][0] - 1, 1.4 if "h2" not in MUT else .01)
        b, e = one(S[0], r)
        ok &= abs(e / s - 1) < .15 and abs(b - a) < .5 * s
        out.append("%g um %.3g +- %.3g (%.3g +- %.3g)" % (lam * 1e3, b, e, a, s))
    return ok, "strength by range, mine (theirs): " + "; ".join(out)


def h3():
    o, out = sea(), []
    for gap in (o["p"][0] - 1, 5.8 if "h3" not in MUT else o["p"][0]):
        S, r = clean(cube(o["M"], o["mu"])[None, :], gap)
        b, e = one(S[0], r)
        out.append((gap, b / e, 1e3 * math.sqrt(1.5 * upto(b, e))))
    return out[0][1] > .3 and out[1][1] < -.3, "Seattle's best r^-3 pull, in its own errors, and its room at 95: " + "; ".join(
        "gap measured at +%.1f um: %+.1f, %.0f um" % q for q in out)


def h4():
    ok, out = True, []
    for n, q in (("1", 1), ("0.1", 1), ("example", 1), ("reader's", 1)):
        a = [extra(r, SHAPE[n](1.0)) / other_road(r, SHAPE[n](1.0)) - 1 for r in (.01, .3, 1, 3, 30)]
        near = extra(.003, SHAPE[n](1.0)) * 3 * PI * .003 / 4
        ok &= max(map(abs, a)) < 2e-3 and abs(near - 1) < .02
        out.append("%s %.0e, near law %.3f" % (n, max(map(abs, a)), near))
    return ok, "heavy waves against ordinary ones, five distances: " + "; ".join(out)


def h5():
    ok, c = True, []
    for t in (1, .5, 1 / 3, .1):
        c.append(far(lone(t, 1.0)))
        ok &= abs(c[-1] - 4 * (1 - t + t * t) / (1 + t) ** 2) < 1e-12 and abs(extra(300, lone(t, 1.0)) * 1.5 * 9e4 / c[-1] - 1) < .01
    twin = max(abs(extra(r, lone(1e-6, 1.0)) / extra(r, lone(1, 2.0 if "h5" not in MUT else 1.9)) - 1) for r in (.01, 1, 100))
    return ok and twin < 1e-4, "c %s; t 0 over like sides of twice the room: 1 to %.0e" % (", ".join("%.2f" % q for q in c), twin)


def steep(a, b, long, n=60):
    side = [(a + (b - a) * (i + .5) / n, long / n) for i in range(n)] + [(b, None)]
    return fit_to([side, side], 1.0)


def h6():
    """far pulls under like sides' without any stronger universe"""
    out = []
    for name, s, own in (("our summit t 0.3, a plane of 0.5 below", below(.3, .5, 2 if "h6" not in MUT else .3, 1.0), 0),
                         ("our summit t 1, a plane of 0.2 below", below(1, .2, 5 if "h6" not in MUT else 1, 1.0), 0),
                         ("by itself, alike, bend growing 0.5 to 2", steep(.5, 2 if "h6" not in MUT else .5, 1), 0),
                         ("by itself, alike, bend growing 0.3 to 3", steep(.3, 3 if "h6" not in MUT else .3, 1.5), 0),
                         ("by itself, half its gravity its own", lone(1, 1.0), 1 if "h6" not in MUT else 0)):
        v = 1 + own
        c = far(s, own)
        out.append((name, c, extra(200 * v, s, own) * 1.5 * 4e4 / c))
    return all(q[1] < .9 and abs(q[2] - 1) < .02 for q in out), "c: " + "; ".join("%s %.3f" % q[:2] for q in out)


def h7():
    """at one and the same pull at 7 and at 50 um: a leaning plane (room as like sides' 10.6 at 7 um) and a summit of our own"""
    out, ok = [], True
    for name, v, t, r in (("example", 20.8, .2, .6), ("reader's", 21.1, .3, .6)):
        L = SHAPE[name](v)
        goal = [extra(q, L) for q in (7, 50)]
        mk = lambda q: below(t, r, t + math.exp(q[1]), math.exp(q[0]))
        f = least_squares(lambda q: [math.log(extra(d, mk(q), n=1500) / g) for d, g in zip((7, 50), goal)], [math.log(12), .3])
        S = mk(f.x)
        b = [extra(d, S) / extra(d, L) for d in (7, 25, 50, 100, 210)]
        chk = b if "h7" in MUT else [b[0]] + b[2:]                                             # broken: alike at 25 um too
        ok &= max(abs(q - 1) for q in chk) < .05 and S[1][0][0] > 0
        out.append("%s: room %.0f against %.0f um, c %.2f against %.2f, pulls %s" % (
            name, room(S), v, far(S), far(L), ", ".join("%.2f" % q for q in b)))
    return ok, "a summit of our own (t 0.2; 0.3) with a weaker plane below, over the leaning shape at 7, 25, 50, 100, 210 um: " + \
        "; ".join(out)


# ------------------------------------------------------------------------------------------------------- the Wuhan balance
GAP, SEEN = np.array([.21, .23, .295, 1.095]), np.array([.5, -.6, -.5, -.8])
PUB = {2: 3.7e-4, 3: 7.5e-5, 4: 2.2e-5, 5: 6.7e-6}                                              # 68 in 100, r^-k, mm


def plates(m, back=0.0):
    """pull of 0.2 mm plates by waves m; back: both balancing plates (0.2 and 0.3 mm) set that much deeper, pulling against"""
    m = np.asarray(m, float)[:, None]
    t = lambda d: 1 - np.exp(-m * d)
    s = np.exp(-m * GAP) * t(.2) ** 2 / m ** 2
    return s if not back else s * t(back) - np.exp(-m * (GAP + back)) * t(.2) * t(.3) / m ** 2 * t(back)


def within(b, e, p=.683):
    return brentq(lambda x: norm.cdf((x - b) / e) - norm.cdf((-x - b) / e) - p, 0, abs(b) + 9 * e)


def power(k, back=0.0):
    m = np.geomspace(1e-3, 900, 1200)
    return np.trapezoid((m ** (k - 1) / gamma(k - 1))[:, None] * plates(m, back), np.log(m), axis=0)


def unit(back=0.0):
    T = plates([10.0], back)[0]                                                               # -0.027 to 0.019 at 100 um, 95
    return .01173 * math.sqrt(T @ T)


def h8():
    out = []
    for back in (0.0, .4 if "h8" not in MUT else 0.0, .6 if "h8" not in MUT else 0.0):
        c = unit(back)
        out.append([v / within(*one(power(k, back) / c, SEEN)) for k, v in PUB.items()])
    a = [max(q) / min(q) for q in out]
    MEMO["h8"] = out
    return a[0] > 2.5 and max(a[1:]) < 1.25, "printed over rebuilt, r^-2, -3, -4, -5: plates left out %s; plates 0.4; 0.6 mm " \
        "deeper %s; %s" % tuple(", ".join("%.2f" % x for x in q) for q in out)


def lots(shape):
    """the waves of a shape shared out on the balances' grid; every shape scales with its room"""
    lm, x = np.log(sea()["mu"]), np.geomspace(3e-7, 3e3, 40000)
    w = weight(x, SHAPE[shape](1.0)) * x * np.gradient(np.log(x))

    def at(v):
        q = np.log(x / (v * 1e-3))
        ok = (q > lm[0]) & (q < lm[-1])
        i = np.searchsorted(lm, q[ok]) - 1
        u = (q[ok] - lm[i]) / (lm[1] - lm[0])
        return np.bincount(i, w[ok] * (1 - u), len(lm)) + np.bincount(i + 1, w[ok] * u, len(lm))
    return at


def top(shape, use="sw", back=None, known=False, p=.95):
    """room under which 95 in 100 lies, v^2 from nought up counted alike.  back: Wuhan rebuilt from its limit at 100 um"""
    o = sea()
    if ("c", known) not in MEMO:
        MEMO["c", known] = clean(o["M"], o["p"][0] - (not known), *((1e-6, 1e-9) if known else ()))
    if "t" + shape not in MEMO:
        MEMO["t" + shape] = lots(shape)
    S, r = MEMO["c", known]
    c = 7.5e-5 / within(*one(power(3), SEEN)) if back is None else unit(back)
    W, at = plates(o["mu"], back or 0.0) / c, MEMO["t" + shape]
    v2 = np.linspace(1e-6, (30 * (1.7 if use == "s" else 1)) ** 2 / far(SHAPE[shape](1.0)), 200)
    x = []
    for v in np.sqrt(v2):
        a = at(v)
        x.append((((r - a @ S) ** 2).sum() if "s" in use else 0) + (((SEEN - a @ W) ** 2).sum() if "w" in use else 0))
    L = np.exp(-(np.array(x) - min(x)) / 2)
    q = np.concatenate([[0], np.cumsum((L[1:] + L[:-1]) / 2)])
    return math.sqrt(np.interp(p, q / q[-1], v2)), np.interp(10.607 ** 2, v2, x)


PAGE = {"1": 14.6, "1/2": 12.6, "1/3": 11.0, "0.1": 8.4, "0": 7.3, "example": 65, "reader's": 45}


def h9():
    a = {n: top(n, p=.95 if "h9" not in MUT else .68) for n in PAGE}
    lone_s, best = top("1", "s")[0], [top("1", "w", back=b)[0] for b in (0.0, .4, .6)]
    ok = all(abs(a[n][0] / v - 1) < .06 for n, v in PAGE.items()) and best[0] < 10.5 and min(best[1:]) > 11
    return ok, "rooms at 95, mine (page): " + "; ".join("%s %.1f (%g)" % (n, a[n][0], v) for n, v in PAGE.items()) + \
        "; Seattle alone %.0f; Wuhan rebuilt from its limit at 100 um, plates out %.1f, in %.1f, %.1f; at 10.6 um leaning " \
        "beats like sides by %.1f in chi^2" % (lone_s, *best, a["1"][1] - a["example"][1])


def h10():
    out = []
    for use in ((7.5e-5,), (7.5e-5, 2.5e-4), (7.5e-5, 2.5e-4, 1.3e-4)):
        s = sum(b ** -2 for b in use) ** -.5 * (1.96 if "h10" not in MUT else 1)
        out.append([1e3 * math.sqrt(1.5 * s / far(SHAPE[n](1.0))) for n in PAGE])
    ok = all(abs(a / b - 1) < .02 for a, b in zip(out[1], PAGE.values()))
    return ok, "by hand, each printed 68 taken as one error about nought, both balances: %s; Wuhan alone t 1 %.1f; with 2007 " \
        "%.1f" % (", ".join("%.1f" % q for q in out[1]), out[0][0], out[2][0])


def h11():
    out, ok = [], True
    for v, page in ((14.5, (.67, .040, .012, .005, .47)), (10.607, (.45, .024, .0065, .0025, .27)), (7.43, (.28, .013, .0028, .0011, .12))):
        n, f = extra(7, lone(1, v)), extra(50, lone(1, v))
        L = SHAPE["reader's"]
        u = brentq(lambda q: extra(7, L(q), n=1500) - n, v, 9 * v)
        u2 = brentq(lambda q: extra(50, L(q), n=1500) - f, v, 9 * v)
        d = f - extra(50, L(u))
        row = (n, f, d / 1.96, d / 5, (extra(7, L(u2)) - n) / (1.96 if "h11" not in MUT else 1))
        ok &= all(abs(a / b - 1) < .06 for a, b in zip(row, page))
        out.append("%g um: %.2f, %.3f, %.4f, %.4f, %.2f" % (v, *row))
    return ok, "room: pull at 7 and 50 um, error needed at 50 for 95 and 5 sigma, at 7 for 95: " + "; ".join(out)


def h12():
    o = sea()
    a = one(*[q[0] if q.ndim > 1 else q for q in clean(cube(o["M"], o["mu"])[None, :], o["p"][0] - 1)])[1]
    b = one(*[q[0] if q.ndim > 1 else q for q in clean(cube(o["M"], o["mu"])[None, :], o["p"][0], 1e-6, 1e-9)])[1]
    alone, both = top("1", "s", known="h12" not in MUT)[0], top("1", known="h12" not in MUT)[0]
    return 2.5 < a / b < 4 and alone < 16 and 10.607 < both < 13, "gap and scale known without error: Seattle %.1f times " \
        "sharper, room %.1f um alone, %.1f with Wuhan" % (a / b, alone, both)


def h13():
    b, e = one(power(3), SEEN)
    now = e * 7.5e-5 / within(b, e)
    cut = [now / (2 / 3 * (7.43e-3) ** 2 * (1 - far(SHAPE[n](1.0))) / 1.96) for n in ("example", "reader's")]
    g, m = np.linspace(.025, .075, 30), np.geomspace(1e-2, 900, 1000)
    T = lambda q: np.exp(-np.asarray(q, float)[:, None] * g) * (1 - np.exp(-np.asarray(q, float)[:, None] * .05)) ** 2 / \
        np.asarray(q, float)[:, None] ** 2
    Q, _ = np.linalg.qr(np.stack([np.ones(30), g - .05, (g - .05) ** 2][:2 if "h13" not in MUT else 1], 1))
    free = lambda q: np.linalg.norm(q - Q @ (Q.T @ q))
    sig = lambda v: 2 * free(np.trapezoid((weight(m * v / 1e3, lone(1, 1.0)) * v / 1e3 * m)[:, None] * T(m), np.log(m), axis=0)) / \
        free(T([100.0])[0])
    see = brentq(lambda v: sig(v) - 2, 1, 60)
    return 3.3 < min(cut) < 4.5 and 8 < see < 10, "far error now %.1f %% of gravity at 50 um; room known to be 7.43: %.1f; %.1f " \
        "times finer tells like sides from leaning; micro-resonator as drawn: %.1f um at 2 sigma, %.1f sigma at 10.6" % (
            now / .0025 * 100, *cut, see, sig(10.607))


def h14():
    P, M, m = .323014 * 86400, 7.01, 6.61
    grow = 2 * P / M * 2.8e-3 / m ** 2 / 3.156e7
    v = 1e3 * math.sqrt((-1.1 + 1.645 * 1.3) * 1e-12 / grow)
    t, k = .3, 2.0 if "h14" not in MUT else 2.6
    same = (1 + 1 / t ** 3) / 2 / room([[(1.0, None)], [(t, None)]]) ** 3 / far(lone(t, k)) - 1
    return 7 < v < 9 and abs(same) < 1e-9 and "h14" not in MUT, "A0620-00 by the timing of 2025 and the old leak: under %.1f um" % v


def h15():
    """the longest way up to a stronger universe at 95, um; the page's waves stop at 900 over the room, too soon for R 1e4"""
    o, out, ok = sea(), [], True
    S, r = clean(o["M"], o["p"][0] - 1)
    W, lm = plates(o["mu"]) / (7.5e-5 / within(*one(power(3), SEEN))), np.log(o["mu"])
    for R, b, want in ((2, 20, 247), (2, 1 / X, 58), (1e4, 20, 31), (1e4, 1 / X, 20)):
        v0 = R / 2 / b + (R - 1) / 2 + 1 / 2 / b                                             # the room if the way's reach is 1
        x = np.geomspace(v0 * 1e-3, v0 * 600 if "h15" not in MUT else 900, 50000)
        w = weight(x, lean(b, 1.0, b, R, 1.0)) * x * np.gradient(np.log(x))
        reach, chi = np.linspace(1, 420, 300), []
        for q in reach:
            z = np.log(x / (q * v0 * 1e-3))
            k = (z > lm[0]) & (z < lm[-1])
            i = np.searchsorted(lm, z[k]) - 1
            u = (z[k] - lm[i]) / (lm[1] - lm[0])
            a = np.bincount(i, w[k] * (1 - u), len(lm)) + np.bincount(i + 1, w[k] * u, len(lm))
            chi.append(((r - a @ S) ** 2).sum() + ((SEEN - a @ W) ** 2).sum())
        L = np.cumsum(np.exp(-(np.array(chi) - min(chi)) / 2) * reach)
        out.append(float(np.interp(.95, L / L[-1], reach)))
        ok &= abs(out[-1] / want - 1) < .08
    return ok, "longest way (outer bends 20; 2.4): R 2 %.0f; %.0f, R 1e4 %.0f; %.0f um" % tuple(out)


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15]


def main():
    both, bad = not {"--selftest", "--mutants"} & set(sys.argv), 0
    if both or "--selftest" in sys.argv:
        for f in CHECKS:
            ok, text = f()
            bad += not ok
            print("[%s] %s: %s" % ("ok" if ok else "BAD", f.__name__, text))
    if "--mutants" in sys.argv:
        for f in CHECKS:
            MUT.add(f.__name__)
            try:
                ok, _ = f()
            except Exception:
                ok = False
            MUT.clear()
            bad += ok
            print("  broken %s: %s" % (f.__name__, "NOT CAUGHT" if ok else "caught"))
    print("all well" if not bad else "%d wrong" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
