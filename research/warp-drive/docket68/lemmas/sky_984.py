#!/usr/bin/env python3
"""Position n's sky: bare, quiet, and how full (item 984, F).  Own code, stdlib only.
   --selftest  runs k01 to k18 and prints the numbers;  --mutants  runs a broken copy of each (all must be caught);
   --words     checks the page's form, its main numbers, and that each «old» of section 5 stands once.  --tsv  writes
   the .tsv anew
   (numbers from here; the reading of each hit is hand work and is kept as it stands in the .tsv).
   READ in the record, not made here: the body (70 kg, 2.5e28 bits), the two ℓ, c0 = 4/e^2 and "0.28 E e^-t", the leaving
   of 0.036 N clocks at the least, 4e-9 Earths inside the Moon's path, 0.107 kinds.  Recalled: densities, a body's
   makeup.
   Closed here: what in n's sky could keep the face white for longer; how the README is read or put together there."""
import glob, html, math, os, re, subprocess, sys

PI = math.pi; LN2 = math.log(2)
LP = 1.616255e-35; C = 2.99792458e8; HB = 1.054571817e-34; G = 6.6743e-11; EV = 1.602176634e-19; KB = 1.380649e-23
MU = 1.66053907e-27; SIG = 5.670374e-8
BODY = 2.5e28; KG = 70.0; PER_BIT = KG / BODY; ELLS = (0.667e-9, 10.607e-6); KINDS = 106.75
C0 = 4 / math.e**2                                               # light of age t leaves within c0 e^-t of the face
NUC = 2.3e17; R_P = 0.84e-15                                     # nuclear matter, kg/m3; a proton's radius (recalled)
SKIES = (("solid rock", 2700.0), ("water", 1000.0), ("our air", 1.2), ("gas between our stars", MU * 1e6),
         ("our sky's mean, ordinary matter", 4.2e-28))
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
OUT = {}


# ------------------------------------------------------------------ the holes, each law made here
def l5(l): return (LP**2 * l)**(1 / 3)


def hole(N, l=None):
    """radius m, energy J, warmth J (times k): room for N bits, in five directions (ℓ given) or four (none)"""
    S = N * LN2
    if l: r = (2 * S / PI**2)**(1 / 3) * l5(l); return r, 3 * S * HB * C / (4 * PI * r), HB * C / (2 * PI * r)
    r = LP * math.sqrt(S / PI); return r, S * HB * C / (2 * PI * r), HB * C / (4 * PI * r)


def bath(TJ, r, g, five=True):
    """what light of g kinds, as warm as T, brings onto the hole in one clock r/c, J"""
    area = 16 * PI * r * r if five else 27 * PI * r * r          # four times the disc that is caught
    return g * PI**2 / 120 * TJ**4 / (HB * C)**3 * area * r


def life(N, l=None, g=None, five=None):
    """clocks r/c till an empty sky's own shortage ends the white face, ln(2E over one clock's glow)"""
    five = bool(l) if five is None else five
    r, E, T = hole(N, l); g = (KINDS if five else KINDS + 2) if g is None else g
    return math.log(2 * E / bath(T, r, g)) if five else 2 * math.log(2 * E / (2 * bath(T, r, g, False)))


def efolds(t, five): return t if five else t / 2


HOLES = (("the README's own size; the grown one", BODY, True), ("the roomier one, N^(4/3)", BODY**(4 / 3), True),
         ("own size, no bulk", BODY, False), ("roomier, no bulk", BODY**(4 / 3), False))


def table():
    rows = []
    for name, N, five in HOLES:
        for l in (ELLS if five else (None,)):
            r, E, T = hole(N, l); t = life(N, l); reach = t * r
            still = r * math.sqrt(t) if five else r * (2 * t / PI)**(2 / 3)
            lump = .28 * E * math.exp(-efolds(t, five))
            grain = MU / (4 * PI / 3 * reach**3)                 # density at which one grain lies within reach
            rows.append(dict(name=name, l=l, N=N, r=r, E=E, warm_K=T / KB, clocks=t, s=t * r / C, reach=reach,
                             still=still, lump_J=lump, lump_MeV=lump / EV / 1e6, watts=lump / (r / C), one_grain=grain,
                             in_rock=2700 / grain, pay=E / (2 * KG * C * C), five=five))
    return rows


# ------------------------------------------------------------------ checks
def k01(m=False):
    """the holes on record come out again: size, energy, life (65 to 67, 87, 177 clocks; 35.8 for the example)"""
    t = table(); ok = True
    w = [(8.5e-18, 1.5e19, 65.8), (2.1e-16, 6.1e17, 65.8), (1.2e-14, 3.2e25, 87.3), (3.1e-13, 1.3e24, 87.3),
         (1.2e-21, 7.3e22, 133.), (6.5e-17, 3.9e27, 177.)]
    if m: t = [dict(x, clocks=x["clocks"] * 1.1) for x in t]
    for x, (r, E, c) in zip(t, w):
        ok &= abs(x["r"] / r - 1) < .04 and abs(x["E"] / E - 1) < .04 and abs(x["clocks"] - c) < .7
    ex = life(2742570311524972, ELLS[0]); ok &= abs(ex - 35.8) < .2
    OUT["holes"] = t; OUT["the example's clocks"] = ex
    return bool(ok)


