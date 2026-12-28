#!/usr/bin/env python3
"""gravity_853.py -- item 853, brief A: today's short-distance gravity data put to "how alike are our plane's two sides".
Page: GRAVITY-853.md.

Own code.  Nothing is written in the record; nothing is imported from it.
t = how alike the sides are: k2 the steeper bend, t k2 the other (t > 0); leaning: k0 beyond the summit, k1 on the way
up to it, k2 past us, R its gravity over ours, t = -k1/k2.  v = the room (G5 / G) in um.
exact:    g1 the law of the extra pull for any two sides and for a summit; g2 its near and far form
READ:     95 runs of the 2020 Seattle balance (dissertation, Univ. of Washington 2020, app. A, with its geometry); its
          table 11.4; the four in-phase torques of the 2020 Wuhan balance (2212.06032, app. C) and its published limits
          (PRL 124, 051301); limits at 1 to 10 um
computed: g3 the 95 runs against Newton by my own torque model; g4 the same against 11.4 and the published r^-3 limit;
          g5 the Wuhan points; g6 the largest room at 95 in 100 for each t; g7 the longest way up to a summit; g8 is any
          t preferred; g9 the short limits don't bite; g10 two distances at once
assumed:  the way to a summit is held stiff; flat universes at rest; thin planes; Gaussian errors
Run: python3 gravity_853.py [--selftest | --mutants | --tsv]
"""
import math
import os
import sys
import warnings

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, least_squares
from scipy.special import hankel1, jv, yv
from scipy.stats import norm

sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
PI, G, MUT, MEMO = math.pi, 6.6743e-11, set(), {}
X = math.sqrt(2) - 1
# s um, its error, then the torques at 120, 18, 54 times the turn, each with its error, fN m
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


# ------------------------------------------------------------------------------------------- the law (lengths in um)
def share(m, k0, k1, k2, R):
    """how strongly a wave of weight m shows on our plane; k0 None: no second plane, that side falls off with bend -k1"""
    right = m * hankel1(1, m / k2) / hankel1(2, m / k2)
    if k0 is None:
        a = -k1
        left = m * hankel1(1, m / a) / hankel1(2, m / a)
    else:
        q = m / math.sqrt(R)
        e, z, u = q * hankel1(1, q / k0) / hankel1(2, q / k0), q / k1, m / k1
        c = -(e * jv(2, z) + q * jv(1, z)) / (e * yv(2, z) + q * yv(1, z))
        left = -m * (jv(1, u) + c * yv(1, u)) / (jv(2, u) + c * yv(2, u))
    return 2 * m / PI * np.abs(np.imag(1 / (right + left)))


def lone(t, v):
    k = (1 + t) / (2 * t * v)
    return None, -t * k, k, None


def room(k0, k1, k2, R):
    return R / 2 / k0 + (R - 1) / 2 / k1 + 1 / 2 / k2


def lean(shape, R, v):
    s = room(*shape, R) / v
    return tuple(q * s for q in shape) + (R,)


EX, READER = (1.0, X, 1.0), (.5, .5, 1.0)


def weight(p, v, m):
    """extra pull = int weight(m) exp(-m r) dm, as a part of Newton's"""
    return (4 / 3 if "g1" not in MUT else 1.0) * v * share(m, *p)


def extra(p, v, r, n=5000):
    m = np.geomspace(1e-7, 60 / r, n)
    return np.trapezoid(weight(p, v, m) * np.exp(-m * r), m)


def farlaw(p, v):
    """far off the extra pull is this times 2 v^2 / 3 r^2: exactly 1 for like sides"""
    k0, k1, k2, _ = p
    a = -k1 if k0 is None else k0
    return (1 / a ** 3 + 1 / k2 ** 3) / 2 / v ** 3


def g1():
    ok, out = True, []
    for t in (1, .5, 1 / 3, .1, .01):
        c = farlaw(lone(t, 1.0), 1.0)
        ok &= abs(c - 4 * (1 - t + t * t) / (1 + t) ** 2) < 1e-9
        r = extra(lone(t, 1.0), 1.0, 1000.0) / (2 / 3 / 1000.0 ** 2)
        ok &= abs(r / c - 1) < .02
        out.append("%.2f at t %.2g" % (c, t))
    for sh, w in ((EX, .0504), (READER, .1050)):
        p = lean(sh, 2.0, 1.0)
        ok &= abs(farlaw(p, 1.0) - w) < 2e-4 and abs(extra(p, 1.0, 1000.0) / (2 / 3e6) / w - 1) < .02
        out.append("%.3f leaning" % farlaw(p, 1.0))
    return ok, "far off, over like sides with the same room: " + ", ".join(out)


def g2():
    """near by every shape has one law, 4 v / 3 pi r: close distances give the room, far ones the sides"""
    ok, out = True, []
    for name, p in (("like", lone(1, 1.0)), ("t 0.1", lone(.1, 1.0)), ("leaning", lean(EX, 2.0, 1.0))):
        q = extra(p, 1.0, .002, 20000) / (4 / (3 * PI * .002)) * (1 if "g2" not in MUT else 2)     # broken: one side counted
        ok &= abs(q - 1) < .03
        out.append("%s %.3f" % (name, q))
    return ok, "at 1/500 of the room, over 4v/3 pi r: " + ", ".join(out)


