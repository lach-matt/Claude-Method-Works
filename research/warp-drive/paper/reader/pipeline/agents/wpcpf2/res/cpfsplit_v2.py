"""WP-CPF2 (B): the split of a leaf in sigma and t, for any per-cell enclosure.  Standalone (numpy and fractions only), so
another module can call it with its own enclosure function.

  counts(boxes, aS, aT, maxsub, win=None)
                                  per cell (ns, nt) = (2^js, 2^jt), the least js, jt >= 0 with sigma's half-width / 2^js
                                  <= 2^-aS and t's / 2^jt <= 2^-aT, reduced (the larger of js, jt first) until
                                  ns * nt <= maxsub; (1, 1) where the mask win is False.  A choice, not a bound: any
                                  counts give a valid upper end.
  vlow(boxes, elems, mode)        v at each box's lower sigma end, by the element's own chart (production: prodbg.VLAY's
                                  box j, v = m'_j + h'_j sigma; provisional: cells.CHART.v_of_s); for a window in v.
  sub_boxes(boxes, ns, nt)        the sub-boxes, sigma cut into ns and t into nt parts at the exact rational points
                                  lo + j (hi - lo) / n, each end rounded outward to binary64 (the lower end down, the upper
                                  end up), x unchanged.  The ends at the leaf's own lo and hi are those floats themselves,
                                  so every sub-box lies in the leaf and the sub-boxes cover it (checked exactly by cover()).
  split_max(fn, boxes, ns, nt)    fn(sub-boxes) -> {name: (M,) upper ends}; per cell and name, the largest over the cell's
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


def counts(boxes, aS, aT, maxsub, win=None):
    boxes = np.asarray(boxes, float)
    n = len(boxes)
    ns = np.ones(n, int); nt = np.ones(n, int)
    HS, HT = 2.0 ** -float(aS), 2.0 ** -float(aT)
    for i in range(n):
        if win is not None and not win[i]:
            continue
        hs = 0.5 * (boxes[i, 1, 1] - boxes[i, 1, 0]); ht = 0.5 * (boxes[i, 0, 1] - boxes[i, 0, 0])
        js = 0
        while hs * 2.0 ** -js > HS and js < 20:
            js += 1
        jt = 0
        while ht * 2.0 ** -jt > HT and jt < 20:
            jt += 1
        while 2 ** (js + jt) > maxsub:
            if js >= jt and js > 0:
                js -= 1
            elif jt > 0:
                jt -= 1
            else:
                break
        ns[i], nt[i] = 2 ** js, 2 ** jt
    return ns, nt


def sub_boxes(boxes, ns, nt):
    """(M, 3, 2) sub-boxes and owner (M,): cell i's sub-boxes, t-major then sigma"""
    boxes = np.asarray(boxes, float)
    subs, own = [], []
    for i, b in enumerate(boxes):
        for (t0, t1) in edges(b[0, 0], b[0, 1], int(nt[i])):
            for (s0, s1) in edges(b[1, 0], b[1, 1], int(ns[i])):
                subs.append([[t0, t1], [s0, s1], [b[2, 0], b[2, 1]]]); own.append(i)
    return np.array(subs, float).reshape(-1, 3, 2), np.array(own, int)


def split_max(fn, boxes, ns, nt):
    """{name: (n,)}: per cell the largest of fn's upper ends over its sub-boxes (+inf where one is not finite)"""
    boxes = np.asarray(boxes, float)
    subs, own = sub_boxes(boxes, ns, nt)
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
    """True iff every sub-box lies in box and their union is box (exact; the sub-boxes are products of a t-partition
    and a sigma-partition each covering its interval, x unchanged, as sub_boxes makes them)"""
    box = np.asarray(box, float); subs = np.asarray(subs, float)
    for s in subs:
        for a in range(3):
            if not (Fr(box[a, 0]) <= Fr(s[a, 0]) <= Fr(s[a, 1]) <= Fr(box[a, 1])):
                return False
    # the union of products of intervals is the product box iff along each axis the distinct intervals cover the axis
    # and every combination is present
    ts = sorted(set((Fr(s[0, 0]), Fr(s[0, 1])) for s in subs)); ss = sorted(set((Fr(s[1, 0]), Fr(s[1, 1])) for s in subs))
    have = set((Fr(s[0, 0]), Fr(s[0, 1]), Fr(s[1, 0]), Fr(s[1, 1])) for s in subs)
    if any((t[0], t[1], q[0], q[1]) not in have for t in ts for q in ss):
        return False
    if any(Fr(s[2, 0]) != Fr(box[2, 0]) or Fr(s[2, 1]) != Fr(box[2, 1]) for s in subs):
        return False
    def covers(iv, lo, hi):
        reach = Fr(lo)
        for a, b in sorted(iv):
            if a > reach:
                return False
            reach = max(reach, b)
        return reach >= Fr(hi)
    return covers(ts, box[0, 0], box[0, 1]) and covers(ss, box[1, 0], box[1, 1])