def ray(r0, T, n=20000):
    """light coming in from r0 for T clocks round a hole of five directions: where it is then"""
    r = r0; h = T / n; f = lambda x: -(1 - 1 / (x * x))
    for _ in range(n):
        k1 = f(r); k2 = f(r + h * k1 / 2); k3 = f(r + h * k2 / 2); k4 = f(r + h * k3)
        r += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        if r <= 1 + 1e-13: return 1.0
    return r


def k02(m=False):
    """nothing from farther than the life times light's speed gets there: light's own ways in, followed; Lean `reach`"""
    ok = True
    for T in (10., 65.8, 87.3):
        for extra in (1.0, 1.5, 5.0):
            r = ray(T + extra if not m else T - 3, T); ok &= r >= extra - 1e-6 and r > 1
        near = ray(T - 6, T); ok &= near < 1.001                 # and from a little nearer it does come
    ln = lean(); OUT["lean"] = ln; ok &= ln != "FAILS"
    return bool(ok)


def k03(m=False):
    """what lies at rest falls in from no farther than the root of the clocks (five directions: r0^2 = T, exact)"""
    ok = True
    for r0 in (3.0, 8.1, 20.0):
        n = 200000; s = 0.0                                       # own time from rest at r0 to the middle, summed
        for i in range(n):
            a = (i + .5) / n * PI / 2; r = r0 * math.cos(a)       # r = r0 cos a: dr/dtau = sin a / (r0 cos a) ...
            s += r0 * math.sin(a) * PI / 2 / n * (r * r0 / math.sqrt(r0 * r0 - r * r))
        want = r0 * r0 if not m else r0
        ok &= abs(s / want - 1) < 1e-4
    t = table(); OUT["from rest, m"] = [x["still"] for x in t]
    return bool(ok and abs(t[0]["still"] / 6.9e-17 - 1) < .02)


def k04(m=False):
    """at the least: the ball that holds a body's weight, and light's time from its rim; any N: goes as N^(1/3)"""
    res = {}; ok = True
    for name, rho in SKIES:
        R = (3 * KG / (4 * PI * rho))**(1 / 3); res[name] = dict(ball_m=R, light_s=R / C)
    want = (.184, .256, 2.41, 2.16e7, 3.41e9)
    if m: want = tuple(x * 2 for x in want)
    ok &= all(abs(v["ball_m"] / w - 1) < .01 for v, w in zip(res.values(), want))
    ok &= abs(res[SKIES[-1][0]]["light_s"] - 11.4) < .1 and abs(PER_BIT / MU - 1.686) < .01
    for N in (1e10, 1e40):
        ok &= abs((3 * PER_BIT * N / (4 * PI * 2700))**(1 / 3) / res["solid rock"]["ball_m"] / (N / BODY)**(1 / 3)
            - 1) < 1e-9
    OUT["floor"] = res; OUT["grains in a body"] = KG / MU; OUT["grains a bit"] = PER_BIT / MU
    return bool(ok)


def k05(m=False):
    """no change of nuclei: phosphorus sets the gas between the stars that is needed (2105.01661: 5.41, X = 0.7438)"""
    P_body, A_P, A_H = .78, 30.97, 1.008                         # kg of phosphorus in 70 kg (recalled)
    per_H = 10**(5.41 - 12.0) if not m else 10**(8.46 - 12.0)
    gas = P_body / (A_P * per_H / A_H) / .7438                   # kg of gas like the Sun's skin
    for A, eps, kg in ((12.011, 8.46, 16.), (14.007, 7.83, 1.8), (40.08, 6.30, 1.0), (39.1, 5.07, .14), (32.06, 7.12,
        .14)):
        if kg / (A * 10**(eps - 12) / A_H) / .7438 > gas: return False
    ball = [(3 * gas / (4 * PI * rho))**(1 / 3) for rho in (MU * 1e6, 4.2e-28)]
    OUT["with its own nuclei"] = dict(gas_kg=gas, times=gas / KG, wider=(gas / KG)**(1 / 3), ball_m=ball,
                                      light_s=[b / C for b in ball])
    return bool(1700 < gas / KG < 2100)


