#!/usr/bin/env python3
"""write_massless.py -- item 702: the README written into a small hole by carriers that have no rest mass.

The record's write is a balance (passage_est Q3, Q4): a hole of the README's size glows by its own heat, and an inflow
brings back exactly the power it loses, so its size holds.  The bits are in the inflow.  The record let every kind of
particle carry them, in at the hole's own heat, and most kinds have rest mass (680, matter_in D12).  Here the hole goes
on glowing in every kind it can make, and only light, or light and the bulk's own gravity waves, brings the README in.

  W0 (read) M's words at 386, 418, 491 and 680; the record's write, 8.63e14 clocks at the example, from hold_small's
     budget; the figures 4 to 40 s of 684 found again.
  W1 (computed, numerical) How much of what is sent at a five-dimensional hole on our plane goes in: every wave of
     spin 0, 1/2 and 1 on our plane, and the bulk's gravity waves (Kodama and Ishibashi's three equations, from
     memory), solved wave by wave.  Checked on the ordinary hole against Page's figures (1976, 1983, from memory)
     and against the record's 1.003, 0.999 and 0.687 (hold_small, item 267).
  W2 (computed; estimate where a kind's mass is near the heat) What the hole gives out, in power and in entropy, for
     the kinds it is hot enough to make.  A kind of rest mass m is counted from the energy m up, with the massless
     kind's waves; W2b tests that on pions, solved with their mass.
  W3 (computed) The write with light alone.  Its power has to match the whole glow, so it comes in hotter than the
     hole, at T_in.  What it brings is counted two ways:
       heat     a bath of light from all sides: the entropy of what goes in, g(Gamma n) for each wave;
       no echo  the most that goes in and leaves nothing of itself outside: g(Gamma n) - g((1 - Gamma) n), the best n
                for each wave.  A README that is all inside asks for this one.
     And the floor by the second law: at a fixed size the hole's own entropy stands still, so what falls in cannot
     hold more entropy than the whole glow gives out, whatever carries it.
  W4 (computed) The same with the bulk's gravity waves beside the light, at one heat.
  W5 (estimate) With magnetic charges on the hole (684, 697): the lines carry the heat out as electrons, 1 to 12
     channels to a step (674 C7), and light brings the README in at that power.  How far the light can use the lines: the
     lines' field lowers the wall for the half of the light whose electric field lies along them, for the first few
     waves only (one-loop vacuum polarisation in a strong field, from memory).  Faster waves of that half may break into
     electrons in so strong a field, so the write is also given for the other half alone, whose electric field runs
     across them.
  W6 (computed) What moves with it: the energy sent in, the face's flutter during the write (passage_est Q6), what the
     hold asks (677, 684), and how hot a hole may be if nothing with rest mass may come out either.
  W7 (estimate) Whether the light arrives as light: pairs made by light on light, and the crowd inside a femtometre.
  W8 (computed) The large end: a hole that cold gives out no kind known to have rest mass above 0.01 eV.

ASSUMED: G5 = G l and the same bulk on both sides (684); the README's bits cost ln 2 of entropy each; one temperature
for each inflow; the hole's glow by the plain theory, with no interaction among the quanta.  Below about 150 MeV of heat
the strong force's particles are counted as pions, kaons and etas, above it as quarks and gluons; both are given for a
body at the largest l.  Neutrinos have rest mass and are not carriers; they are counted in the glow, three kinds of two.

python3 write_massless.py [--selftest | --mutants]        (about 15 s; numpy and scipy)
"""
import importlib.util
import math
import os
import re
import sys

import numpy as np
from scipy.special import h1vp, hankel1

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
HOME = HERE
LEMMAS = HERE if os.path.exists(os.path.join(HERE, "hold_small.py")) else HOME
RULINGS = os.path.join(os.path.dirname(LEMMAS), "M-RULINGS-2026-10-03.md")
MUT, CACHE = {}, {}
WORDS = ((386, "How can it be a gas if matter cannot travel, only information can travel?"),
         (418, "if anything falls in it is still only every part of the one README from position 1"),
         (491, "our plane's matter doesn't travel, just information"),
         (680, "The README is currently massless/matterless, only information about the matter/mass"))