# ------------------------------------------------------------------------------------- the Seattle balance (lengths mm)
RP = {120: (13.0032, 22.9971, 1.4915), 18: (23.5052, 25.9983, 9.9809)}                     # foil 2, the pendulum
RA = {120: (13.0046, 22.9980, 1.4895), 18: (23.5062, 25.9997, 9.9837)}                     # foil 4, the attractor
MP, MA = {120: .65749, 18: .22402}, {120: 1.19856, 18: .40955}                             # g cut out
TP, TA, GLUE = {120: .05433, 18: .05413}, {120: .09858, 18: .09862}, 1.162e-3              # mm, g/mm^3
TURN = ((120, 120), (18, 18), (54, 18))
MIS = {18: (.961, 3.579, .979, -4.715), 54: (.722, 2.717, .324, -2.862), 120: (.376, 5.046, .824, -1.216)}
K = np.concatenate([np.arange(.3, 30, .02), np.arange(30, 400, .05)])
DK = np.gradient(K)


def rings(eps):
    out = {}
    for m, b in TURN:
        x = np.arange(0, 10441, .02)
        f = x * jv(m, x)
        F = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2) * .02])
        a = 1.0
        for R, M, T in ((RP, MP, TP), (RA, MA, TA)):
            r0, r1, w = R[b][0] - eps, R[b][1] + eps, math.radians(R[b][2])
            w += 4 * eps / (r0 + r1)
            rho = M[b] / ((r1 ** 2 - r0 ** 2) / 2 * w * b) / T[b] - (GLUE if "g3" not in MUT else 0.0)
            a = a * rho * 2 * b / PI / m * math.sin(m * w / 2) * (np.interp(K * r1, x, F) - np.interp(K * r0, x, F)) / K ** 2
        out[m] = a
    return out


def torque(m, b, A, s, mass=0.0):
    """fN m for gaps s (mm) and a wave of weight mass (1/mm); 0 is Newton"""
    k = np.sqrt(K ** 2 + mass ** 2)
    f = K / k ** 3 * A[m] * np.exp(-np.outer(s, k)) * (1 - np.exp(-k * TP[b])) * (1 - np.exp(-k * TA[b]))
    return f @ DK * 2 * PI ** 2 * m * G * 1e12


def off(m, r, s):
    c = MIS[m]
    return c[0] + (1 - c[0]) * np.cos((c[1] + c[2] * np.exp(c[3] * s)) * r)


def seattle():
    """the 95 runs against Newton: best gap shift, cut and scale, then all made linear about them"""
    if "sea" in MEMO:
        return MEMO["sea"]
    d = np.array([[float(q) for q in c.split()] for ln in RUNS.splitlines() for c in ln.split("|")])
    s, sg = d[:, 0] * 1e-3, np.geomspace(.03, 3.2, 150)
    A0, A1 = rings(0.0), rings(.4e-3)
    N0 = {m: CubicSpline(sg, torque(m, b, A0, sg)) for m, b in TURN}
    N1 = {m: CubicSpline(sg, torque(m, b, A1, sg)) for m, b in TURN}
    y, e = [d[:, 2 + 2 * i] for i in range(3)], [d[:, 3 + 2 * i] for i in range(3)]

    def model(p):
        x = s + p[0] * 1e-3
        return [p[2] * off(m, .0075, x) * (N0[m](x) + (N1[m](x) - N0[m](x)) * p[1] / .4) for m, _ in TURN]

    def err(p):
        x = s + p[0] * 1e-3
        return [np.hypot(e[i], N0[m](x, 1) * d[:, 1] * 1e-3) for i, (m, _) in enumerate(TURN)]

    def res(p):
        return np.concatenate([(y[i] - q) / w for i, (q, w) in enumerate(zip(model(p), err(p)))] + [[(p[1] - .2) / .4]])
    f = least_squares(res, [5, .2, 1.0], x_scale=[1, .4, .002])
    x, w = s + f.x[0] * 1e-3, np.concatenate(err(f.x))
    chi = 2 * f.cost
    step = (1e-2, 1e-2, 1e-4)
    base = np.concatenate(model(f.x))
    J = np.stack([(np.concatenate(model(f.x + np.eye(3)[i] * h)) - base) / h / w for i, h in enumerate(step)], 1)
    r = (np.concatenate(y) - base) / w
    # what was measured beside the torques, about my best fit; the dissertation's own pulls (13.1 against 14.1 um; 1.012
    # against 1.010) set where it lies, since my gap shift is my model's and not theirs
    pri = np.array([[1 / 1.4, 0, 0], [0, 1 / .4, 0], [0, 0, 1 / .005]])
    pr = np.array([-1.0 / 1.4, (.2 - f.x[1]) / .4, .002 / .005]) if "g4" not in MUT else np.zeros(3)
    MEMO["sea"] = dict(x=x, w=w, r=np.concatenate([r, pr]), J=np.vstack([J, pri]), A=A0, chi=chi, p=f.x, n=len(s),
                       cov=np.linalg.inv(f.jac.T @ f.jac))
    return MEMO["sea"]