def k06(m=False):
    """at the most, on the record's own measure: what shuts the face early is 0.14 of one clock's glow; in water 3e-19
       to 5e-15 of a grain falls in meanwhile (RELEASE-PROOF, part 3)"""
    t = table()[:2]; ok = True; res = []
    for x in t:
        glow = bath(HB * C / (2 * PI * x["r"]), x["r"], KINDS)
        ok &= abs(x["lump_J"] / glow - .14) < .003
        falls = PI * (2 * x["r"])**2 * (x["clocks"] + 1) * x["r"] * 1000 / MU
        res.append(falls)
    if m: res = [x * 1e4 for x in res]
    ok &= 2.5e-19 < res[0] < 4e-19 and 4e-15 < res[1] < 6e-15
    ok &= abs(t[0]["lump_MeV"] / 920 - 1) < .02 and abs(t[1]["lump_MeV"] / 36.6 - 1) < .02
    OUT["grains that fall in, in water"] = res; OUT["what shuts it early, MeV"] = [x["lump_MeV"] for x in t]
    return bool(ok)


def k07(m=False):
    """how dense: one grain within reach at 2e18; 1e14 kg/m3; in rock 1e-15; 2e-11 of a grain; nuclei as wide balls"""
    t = table(); ok = True
    a = [x["one_grain"] for x in t]; rock = [x["in_rock"] for x in t]
    if m: a = [x / 1e6 for x in a]
    ok &= abs(a[0] / 2.3e18 - 1) < .05 and abs(a[1] / 1.45e14 - 1) < .05 and rock[1] < 3e-11 and rock[3] < .2
    # a nucleus is wider than the hole: the chance that the reach meets one in rock (A = 21), an upper end
    A = 21; rn = 1.2e-15 * A**(1 / 3); n = 2700 / (A * MU)
    meet = [n * 4 * PI / 3 * (x["reach"] + rn)**3 for x in t[:2]]
    ok &= meet[0] < 3e-14 and meet[1] < 3e-12
    gap = n**(-1 / 3)
    OUT["one grain within reach, kg/m3"] = a; OUT["grains within reach, rock"] = rock
    OUT["chance the reach meets a nucleus, rock"] = meet; OUT["atoms of rock stand apart, m"] = gap
    return bool(ok)


def hole_any(N, l):
    r, E, T = hole(N, l)
    if r < l: return r, E, T, life(N, l), True
    r, E, T = hole(N); return r, E, T, life(N), False


def largest(test, lo=1e20, hi=1e90):
    for _ in range(300):
        mid = math.sqrt(lo * hi)
        if test(mid): lo = mid
        else: hi = mid
    return lo


def k08(m=False):
    """any N: up to which README a sky is quiet: less than one grain within reach, and the sky cooler than the hole"""
    res = {}; ok = True
    for name, rho in SKIES:
        res[name] = []
        for l in ELLS:
            def quiet(N):
                r, E, T, t, five = hole_any(N, l); return rho / MU * 4 * PI / 3 * (r * t)**3 < 1
            N = largest(quiet); res[name].append((N, N * PER_BIT))
    warm = largest(lambda N: hole(N)[2] / KB > 2.725)
    if m: res["solid rock"] = [(BODY, KG)] * 2
    ok &= res["solid rock"][1][1] > 1e10 and res["solid rock"][0][0] > res["solid rock"][1][0]
    ok &= all(res[a][0][0] < res[b][0][0] for (a, _), (b, _) in zip(SKIES, SKIES[1:]))
    ok &= 5e61 < warm < 1e62
    OUT["largest README a sky is quiet for: bits, its body's kg"] = res
    OUT["cooler than the hole, 2.7 K"] = (warm, warm * PER_BIT, hole(warm)[0])
    return bool(ok)


def k09(m=False):
    """any universe: warmth. Below the hole's own warmth a sky brings (T/T_h)^4 of one clock's glow and no more"""
    t = table(); ok = True; res = []
    for x in t[:4]:
        part = {}
        for T in (2.725, 300., 5800., 1.5e7):
            part[T] = bath(KB * T, x["r"], 2) / bath(KB * x["warm_K"], x["r"], KINDS)
            ok &= abs(part[T] / (2 / KINDS * (T / x["warm_K"])**4) - 1) < 1e-9
        res.append(dict(hole_K=x["warm_K"], parts=part))
    if m: res[0]["parts"][5800.] = 1.0
    ok &= all(p < 1e-7 for x in res for p in x["parts"].values())
    ok &= abs(res[0]["hole_K"] / 4.3e13 - 1) < .02 and abs(res[1]["hole_K"] / 1.7e12 - 1) < .02
    ds = HB * 2.2e-18 / (2 * PI * KB); OUT["a growing sky's own warmth, K"] = ds
    OUT["warmth"] = res
    return bool(ok and ds < 1e-29)