HB, C, G, EV = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19
PI, LN2, ALPHA = math.pi, math.log(2), 1 / 137.035999
EXAMPLE, BODY = 2742570311524972, 1.088e29
LOW, TOP = 6.671e-10, 1.0607e-5                                    # m, the window for l (684)
TH = 1 / (2 * PI)                                                  # the hole's heat, in hbar c/r_h
# rest masses in MeV and degrees of freedom (standard values)
LEPTONS = (("light", "vector", 2, 0.0), ("neutrinos", "spinor", 6, 0.0), ("electrons", "spinor", 4, 0.511),
           ("muons", "spinor", 4, 105.66), ("taus", "spinor", 4, 1776.9))
MESONS = (("pions", "scalar", 2, 139.57), ("pions 0", "scalar", 1, 134.98), ("kaons", "scalar", 4, 495.6),
          ("etas", "scalar", 1, 547.9))
QUARKS = (("gluons", "vector", 16, 0.0), ("u", "spinor", 12, 2.2), ("d", "spinor", 12, 4.7), ("s", "spinor", 12, 93.5),
          ("c", "spinor", 12, 1273.0), ("b", "spinor", 12, 4183.0), ("t", "spinor", 12, 172570.0))
HEAVY = (("W", "vector", 4, 80369.0), ("W long", "scalar", 2, 80369.0), ("Z", "vector", 2, 91188.0),
         ("Z long", "scalar", 1, 91188.0), ("higgs", "scalar", 1, 125200.0))


# ------------------------------------------------------------------ W1: what goes in, wave by wave
def solve(pot, lapse, w, far):
    """a wave that only goes in at the hole, carried out to r = far: psi and d psi/dr* there (r_h = 1)"""
    psi = np.ones(np.broadcast(w, pot(2.0)).shape, complex)
    phi = -1j * w * psi

    def march(psi, phi, xs, at):
        for x, h in zip(xs[:-1], np.diff(xs)):
            def d(y, p, q):
                r, j = at(y)
                return j * q, j * (pot(r) - w * w) * p
            a = d(x, psi, phi)
            b = d(x + h / 2, psi + h / 2 * a[0], phi + h / 2 * a[1])
            c = d(x + h / 2, psi + h / 2 * b[0], phi + h / 2 * b[1])
            e = d(x + h, psi + h * c[0], phi + h * c[1])
            psi = psi + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + e[0])
            phi = phi + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + e[1])
        return psi, phi
    psi, phi = march(psi, phi, np.linspace(math.log(1e-9), math.log(0.5), 1200),
                     lambda u: (1 + math.exp(u), math.exp(u) / lapse(1 + math.exp(u))))
    n = int((far - 1.5) / min(0.04, 0.08 / float(np.max(w)))) + 2
    return march(psi, phi, np.linspace(1.5, far, n), lambda r: (r, 1 / lapse(r)))


def goes_in(kind, w, lmax, far, m=0.0, ordinary=False):
    """W1: (how many waves there are for each l, the share Gamma of each that goes in), rows w, columns l"""
    w = np.asarray(w, float)[:, None]
    if ordinary:
        lapse, star = (lambda r: 1 - 1 / r), far + math.log(far - 1)
    else:
        lapse, star = (lambda r: 1 - 1 / r ** 2), far + 0.5 * math.log((far - 1) / (far + 1))
    first = {"scalar": 0, "vector": 1, "spinor": 1}.get(kind, 2)
    el = np.arange(first, lmax + 1)[None, :].astype(float)
    if kind == "scalar":
        slope = (lambda r: 1 / r ** 3) if ordinary else (lambda r: 2 / r ** 4)

        def pot(r):
            return lapse(r) * (el * (el + 1) / r ** 2 + slope(r) + m * m)
        nu, many = np.sqrt((el + 0.5) ** 2 - (0 if ordinary else m * m)), 2 * el + 1
    elif kind == "vector":
        def pot(r):
            return lapse(r) * el * (el + 1) / r ** 2
        nu, many = el + 0.5, 2 * el + 1
    elif kind == "spinor":
        up = (lambda r: 1 / r ** 2) if ordinary else (lambda r: 2 / r ** 3)

        def pot(r):
            f = lapse(r)
            return el * el * f / r ** 2 + el * (up(r) * math.sqrt(f) / (2 * r) - f ** 1.5 / r ** 2)
        nu, many = el - 0.5, 2 * el
    elif kind == "axial":                                          # the ordinary hole's own gravity waves
        def pot(r):
            return lapse(r) * (el * (el + 1) / r ** 2 - 3 / r ** 3)
        nu, many = el + 0.5, 2 * el + 1
    else:                                                          # the bulk's: tensor, vector and scalar kinds
        k = el * (el + 2)
        if kind == "bulk tensor":
            def pot(r):
                return lapse(r) / r ** 2 * (k + 0.75 + 9 / (4 * r ** 2))
            many = 2 * (el - 1) * (el + 3)
        elif kind == "bulk vector":
            def pot(r):
                return lapse(r) / r ** 2 * (k + 0.75 - 27 / (4 * r ** 2))
            many = 2 * el * (el + 2)
        else:
            q = k - 3

            def pot(r):
                x = 1 / r ** 2
                top = 1296 * x ** 3 + 12 * (52 * q - 12) * x ** 2 - 36 * (12 - q) * q * x + 16 * q ** 3 + 60 * q * q
                return lapse(r) * top / (16 * r ** 2 * (q + 6 * x) ** 2)
            many = (el + 1) ** 2
        nu = el + 1
    psi, phi = solve(pot, lapse, w, far)
    p = np.sqrt(w * w - m * m)
    x = p * star * np.ones_like(nu)
    out = np.sqrt(PI * x / 2) * hankel1(nu, x)
    slope = p * (np.sqrt(PI * x / 2) * h1vp(nu, x) + 0.5 * np.sqrt(PI / (2 * x)) * hankel1(nu, x))
    came = (psi * slope - phi * out) / (np.conj(out) * slope - np.conj(slope) * out)
    return many, np.minimum(w / p / np.abs(came) ** 2, 1.0)


