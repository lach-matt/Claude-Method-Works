#!/usr/bin/env python3
"""check_map36_864.py -- second reader of the section "The 36 places" on bulkmap.html (items 864, 865; brief 2 to 5).

Own code; nothing is imported from the page's makers.  It reads bulkmap.html, CELLS-864.tsv and one capture, writes
nothing unless told to patch a copy.

  m1   the eleven universes' cards: light, depth, width, element, first filled, against the table and the laws   exact
  m2   the ten in lines: the page's short form against a full 10 x 10 sum; place 27 lowest                       exact
  m3   strengths: 0.107 T, the blur at 7.3e-4 T, eight crossings, how even "seven even steps" are at 0.3 T        exact
  m4   other universes: orbits by light squared, the four and six by its fourth power; what the read-out says    exact
  m5   the slider, step by step: figures written "1.1e+2"; where chart and read-out part; the chips' landings    exact
  m6   hydrogen in lines by a mesh of my own: 1s, 2p, 3d, 2s at the page's eleven strengths; 3d under 2s      computed
  m7   gravity's 36 in the 12 kinds of region: mirrors, pushes, in / between / shut, 81 in all; the trip's parts exact
  m8   a(n): its 3d against our magnesium, not our sodium; who fills the ten                                     exact
  m9   gravity's share in an atom for 2b and 2P; clocks lose half of time's part                              computed
  m10  every old text of the page's corrections stands there once (or its new text does)                         exact

python3 check_map36_864.py [--selftest | --mutants | --patch IN OUT] [--page PATH]
"""
import csv
import json
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial.laguerre import laggauss
from scipy.optimize import brentq

ROOT = "/home/user/Claude-Method-Works"
D68 = os.path.join(ROOT, "research/warp-drive/docket68")
if not os.path.isdir(D68):
    D68 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPTURE = "extracted/archives/restore-point-2-13/captures/LADDER-K-Kr.tsv"
PAGE = os.path.join(D68, "bulkmap.html")
MUB, LINE, HA, B0, A0 = 0.46686448, 4.135667696e-15, 27.211386, 2.350517e5, 5.29177211e-11
MUT = set()