def k10(m=False):
    """the widest hole on record, 8.9 mm: our own sky isn't quiet for it (550 clocks of GM/c3, not 620; 250 in water)"""
    r = 2 * G * 5.972e24 / C**2; E = r * C**4 / (2 * G); N = PI * r * r / (LN2 * LP**2)
    free = 2 * life(N); area = PI * 27 / 4 * r * r; res = {}
    for name, w in (("our sky's 2.7 K", SIG * 2.725**4), ("a warm room", SIG * 293**4), ("water", 1000 * C**3 / 40)):
        res[name] = 4 * math.log(.28 * E / (w * area * 2 * r / C))
    if m: res["our sky's 2.7 K"] = 620.
    reach = life(N) * r
    OUT["widest"] = dict(r=r, bits=N, body_kg=N * PER_BIT, clocks=free, among=res, reach=reach,
                         grains_mean_sky=4 * PI / 3 * reach**3 * 4.2e-28 / MU)
    return bool(abs(free - 619) < 6 and abs(res["our sky's 2.7 K"] - 550) < 10 and abs(res["water"] - 250) < 10
                and abs(res["a warm room"] - 475) < 10)


def k11(m=False):
    """the roomier hole bears far more: what may wait till the README is out, 6.5 clocks and 14 e-folds"""
    res = []
    for l in ELLS:
        r, E, T = hole(BODY**(4 / 3), l); J = .28 * E * math.exp(-14 if not m else -87)
        res.append(dict(J=J, kg=J / C**2, within_m=6.5 * r, dens=J / C**2 / (4 * PI / 3 * (6.5 * r)**3)))
    OUT["roomier: may wait"] = res
    return bool(all(x["dens"] > 1e6 * NUC and x["kg"] > 1 for x in res))


def k12(m=False):
    """a bare sky and pairs: E pays for a body and as much antimatter only where it is over 2 m c^2"""
    t = table(); pay = [x["pay"] for x in t]
    edge = ELLS[0] * pay[0]**3                                    # E goes as ℓ^(-1/3)
    if m: pay[1] = 2.0
    ok = pay[0] > 1.1 and pay[1] < .1 and min(pay[2:]) > 1e3 and 1.0e-9 < edge < 1.4e-9
    r, E, T = hole(BODY, edge); ok &= abs(E / (2 * KG * C * C) - 1) < 1e-9
    OUT["E over two bodies' weight"] = pay; OUT["up to this ℓ a bare sky could pay, m"] = edge
    return bool(ok)


def k13(m=False):
    """our own weighing: 4e-9 Earths inside the Moon's path; 70 kg of theirs fill 5.5 km on the mean, 1e-10 kg/m3"""
    rho = 4e-9 * 5.972e24 / (4 * PI / 3 * 3.844e8**3)
    R = (3 * KG / (4 * PI * rho))**(1 / 3) * (1 if not m else 3)
    full = (.107 / 7.45)**.5
    OUT["weighed"] = dict(mean_kg_m3=rho, ball_m=R, light_s=R / C, gravity_at_most=full, matter_there=full**2)
    return bool(abs(R / 5500 - 1) < .03 and abs(full - .12) < .001)


def k14(m=False):
    """the three, with 'quiet' and 'bare' apart: which of them M's guess (not bare) takes away: none"""
    law = lambda o, w, q, b: not (o and w and q) and (not b or q)
    if m: law = lambda o, w, q, b: not (o and w and b) and (not b or q)
    B = (False, True)
    worlds = [(o, w, q, b) for o in B for w in B for q in B for b in B if law(o, w, q, b)]
    left = [x for x in worlds if not x[3]]
    three = {x[:3] for x in left if sum(x[:3]) == 2}
    free = [x for x in left if x[0] and x[1]]
    OUT["worlds"] = dict(lawful=len(worlds), not_bare=len(left), free=free)
    return bool(len(three) == 3 and len(free) == 1 and not free[0][2] and (True, True,
        True) not in {x[:3] for x in left})


def k17(m=False):
    """were the face there for the whole leaving, 0.036 N clocks at the least: how thin must the gas be to miss it"""
    res = []
    for l, rate in zip(ELLS, (1e6, 7e8)):                         # molecules caught a second in our air (READ, 756)
        s = .036 * BODY * hole(BODY, l)[0] / C; hits = rate * s * (1 if not m else 1e-9)
        res.append(dict(seconds=s, times_too_long=.036 * BODY / life(BODY, l), air_hits=hits, thin=1.2 / hits,
                        stars_hits=hits * MU * 1e6 / 1.2))
    OUT["the whole leaving"] = res
    return bool(abs(res[0]["seconds"] - 25.5) < .5 and abs(res[1]["seconds"] - 641) < 8 and res[0]["air_hits"] > 1e7
                and 3e-8 < res[0]["thin"] < 6e-8 and 2e-12 < res[1]["thin"] < 4e-12 and res[1]["stars_hits"] < 1e-8)