def steep(kind, w, lmax):
    """the same for fast waves, w over 6, by the wall's height and its curve: V = L^2 f/r^2, its top L^2/4 at r^2 = 2"""
    first = {"scalar": 0, "vector": 1, "spinor": 1}.get(kind, 2)
    el = np.arange(first, lmax + 1)[None, :].astype(float)
    big = {"scalar": (el + 0.5) ** 2, "vector": el * (el + 1), "spinor": el ** 2}.get(kind, (el + 1) ** 2)
    x = -2 * PI * (w[:, None] ** 2 - big / 4) / np.sqrt(big)       # V'' at the top is -L^2/2 in r*
    many = {"scalar": 2 * el + 1, "vector": 2 * el + 1, "spinor": 2 * el, "bulk tensor": 2 * (el - 1) * (el + 3),
            "bulk vector": 2 * el * (el + 2)}.get(kind, (el + 1) ** 2)
    return many, 1 / (1 + np.exp(np.clip(x, -700, 700)))


def table(kind):
    """w, the count of waves for each l, Gamma(w, l): solved to w = 6, by steep() to 60"""
    if kind not in CACHE:
        parts = [(np.linspace(0.01, 0.5, 50), 6, 120.0), (np.linspace(0.525, 2.0, 60), 10, 40.0),
                 (np.linspace(2.05, 6.0, 80), 20, 30.0)]
        ws = [p[0] for p in parts] + [np.geomspace(6.1, 60, 140)]
        rows = [goes_in(kind, *p) for p in parts] + [steep(kind, ws[3], 130)]
        n = rows[3][1].shape[1]
        gam = np.vstack([np.pad(r[1], ((0, 0), (0, n - r[1].shape[1]))) for r in rows])
        CACHE[kind] = np.concatenate(ws), rows[3][0], gam
    return CACHE[kind]


def area(y, x):
    return float(np.trapezoid(y, x))


def room(x):
    """the entropy of a light wave that holds x quanta on the average, in nats"""
    x = np.maximum(x, 1e-300)
    return (1 + x) * np.log1p(x) - x * np.log(x)


def room_f(x):
    x = np.clip(x, 1e-300, 1 - 1e-15)
    return -x * np.log(x) - (1 - x) * np.log1p(-x)


def heat(kind, t, m=0.0):
    """power and entropy for each degree of freedom that a bath at t sends in through the walls, or a hole at t sends
    out: hbar c^2/r_h^2 and 1/(r_h/c).  m, the rest mass, only cuts the energies below it"""
    w, many, gam = table(kind)
    bose = kind != "spinor"
    if m > 0:                                                      # begin exactly at m
        w0 = np.unique(np.concatenate([[m], np.linspace(m, m + 12 * t, 400), w[w > m]]))
        gam = np.stack([np.interp(w0, w, gam[:, j]) for j in range(gam.shape[1])], 1)
        w = w0
    n = 1 / (np.exp(np.minimum(w / t, 700)) + (-1 if bose else 1))
    flow = (many * gam).sum(1) * n * w / (2 * PI)
    ent = (many * (room if bose else room_f)(gam * n[:, None])).sum(1) / (2 * PI)
    return area(flow, w), area(ent, w)


