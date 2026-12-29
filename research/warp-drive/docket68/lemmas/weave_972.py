#!/usr/bin/env python3
"""weave_972.py -- the drawing "Fields that weave through each other" of the bulk map (item 972), held to the cloud.

The page's own script is read for its two arrangements, and its way of strewing dots is made again here, own code.
w1  the four ways and steepnesses on the page are those of cloud_972.py; at right angles all alike.
w2  the dots of gravity's cloud follow the held wave's share, Om^-6 over the four hidden ways: at right angles against
    the shadow 1 - (1 + 3q)/(1 + q)^3 in both views; at other angles against a weighed draw of its own.
w3  the dots of a field lie on its sheet and follow Om^-7 there: s/(1 + s) by a law of betas (3, 4).
w4  each field's part in holding the cloud, a quarter each, and 0.34, 0.22, 0.27, 0.17, as the page has it.
w5  the trembling step keeps both spreads (it sends as many back as over).
w6  what the page tells of a place: gravity Om^-2, clocks Om^-1: 1/4, 1/9, 1/16 and 1/2, 1/3, 1/4.

python3 weave_972.py [--selftest | --mutants | --browser]   (--browser asks the page itself for its dots, eight draws)
"""
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
from scipy.stats import beta

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.environ.get("BULKMAP") or os.path.join(HERE, "..", "bulkmap.html")
R = np.array([.1, .25, .5, 1., 2., 4.])
RIGHT, OTHER = (np.eye(4), np.ones(4)), None
MUT = ""


def om(x, sh):
    return 1 + np.abs(x @ sh[0].T) @ sh[1]


def other():
    n = np.array([[1., 0, 0, 0], [.45, .893, 0, 0], [-.6, .62, .5, 0], [.75, -.3, .3, .5]])
    return n / np.linalg.norm(n, axis=1)[:, None], np.array([1., .8, .9, .7])


def strew(i, N, sh, rng):
    """the page's way: a direction by rho^-4 (rho^-3 on a sheet), then rho r by a ratio of two gammas"""
    d, out = (4 if i < 0 else 3), []
    x = rng.normal(size=(60 * N, 4))
    if i >= 0:
        x -= (x @ sh[0][i])[:, None] * sh[0][i]
    x /= np.linalg.norm(x, axis=1)[:, None]
    rho = om(x, sh) - 1
    lo = rho.min() * .97
    take = rng.uniform(size=len(rho)) < (lo / rho)**(d if MUT != "w2" else 1)
    x, rho = x[take][:N], rho[take][:N]
    s = rng.gamma(4, size=len(x)) / rng.gamma(2, size=len(x)) if i < 0 else \
        rng.gamma(3, size=len(x)) / rng.gamma(4 if MUT != "w3" else 2, size=len(x))
    return x * (s / rho)[:, None]


def shadow(q):
    return 1 - (1 + 3 * q) / (1 + q)**3


def below(v):
    return np.array([(v < q).mean() for q in R])


def weighed(sh, rng, N=1500000):
    """how much of Om^-6 lies within r of the middle, by a draw of another law, weighed"""
    r = rng.gamma(4, size=N) / rng.gamma(1.8, size=N)
    d = rng.normal(size=(N, 4))
    d /= np.linalg.norm(d, axis=1)[:, None]
    w = om(r[:, None] * d, sh)**-6. * (1 + r)**5.8
    return np.array([w[r < q].sum() for q in R]) / w.sum()


def page():
    t = open(PAGE, encoding="utf-8").read()
    m = re.findall(r"n: (\[\[.*?\]\])(\.map\(unit\))?, k: (\[.*?\]), s: (\[.*?\])", t)
    num = lambda s: np.array(json.loads(re.sub(r"(?<![\d])\.(\d)", r"0.\1", s)))
    return t, [(num(a) / np.linalg.norm(num(a), axis=1)[:, None], num(k), num(s)) for a, _, k, s in m]


def w1():
    _, sh = page()
    n, k = other()
    if MUT == "w1":
        k = k[::-1]
    sys.path.insert(0, HERE)
    import cloud_972 as c
    ok = len(sh) == 2 and np.allclose(sh[0][0], np.eye(4)) and np.allclose(sh[0][1], 1)
    ok &= np.allclose(sh[1][0], n) and np.allclose(sh[1][1], k) and np.allclose(c.SLANT, n) and np.allclose(c.STEEP, k)
    return ok, "two arrangements on the page, the second as in cloud_972.py"


def w2():
    rng = np.random.default_rng(1)
    x = strew(-1, 40000, RIGHT, rng)
    a = [np.abs(below(np.abs(x[:, c]).sum(axis=1)) - shadow(R)).max() for c in ([0, 1], [2, 3])]
    y = strew(-1, 40000, other(), rng)
    b = np.abs(below(np.linalg.norm(y, axis=1)) - weighed(other(), rng)).max()
    return max(a + [b]) < .012, f"off by {max(a):.3f} at right angles, {b:.3f} at other angles"