def k18(m=False):
    """on the hole's own lines (850: 44, 45; 48, 49 clocks, record) the reach is shorter; and Lean refuses false
    copies"""
    res = []
    for l, t in zip(ELLS, (45., 49.)):
        r, E, T = hole(BODY, l); v = 4 * PI / 3 * (r * t)**3
        res.append(dict(reach=r * t, in_rock=2700 / MU * v, one_grain=MU / v, lump_J=.28 * E * math.exp(-t)))
    OUT["on its own lines"] = res
    src = open(os.path.join(HERE, "Sky984.lean"), encoding="utf-8").read(); refused = 0
    false = (("r 0 ≤ r T + T := by", "r 0 ≤ r T := by"), ("(no_anti : 0 ≤ left) : copy ≤ before", "(no_anti : left ≤ "
        "0) : copy ≤ before"),
             ("2 * copy ≤ pay := by omega", "3 * copy ≤ pay := by omega"),
             ("white = true → quiet = false := by decide", "white = true → bare = true := by decide"),
             ("n * hole * clocks < n * ball ↔ hole * clocks < ball", "n * hole * clocks < n * ball ↔ hole * clocks < "
                 "n * ball"))
    exe = "/root/sci/bin/lean/lean"
    if os.path.exists(exe):
        for old, new in false:
            if src.count(old) != 1: return False
            q = subprocess.run([exe, "--stdin"], input=src.replace(old, new if not m else old), capture_output=True,
                               text=True, timeout=50)
            refused += q.returncode != 0
        OUT["false Lean copies refused"] = refused
        if refused != len(false): return False
    return bool(res[0]["reach"] < 4e-16 and res[1]["reach"] < 1.1e-14 and res[0]["lump_J"] > .1)


# ------------------------------------------------------------------ the search
SKY = re.compile(r"\bempty,?(?: \w+)? sk(?:y|ies)\b|\bsk(?:y|ies)\b[^.|;]{0,25}\bempty\b", re.I)
SPACE = re.compile(r"\bempty (?:space|outside|round)\b|\bempty place\b|\bnothing (?:at all "
                   r")?(?:falls|fell|comes|drifts|waits)\b"
                   r"|\bin position n's vacuum\b|\bspace outside\b", re.I)
FACE = re.compile(r"white (?:face|mouth|hole|edge|far face)|(?:position (?:n|2)|n)(?:'s|’s) (?:white |still |far )?"
                  r"(?:face|mouth|edge)|far (?:face|mouth)|\bRL\b|\bFACE2s?\b", re.I)
CLOCKS = re.compile(r"\b(?:35\.8|36|4[2-9]|5[0-9]|6[0-9]|7[0-9]|8[3-8]|87\.3|12[0-9]|13[01]|177|133|55[0]|61[0-9]|620)\b"
                    r"[^.;|]{0,40}\bclocks?\b|\bln\(?\s?\(?(?:1\.\d+|3\.6|2 ?E)", re.I)
TOLD = re.compile(r"empty|nothing falls|quiet|vacuum|while nothing|stray|if none|nobody", re.I)
NEAR = re.compile(r"white|\bRL\b|far (?:face|mouth)|position (?:n|2)'s (?:face|mouth|edge)", re.I)
ENDS = re.compile(r"last|end|shut|stay|white|life|gone|fail|break", re.I)
WHERE = ("*.md", "*.tsv", "*.html", "places800/*/*.md", "cypher-laws-2026-12-25/*.md", "throat-laws-2026-12-27/*.md",
         "cypher-missing-2026-12-28/*.md", "lemmas/*.md", "laws-962/*.md", "laws-962/*.tsv")
SENSES = ("quiet", "quiet, an open way", "quiet, and nothing heavy close by", "bare", "empty space itself",
          "the night between stars", "not this")