def quanta(kind, t):
    """a quantum's mean energy (over t) and the bits it brings, in a bath at t, of what goes in"""
    w, many, gam = table(kind)
    n = area((many * gam).sum(1) / np.expm1(np.minimum(w / t, 700)), w) / (2 * PI)
    p, s = heat(kind, t)
    return p / n / t, s / n / LN2


def waves():
    """W1's checks: the brane kinds against a black body of radius 2 r_h, the bulk's waves in scalar degrees, and the
    ordinary hole against Page"""
    o = {}
    for k in ("scalar", "spinor", "vector"):
        black = 2 * PI ** 3 / 15 * TH ** 4 * (7 / 8 if k == "spinor" else 1)
        p, s = heat(k, TH)
        o[k] = p / black, s * TH / p
    black = 2 * PI ** 3 / 15 * TH ** 4
    o["bulk"] = sum(heat(k, TH)[0] for k in ("bulk tensor", "bulk vector", "bulk scalar")) / black
    t, w = 1 / (4 * PI), np.concatenate([np.linspace(0.02, 0.4, 39), np.linspace(0.42, 1.8, 70)])
    for k, dof in (("vector", 2), ("spinor", 2), ("axial", 2)):
        many, gam = goes_in(k, w, 7, 250.0, ordinary=True)
        n = 1 / (np.exp(w / t) + (1 if k == "spinor" else -1))
        p = dof * area((many * gam).sum(1) * w * n, w) / (2 * PI)
        s = dof * area((many * (room_f if k == "spinor" else room)(gam * n[:, None])).sum(1), w) / (2 * PI)
        o["page " + k] = p / 4, s * t / p                          # r_h = 2 M
    o["steep"] = []
    for k in ("scalar", "spinor", "vector", "bulk tensor", "bulk vector", "bulk scalar"):
        many, a = steep(k, np.array([6.0]), 20)
        o["steep"].append(abs(float((many * a).sum() / (many * goes_in(k, [6.0], 20, 30.0)[1]).sum()) - 1))
    return o


# ------------------------------------------------------------------ W2: the glow
def hole(bits, ell):
    """r_h (m), the clock (s), the heat (MeV), E5 (J)"""
    rh = (2 * bits * LN2 / PI ** 2 * HB * G / C ** 3 * ell) ** (1 / 3)
    heat_ = HB * C / (2 * PI * rh)
    return {"rh": rh, "clock": rh / C, "heat": heat_ / EV / 1e6, "E": 1.5 * bits * LN2 * heat_,
            "unit": HB * C / rh / EV / 1e6}


def kinds(mev, strong=None):
    """the kinds a hole this hot gives out; strong: 'free' quarks and gluons or 'bound' mesons (None: by the heat)"""
    strong = strong or ("free" if mev > 150 else "bound")
    return LEPTONS + (QUARKS if strong == "free" else MESONS) + HEAVY


def glow(bits, ell, strong=None):
    """W2: power and entropy of the whole glow (r_h units), light's share, and the share with rest mass"""
    h = hole(bits, ell)
    p, s, lit, heavy = 0.0, 0.0, 0.0, 0.0
    for name, kind, dof, m in kinds(h["heat"], strong):
        if m / h["heat"] > 40:
            continue
        a, b = heat(kind, TH, m / h["unit"])
        p, s = p + dof * a, s + dof * b
        lit += dof * a if name == "light" else 0
        heavy += dof * a if name not in ("light", "gluons") else 0
    for k in ("bulk tensor", "bulk vector", "bulk scalar"):
        a, b = heat(k, TH)
        p, s = p + a, s + b
    return {"p": p, "s": s, "light": lit / p, "massive": heavy / p}


def pions():
    """W2b: pions with their mass in the wave equation, against the cut, at a body's heat and the largest l"""
    m = 139.57 / hole(BODY, TOP)["unit"]
    w = m + np.concatenate([np.geomspace(0.004, 0.3, 40), np.linspace(0.33, 2.4, 60)])
    many, gam = goes_in("scalar", w, 9, 90.0, m=m)
    true = area((many * gam).sum(1) * w / np.expm1(w / TH), w) / (2 * PI)
    return heat("scalar", TH, m)[0] / true


