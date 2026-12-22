"""WP-CPF2 (B): the split of a leaf in sigma and t, and in x on a leaf at the axis, for any per-cell enclosure.
Standalone (numpy and fractions only), so another module can call it with its own enclosure function.

  counts(boxes, aS, aT, maxsub, win=None, aX=None)
                                  per cell (ns, nt, nx) = (2^js, 2^jt, 2^jx), the least js, jt >= 0 with sigma's
                                  half-width / 2^js <= 2^-aS and t's / 2^jt <= 2^-aT, and, on a cell one of whose x ends
                                  is the axis x = -1 or x = +1 and only when aX is given, the least jx with x's half-width
                                  / 2^jx <= 2^-aX (jx = 0 elsewhere); then reduced (the largest of js, jt, jx first, ties
                                  in that order) until ns * nt * nx <= maxsub; (1, 1, 1) where the mask win is False.
                                  Returns (ns, nt) without aX, (ns, nt, nx) with it.  A choice, not a bound: any counts
                                  give a valid upper end.  (The axis cells are those where the engine's coordinate
                                  rho = sqrt((1 +- x)/2) spans the widest interval: the cell [-1, -1 + 2h] has rho in
                                  [0, sqrt(h)].)
  at_axis(boxes)                  per cell: one of its x ends is -1 or +1.
  vlow(boxes, elems, mode)        v at each box's lower sigma end, by the element's own chart (production: prodbg.VLAY's
                                  box j, v = m'_j + h'_j sigma; provisional: cells.CHART.v_of_s); for a window in v.
  sub_boxes(boxes, ns, nt, nx=None)
                                  the sub-boxes, t cut into nt, sigma into ns and x into nx parts at the exact rational
                                  points lo + j (hi - lo) / n, each end rounded outward to binary64 (the lower end down,
                                  the upper end up).  The ends at the leaf's own lo and hi are those floats themselves,
                                  so every sub-box lies in the leaf and the sub-boxes cover it (checked exactly by
                                  cover()).  A leaf does not straddle x = 0, so neither does a sub-box.
  split_max(fn, boxes, ns, nt, nx=None)
                                  fn(sub-boxes) -> {name: (M,) upper ends}; per cell and name, the largest over the cell's
                                  sub-boxes (+inf if one is not finite).  Valid: every point of the leaf lies in a sub-box,
                                  whose upper end bounds the quantity there, so the largest bounds it on the whole leaf.
  cover(box, subs)                exact (Fractions) check that the sub-boxes lie in box and that their union is box."""
from fractions import Fraction as Fr
import math
import numpy as np


def _down(q):
    f = float(q)
    if Fr(f) > q:
        f = float(np.nextafter(f, -np.inf))
    return f


def _up(q):
    f = float(q)
    if Fr(f) < q:
        f = float(np.nextafter(f, np.inf))
    return f


def edges(lo, hi, n):
    """n intervals [_down(e_j), _up(e_(j+1))], e_j = lo + j (hi - lo) / n exactly"""
    lo, hi = float(lo), float(hi)
    if n == 1:
        return [(lo, hi)]
    L, H = Fr(lo), Fr(hi)
    e = [L + (H - L) * j / n for j in range(n + 1)]
    out = [(_down(e[j]), _up(e[j + 1])) for j in range(n)]
    assert out[0][0] == lo and out[-1][1] == hi
    return out


def vlow(boxes, elems, mode):
    import os, sys
    eng = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eng')
    if eng not in sys.path:
        sys.path.append(eng)
    boxes = np.asarray(boxes, float)
    if mode == 'prod':
        import prodbg as PB
        ch = {j: (float((lo + hi) / 2), float((hi - lo) / 2)) for j, (lo, hi) in enumerate(PB.VLAY['box'], 1)}
        return np.array([ch[int(e[1])][0] + ch[int(e[1])][1] * b[1, 0] for b, e in zip(boxes, np.asarray(elems))])
    import cells as CL
    return np.array([float(CL.CHART.v_of_s(b[1, 0])) for b in boxes])


def at_axis(boxes):
    boxes = np.asarray(boxes, float)
    return (boxes[:, 2, 0] == -1.0) | (boxes[:, 2, 1] == 1.0)