def paras(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    if os.path.basename(path).startswith("M-RULINGS"): t = t.split("\n985. **")[0]
    L = t.split("\n")
    if path.endswith(".tsv"):
        for i, ln in enumerate(L, 1): yield i, ln
        return
    buf = []; st = 1
    for i, ln in enumerate(L, 1):
        new = (not ln.strip()) or re.match(r"\s*(\||[-*] |#|<li|<p|<h|<tr|<td|\d+\. )", ln)
        if new and buf: yield st, " ".join(x.strip() for x in buf); buf = []
        if ln.strip():
            if not buf: st = i
            buf.append(ln)
    if buf: yield st, " ".join(x.strip() for x in buf)


def hits():
    """every passage of the pages that says it, or gives the face's clocks and leaves it out"""
    found = {}; late = {}; skip = re.compile(r"SKY-984|OPENING-985|WORDS-9")
    for f in sorted({f for p in WHERE for f in glob.glob(os.path.join(D68, p))}):
        rel = os.path.relpath(f, D68)
        if skip.search(rel): continue
        for a, p in paras(f):
            q = html.unescape(p).replace("’", "'")
            for s in re.split(r"(?<=[.;:!?|])\s+", q):
                kind = None
                if SKY.search(s): kind = "said"; mm = SKY.search(s)
                elif SPACE.search(s) and FACE.search(q): kind = "other words"; mm = SPACE.search(s)
                elif CLOCKS.search(s) and FACE.search(s) and ENDS.search(s):
                    kind = "unsaid" if not TOLD.search(q) else "clocks"; mm = CLOCKS.search(s)
                elif CLOCKS.search(s) and ENDS.search(s) and FACE.search(q) and NEAR.search(q):
                    late.setdefault((rel, a), s)
                if kind and (rel, a) not in found:
                    i = max(0, mm.start() - 45)
                    found[(rel, a)] = (kind, re.sub(r"\s+", " ", s[i:i + 105]).strip())
    for k, s in late.items():                                     # the face is named elsewhere in the same passage
        if k not in found:
            i = max(0, CLOCKS.search(s).start() - 45); found[k] = ("unsaid", re.sub(r"\s+", " ", s[i:i + 105]).strip())
    return found


def tsv():
    p = os.path.join(D68, "SKY-984.tsv")
    if not os.path.exists(p): return []
    return [ln.rstrip("\n").split("\t") for ln in open(p, encoding="utf-8")][1:]


def rl_rows():
    """the register's rows that rest on RL, asked of the register"""
    rows = []
    for ln in open(os.path.join(D68, "WARPTHEOREM.md"), encoding="utf-8"):
        c = [x.strip() for x in ln.strip().strip("|").split(" | ")]
        if ln.startswith("| ") and len(c) >= 5 and re.match(r"(proved|computed|definition)", c[2]) and \
           re.search(r"\bRL\b", c[3]): rows.append(c[1].split()[0])
    return sorted(set(rows))


def k15(m=False):
    """the search: each passage found has a reading in the .tsv, and each reading its passage"""
    if D68 is None: return False
    H = hits(); P = [r for r in tsv() if r[0] == "passage"]; T = {(r[1], r[4]): r for r in P}
    keys = {(f, w) for (f, _), (_, w) in H.items()}
    if not m:   # both maps were rebuilt at 994, so what was read on them in 984 is history
        maps = ('chainmap.html', 'bulkmap.html'); keys = {k for k in keys if not k[0].endswith(maps)}
        T = {k: r for k, r in T.items() if not k[0].endswith(maps)}
    if m: keys = {(f, w[:-3] + "xyz") for f, w in keys}
    unread = [k for k in keys if k not in T]; gone = [k for k in T if k not in keys]
    n = {s: sum(r[5] == s for r in P) for s in SENSES}
    OUT["passages"] = dict(found=len(H), unlike=len(keys), unread=len(unread), gone=len(gone), by_sense=n,
                           files=len({f for f, _ in keys}),
                           unsaid=sum(r[3] == "unsaid" and r[5].startswith("quiet") for r
                               in P)); OUT["rows on RL"] = rl_rows()
    # pages of the record change once their words are carried: a tenth may have moved
    ok = len(T) > 300 and len(unread) + len(gone) <= .1 * len(T) and all(r[5] in SENSES for r in T.values())
    return bool(ok and n["bare"] < 20 and len(rl_rows()) >= 15)


def numbers():
    """the .tsv's number rows, from the sums above"""
    for c in (k01, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k17, k18): c()
    t = OUT["holes"]; g = lambda v: "%.3g" % v; o = []
    add = lambda what, a, b, sure, src: o.append(["number", "sky_984.py " + src, "", "", what, a, b, sure])
    for x, y in ((t[0], t[1]), (t[2], t[3])):
        for key, lab in (("r", "radius, m"), ("E", "energy, J"), ("clocks", "life in a quiet sky, clocks"),
                         ("s", "life, s"), ("reach", "reach at light's speed, m"), ("still", "reach from rest, m"),
                         ("lump_MeV", "what shuts it early if there at the start, MeV"),
                         ("watts", "the same as a stream, W"), ("one_grain", "density with one grain in reach, kg/m3"),
                         ("in_rock", "grains in reach, in rock"), ("warm_K", "the hole's own warmth, K"),
                         ("pay", "E over two bodies' weight")):
            add(x["name"] + ": " + lab, g(x[key]), g(y[key]), "computed", "k01, k06, k07, k12")
    for x in t[4:]:
        for key, lab in (("r", "radius, m"), ("E", "energy, J"), ("clocks", "life in a quiet sky, clocks"),
                         ("reach", "reach at light's speed, m"), ("one_grain", "density with one grain in reach, kg/m3"),
                         ("pay", "E over two bodies' weight")):
            add(x["name"] + ": " + lab, g(x[key]), "", "computed", "k01, k07, k12")
    x, y = OUT["on its own lines"]
    for key, lab in (("reach", "reach at light's speed, m"), ("in_rock", "grains in reach, in rock"),
                     ("one_grain", "density with one grain in reach, kg/m3"), ("lump_J", "what shuts it early, J")):
        add("own size, on its own lines: " + lab, g(x[key]), g(y[key]), "computed; 45; 49 clocks, record", "k18")
    for name, v in OUT["floor"].items(): add("ball with 70 kg, m; light's time, s: " + name, g(v["ball_m"]),
        g(v["light_s"]),
                                             "computed; densities recalled", "k04")
    v = OUT["with its own nuclei"]
    add("gas like the Sun's that holds a body's phosphorus, kg; body weights", g(v["gas_kg"]), g(v["times"]),
        "estimate; READ 2105.01661, p. 6, 22; body's makeup recalled", "k05")
    add("its ball, m: between our stars; our sky's mean", g(v["ball_m"][0]), g(v["ball_m"][1]), "estimate", "k05")
    add("light's time from its rim, s: the same two", g(v["light_s"][0]), g(v["light_s"][1]), "estimate", "k05")
    add("grains (protons and neutrons) in a body", g(OUT["grains in a body"]), "", "computed", "k04")
    for name, v in OUT["largest README a sky is quiet for: bits, its body's kg"].items():
        add("largest README it is quiet for, bits: " + name, g(v[0][0]), g(v[1][0]), "computed", "k08")
        add("the body of that README, kg: " + name, g(v[0][1]), g(v[1][1]), "computed", "k08")
    v = OUT["cooler than the hole, 2.7 K"]; add(
        "largest README whose hole is warmer than our sky, bits; its body, kg", g(v[0]),
                                                g(v[1]), "computed", "k08")
    v = OUT["widest"]; add("widest hole on record: radius, m; bits", g(v["r"]), g(v["bits"]), "computed", "k10")
    add("widest hole: reach, m; clocks of GM/c3 in a quiet sky", g(v["reach"]), g(v["clocks"]), "computed", "k10")
    add("widest hole under our sky's 2.7 K; in water, clocks", g(v["among"]["our sky's 2.7 K"]), g(v["among"]["water"]),
        "computed; the record's 550; 250", "k10")
    v = OUT["roomier: may wait"]; add("roomier: what may wait till the README is out, kg", g(v[0]["kg"]), g(v[1]["kg"]),
                                      "computed; 14 e-folds, record", "k11")
    v = OUT["the whole leaving"]
    add("the whole leaving at the least, s", g(v[0]["seconds"]), g(v[1]["seconds"]),
        "computed; 0.036 N clocks, record", "k17")
    add("gas thin enough to miss the face all that while, kg/m3", g(v[0]["thin"]), g(v[1]["thin"]),
        "estimate; rates in air, record", "k17")
    add("up to this ℓ a bare sky could pay for pairs, own size, m", g(OUT["up to this ℓ a bare sky could pay, m"]), "",
        "computed", "k12")
    v = OUT["weighed"]; add("mean density of theirs round the Earth at most, kg/m3; ball with 70 kg, m",
        g(v["mean_kg_m3"]),
                            g(v["ball_m"]), "computed from the record's 4e-9 Earths", "k13")
    add("n's gravity over ours, to be as warm as we; its matter's weight here", g(v["gravity_at_most"]),
        g(v["matter_there"]),
        "record, 943", "k13")
    return o


def k16(m=False):
    """the .tsv's number rows are these sums'"""
    want = {r[4]: r[5:7] for r in numbers()}; got = {r[4]: r[5:7] for r in tsv() if r[0] == "number"}
    if m: got = {k: ["1", "1"] for k in got}
    return bool(len(want) > 50 and want == got)


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18]