def w3():
    rng, dev = np.random.default_rng(2), []
    for i in range(4):
        x = strew(i, 40000, RIGHT, rng)
        dev += [np.abs(x[:, i]).max(), np.abs(below(np.abs(x).sum(axis=1)) - beta.cdf(R / (1 + R), 3, 4)).max()]
    y = strew(2, 20000, other(), rng)
    s = om(y, other()) - 1                                    # rho r has the same law at any angles
    dev += [np.abs(y @ other()[0][2]).max(), np.abs(below(s) - beta.cdf(R / (1 + R), 3, 4)).max()]
    return max(dev) < .013, f"off by {max(dev):.3f}"


def w4():
    """thin sheets: steepness times the integral of Om^-7 over the sheet"""
    rng, sh, out = np.random.default_rng(3), other(), []
    N = 400000
    r = rng.gamma(3, size=N) / rng.gamma(2.5, size=N)
    d = rng.normal(size=(N, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    for i in range(4):
        B = np.linalg.svd(sh[0][i:i + 1])[2][1:]
        out.append(sh[1][i] * (om((r[:, None] * d) @ B, sh)**-7. * (1 + r)**5.5).mean())
    out = np.array(out) / sum(out)
    want = page()[1][1][2] if MUT != "w4" else np.full(4, .25)
    return np.abs(out - want).max() < .01 and np.allclose(page()[1][0][2], .25), \
        "parts " + ", ".join(f"{v:.3f}" for v in out)


def w5():
    rng, sh = np.random.default_rng(4), other()
    x, y = strew(-1, 20000, sh, rng), strew(1, 20000, sh, rng)
    n, p = sh[0][1], (6 if MUT != "w5" else 3)
    a, b = below(np.linalg.norm(x, axis=1)), below(np.linalg.norm(y, axis=1))
    for _ in range(300):
        d = .3 * rng.normal(size=x.shape)
        go = rng.uniform(size=len(x)) < (om(x, sh) / om(x + d, sh))**p
        x = np.where(go[:, None], x + d, x)
        d = .3 * rng.normal(size=y.shape)
        d -= (d @ n)[:, None] * n
        go = rng.uniform(size=len(y)) < (om(y, sh) / om(y + d, sh))**7.
        y = np.where(go[:, None], y + d, y)
    dev = max(np.abs(below(np.linalg.norm(x, axis=1)) - a).max(), np.abs(below(np.linalg.norm(y, axis=1)) - b).max())
    return dev < .02 and np.abs(y @ n).max() < 1e-9, f"moved by {dev:.3f} in 300 steps"


def w6():
    t, _ = page()
    f = om(np.array([[1., 0, 0, 0], [2, 0, 0, 0], [3, 0, 0, 0]]), RIGHT)
    want = "¼ of ours, two reaches ⅑, three 1/16. Clocks there run at ½, ⅓ and ¼" if MUT != "w6" else "½ of ours, two"
    ok = np.allclose(f**-2., [1 / 4, 1 / 9, 1 / 16]) and np.allclose(1 / f, [1 / 2, 1 / 3, 1 / 4])
    return ok and want in t and "n(f ** -2)" in t and "n(1 / f)" in t, "the page's sentence and its readout"


CHECKS = [w1, w2, w3, w4, w5, w6]
JS = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
const er=[];p.on('pageerror',e=>er.push(String(e)));await p.goto('file://'+process.argv[2]);const o={};
for(const q of [0,1]){let A=[];for(let k=0;k<8;k++){
await p.evaluate(q=>{document.getElementById('wv'+(1-q)).click();document.getElementById('wv'+q).click()},q);
A=A.concat(await p.evaluate(()=>weave972()))}o[q]=A}
console.log(JSON.stringify({o,er}));await b.close()})()"""


def browser():
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "w.js")
        open(f, "w").write(JS)
        got = json.loads(subprocess.run(["node", f, os.path.abspath(PAGE)], capture_output=True, text=True).stdout)
    a, b = (np.array(got["o"][q]) for q in "01")
    g, h = a[a[:, 0] < 0][:, 1:], b[b[:, 0] < 0][:, 1:]
    dev = [np.abs(below(np.abs(g[:, c]).sum(axis=1)) - shadow(R)).max() for c in ([0, 1], [2, 3])]
    dev.append(np.abs(below(np.linalg.norm(h, axis=1)) - weighed(other(), np.random.default_rng(5))).max())
    s = np.abs(a[a[:, 0] >= 0][:, 1:]).sum(axis=1)
    dev.append(np.abs(below(s) - beta.cdf(R / (1 + R), 3, 4)).max())
    print("the page's own dots:", len(a), len(b), "off by", ", ".join(f"{v:.3f}" for v in dev), "errors", got["er"])
    return max(dev) < .02 and not got["er"]


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--browser":
        sys.exit(not browser())
    if arg == "--mutants":
        left = []
        for c in CHECKS:
            MUT = c.__name__
            try:
                left += [c.__name__] if c()[0] else []
            except Exception:
                pass
        print(len(CHECKS) - len(left), "of", len(CHECKS), "broken copies caught", left)
        sys.exit(bool(left))
    res = [(c.__name__, *c()) for c in CHECKS]
    for r in res:
        print(r[0], "ok " if r[1] else "BAD", r[2])
    print(sum(bool(r[1]) for r in res), "of", len(res), "pass")
    sys.exit(not all(r[1] for r in res))