# the corrections to the page: old text, new text (CHECK-MAP36-864.md, 2 and 3)
CHANGES = [
    ("(sp * 1e6).toPrecision(2).replace('.0', '')",
     '+(sp * 1e6).toPrecision(2)'),
    ("cu !== 'x' && L2 < 1",
     'b >= 1e3 && L2 < 1'),
    ('4.59],[705000.0,31.69,19.14,15.16,4.53]',
     '4.78],[705000.0,31.69,19.14,15.16,4.97]'),
    ('b > 2.23e5',
     'b > 2.178e5'),
    (": 'in '}",
     ": t.w === 'halfway' ? '' : 'in '}"),
    ('too small to show.") : `',
     'too small to show.") : cu === \'a\' ? `A sixteenth as deep and four times as wide${o ? \' as in our magnesium'
     "' : ''}.` : `"),
    ("'None. Its elements are only our even ones.'",
     '`None of its own. ${o[2]} fills it along with a neighbour.`'),
    ('so here it is one electron alone.',
     'so this is ours, made to its measure.'),
    ('"el">${EL[r + \',\' + c]}<',
     '"el" data-e="${EL[r + \',\' + c]}"><'),
    ('const drawX = () => {',
     "const drawX = () => { $('wall').querySelectorAll('.el').forEach(e => e.textContent = cu === 'a' && /^(H|Li|B|N"
     "|F|Na|Al|P|Cl)$/.test(e.dataset.e) ? '–' : e.dataset.e);"),
    ("sup('-' + e))]",
     "sup('-' + e)).replace('it holds for', 'its reach is').replace(' um', ' µm') + (pn ? '' : '. Clocks lose half o"
     "f that.')]"),
    ('b > .107 *',
     'b > .3 *'),
    ('b < .01 * L2',
     'b < 7e-4 * L2'),
    ('b < .01 * z',
     'b < 7e-4 * z'),
    ('${o[2]} fills it first',
     "${cu === 'c' ? 'anti-' : ''}${o[2]} fills it first"),
    (', in ${q[2]}',
     ", in ${cu === 'c' ? 'anti' : ''}${q[2]}"),
    ("electrons lost` : ''",
     'electrons lost${cn === 33 ? " (NIST\'s estimate)" : \'\'}` : \'\''),
    ('Yes, eleven of them.</b>',
     'Yes, but for one law.</b> Each of the 36 has a name of its own, and there are five reasons. Eleven can be trac'
     'ed.'),
    ('(by you, 865).</p>',
     "(by you, 865). The missing law is z(n)'s (869).</p>"),
    ('ours (exact law). Dead',
     'ours. The six and the four go by its fourth power, 0.0087 (exact laws). If the lines run the other way, read c'
     'olumn 12 for column 3. Dead'),
    ('each on a level of its own.',
     'and at eight strengths on the way two of them cross.'),
    ('lie on seven even steps.',
     'lie on seven steps, nearly even.'),
    ('into seven even steps',
     'into seven steps, nearly even'),
    ('seven even steps, three of them shared by two (exact).',
     'seven steps, nearly even, and three of them nearly shared by two.'),
    ('neutron stars only',
     'neutron stars'),
    ('in hydrogen (computed)',
     'in hydrogen (computed; a(n) has none)'),
    ("The electron's charge, half of ours.",
     "The electron has half a proton's charge: read it as light's strength at a quarter and a proton of "
     "two steps (803)."),
    ('Why it is 0.31 is open.',
     'Why it is 0.31 is open, and so is how it goes down while the strong force stays, as its nuclei need (866).'),
    (': a plane five times as thick, or a weaker light in the bulk.',
     ". What turns it down is open: a thicker plane thins the strong force too, and light's field, if it is the whole "
     "bulk's, is one for all (866)."),
    ('at most 4 parts in 10³⁴',
     'at most 1 part in 10³⁴'),
    ('by its own Planck length.',
     'by its own Planck length. In an atom that is at most 4 parts in 10³⁴.'),
    ('copper come first.',
     'copper come first. As built its sky falls in at once. This holds if its push fits.'),
    ('pair of directions. They',
     'pair of directions, each with itself too. They'),
    ('and tap a part.',
     'and tap a part. In the trip <i>ours 1</i> leads outward from the hole.'),
    ('Neither is worked.</li>',                        # 869 has since given the line before it other words
     'What lets light go down while the strong force stays, as y(n), e(n), b(n) need (866).</li>'),
    ('CELLS-864 and PARTS-864,',
     'CELLS-864, PARTS-864, NEUTRON-866, AXIS-866, REGION-869,'),
]


def block():
    with open(PAGE, encoding="utf-8") as f:
        s = f.read()
    i = s.index('id="data36">') + len('id="data36">')
    return s, json.loads(s[i:s.index("</script>", i)])


# ---- the ten in lines ----------------------------------------------------------------------------------------------
def full(b, z):
    """10 x 10: the spin's tie and lines (tesla) that favour +2, +1/2; each block of equal j keeps its order"""
    m = np.arange(2, -3, -1.0)
    lz, sz = np.kron(np.diag(m), np.eye(2)), np.kron(np.eye(5), np.diag([0.5, -0.5]))
    lp = np.kron(np.diag(np.sqrt(6 - m[1:] * (m[1:] + 1)), 1), np.eye(2))
    sp = np.kron(np.eye(5), np.array([[0, 1.0], [0, 0]]))
    h = z * (lz @ sz + 0.5 * (lp @ sp.T + lp.T @ sp)) - MUB * b * (lz + 2 * sz)
    j, out = np.diag(lz + sz), {}
    for v in np.arange(-2.5, 3):
        at = np.where(abs(j - v) < 1e-9)[0]
        e = np.linalg.eigvalsh(h[np.ix_(at, at)])
        for k in at:
            out[int(lz[k, k]), int(2 * sz[k, k])] = e[0] if len(at) == 1 or sz[k, k] > 0 else e[1]
    return out


def short(x, b, light):
    """the page's ten36(), line for line"""
    t, z, o = -x["x"] * b, x["z"] * light**(4 if "tie by fourth" in MUT else 2), {}
    for no, _, _, name, m, s, _ in x["cells"]:
        if name == "3d":
            j = m + s / 2
            q = math.sqrt(t * t + 2 * t * j * z + 6.25 * z * z) / 2
            o[no] = s * m / 2 * z + t * (m + s) if abs(j) == 2.5 else -z / 4 + t * j - (-s if "branch" in MUT else s) * q
    return o