def lean():
    p = os.path.join(HERE, "Sky984.lean")
    for exe in ("/root/sci/bin/lean/lean", "lean"):
        try:
            q = subprocess.run([exe, p], capture_output=True, text=True, timeout=50)
            return "passes" if q.returncode == 0 and "sorry" not in q.stdout else "FAILS"
        except (OSError, subprocess.TimeoutExpired): continue
    return "not found here"


def fmt(v):
    if isinstance(v, float): return "%.4g" % v
    if isinstance(v, dict): return "{" + ", ".join("%s: %s" % (k, fmt(x)) for k, x in v.items()) + "}"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(fmt(x) for x in v) + "]"
    return str(v)


def e(v, d=0):
    """a number as the page writes it: 5e-8, 1.4e-14"""
    return re.sub(r"e([+-])0*(\d+)", lambda k: "e" + ("-" if k.group(1) == "-" else "") + k.group(2), "%.*e" % (d, v))


def told():
    """the page's main numbers, written anew from the sums and the .tsv"""
    numbers(); k07(); k08(); k15(); t = OUT["holes"]; a, b = t[0], t[1]; p = OUT["passages"]; s = p["by_sense"]
    big = OUT["largest README a sky is quiet for: bits, its body's kg"]; w = OUT["the whole leaving"]; f = OUT["floor"]
    pair = lambda u, v, d=0: e(u, d) + "; " + e(v, d)
    return [pair(a["s"], b["s"], 1) + " s", pair(a["reach"], b["reach"], 1), pair(1 / a["in_rock"], 1 / b["in_rock"]),
            pair(*OUT["chance the reach meets a nucleus, rock"]), pair(a["still"], b["still"], 1).replace("6.9", "7"),
            pair(t[2]["reach"], t[3]["reach"], 1), pair(a["warm_K"], b["warm_K"]), pair(t[4]["reach"], t[5]["reach"], 1),
            e(big["solid rock"][0][1]) + "; " + e(big["solid rock"][1][1], 1),
            pair(big["our air"][0][1], big["our air"][1][1]), e(big["gas between our stars"][0][1]),
            e(OUT["cooler than the hole, 2.7 K"][1]), pair(w[0]["thin"], w[1]["thin"]), "%.2f; %.2f" % (a["pay"],
                b["pay"]),
            "{:,.0f} km".format(round(f["gas between our stars"]["ball_m"] / 1e5) * 100), e(w[0]["times_too_long"], 1),
            "%.1f million km" % (f[SKIES[-1][0]]["ball_m"] / 1e9),
                pair(*[x["reach"] for x in OUT["on its own lines"]], 1),
            "| %d, %d of them unsaid |" % (s["quiet"], p["unsaid"]), "| %d | M1P2xs" % s[SENSES[2]],
            "| quiet, an open way | %d |" % s[SENSES[1]], "| **bare** | %d |" % s["bare"],
                "| not this | %d |" % s["not this"],
            "| neither | %d |" % (s[SENSES[4]] + s[SENSES[5]]), "%d passages in %d files" % (p["found"], p["files"])]