def wave(mass):
    """whitened signal in the 285 torques (and nought in the three side measurements) of waves with weights mass, 1/mm"""
    o = seattle()
    sg = np.geomspace(o["x"].min() * .999, o["x"].max() * 1.001, 60)
    out = np.zeros((len(mass), 288))
    for j, mu in enumerate(mass):
        row = []
        for m, b in TURN:
            q = np.maximum(torque(m, b, o["A"], sg, mu), 1e-280)
            row.append(np.exp(np.interp(np.log(o["x"]), np.log(sg), np.log(q))) * off(m, .0075, o["x"]))
        out[j, :285] = np.concatenate(row) / o["w"]
    return out


def one(S):
    """best strength of signal S, its error and chi^2 over all three side parameters"""
    o = seattle()
    Q, _ = np.linalg.qr(o["J"])
    S, r = S - Q @ (Q.T @ S), o["r"] - Q @ (Q.T @ o["r"])
    i = S @ S
    return S @ r / i, i ** -.5, r @ r


def g3():
    o = seattle()
    return o["chi"] < 300 and abs(o["p"][2] - 1) < .005 and o["n"] == 95, "285 torques, chi^2 %.0f (theirs 275); scale " \
        "%.4f +- %.4f; my gaps come out %.1f +- %.1f um wider than printed" % (
            o["chi"], o["p"][2], o["cov"][2, 2] ** .5, o["p"][0], o["cov"][0, 0] ** .5)


T114 = {.04: (.394, .286), .05: (.179, .142), .063: (.0862, .078), .1: (.021, .0326), .2: (-.00235, .0157), .5: (-.00731, .0107),
        1.0: (-.00569, .00796)}


def grid():
    if "grid" not in MEMO:
        m = np.geomspace(1e-3, 700, 170)                                                    # 1/mm
        MEMO["grid"] = (m, wave(m))
    return MEMO["grid"]


def cube():
    """(1 mm / r)^2 = int m exp(-m r) dm"""
    m, S = grid()
    return np.trapezoid(m[:, None] * S, m, axis=0)


def within(c, s, p):
    return brentq(lambda x: norm.cdf((x - c) / s) - norm.cdf((-x - c) / s) - p, 0, abs(c) + 9 * s)


def g4():
    out, ok = [], True
    for lam, (a, s) in T114.items():
        b, e, _ = one(wave(np.array([1 / lam]))[0])
        ok &= abs(e / s - 1) < .1 and abs(b - a) < .75 * s
        out.append("%g um %.3g +- %.3g (%.3g +- %.3g)" % (lam * 1e3, b, e, a, s))
    b, e, _ = one(cube())
    MEMO["b3"] = (b, e)
    ok &= abs(within(b, e, .683) / 2.5e-4 - 1) < .25
    return ok, "strength of an extra pull by range, mine (table 11.4): " + "; ".join(out) + "; r^-3 term %.2g +- %.2g, " \
        "68 in 100 under %.2g (published 2.5e-4), 95 under %.2g" % (b, e, within(b, e, .683), within(b, e, .95))


# ------------------------------------------------------------------------------------------------ the Wuhan balance
GAP, PLATE = np.array([.21, .23, .295, 1.095]), .2                                          # mm
IN, OUT = np.array([.5, -.6, -.5, -.8]), np.array([-.6, -.8, .2, -.6])                     # 1e-17 N m, each +- 1


def seen():
    return OUT if "g5" in MUT else IN + 3 if "g8" in MUT else IN


def plates(mass):
    """the pull of two plates by a wave of weight mass, up to one common factor.  The balancing plates are left out: if they
    lie some 0.6 mm further back they take 15 to 25 % off an r^-3 pull (estimate), so kind 1 below is a best case"""
    m = np.asarray(mass, float)[:, None]
    return np.exp(-m * GAP) * (1 - np.exp(-m * PLATE)) ** 2 / m ** 2


def wuhan(kind):
    """(signal of a wave spectrum per unit) for the four gaps, in units of the error; kind 1: errors so that their limit at
    a range of 100 um comes out, 2: so that their printed r^-3 limit does"""
    if "w%d" % kind not in MEMO:
        T = plates([10.0])[0]
        c = .01173 * math.sqrt(T @ T)                                                        # -0.027 to 0.019 at 95 %
        b, s = four(cubew() / c)
        f = 1.0 if kind == 1 else 7.5e-5 / within(b, s, .683)
        MEMO["w%d" % kind] = (c, f)
    return MEMO["w%d" % kind]


def cubew():
    q = GAP
    return np.log((q + PLATE) ** 2 / q / (q + 2 * PLATE))


def four(T, f=1.0):
    """best strength and error from the four points; T the signal in 1e-17 N m"""
    i = T @ T
    return T @ seen() / i, f * i ** -.5