def stage(own, light):
    """which picture the ten make: 0 near six and four, 1 all apart, 2 near seven steps; by own lines (tesla by count)"""
    b = own / light**4
    return 0 if b < 7.3e-4 else 1 if b < 0.3 else 2


# ---- hydrogen in lines: Lagrange functions on a Laguerre mesh -------------------------------------------------------
def held(g, m, n=0, size=44, ways=11):
    x, i = laggauss(size)[0], np.arange(size)
    a, b = np.meshgrid(x, x, indexing="ij")
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (-1.0)**(i[:, None] - i[None, :]) * (a + b) / (np.sqrt(a * b) * (a - b)**2)
    t[i, i] = (4 + (4 * size + 2) * x - x * x) / (12 * x * x)
    h = 0.30 / (1 + 0.45 * g) * (1 + 0.35 * m)
    r, t = h * x, t / (2 * h * h)
    l = np.arange(m, m + 2 * ways + 2)
    c = np.sqrt((l[1:]**2 - m * m) / (4.0 * l[1:]**2 - 1))
    c = np.diag(c, 1) + np.diag(c, -1)
    across, l = (np.eye(len(l)) - c @ c)[:2 * ways:2, :2 * ways:2], l[:2 * ways:2]
    squeeze = 0 if "no squeeze" in MUT else g * g / 8
    ham = np.kron(np.eye(ways), t - np.diag(1 / r)) + np.kron(np.diag(l * (l + 1) / 2.0), np.diag(r**-2)) + \
        squeeze * np.kron(across, np.diag(r * r))
    return (g / 2 - np.linalg.eigvalsh(ham)[n] + m * g / 2) * HA