def counts(boxes, aS, aT, maxsub, win=None, aX=None):
    boxes = np.asarray(boxes, float)
    n = len(boxes)
    ns = np.ones(n, int); nt = np.ones(n, int); nx = np.ones(n, int)
    HS, HT = 2.0 ** -float(aS), 2.0 ** -float(aT)
    HX = 2.0 ** -float(aX) if aX is not None else None
    ax = at_axis(boxes) if n else np.zeros(0, bool)
    for i in range(n):
        if win is not None and not win[i]:
            continue
        hs = 0.5 * (boxes[i, 1, 1] - boxes[i, 1, 0]); ht = 0.5 * (boxes[i, 0, 1] - boxes[i, 0, 0])
        hx = 0.5 * (boxes[i, 2, 1] - boxes[i, 2, 0])
        j = [0, 0, 0]                                        # js, jt, jx
        while hs * 2.0 ** -j[0] > HS and j[0] < 20:
            j[0] += 1
        while ht * 2.0 ** -j[1] > HT and j[1] < 20:
            j[1] += 1
        if HX is not None and ax[i]:
            while hx * 2.0 ** -j[2] > HX and j[2] < 20:
                j[2] += 1
        while 2 ** sum(j) > maxsub:
            k = max(range(3), key=lambda a: (j[a], -a))
            j[k] -= 1
        ns[i], nt[i], nx[i] = 2 ** j[0], 2 ** j[1], 2 ** j[2]
    if aX is None:
        return ns, nt
    return ns, nt, nx


def sub_boxes(boxes, ns, nt, nx=None):
    """(M, 3, 2) sub-boxes and owner (M,): cell i's sub-boxes, t-major, then sigma, then x"""
    boxes = np.asarray(boxes, float)
    if nx is None:
        nx = np.ones(len(boxes), int)
    subs, own = [], []
    for i, b in enumerate(boxes):
        for (t0, t1) in edges(b[0, 0], b[0, 1], int(nt[i])):
            for (s0, s1) in edges(b[1, 0], b[1, 1], int(ns[i])):
                for (x0, x1) in edges(b[2, 0], b[2, 1], int(nx[i])):
                    subs.append([[t0, t1], [s0, s1], [x0, x1]]); own.append(i)
    return np.array(subs, float).reshape(-1, 3, 2), np.array(own, int)


def split_max(fn, boxes, ns, nt, nx=None):
    """{name: (n,)}: per cell the largest of fn's upper ends over its sub-boxes (+inf where one is not finite)"""
    boxes = np.asarray(boxes, float)
    subs, own = sub_boxes(boxes, ns, nt, nx)
    r = fn(subs)
    out = {}
    for k, v in r.items():
        v = np.asarray(v, float)
        v = np.where(np.isfinite(v), v, np.inf)
        o = np.full(len(boxes), -np.inf)
        np.maximum.at(o, own, v)
        out[k] = o
    return out, len(subs)


def cover(box, subs):
    """True iff every sub-box lies in box and their union is box (exact; the sub-boxes are products of a partition of
    each axis, as sub_boxes makes them: along each axis the distinct intervals must cover it, and every combination of
    them must be present)"""
    box = np.asarray(box, float); subs = np.asarray(subs, float)
    for s in subs:
        for a in range(3):
            if not (Fr(box[a, 0]) <= Fr(s[a, 0]) <= Fr(s[a, 1]) <= Fr(box[a, 1])):
                return False
    ivs = [sorted(set((Fr(s[a, 0]), Fr(s[a, 1])) for s in subs)) for a in range(3)]
    have = set(tuple((Fr(s[a, 0]), Fr(s[a, 1])) for a in range(3)) for s in subs)
    for c in ((p, q, r) for p in ivs[0] for q in ivs[1] for r in ivs[2]):
        if c not in have:
            return False
    def covers(iv, lo, hi):
        reach = Fr(lo)
        for a, b in sorted(iv):
            if a > reach:
                return False
            reach = max(reach, b)
        return reach >= Fr(hi)
    return all(covers(ivs[a], box[a, 0], box[a, 1]) for a in range(3))