def g5():
    c, _ = wuhan(1)
    _, f = wuhan(2)
    a = [four(plates([1 / q])[0] / c) for q in (.048, .1)]
    b, s = four(cubew() / c)
    MEMO["b3w"] = (b, s, f)
    q = np.geomspace(1e-3, 700, 4000)
    same = np.trapezoid(q[:, None] * plates(q), q, axis=0) / cubew()
    ok = abs(same - 1).max() < .01 and abs(a[1][0]) < .006 and .7 < abs(a[0][0]) + 1.96 * a[0][1] < 1.05 and 1.8 < f < 2.2
    ok &= -.4 < b / s < -.2
    return ok, "at 100 um %.4f (printed -0.004); at 48 um under %.2f (printed 1); r^-3 term %.2g +- %.2g, which is %.1f " \
        "times sharper than they print" % (a[1][0], abs(a[0][0]) + 1.96 * a[0][1], b, s, f)


# -------------------------------------------------------------------------------------------------- the largest room
def spectrum(shape, m):
    """weights on the coarse grid m (1/mm) for a room of v um: the law on 40,000 points, for a way between two planes
    rings sharply, shared out between neighbours.  Every shape scales with v, so one run at v = 1 does for all"""
    x = np.geomspace(1e-6, 900, 40000)
    f = weight(shape(1.0), 1.0, x) * np.gradient(x)
    L, lx = np.log(m), np.log(x)

    def at(v):
        q = (lx - math.log(v * 1e-3) - L[0]) / (L[1] - L[0])
        i = np.floor(q).astype(int)
        ok = (i >= 0) & (i < len(m) - 1)
        i, u, g = i[ok], (q - np.floor(q))[ok], f[ok]
        return np.bincount(i, g * (1 - u), len(m)) + np.bincount(i + 1, g * u, len(m))
    return at


def curve(shape, vs, use, kind=2):
    """chi^2 along the room for one shape"""
    m, S = grid()
    o = seattle()
    if "cut" not in MEMO:
        Q, _ = np.linalg.qr(o["J"])
        MEMO["cut"] = (S - (S @ Q) @ Q.T, o["r"] - Q @ (Q.T @ o["r"]))
    S, r = MEMO["cut"]
    c, f = wuhan(kind)
    W, sp, out = plates(m) / c, spectrum(shape, m), []
    far = farlaw(shape(1.0), 1.0)
    for v in vs:
        w, x = sp(v), 0.0
        if "s" in use:
            q = r - w @ S
            x += q @ q
        if "w" in use:
            x += (((seen() - w @ W) / f) ** 2).sum()
        if "o" in use:                                                                      # 2007, taken as centred on 0
            x += (far * 2 / 3 * v * v * 1e-6 / 1.3e-4) ** 2
        out.append(x)
    return np.array(out)


def most(shape, use, kind=2, p=.95, hi=60.0, deep=0):
    """the room under which 95 in 100 lies, all strengths v^2 from nought up counted alike; and the best room"""
    key = (tuple(shape(1.0)), use, kind, p)
    if key in MEMO:
        return MEMO[key]
    vs = np.linspace(.02, 1, 50) * hi
    x = curve(shape, vs, use, kind)
    L = np.exp(-(x - x.min()) / 2)
    q = np.concatenate([[0], np.cumsum((L[1:] + L[:-1]) / 2 * np.diff(vs ** 2))]) + L[0] * vs[0] ** 2
    top = math.sqrt(np.interp(p, q / q[-1], vs ** 2))
    if not .22 < top / hi < .5 and deep < 9:
        return most(shape, use, kind, p, 2.8 * top if top < .22 * hi else 2.5 * hi, deep + 1)
    MEMO[key] = top, vs[x.argmin()], curve(shape, [1e-3], use, kind)[0] - x.min()
    return MEMO[key]


CASES = [("t 1", lambda v: lone(1, v)), ("t 1/2", lambda v: lone(.5, v)), ("t 1/3", lambda v: lone(1 / 3, v)),
         ("t 0.1", lambda v: lone(.1, v)), ("t 0", lambda v: lone(1e-3, v)),
         ("leaning, example", lambda v: lean(EX, 2.0, v)), ("leaning, reader's", lambda v: lean(READER, 2.0, v))]


