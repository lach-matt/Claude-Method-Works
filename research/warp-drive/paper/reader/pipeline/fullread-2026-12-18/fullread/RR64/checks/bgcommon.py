"""Shared parsing for the background tables (96-tables.md, sec:tab-bg)."""
import re
from fractions import Fraction as Fr
import mpmath as mp

P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md"
LINES = open(P, encoding="utf-8").read().split("\n")

def num(s):
    s = s.strip().replace("\u2212", "-")
    m = re.fullmatch(r"(-?[0-9.]+)·10([⁻]?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", s)
    if m:
        sup = "⁰¹²³⁴⁵⁶⁷⁸⁹"
        e = int("".join(str(sup.index(ch)) for ch in m.group(3)))
        if m.group(2):
            e = -e
        return Fr(m.group(1)) * Fr(10) ** e
    return Fr(s)

def section(label):
    for i, l in enumerate(LINES):
        if "{#" + label + "}" in l:
            return i
    raise KeyError(label)

def table_rows(start, ncols=None):
    """rows of the first markdown table after line index start"""
    i = start
    while not LINES[i].startswith("|"):
        i += 1
    i += 2
    rows = []
    while i < len(LINES) and LINES[i].startswith("|"):
        cells = [c.strip() for c in LINES[i].strip().strip("|").split("|")]
        rows.append(cells)
        i += 1
    return rows, i

def rhat_segments():
    i = section("sec:tab-bg-nprime")
    segs = []
    cur = None
    while True:
        l = LINES[i]
        if l.startswith("The function Ŝ"):
            break
        m = re.match(r"\s+\[([0-9.]+), ([0-9.]+)\], degree (\d+):", l)
        if m:
            cur = [Fr(m.group(1)), Fr(m.group(2)), int(m.group(3)), []]
            segs.append(cur)
        elif cur is not None and l.strip() and re.fullmatch(r"[\s0-9.\u2212-]+", l):
            cur[3] += [Fr(t.replace("\u2212", "-")) for t in l.split()]
        i += 1
    for s in segs:
        assert len(s[3]) == s[2] + 1, s[:3]
    # first segment, affine: 2.321 - 0.47 (u - 5.7) on [5.7, 5.73]
    a, b = Fr("5.7"), Fr("5.73")
    c, h = (a + b) / 2, (b - a) / 2
    first = [a, b, 1, [Fr("2.321") - Fr("0.47") * (c - a), -Fr("0.47") * h]]
    return [first] + segs

def ray_coeffs():
    i = section("sec:tab-bg-ray")
    rows = {}
    cur = None
    while True:
        l = LINES[i]
        if l.startswith("At u = 7.2"):
            break
        m = re.match(r"\s+j =\s*(\d+):(.*)", l)
        if m:
            cur = int(m.group(1))
            rows[cur] = [int(t.replace("\u2212", "-")) for t in m.group(2).split()]
        elif cur is not None and l.startswith("            ") and l.strip():
            rows[cur] += [int(t.replace("\u2212", "-")) for t in l.split()]
        i += 1
    assert sorted(rows) == list(range(25))
    for j in rows:
        assert len(rows[j]) == 13, (j, len(rows[j]))
    return [[Fr(v, 10**14) for v in rows[j]] for j in range(25)]

def beta(w):
    w = mp.mpf(w)
    if abs(w) >= 1:
        return mp.mpf(0)
    return mp.e ** (1 - 1 / (1 - w * w))

def Bfun(u):  # ℬ(u) = 1.7 b(u; 5.7, 7.2)
    return mp.mpf("1.7") * beta((mp.mpf(u) - mp.mpf("6.45")) / mp.mpf("0.75"))