# ------------------------------------------------------------------ W3, W4: the write
def bath(power, carriers, dof):
    """the heat T_in (over T_H) at which these carriers bring in this power, and the entropy they bring"""
    lo, hi = TH / 30, 6.0
    for _ in range(50):
        mid = math.sqrt(lo * hi)
        got = sum(d * heat(k, mid)[0] for k, d in zip(carriers, dof))
        lo, hi = (mid, hi) if got < power else (lo, mid)
    t = TH if MUT.get("own heat") else math.sqrt(lo * hi)
    assert t < 5, "too hot for the table of waves"
    return t / TH, sum(d * heat(k, t)[1] for k, d in zip(carriers, dof))


def no_echo(power, dof=2, thin=1):
    """W3: the most light can bring in at this power and leave nothing of itself outside.  Waves of which more than half
    goes in; n in each from d/dn [g(Gamma n) - g((1 - Gamma) n)] = b w Gamma"""
    w, many, gam = table("vector")
    w, gam = w[::thin], gam[::thin]
    use = gam > 0.5
    ww, gg = np.broadcast_to(w[:, None], gam.shape)[use], np.minimum(gam[use], 1 - 1e-12)

    def fill(b):
        lo, hi = np.full(ww.shape, 1e-12), np.full(ww.shape, 1e6)
        for _ in range(60):
            n = np.sqrt(lo * hi)
            gain = gg * np.log1p(1 / (gg * n)) - (1 - gg) * np.log1p(1 / ((1 - gg) * n)) - b * ww * gg
            lo, hi = np.where(gain > 0, n, lo), np.where(gain > 0, hi, n)
        return np.sqrt(lo * hi)

    def total(v):
        full = np.zeros(gam.shape)
        full[use] = v
        return dof * area((many * full).sum(1), w) / (2 * PI)
    lo, hi = 0.05, 60.0
    for _ in range(32):
        b = math.sqrt(lo * hi)
        lo, hi = (b, hi) if total(ww * gg * fill(b)) > power else (lo, b)
    n = fill(math.sqrt(lo * hi))
    return total(room(gg * n) - room((1 - gg) * n))


def write(bits, ell, strong=None):
    """W3, W4: every time in the hole's clocks and in seconds"""
    h, g = hole(bits, ell), glow(bits, ell, strong)
    out = g["p"] * (g["light"] if MUT.get("light glows alone") else 1.0)
    t, s = bath(out, ("vector",), (2,))
    waves_ = ("vector", "bulk tensor", "bulk vector", "bulk scalar")
    tb, sb = bath(out, waves_, (2, 1, 1, 1))
    tg, sg = bath(out, ("vector",), (18,))
    need = bits * LN2
    clocks = {"record": record(bits), "floor": need / g["s"], "light": need / s, "no echo": need / no_echo(out),
              "with bulk": need / sb, "with gluons": need / sg}
    return {"hole": h, "glow": g, "T_in": t, "T_bulk": tb, "T_gluons": tg, "clocks": clocks,
            "s": {k: v * h["clock"] for k, v in clocks.items()}, "energy": out / s / (1.5 * TH),
            "each": quanta("vector", t * TH), "watts": g["p"] * HB * C ** 2 / h["rh"] ** 2}