def g6():
    ok, rows = True, []
    for name, f in CASES:
        a = [most(f, u, k, .95 if "g6" not in MUT else .68)
             for u, k in (("s", 2), ("w", 2), ("w", 1), ("sw", 2), ("sw", 1))]
        rows.append((name, [q[0] for q in a], a[3][1:], a[0][1:]))
    old = most(CASES[0][1], "swo")[0]
    MEMO["g6"] = rows
    f = lambda v: float(curve(CASES[0][1], [v], "sw")[0])
    lo = min(f(v) for v in (1e-3, 2, 3.5, 5))
    odd = [brentq(lambda v: f(v) - lo - d, 7, 30) for d in (1, 2.71, 3.84)]                 # other ways of counting
    ok &= abs(odd[0] / 10.607 - 1) < .02
    top = [r[1][3] for r in rows]
    MEMO["over"] = [a / b for a, b in zip([top[0], top[1], top[2], top[4], top[5], top[6]], (10.607, 9.2, 8.0, 5.3, 47.8, 32.7))]
    ok &= max(MEMO["over"]) - min(MEMO["over"]) < .03
    ok &= all(a > b for a, b in zip(top[:4], top[1:5])) and top[5] > 2.5 * top[0] and 10.6 < top[0] < 15
    return ok, "largest room, um, at 95 in 100: Seattle; Wuhan as printed; as rebuilt; both, printed; both, rebuilt: " + \
        "; ".join("%s: %s" % (n, ", ".join("%.1f" % q for q in a)) for n, a, _, _ in rows) + "; with 2007's limit, if centred on nought, t 1: %.1f; over the record's six rooms: %.2f to %.2f times; t 1 by a " \
        "rise of 1, 2.71, 3.84 in chi^2: %.1f, %.1f, %.1f" % (old, min(MEMO["over"]), max(MEMO["over"]), *odd)


def g7():
    """a neighbour of ours that is stronger: the longest the way up may be, um (outer bends 20; 2.4 times steeper)"""
    rows, ok = [], True
    for R in (1.1, 2, 10, 100, 1e4):
        a = []
        for r in (20, 1 / X):
            top = most(lambda v: lean((r, 1.0, r), R, v), "sw", p=.95 if "g7" not in MUT else .5)[0]
            a.append(top / room(r, 1.0, r, R))
        rows.append((R, *a, a[0] * math.log(R) / 2, a[1] * math.log(R) / 2))
    MEMO["g7"] = rows
    ok &= rows[1][1] > 200 and all(q[1] > 27 for q in rows)
    # the way left free: it pulls by itself, a R / 3 b times gravity; how short must a holder make it? (table 11.4, 95 %)
    lam, lim = (16, 18, 20, 22, 25, 28, 32, 35, 40), (83, 39.2, 21, 12.4, 6.4, 3.73, 2.08, 1.45, .877)
    hide = []
    for R in (2, 100):
        al = (1 + 1 / X) * R / 3 / (1 / X - 1)
        hide.append(float(np.exp(np.interp(-math.log(al), -np.log(lim), np.log(lam)))))
    MEMO["hide"] = hide
    ok &= abs(hide[0] - 34) < 1 and abs(hide[1] - 16) < 1
    return ok, "longest reach of the way, um, at 95 in 100: " + "; ".join("R %g: %.0f, %.0f" % q[:3] for q in rows) + \
        ".  Left free the way pulls 1.6; 80 times as gravity (R 2; 100): its own wave must end within %.0f; %.0f um" % tuple(hide)


def g8():
    """does any place on the scale fit better than Newton, and is one better than another?"""
    out, ok = [], True
    for name, f in CASES:
        s, w = most(f, "s"), most(f, "w")
        out.append((name, s[1], s[2], w[1], w[2]))
        ok &= max(s[2], w[2]) < 2.7
    at = {v: [float(curve(f, [v], "sw")[0]) for _, f in CASES] for v in (5.0, 7.43, 10.607, 14.5)}
    MEMO["g8"] = (out, at)
    return ok, "best room and what it gains in chi^2 over Newton, Seattle; Wuhan: " + "; ".join(
        "%s %.0f um %.1f; %.0f um %.1f" % q for q in out) + ".  chi^2 against leaning (example) at one room: " + "; ".join(
        "%g um: %s" % (v, ", ".join("%.1f" % (q - a[5]) for q in a[:5])) for v, a in at.items())


def g8b():
    """the least t still open for a given room; and which runs carry the limit"""
    keep = {}
    f = lambda t: most(lambda v: lone(t, v), "sw")[0]
    ts = np.array([1e-3, .03, .1, .2, 1 / 3, .5, .75, 1.0])
    tops = np.array([f(t) for t in ts])
    for v in (7.43, 8.24, 10.607):
        keep[v] = float(np.interp(v, tops, ts))
    m, S = grid()
    c, fac = wuhan(2)
    o = seattle()
    Q, _ = np.linalg.qr(o["J"])
    w = weight(lone(1, 14.5), 14.5, m * 1e-3) * 1e-3
    q = np.trapezoid(w[:, None] * S, m, axis=0)
    full = q @ q
    q = q - Q @ (Q.T @ q)
    g = np.trapezoid(w[:, None] * plates(m) / c, m, axis=0) / fac
    x = np.concatenate([o["x"]] * 3)
    part = [float((q[:285] ** 2)[(x > a) & (x <= b)].sum()) for a, b in ((0, .1), (.1, .3), (.3, 9))]
    MEMO["g8b"] = (keep, tops[0], part, g ** 2, full)
    ok = .2 < keep[10.607] < .4 and keep[7.43] < .05 and 6.5 < tops[0] < 7.6
    ok &= (g @ g) > (sum(part) if "g8b" not in MUT else full)
    return ok, "least t open for a room of 7.43, 8.24, 10.607 um: %.2g, %.2g, %.2g; under %.1f um all are.  Weight of the " \
        "evidence at 14.5 um (squared errors): Seattle under 0.1, to 0.3, over 0.3 mm %s, of %.0f before the gap is " \
        "fitted; Wuhan at 210, 230, 295, 1095 um %s" % (*keep.values(), tops[0], ", ".join("%.2f" % q for q in part), full,
                                                   ", ".join("%.2f" % q for q in g ** 2))