# ---- gravity's 36 --------------------------------------------------------------------------------------------------
def kind(side, off):
    """a region off `off` walls, on our plane (side 0) or not.  Directions: time, ours 3, depth, walls 3"""
    holds = {4: side == "0", **{5 + k: k >= off for k in range(3)}}           # sheet that leads off along this direction
    cells = []
    for a in range(8):
        for b in range(a, 8):
            if a == b:
                push = {k for k, v in holds.items() if v and (k != a or "own too" in MUT)}
                cells.append([int(4 in push), len(push - {4})])
            else:
                cells.append(sum(1 for k in (a, b) if holds.get(k, True)))
    open_ = 4 + sum(not v for v in holds.values())
    shut = 8 - open_
    n = math.comb(3, off) * 2**off
    return cells, [open_ * (open_ + 1) // 2, open_ * shut, shut * (shut + 1) // 2], n


# ---- checks --------------------------------------------------------------------------------------------------------
def checks():
    out, (page, x) = [], block()
    add = lambda tag, ok, text: out.append((tag, bool(ok), text))
    u = {q["id"]: q for q in x["u"]}
    light = dict(x=1, z=1, d=1, e=.305, c=1, a=.25, y=.305, b=.2, **{"2b": 1, "2c": 1, "2P": 1})
    if "light" in MUT:
        light["e"] = .33

    with open(os.path.join(D68, "CELLS-864.tsv"), encoding="utf-8") as f:
        rows = {(r["universe"], int(r["cell"])): r for r in csv.DictReader(f, delimiter="\t")}
    ladder = {}
    with open(os.path.join(ROOT, CAPTURE), encoding="utf-8") as f:
        for r in (q.rstrip("\n").split("\t") for q in f if q.strip() and q[0] != "#"):
            if int(r[1]) == 2:
                ladder[int(r[0])] = float(r[2])
    bad = []
    for k, q in u.items():
        l2, r = light[k]**2, rows[k, 27]
        host, wide = (1.8930, 0.4513) if k == "a" else (1.5221, 0.5521)
        for a, b, tol in ((q["L"], light[k], 1e-9), (q["d"][0], host * l2, 6e-5), (q["d"][1], wide / light[k], 6e-3),
                          (q["he"][0], 24.5874 * l2, 2e-3), (q["he"][1], .0492 / light[k], 2e-4),
                          (q["d"][0], float(r["depth_eV"]), 1e-9), (q["d"][1], float(r["width_nm"]), 1e-9)):
            bad += [(k, a, b)] if abs(a - b) > tol else []
        for i, (el, ev, first) in enumerate(q["own"]):
            r = rows[k, 27 + i]
            bad += [(k, i, el)] if (el, first) != (r["own_element"], r["first_filled"]) else []
            if ev:
                bad += [(k, i, ev)] if abs(ev - ladder[21 + i] * l2) > 2e-3 else []
    plain = "Sc Ti V Cr Mn Fe Co Ni Cu Zn".split()
    firsts = plain[:4] + ["Cr"] + plain[5:9] + ["Cu"]
    bad += [k for k in u if k != "a" and [o[2] for o in u[k]["own"]] != (plain if k == "2c" else firsts)]
    add("m1", not bad, "11 cards: light, two depths, two widths, ten elements, who is first; off: %s" % (bad or "none"))

    name = {c[0]: (c[4], c[5]) for c in x["cells"] if c[3] == "3d"}
    worst = max(abs(full(b, x["z"])[name[n]] - v) / (MUB * b) for b in (1e-3, .02, .05, .107, .3, 3, 300)
                for n, v in short(x, b, 1).items())
    low = all(min(p, key=p.get) == 27 for p in (short(x, b, 1) for b in (1e-3, .02, .05, .3, 3, 300)))
    still = sorted(round(v, 5) for v in short(x, 0, 1).values())
    add("m2", worst < 1e-5 and low and [still.count(v) for v in sorted(set(still))] == [6, 4],
        "off by %.0e of a step at most; 27 lowest: %s; no lines %s; over the depth %.2e" %
        (worst, low, sorted(set(still)), (still[-1] - still[0]) / 12276.6))

    bs = np.geomspace(1e-3, 30, 6000)
    e = np.array([[short(x, b, 1)[n] for n in range(27, 37)] for b in bs])
    hits = sorted(bs[k] for i in range(10) for j in range(i)
                  for k in np.where((e[1:, i] - e[1:, j]) * (e[:-1, i] - e[:-1, j]) < 0)[0])
    blur = 1 / (2 * math.pi * (39e-9 if "life" in MUT else 19.5e-9)) / 2.99792458e10
    first = brentq(lambda b: min(np.diff(sorted(short(x, b, 1).values()))) - blur, 1e-4, 5e-3)
    odd = {b: max(abs(short(x, b, 1)[n] / (MUB * b) + sum(name[n])) for n in name) for b in (.3, .464, 3)}
    pair = max(abs(short(x, .3, 1)[a] - short(x, .3, 1)[c]) for a, c in ((29, 32), (30, 33), (31, 34))) / (MUB * .3)
    add("m3", abs(2.5 * abs(x["z"]) / MUB - .107) < 1e-3 and abs(first / 7.3e-4 - 1) < .02 and len(hits) == 8 and
        .025 < hits[0] < .027 and .12 < hits[-1] < .13 and .15 < odd[.3] < .17,
        "one step = the gap at %.3f T; all apart by the blur from %.1e T; %d crossings, %.3f to %.3f T; the seven steps"
        " are uneven by %.0f in 100 at 0.3 T, %.0f at the chip, %.1f at 3 T; pairs up to %.0f in 100 apart at 0.3 T" %
        (2.5 * abs(x["z"]) / MUB, first, len(hits), hits[0], hits[-1], 100 * odd[.3], 100 * odd[.464], 100 * odd[3],
         100 * pair))

    same, say = [], []
    for k in "eyba":
        l = light[k]
        a, b = short(x, .3 * l**2, l), short(x, .3, 1)                        # b of the page = own / L^2 = 0.3 L^2
        same.append(max(abs(a[n] / l**2 - b[n]) for n in a))
        own = 10**chip(1, l) * LINE
        say.append((k, own, own / l**2, stage(own / l**2, 1), stage(own, l), own / l**4))
    add("m4", max(same) < 1e-12 and all(s[3] == 1 and s[4] == 2 for s in say) and abs(.305**4 - .0087) < 1e-4,
        "the ten of L at own lines L^4 x B look as ours at B; the old read-out at the chip 'four and six gone': " +
        "; ".join("%s says %.3f T would do it with us, right is %.2f" % (s[0], s[2], s[5]) for s in say))

    odd_, part, land = {}, [], []
    for k in light:
        l2 = light[k]**2
        for i in range(209):
            n = round(10 + .05 * i, 2)
            b = 10**n * LINE / l2 if n > 10 else 0
            v = short(x, min(b, 1e3), light[k]).values()
            sp = (max(v) - min(v)) / 12277
            if b <= 1e3 and 9.95e-5 <= sp < 1e-3:
                odd_.setdefault(k, []).append(n)
            if (b >= 2.2e5 * .99) != (b > 2.23e5):
                part.append((k, n))
        at = [10**chip(i, light[k]) * LINE / l2 for i in range(1, 5)]
        land.append(at[0] > .3 * l2 and 1.4e4 <= at[1] < 1.67e5 and 1.67e5 <= at[2] < 2.178e5 and
                    5.05e5 <= at[3] < 1.01e6)
    add("m5", all(19 <= len(v) <= 21 for v in odd_.values()) and len(odd_) == 11 and
        chip(1, 1) in odd_["x"] and part == [("e", 18.7), ("y", 18.7)] and all(land),
        "by the old code 'e+2 millionths' on %d places of the slider in all, ours from %.2f, the chip's own landing, to"
        " %.2f; chart and read-out part at %s; every chip lands in its stretch: %s" % (
            sum(map(len, odd_.values())), odd_["x"][0], odd_["x"][-1], part, all(land)))

    off = []
    for t, s1, p2, d3, s2 in x["h"]:
        big = dict(size=60, ways=20) if t > 3e5 else {}
        mine = held(t / B0, 0), held(t / B0, 1), held(t / B0, 2), held(t / B0, 0, 1, **big)
        off.append((t, max(abs(a - b) for a, b in zip(mine[:3], (s1, p2, d3))), mine[3] - s2, mine[3], p2 > s2))
    cross = brentq(lambda g: held(g, 2) - held(g, 0, 1), .06, .3, xtol=1e-5) * B0
    fixed = off[-1][2] < .02
    add("m6", max(o[1] for o in off) < .011 and max(abs(o[2]) for o in off[:9]) < .02 and
        (fixed or (abs(off[9][2] - .19) < .01 and abs(off[10][2] - .44) < .01)) and abs(cross / 2.87e4 - 1) < .01 and
        all(o[4] for o in off),
        "1s, 2p, 3d right to %.3f eV; 2s right to 225,000 T, then %.2f and %.2f eV (the page: %+.2f, %+.2f); 3d"
        " under 2s at %.3g T = %.1e lines, in e(n) %.1e" % (
            max(o[1] for o in off), off[9][3], off[10][3], -off[9][2], -off[10][2], cross,
            cross / LINE, cross / LINE * .305**2))

    wrong, total = [], 0
    for key, r in x["reg"].items():
        cells, io, n = kind(key[0], int(key[1]))
        total += r["n"]
        wrong += [key] if (cells, io, n) != (r["c"], r["io"], r["n"]) else []
    trip = [sorted(t["on"]) for t in x["trip"]]
    meant = [[], ["time x ours 1"], ["time x ours 1"], ["time x depth"], ["time x depth"],
             ["ours 1 x depth", "time x depth"], ["time x ours 1"], []]                 # the trip of CHECK-HOLDCAN-1069 since 1069
    add("m7", not wrong and total == 81 and len(x["reg"]) == 12 and trip == meant,
        "12 kinds x 36: mirrors, pushes and counts as mine, off: %s; regions %d; the trip lights %s" % (
            wrong or "none", total, "; ".join("+".join(t) or "-" for t in trip)))

    a, me = u["a"], u["x"]
    seats, done = [], 0
    for z in range(22, 31, 2):                                       # titanium to zinc: how many of the ten each has
        d = z - 20 + (1 if z == 24 and "plain chromium" not in MUT else 0)
        seats.append(d - done)
        done = d
    none = sum(o[0][:4] == "none" for o in a["own"])
    listed = [sum(o[2] == "a(%d)" % n for o in a["own"]) for n in range(11, 16)]
    add("m8", abs(a["d"][0] / me["d"][0] - .078) < 5e-4 and abs(a["d"][0] / 1.893 - 1 / 16) < 1e-4 and
        abs(a["d"][1] / .4513 - 4) < 1e-2 and seats == listed == [2, 3, 1, 2, 2],
        "against our sodium %.3f as deep, %.2f as wide; against our magnesium %.4f and %.2f; filled by %s; places"
        " with 'None' that are filled all the same: %d" % (
            a["d"][0] / me["d"][0], a["d"][1] / me["d"][1], a["d"][0] / 1.893, a["d"][1] / .4513, listed, none))

    def share(times, reach, ell=10.607e-6):             # deep inside the reach the pull is 4 l / 3 pi r times stronger
        near = 4 * ell * reach / (3 * math.pi * A0) * 2 / 135
        return 6.6743e-11 * times * 22.98977 * 1.6605391e-27 * 9.1093837e-31 / (1.054571817e-34 * 2.99792458e8 *
                                                                                7.2973526e-3) * 18 * (1 / 9 + near)
    one, two, long_ = share(1, 1), share(2, 2**-.5), share(2, 2**(-.5 if "short reach" in MUT else .5))
    clock = 1 - math.sqrt(1 - 2 * 3.986004e14 / 6.371e6 / 2.99792458e8**2)
    add("m9", abs(one / 2.283e-34 - 1) < .01 and .9e-34 < two - one < 1e-34 and 4.1e-34 < long_ - one < 4.3e-34 and
        abs(clock / 7e-10 - 1) < .01,
        "gravity's share, largest reach: ours %.2e, more by %.1e at 2b and 2c, by %.1e at 2P; a clock on the Earth loses"
        " %.1e, time's part is less by %.1e" % (one, two - one, long_ - one, clock, 2 * clock))

    txt = page.replace("What lets light go down", "") if "text gone" in MUT else page
    lost = [o[:50] for o, n in CHANGES if txt.count(o) != 1 and txt.count(n) != 1]
    made = sum(o not in txt and n in txt for o, n in CHANGES)
    add("m10", not lost, "%d corrections, old text gone from the page: %d; not found once: %s" % (
        len(CHANGES), made, lost or "none"))
    return out


def chip(i, light):
    """where the page's buttons put the slider"""
    b = (0, .107, 1.41e4, 1.68e5, 5.1e5)[i]
    if "chip by square" in MUT and i == 1:
        return math.ceil(math.log10(b * 1.03 * light**2 / LINE) * 20) / 20 - .6
    up = math.log10(b * 1.03 * light**(4 if i == 1 else 2) / LINE)
    return round(math.ceil(up * 20) / 20 + (.6 if i == 1 else 0), 2)


def run():
    r = checks()
    for tag, ok, text in r:
        print("[%s] %s %s" % ("ok" if ok else "FAIL", tag, text))
    print("selftest: %d/%d" % (sum(q[1] for q in r), len(r)))
    return all(q[1] for q in r)


def mutants():
    todo, n = (("light", "m1"), ("branch", "m2"), ("life", "m3"), ("tie by fourth", "m4"), ("chip by square", "m5"),
               ("no squeeze", "m6"), ("own too", "m7"), ("plain chromium", "m8"), ("short reach", "m9"),
               ("text gone", "m10")), 0
    for name, tag in todo:
        MUT.add(name)
        try:
            bad = [q[0] for q in checks() if not q[1]]
        except ValueError:
            bad = [tag]
        MUT.clear()
        n += tag in bad
        print("[%s] %s: %s" % ("caught" if tag in bad else "MISSED", name, " ".join(bad)))
    print("mutants: %d/%d" % (n, len(todo)))
    return n == len(todo)


def patch(src, dst):
    with open(src, encoding="utf-8") as f:
        s = f.read()
    for old, new in CHANGES:
        if s.count(old) != 1:
            sys.exit("not there once: " + old)
        s = s.replace(old, new)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(s)
    print("patched", dst)


if __name__ == "__main__":
    if "--page" in sys.argv:
        PAGE = sys.argv[sys.argv.index("--page") + 1]
    if "--patch" in sys.argv:
        patch(*sys.argv[sys.argv.index("--patch") + 1:][:2])
    else:
        sys.exit(0 if (mutants if "--mutants" in sys.argv else run)() else 1)
