#!/usr/bin/env python3
"""device_1072.py -- are the numbers of DEVICE-1072.md, part 2, those of its sources?  Own code, stdlib only.
Each test makes one cell again from the sources' inputs, and looks that the page prints it.
  d01 beat      light's time over r, and 1.3 beats
  d02 where     2.4 r, in metres
  d03 depth     light's time over ell
  d04 pace      how far under light's pace a thing is with 36,000; 7,000 times its weight in push
  d05 push      all ends together: half the last one's push times their number, over E
  d06 leaving   the beats of the leaving, in seconds
  d07 lines     by light of 1/90; 1/95 in place of 1/126, the root of that times as many
  d08 push      that is 0.8 times the root of the lines, whatever the radius; the first so many need less than their weight
  d09 pull      1.41 weights on the slope, three times that on our slope, in newton
  d10 late      one ell late asks e times as many; each r of the drawn-out piece asks of an end its pull times r, over the last one's push
--selftest runs them and the broken copies."""
import math
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C, TEV = 299792458., 1.602176634e-7
BASE = dict(r=(7.0e-18, 1.76e-16), E=(1.05e19, 4.16e17), ell=(.667e-9, 10.607e-6), n=(1.7e9, 6.6e7), w=(34800., 288.), g=(3.6e4, 7.0e3), al=126., again=1.2,
            shut=1.311, reach=2.4, out=((1e19, 4e19), (5e20, 2e21)), soft=(90., 95.), half=.5)


def near(x, y, tol):
    return abs(x / y - 1) <= tol


def page():
    with open(os.path.join(HERE, "DEVICE-1072.md"), encoding="utf8") as f:
        return " ".join(f.read().split())


def tests(K, t):
    r, E, ell, n, w, g = (K[k] for k in ("r", "E", "ell", "n", "w", "g"))
    beat = [x / C for x in r]
    yield "d01", near(beat[0], 2.3e-26, .03) and near(beat[1], 5.9e-25, .03) and near(beat[0] * K["shut"], 3e-26, .05) and near(beat[1] * K["shut"], 8e-25, .05) \
        and "2.3e-26; 5.9e-25 s" in t and "3e-26; 8e-25 s" in t
    yield "d02", near(r[0] * K["reach"], 1.7e-17, .03) and near(r[1] * K["reach"], 4.2e-16, .03) and "1.7e-17; 4.2e-16 m" in t
    yield "d03", near(ell[0] / C, 2.2e-18, .03) and near(ell[1] / C, 3.5e-14, .03) and "2.2e-18; 3.5e-14 s" in t
    more = [n[i] * (K["al"] / K["soft"][i]) ** .5 for i in (0, 1)]
    yield "d04", near(.5 / g[0] ** 2, 4e-10, .05) and near(.5 / g[1] ** 2, 1e-8, .05) and "4e-10; 1e-8" in t
    share = [K["half"] * more[i] * g[i] * w[i] * TEV / E[i] for i in (0, 1)]
    yield "d05", near(share[0], 2e-8, .1) and near(share[1], 3e-11, .1) and "2e-8; 3e-11 of E" in t
    sec = [[b * beat[i] for b in K["out"][i]] for i in (0, 1)]
    yield "d06", near(sec[0][0], 2e-7, .2) and near(sec[0][1], 1e-6, .1) and near(sec[1][0], 3e-4, .1) and near(sec[1][1], 1e-3, .2) and "2e-7 to 1e-6; 3e-4 to 1e-3 s" in t
    yield "d07", near(more[0], 2.0e9, .03) and near(more[1], 7.6e7, .03) and "2.0e9; 7.6e7" in t
    root = [g[i] / more[i] ** .5 for i in (0, 1)]; light = [more[i] / g[i] for i in (0, 1)]
    yield "d08", near(root[0], .8, .03) and near(root[1], .8, .03) and near(light[0], 6e4, .1) and near(light[1], 1e4, .1) and "60,000; 10,000" in t
    pull = [3 * 2 ** .5 * E[i] / ell[i] for i in (0, 1)]
    yield "d09", near(pull[0], 6.7e28, .02) and near(pull[1], 1.7e23, .03) and "6.7e28; 1.7e23 N" in t
    again = [pull[i] * r[i] / more[i] / (g[i] * w[i] * TEV) for i in (0, 1)]
    yield "d10", near(math.e, 2.7, .01) and near(again[0], K["again"], .05) and near(again[1], K["again"], .05) and "1.2 times as much push again" in t and "2.7 times as many" in t


def run(K=BASE, t=None, show=True):
    t, ok = t or page(), []
    for name, good in tests(K, t):
        ok.append((name, good))
        if show:
            print("[%s] %s" % ("ok" if good else "FAIL", name))
    return ok


BROKEN = [("d01", "r", (8e-18, 2e-16)), ("d01", "shut", 2.6), ("d02", "reach", 1.2), ("d03", "ell", (1e-9, 1e-5)), ("d04", "g", (1e4, 1e3)), ("d05", "half", 2.),
          ("d05", "n", (1.7e10, 6.6e8)), ("d06", "out", ((1e20, 4e20), (5e21, 2e22))), ("d07", "soft", (137., 137.)), ("d07", "al", 137.), ("d08", "g", (2.9e4, 5.7e3)),
          ("d09", "E", (1e18, 4e16)), ("d10", "again", 2.)]

if __name__ == "__main__":
    good = run()
    caught = 0
    for name, key, v in BROKEN:
        bad = not dict(run(dict(BASE, **{key: v}), show=False))[name]
        caught += bad
        print("[%s] %s with %s changed" % ("caught" if bad else "MISSED", name, key))
    n = sum(g for _, g in good)
    print("selftest: %d/%d, broken copies caught: %d/%d" % (n, len(good), caught, len(BROKEN)))
    sys.exit(0 if n == len(good) and caught == len(BROKEN) else 1)