def record(bits):
    """W0: passage_est Q4's write in clocks, 45 N ln2/(g gamma), from hold_small's own numbers"""
    if "hs" not in CACHE:
        spec = importlib.util.spec_from_file_location("wm_hs", os.path.join(LEMMAS, "hold_small.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        CACHE["hs"] = mod.GREY_SPIN, mod.GRAV_BULK_DOF
    return 45 * bits * LN2 / sum(n * g for n, g in CACHE["hs"][0].values())


# ------------------------------------------------------------------ W5: the lines
def lines(count=25000, bits=BODY, ell=TOP):
    """W5: for 1 and 12 channels a step: the write with electrons in along the lines, as 684 had it, and with light in
    and electrons out.  Then the guided light: how many waves l the lines' field lets through with no wall"""
    h, rest = hole(bits, ell), glow(bits, ell)
    field = count / 2                                              # e B r_h^2/hbar at the edge
    me = 0.511 / h["unit"]
    push = 2 * ALPHA * field / PI                                  # (the light's own mass in the lines)^2, r_h = 1
    eps = push / (6 * me * me)
    top = 0
    while (top + 1) * (top + 2) / eps < 2 * me * me:               # half of the 4 m^2 at which pairs begin
        top += 1
    free = top * (top + 2)
    o = {"field": count * 2 * PI * HB / EV / (4 * PI * h["rh"] ** 2), "eps": eps, "top": top, "free": free,
         "wide": math.sqrt(push), "W": math.sqrt(field) * h["unit"] / 80369.0}
    need = bits * LN2
    for k in (1, 12):
        p = k * count * PI / 12 * TH ** 2
        whole = p + rest["p"]
        t, s = bath(whole, ("vector",), (2,))
        one = bath(whole, ("vector",), (1,))[1]
        sw = no_echo(whole, dof=1)

        def guided(x):                                             # the first waves of one kind open, the rest as before
            w, many, gam = table("vector")
            n = 1 / np.expm1(np.minimum(w / x, 700))
            low = (many * gam)[:, :top].sum(1) * n * w
            ent = (many * room(gam * n[:, None]))[:, :top].sum(1)
            a, b = heat("vector", x)
            return (2 * a - area(low, w) / (2 * PI) + free * PI * x * x / 12,
                    2 * b - area(ent, w) / (2 * PI) + free * PI * x / 6)
        lo, hi = TH, 6.0
        for _ in range(40):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if guided(mid)[0] < whole else (lo, mid)
        o[k] = {"electrons": need / (2 * p / TH) * h["clock"], "light": need / s * h["clock"], "T_in": t,
                "one half": need / one * h["clock"], "no echo": need / sw * h["clock"],
                "guided": need / guided(lo)[1] * h["clock"], "energy": whole / s / (1.5 * TH),
                "watts": whole * HB * C ** 2 / h["rh"] ** 2, "glow bits": (2 * p / TH + rest["s"]) / s,
                "floor": need / (2 * p / TH + rest["s"]) * h["clock"]}
    return o


# ------------------------------------------------------------------ W6 to W8
def moves(w, bits):
    """W6: the face's flutter over the write by passage_est Q6's rule, in bits, at the start and with its growth; the
    match in power it asks, the record's 1/N beside its E5/2 sent in; and what the hold asks beside the record's"""
    x = w["energy"]                                                # e-folds: the write over two lives
    each = 3 * 1.0823232 / 1.2020569
    kick = math.sqrt(w["energy"] * 1.5 * bits * LN2 * each * (1 + w["T_in"])) / LN2
    return {"x": x, "bits": kick, "grown": kick * math.sqrt(math.expm1(2 * x) / (2 * x)),
            "match": 0.5 / x / bits, "asks": math.log(w["clocks"]["light"] / w["clocks"]["record"])}


def cold(share=1e-3):
    """W6: how cold a hole must be for less than this share of its glow to be electrons, and its README, at the largest
    l.  The neutrinos stay"""
    lit = 2 * heat("vector", TH)[0]
    lo, hi = 1.0, 60.0
    for _ in range(50):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 4 * heat("spinor", TH, x * TH)[0] > share * lit else (lo, x)
    mev = 0.511 / hi
    return mev, BODY * (hole(BODY, TOP)["heat"] / mev) ** 3


def arrives(w):
    """W7: the chance that a light quantum on its way in makes a pair with another, a^2 L N/(2 w^2) with N the quanta a
    clock; how many are within one femtometre at once; and a rough chance to turn into quarks there, 5e-5 fm^2 of
    cross-section over a disc of 1.8 fm"""
    h, energy = w["hole"], w["each"][0] * w["T_in"] * TH
    rate = w["glow"]["p"] / energy
    log = math.log(max((energy * h["unit"] / 0.511) ** 2, 3))
    crowd = rate * 1e-15 / h["rh"]
    return rate * ALPHA ** 2 * log / (2 * energy ** 2), crowd, crowd * 5e-5 / (PI * 1.8 ** 2) if h["rh"] < 1e-16 else 0.0


def large():
    """W8: the heat (eV) of the four-dimensional hole as wide as l at its largest, and of the widest, 8.87 mm; its write
    with the light and the gravity waves it gives out itself, in clocks of GM/c^3 for each bit"""
    a = [HB * C / (4 * PI * r) / EV for r in (TOP, 8.87e-3)]
    o = waves() if "w" not in CACHE else CACHE["w"]
    s = sum(o["page " + k][0] * o["page " + k][1] for k in ("vector", "axial")) * 8 * PI     # entropy over 1/M
    black = (PI ** 2 / 120) / (8 * PI) ** 4 * 4 * 27 * PI                                 # for each degree, over M^2
    rate = 27 / (491520 * PI)                                      # the record's (passage_est, face2_open)
    return a, LN2 / s, rate / black, [3 * LN2 / (32 * PI * 108.75 * x) for x in (rate, black)]


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def compute(live=True):
    CACHE["w"] = waves()
    o = {"words": all(" ".join(w.split()) in _item(n) for n, w in WORDS), "waves": CACHE["w"], "cases": {}}
    for name, bits in (("example", EXAMPLE), ("body", BODY)):
        for at, ell in (("0.667 nm", LOW), ("top", TOP)):
            o["cases"][name, at] = write(bits, ell)
    if live:
        o["cases"]["body", "50 nm"] = write(BODY, 5e-8)
        o["cases"]["body", "top, quarks"] = write(BODY, TOP, "free")
        o["pions"], o["lines"], o["cold"], o["large"] = pions(), lines(), cold(), large()
    o["moves"] = {k: moves(v, EXAMPLE if k[0] == "example" else BODY) for k, v in o["cases"].items()}
    o["arrives"] = {k: arrives(v) for k, v in o["cases"].items()}
    return o


def clock(s):
    for size, unit in ((86400.0, "days"), (3600.0, "h"), (60.0, "min")):
        if s >= size:
            return "%.3g %s" % (s / size, unit)
    return "%.3g s" % s


def checks(o):
    r = [("W0", "read", "M's words at 386, 418, 491 and 680", o["words"])]
    c = o["cases"]
    e, low, top = c["example", "top"], c["body", "0.667 nm"], c["body", "top"]
    was = [x["s"]["record"] for x in (low, top)]
    r.append(("W0", "computed", "the record's write found again: %.3g clocks at the example, %.4g s and %.4g s for a "
              "body" % (e["clocks"]["record"], *was), "%.3g" % e["clocks"]["record"] == "8.63e+14"
              and abs(was[0] / 1582 - 1) < 2e-3 and abs(was[1] / 39786 - 1) < 2e-3))
    w = o["waves"]
    a = [w[k][0] for k in ("scalar", "spinor", "vector")]
    r.append(("W1", "computed, numerical", "what goes in, over a black body 2 r_h in radius: spin 0 %.3f, spin 1/2 "
              "%.3f, light %.3f (the record's 1.003, 0.999, 0.687); the bulk's gravity waves %.3f of one spin-0 kind "
              "(the record has 0.61, READ)" % (*a, w["bulk"]),
              max(abs(x - y) for x, y in zip(a, (1.003, 0.999, 0.687))) < 5e-3 and 0.55 < w["bulk"] < 0.65))
    a = [w["page " + k] for k in ("vector", "spinor", "axial")]
    r.append(("W1", "computed, against print", "the ordinary hole: light %.3e, one neutrino kind %.3e, gravity %.2e "
              "over M^2 (Page 3.36e-5, 8.18e-5, 3.84e-6); entropy over E/T %.3f, %.3f, %.3f (1.500, 1.639, 1.348)" % (
                  *[x[0] for x in a], *[x[1] for x in a]),
              all(abs(x[0] / y - 1) < 0.01 and abs(x[1] - z) < 0.005 for x, y, z in zip(
                  a, (3.3638e-5, 8.183e-5, 3.84e-6), (1.5003, 1.6391, 1.3481)))))
    r.append(("W1", "computed", "where the rule for fast waves takes over it is off by %.1e of their number at most "
              "on our plane, and %.1e in the bulk" % (max(w["steep"][:3]), max(w["steep"][3:])),
              max(w["steep"][:3]) < 0.01 and max(w["steep"][3:]) < 0.1))
    for k, v in c.items():
        q, s, n = v["glow"], v["s"], v["clocks"]
        four = ("record", "floor", "light", "no echo")
        r.append(("W3", "computed", "%s, %s: heat %.3g MeV, light %.3f of the glow, rest mass %.3f.  Light comes in at "
                  "%.2f of the hole's heat, %.2f E5 in all, %.1e W, %.1f bits a quantum" % (
                      *k, v["hole"]["heat"], q["light"], q["massive"], v["T_in"], v["energy"], v["watts"], v["each"][1]),
                  1.3 < v["T_in"] < 3.3 and 5 < v["each"][1] < 8))
        r.append(("W3", "computed", "%s, %s: the write, record %s; floor %s; light %s; no echo %s; in clocks %.3g, "
                  "%.3g, %.3g, %.3g" % (*k, *[clock(s[x]) for x in four], *[n[x] for x in four]),
                  s["floor"] < s["light"] < s["no echo"] < 1.6 * s["light"] and 1.3 < s["light"] / s["floor"] < 3.6))
        r.append(("W4", "computed", "%s, %s: with the bulk's waves beside the light %s (at %.2f); with free gluons %s "
                  "(at %.2f)" % (*k, clock(s["with bulk"]), v["T_bulk"], clock(s["with gluons"]), v["T_gluons"]),
                  s["floor"] < s["with bulk"] < s["light"] and s["with gluons"] < s["light"]))
    a = [[x["s"][p] / x["s"][q] for x in (e, low, top)] for p, q in (("light", "floor"), ("light", "record"),
                                                                    ("no echo", "light"))]
    r.append(("W3", "computed", "light over the floor: example %.2f, body %.2f at the least l and %.2f at the top; over "
              "the record's figure %.2f, %.2f, %.2f; no echo over light %.2f, %.2f, %.2f" % tuple(sum(a, [])),
              1.5 < a[0][2] < 2.0 and 2.4 < a[1][0] < 3.0))
    m = o["moves"]
    for k, v in m.items():
        r.append(("W6", "computed", "%s, %s: the face flutters by %.2g bits, %.2g grown over %.2f of two lives; match "
                  "%.2g; the hold asks %+.1f more" % (*k, v["bits"], v["grown"], v["x"], v["match"], v["asks"]),
                  v["x"] < 2 and v["bits"] > 0))
    r.append(("W6", "computed", "the example's flutter is %.1f times the record's 1.3e8 bits" % (
        m["example", "top"]["bits"] / 1.27e8), 1.5 < m["example", "top"]["bits"] / 1.27e8 < 3))
    for k, v in o["arrives"].items():
        r.append(("W7", "estimate", "%s, %s: on its way in a quantum makes a pair with chance %.0e; %.2g of them "
                  "within a femtometre at once, a rough chance of %.0e to turn into quarks there" % (*k, *v),
                  v[0] < 1e-2))
    if "lines" not in o:
        return r
    r.append(("W2", "computed", "the cut at the rest mass gives pions %.2f of what their own waves give" % o["pions"],
              0.8 < o["pions"] < 1.25))
    q = o["lines"]
    for k in (1, 12):
        v = q[k]
        r.append(("W5", "estimate", "25,000 charges, %d channels a step: electrons in %s; light in %s at %.1f of the "
                  "hole's heat, %s with one half of it, %s with that half and no echo, %s with the guided waves" % (
                      k, clock(v["electrons"]), clock(v["light"]), v["T_in"], clock(v["one half"]), clock(v["no echo"]),
                      clock(v["guided"])),
                  3 < v["electrons"] < 45 and v["guided"] < v["light"] < v["one half"] < v["no echo"]
                  and 10 < v["light"] / v["electrons"] < 50))
        r.append(("W5", "estimate", "the same: %.1f E5 sent in, %.1e W; the glow takes %.0f times N ln2 out" % (
            v["energy"], v["watts"], v["glow bits"]), v["energy"] > 5))
    r.append(("W5", "estimate", "at the hole's edge %.1e T, %.2f of the W's; the vacuum is %.1e times easier along the "
              "lines, so light waves up to l = %d meet no wall there: %d channels, beside the electrons' 25,000; the "
              "light's own mass across the lines %.1f hbar c/r_h" % tuple(q[k] for k in (
                  "field", "W", "eps", "top", "free", "wide")), 0.3 < q["W"] < 1 and 2 < q["top"] < q["wide"]))
    r.append(("W6", "computed", "if no electron may come out either (under 1/1000 of the light), the hole must be under "
              "%.3f MeV: a README of %.1e bits, a body's times %.0e" % (*o["cold"], o["cold"][1] / BODY),
              o["cold"][1] > 1e36))
    (hot, cool), per, slip, was = o["large"]
    r.append(("W8", "computed", "the large end: a hole l wide is at %.1e eV, the widest at %.1e eV; its own light and "
              "gravity waves write a README in %.0f N clocks of GM/c^3" % (hot, cool, per),
              hot < 0.01 and 100 < per < 1000))
    r.append(("W8", "computed", "the record's 108.75 kinds give %.1f N there, or %.2f N with the rate put right: "
              "27/(491520 pi) is %.2f of a black body's" % (*was, slip), abs(slip - 0.25) < 1e-12))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """light sent in at the hole's own heat (its share of the glow, and the hole shrinks); a hole that glows in light
    alone.  Both have to fail"""
    caught = 0
    for m in ("own heat", "light glows alone"):
        MUT[m] = True
        bad = [x[0] for x in checks(compute(live=False)) if not x[3]]
        MUT.clear()
        caught += bool(bad)
        print("  [%s] %s: %s" % ("caught" if bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/2" % caught)
    return caught == 2


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