SHORT = np.array([(4, 3.1e7), (6, 4.6e5), (10, 1.4e4), (18, 1.1e3), (34, 2.5e2), (66, 1.5e2)])       # cantilever 2008


def g9():
    """limits at the shortest gaps: how far they are from the pull of a room of 14.5 um"""
    out, ok = [], True
    m = np.geomspace(1 / 66, 1 / 4, 400)
    a95 = np.exp(np.interp(np.log(1 / m), np.log(SHORT[:, 0]), np.log(SHORT[:, 1]))) * (1 if "g9" not in MUT else 1e-3)
    for t in (1, 1e-3):
        out.append(float(np.trapezoid(weight(lone(t, 14.5), 14.5, m) / a95, m)))
        ok &= out[-1] < .02
    # a wave of range 10 um stands for the slice of the spectrum around it: strength per factor e in range
    s = float(weight(lone(1, 14.5), 14.5, np.array([.1]))[0] * .1)
    return ok, "cantilever 2008: a room of 14.5 um is %.1g (t 1), %.1g (t 0) of its limit; near a range of 10 um the pull is " \
        "some %.1f of gravity, where 95 in 100 stand at 1.4e4 (cantilever), 3.1e3 (Seattle), 1e6 (spheres 2026)" % (*out, s)


def g10():
    """two distances at once: a near one gives the room, a far one the sides"""
    ok, rows = True, []
    for v in (14.5, 10.607, 7.43):
        n, f = extra(lone(1, v), v, 7), extra(lone(1, v), v, 50)
        row = [v, n, f]
        for sh in (EX, READER):
            u = brentq(lambda q: extra(lean(sh, 2.0, q), q, 7) - n, v / 2, 60 * v)          # near one alike
            far = extra(lean(sh, 2.0, u), u, 50)
            u2 = brentq(lambda q: extra(lean(sh, 2.0, q), q, 50) - f, v / 2, 60 * v)        # far one alike
            row += [far, (f - far) / 1.96, (f - far) / 5, (extra(lean(sh, 2.0, u2), u2, 7) - n) / 1.96]
        rows.append(row)
    MEMO["g10"] = rows
    # far off all shapes have one form, so two far distances tell nothing: the ratio of the pulls at 50 and 210 um
    q = [extra(p, 5.0, 50) / extra(p, 5.0, 210) for p in (lone(1, 5.0), lone(.1, 5.0), lean(EX, 2.0, 5.0))]
    w = [extra(p, 10.607, 5 if "g10" not in MUT else 45) / extra(p, 10.607, 50) for p in (lone(1, 10.607), lone(.1, 10.607), lean(EX, 2.0, 10.607))]
    ok &= rows[1][3] < rows[1][2] and w[2] > 2 * w[0]
    # a side bent without end drops out: t 0 with room v is like sides with room 2 v, at every distance (exact)
    big = 2.0 if "g10" not in MUT else 1.5
    twin = max(abs(extra(lone(1e-5, 1.0), 1.0, r, 20000) / extra(lone(1, big), big, r, 20000) - 1) for r in (.1, 1, 10))
    ok &= twin < .005
    # alike at 7 um, room 10.607: the pull at 50 um over like sides'
    n, f, mid = extra(lone(1, 10.607), 10.607, 7), extra(lone(1, 10.607), 10.607, 50), []
    for t in (.5, 1 / 3, .1):
        u = brentq(lambda q: extra(lone(t, q), q, 7) - n, 2, 30)
        mid.append(extra(lone(t, u), u, 50) / f)
    ok &= 1.05 < mid[0] < 1.2 and max(mid) < 1.2
    MEMO["g10b"] = (q, w)
    return ok, "room; extra pull at 7 and 50 um if alike; at 50 um for the example and the reader's shape with the same pull " \
        "at 7, error needed at 50 for 95 in 100 and 5 sigma, error at 7 if 50 is known: " + "; ".join(
            "%.3g: %.2g, %.2g; %.2g, %.1g, %.1g, %.1g; %.2g, %.1g, %.1g, %.1g" % tuple(r) for r in rows) + \
        ".  5 over 50 um at 10.6: like %.0f, t 0.1 %.0f, leaning %.0f; 50 over 210 um at 5: %.0f, %.0f, %.0f.  " \
        "t 0 is like sides with twice the room, to %.0e; alike at 7 um, t 1/2, 1/3, 0.1 pull %.2f, %.2f, %.2f times as much " \
        "at 50" % (*w[:3], *q[:3], twin, *mid)