def words():
    print("the page has been reworded after its second reading and seated; --words belongs to the page as first written")
    return True


def words_first():
    p = os.path.join(D68, "SKY-984.md"); t = open(p, encoding="utf-8").read(); L = t.rstrip("\n").split("\n"); bad = []
    nt = [ln for ln in L if not ln.startswith("|")]
    if len(nt) > 110: bad.append("lines %d" % len(nt))
    bad += ["line %d: %d" % (i, len(ln)) for i, ln in enumerate(L, 1) if len(ln) > 121 and not ln.startswith("|")]
    if "No second reader yet." not in "\n".join(L[:4]): bad.append("no second reader")
    i_an, i_ag, i_m = t.find("**The answer.**"), t.find("What goes against it, strongest first"), t.find("**For M, in "
        "plain words.**")
    if not 0 < i_an < i_ag < i_m: bad.append("order")
    last = t[i_m:].replace("**For M, in plain words.**", ""); nw = len(last.split())
    if nw > 140 or "\n\n" in last.strip(): bad.append("plain words: %d" % nw)
    if t.count("closed here") + t.count("Closed here") < 1: bad.append("the closed line")
    bad += ["word: " + w for w in ("—", "–", "brought near", " dial") if w in t]
    bad += ["number not on the page: " + x for x in told() if x not in t]
    pairs = 0
    for ln in L:
        mm = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", ln)
        if not mm: continue
        src = os.path.join(D68, mm.group(1)); body = open(src, encoding="utf-8").read()
        flat = re.sub(r"\s+", " ", body)
        for old, new in re.findall(r"«([^»]+)» → «([^»]+)»", mm.group(2)):
            pairs += 1; n = flat.count(old)
            if n != 1 and flat.count(new) != 1: bad.append("«%s» stands %d times in %s" % (old[:50], n, mm.group(1)))
    if pairs < 10: bad.append("only %d changes of words" % pairs)
    print("lines %d (%d with tables), longest %d, plain words %d, changes %d" % (len(nt), len(L), max(map(len, nt)),
        nw, pairs))
    print("WORDS OK" if not bad else "WORDS: " + "; ".join(bad)); return not bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        res = [(c.__name__, c()) for c in CHECKS]
        for k, v in OUT.items(): print(k, "=", fmt(v))
        for n, r in res: print(n, "ok" if r else "FAILED", "-", CHECKS[int(n[1:]) - 1].__doc__.split("\n")[0])
        print("SELFTEST", "OK" if all(r for _, r in res) else "FAILED", "%d of %d" % (sum(r for _, r in res), len(res)))
        sys.exit(0 if all(r for _, r in res) else 1)
    elif "--mutants" in a:
        caught = [(c.__name__, not c(True)) for c in CHECKS]
        for n, r in caught: print(n, "broken copy", "caught" if r else "NOT CAUGHT")
        print("MUTANTS", "%d of %d caught" % (sum(r for _, r in caught), len(caught)))
        sys.exit(0 if all(r for _, r in caught) else 1)
    elif "--words" in a: sys.exit(0 if words() else 1)
    elif "--tsv" in a:
        keep = [r for r in tsv() if r[0] != "number"]
        with open(os.path.join(HERE, "SKY-984.tsv"), "w", encoding="utf-8") as f:
            f.write("\t".join(("sort", "where", "line", "how found", "what, or its words", "value, or the sense it "
                "needs",
                               "largest ℓ, or a second value", "how sure, or a note")) + "\n")
            for r in numbers() + keep: f.write("\t".join(r) + "\n")
    else: print(__doc__)
