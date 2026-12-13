#!/usr/bin/env python3
"""Read the 95 % upper limit on the Yukawa strength from Fig. 5 (bottom panel) of
Lee, Adelberger, Cook, Fleischer and Heckel, Phys. Rev. Lett. 124, 101101 (2020),
arXiv:2002.11761v1, as the figure's own vector paths give it.

    pdftocairo -svg -f 4 -l 4 2002.11761v1.pdf page4.svg
    python3 -I readcurve.py page4.svg

The figure is drawn as two-point line segments under one affine transform.  The
axes are calibrated on the figure's own tick marks: the three long ticks of the
bottom axis are the decades 1e-5, 1e-4 and 1e-3 m, and the ten long ticks of the
left axis the decades 1e-3 to 1e6.  The three heavy curves in the experiment's own
colour are its results of 2004, 2007 and 2020; they are told apart by where each
crosses strength 1, which the three papers print (197, 56 and 38.6 micrometres).
Nothing is fitted: values between vertices are interpolated on the log-log axes
on which the curve is drawn.  Standard library only.
"""
import math
import re
import sys

COLOUR = 'rgb(33.300781%, 0%, 100%)'
HEAVY = 'stroke-width="13.0392"'


def segments(svg, colour, extra=""):
    out = []
    for e in re.findall(r'<path\b[^>]*>', svg):
        if 'transform="matrix(0.049269' not in e or colour not in e or extra not in e:
            continue
        d = re.search(r' d="([^"]+)"', e).group(1)
        p = []
        for seg in re.finditer(r'([ML])\s*([-\d.eE ]*)', d):
            v = [float(x) for x in seg.group(2).split()]
            p += [(v[i], v[i + 1]) for i in range(0, len(v) - 1, 2)]
        if len(p) == 2:
            width = float(re.search(r'stroke-width="([^"]+)"', e).group(1))
            out.append((p[0], p[1], width))
    return out


def calibrate(svg):
    black = segments(svg, 'stroke="rgb(0%, 0%, 0%)"')
    frame = [s for s in black if abs(s[2] - 10.5) < 1.0]
    x0 = min(min(s[0][0], s[1][0]) for s in frame)
    y0 = min(min(s[0][1], s[1][1]) for s in frame)
    xt = sorted({round(a[0], 2) for a, b, w in black
                 if abs(a[0] - b[0]) < 0.01 and abs(min(a[1], b[1]) - y0) < 1
                 and 100 < abs(a[1] - b[1]) < 120})
    yt = sorted({round(a[1], 2) for a, b, w in black
                 if abs(a[1] - b[1]) < 0.01 and abs(min(a[0], b[0]) - x0) < 1
                 and 100 < abs(a[0] - b[0]) < 120})
    assert len(xt) == 3 and len(yt) == 10, (xt, yt)
    dx = (xt[2] - xt[0]) / 2.0
    dy = (yt[9] - yt[0]) / 9.0
    # the minor ticks left of the first long tick put the left edge at 2e-6 m
    assert abs((xt[0] - x0) / dx - math.log10(5)) < 2e-3
    lx = lambda x: -5 + (x - xt[0]) / dx
    ly = lambda y: -3 + (y - yt[0]) / dy
    return lx, ly, (xt, yt, dx, dy)


def chains(segs):
    out = [[segs[0][0], segs[0][1]]]
    for a, b, w in segs[1:]:
        if math.dist(out[-1][-1], a) < 0.5:
            out[-1].append(b)
        else:
            out.append([a, b])
    return out


def interp(curve, x, col=0):
    """curve: list of (log10 range, log10 strength); read column 1-col at column col = x."""
    hits = []
    for p, q in zip(curve, curve[1:]):
        a, b = p[col], q[col]
        if (a - x) * (b - x) <= 0 and a != b:
            t = (x - a) / (b - a)
            hits.append(p[1 - col] + t * (q[1 - col] - p[1 - col]))
    return hits


def main(path):
    svg = open(path, encoding="utf-8").read()
    lx, ly, cal = calibrate(svg)
    print("long ticks, bottom axis:", cal[0], " decade =", round(cal[2], 3))
    print("long ticks, left axis  :", cal[1][0], "...", cal[1][-1], " decade =", round(cal[3], 3))
    cs = chains(segments(svg, COLOUR, HEAVY))
    curves = [[(lx(x), ly(y)) for x, y in c] for c in cs]
    for k, c in enumerate(curves):
        cross = [10 ** v * 1e6 for v in interp(c, 0.0, col=1)]
        print("curve %d: %d vertices, range %.3g to %.3g m, strength 1 at %s um"
              % (k, len(c), 10 ** min(p[0] for p in c), 10 ** max(p[0] for p in c),
                 ", ".join("%.2f" % v for v in cross)))
    new = min(curves, key=lambda c: min(10 ** v for v in interp(c, 0.0, col=1)))
    old = sorted(curves, key=lambda c: min(10 ** v for v in interp(c, 0.0, col=1)))[1]
    for lam in (38.6e-6, 56e-6, 85e-6, 88.1e-6, 87.5e-6, 88.7e-6, 100e-6):
        print("range %6.1f um: 2020 curve %.4f   2007 curve %.4f"
              % (lam * 1e6, 10 ** interp(new, math.log10(lam))[0],
                 10 ** interp(old, math.log10(lam))[0]))
    print("vertices of the 2020 curve between 30 and 130 um (um, strength):")
    v = sorted((10 ** a * 1e6, 10 ** b) for a, b in new if 30e-6 <= 10 ** a <= 130e-6)
    print(", ".join("(%.2f, %.4f)" % p for p in v))
    print("vertices of the 2007 curve between 50 and 100 um (um, strength):")
    v = sorted((10 ** a * 1e6, 10 ** b) for a, b in old if 50e-6 <= 10 ** a <= 100e-6)
    print(", ".join("(%.2f, %.4f)" % p for p in v))


if __name__ == "__main__":
    main(sys.argv[1])