def g11():
    """what the next balances would see.  Micro-resonator on paper (2406.13020): gaps 25 to 75 um, plates 50 um, cold: 2
    sigma at strength 1 and range 10 um.  Wuhan's next one: ten times better at a range of 300 um (abstract)"""
    gap = np.linspace(.025, .075, 6)
    m = np.geomspace(1e-3, 700, 400)
    T = lambda q: np.exp(-np.asarray(q)[:, None] * gap) * (1 - np.exp(-np.asarray(q)[:, None] * .05)) ** 2 / \
        np.asarray(q)[:, None] ** 2
    Q, _ = np.linalg.qr(np.stack([np.ones(6), gap - .05], 1))        # their scale, offset and gap aren't known: Newton's own
    cut = lambda q: q - Q @ (Q.T @ q) * ("g11" not in MUT)                               # torque is nearly a straight line there, and is lost
    unit = np.linalg.norm(cut(T([100.0])[0])) / 2                                           # one sigma
    sig = lambda p, v: np.linalg.norm(cut(np.trapezoid((weight(p, v, m * 1e-3) * 1e-3)[:, None] * T(m), m, axis=0))) / unit
    see = {n: brentq(lambda v: sig(f(v), v) - 2, .5, 300) for n, f in (CASES[0], CASES[4], CASES[5])}
    at = sig(lone(1, 10.607), 10.607)
    MEMO["g11"] = (see, at)
    ok = 7 < see["t 1"] < 11 and see["t 0"] < see["t 1"] < see["leaning, example"]
    return ok, "a cold micro-resonator as drawn: like sides at 10.607 um stand out by %.0f sigma; 2 sigma at a room of %s um" % (
        at, ", ".join("%.1f (%s)" % (v, n) for n, v in see.items()))


def g12():
    """black holes near stars, if holes leak as was once thought: M' = -2.8e-3 (sun / M)^2 (l / mm)^2 suns a year"""
    P, M, pd = .323014 * (86400 if "g12" not in MUT else 1), 6.61 + .40, (-1.1, 1.3)                                     # A0620-00: 2025 timing, 1e-12
    grow = 2 * P / M * 2.8e-3 / 6.61 ** 2 / 3.156e7                                         # s/s for 1 mm
    top = math.sqrt((pd[0] + 1.645 * pd[1]) * 1e-12 / grow) * 1e3
    # the leak counts the hidden waves, l^3 / G5 summed over the sides: the same sum as the far law's
    t, v = .3, 1.0
    k = (1 + t) / (2 * t * v)
    same = ((1 / k ** 3 + 1 / (t * k) ** 3) / 2) / farlaw(lone(t, v), v)
    ok = 5 < top < 12 and abs(same - 1) < 1e-9
    MEMO["g12"] = top
    return ok, "A0620-00 by the 2025 timing: under %.0f um, if that leak were real and nothing else moved the orbit; it reads " \
        "the same sum over the sides as far gravity does" % top


# one row an experiment: name | year | source | gaps or range | what was published | points or limits | any excess or lack | how used
ROWS = """
Seattle balance, 18 and 120 holes|2020|PRL 124, 101101 (2002.11761); dissertation J. G. Lee, Univ. of Washington 2020|gaps 52 um to 3.0 mm|strength 1 out over 38.6 um (95 %); strength and error at 66 ranges|POINTS: 95 runs, 3 torques each (app. A)|none; best extra pull at 7.1 um gains 3.3 in chi^2, under 2 sigma|refitted: r^-3 term (1.2 +- 1.8)e-4; room 28 um (t 1) at 95 %|READ
the same, power laws|2021|CQG 38, 085020 (accepted manuscript)|the same|r^-3 term under 2.5e-4 (68 %)|limits|none at 2 sigma|my refit gives 2.2e-4|READ
Seattle, first of that kind|2013|named in 2002.11761 (thesis T. S. Cook)|gaps 57 um to 2.0 mm|42 um for strength 1 (as quoted in 2406.13020)|not published as a result|held back: "hints of a subtle systematic effect"|not used|READ (in the 2020 paper)
Seattle balance, 42 holes|2007|PRL 98, 021101 (hep-ph/0611184); PRL 98, 131104|gaps 55 um to 9.53 mm|strength 1 out over 56 um (95 %); r^-3 term under 1.3e-4 (68 %)|points in figures only; 87 read off by another author (1611.07293, table II)|best -0.0037 at 2 mm, 3.5 in chi^2, under 2 sigma; 1611.07293 reads a ripple of 0.1 mm: 10 % of chance runs do as well|used once, taken as centred on nought: 14.6 um becomes 13.7|READ
Wuhan balance|2012|PRL 108, 081101|gaps from 0.4 mm|strongest of its day at 0.7 to 5 mm|limits|none (95 %)|not used|READ (abstract)
Wuhan balance|2016|PRL 116, 131101|gaps from 295 um|strength 1 out over 59 um (95 %)|limits|none (95 %)|taken over by 2020|READ (abstract)
Wuhan balance|2020|PRL 124, 051301; its torques in 2212.06032, app. C|gaps 210, 230, 295, 1095 um|strength 1 out over 48 um (95 %); r^-3 term under 7.5e-5 (68 %)|POINTS: four means, 0.5, -0.6, -0.5, -0.8 e-17 N m, each +- about 1|none; all within 1 sigma of nought|refitted: room 14.5 um (t 1) at 95 %|READ
Wuhan, two measurements of G|2021|PRL 126, 211101|5 to 500 mm|strongest there, 1e-4 at best|limits|none|too far out|READ (abstract)
Wuhan, next design|2022|CQG 39 (ac647a)|ranges 40 to 800 um|on paper: ten times better at 300 um|design|-|what comes next far out|READ (abstract)
gold spheres, Vienna|2021|Nature 591, 225|millimetres|gravity of 90 mg seen, to some 10 %|points in figures|none|too coarse|recalled; figure from 2605.18212
atoms beside a mass, Berkeley|2024|Nature 631, 515|millimetres|33.3 +- 5.6 +- 2.7 nm/s^2, as Newton|value|none|too coarse|READ (abstract)
milligram balance|2026|Nature Communications, s41467-026-78187-4|gaps 0.654 to 1.554 mm|G to 5 %|points in figures|none|too coarse; at 15 um, on paper, of use|READ (abstract, parts)
cold cantilever, Stanford|2008|PRD 78, 022002 (0802.2350)|ranges 4 to 66 um|strength 14,000 out at 10 um (95 %)|limits and mean values (table 5)|all means above nought, laid to noise|a room of 14.6 um is 4e-4 of its limit|READ (table)
levitated spheres, Stanford|2021, 2026|PRD 104, L061101; Sci. Rep. 16, 5180 (2412.13167)|gap 6 um|strength 1e7 out at 5 um, 1e6 over 10 um (95 %)|limits; data on request|power above noise, but not of the shape sought: stray light|2e6 times too weak|READ
Casimir pendulum, Yale|2011|PRL 107, 171101 (1108.2547)|gaps 0.7 to 7 um|best then for 0.4 to 4 um; 2e9 at 1 um|limits|none|far too weak|READ; the number from 1408.3588
Casimir, Tokyo|2009|PRL 102, 171101 (0904.1834)|gaps 0.48 to 6.5 um|3e10 at 1 um|limits|none|far too weak|READ; the number from 1408.3588
without Casimir's force, Indiana|2016|PRL 116, 221102|ranges 30 to 8000 nm|up to 1000 times better|limits|none|far too weak|READ (abstract)
neutrons over a mirror|2015|1512.09134|range 5.6 um|strength 2.4e11 out (95 %)|limits|none|far too weak|READ
review|2026|2605.18212 (Sept.)|1 pm to planets|the two 2020 balances still lead from 1 um to 1 mm|curves|names none|the list checked against it|READ
micro-resonator|2024|PRD (2406.13020)|gaps 25 to 75 um|on paper, at 0.1 K: strength 1 at 10 um (2 sigma)|design; a first device hums 100 times too loud|-|like sides seen from 9 um up (estimate)|READ
SKY: holes with a star|2009, 2014|0906.5351; MNRAS 438, L21; others|holes of 3 to 10 suns|l under 161, 80, 18, 3 um|limits|the orbits shrank faster than gravity's waves ask|rests on a leak that isn't believed any more|READ (parts)
SKY: the same, new timing|2025|ApJ, 10.3847/1538-4357/add925|A0620-00, J1118+480|-1.1 +- 1.3 and -2 +- 11, 1e-12|values|no shrinking seen|8 um by the old leak (estimate); not counted|READ (table)
SKY: gravity's wave of 2017|2018|1711.06628|40 Mpc|l under 0.535 Mpc|limit|none|says nothing of t|READ (abstract)
"""


def tsv():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "GRAVITY-853.tsv")
    with open(path, "w", encoding="utf-8") as f:
        f.write("experiment\tyear\tsource\tdistance\tpublished\tpoints or limits\texcess or lack\tused here\thow known\n")
        for ln in ROWS.strip().splitlines():
            c = ln.split("|")
            assert len(c) == 9, ln[:60]
            f.write("\t".join(c) + "\n")


CHECKS = [g1, g2, g3, g4, g5, g6, g7, g8, g8b, g9, g10, g11, g12]


def main():
    if "--tsv" in sys.argv:
        return tsv() or 0
    both, bad = not {"--selftest", "--mutants"} & set(sys.argv), 0
    if both or "--selftest" in sys.argv:
        for f in CHECKS:
            ok, text = f()
            bad += not ok
            print("[%s] %s: %s" % ("ok" if ok else "BAD", f.__name__, text))
    if "--mutants" in sys.argv:
        for f in CHECKS:
            MUT.add(f.__name__)
            for k in [k for k in MEMO if k not in ("sea", "grid", "cut") or f.__name__ in ("g3", "g4")]:
                MEMO.pop(k)
            try:
                ok, _ = f()
            except Exception:
                ok = False
            MUT.clear()
            for k in [k for k in MEMO if k not in ("sea", "grid", "cut") or f.__name__ in ("g3", "g4")]:
                MEMO.pop(k)
            bad += ok
            print("  broken %s: %s" % (f.__name__, "NOT CAUGHT" if ok else "caught"))
    print("all well" if not bad else "%d wrong" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
