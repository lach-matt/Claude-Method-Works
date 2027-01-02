#!/usr/bin/env python3
"""Item 1043, G, stage 2: the electrons' sums, cores held still.  Run with a python that has pyscf 2.15, one thread.
  sums2_1043.py   does what isn't yet in ../SUMS2-1043.json, stops after 40 s; call again until "all done"
Strength of light enters through light-speed effects only (one-component exact two-component Hamiltonian, no spin-orbit).
Everything is in own units of the place, which at weight 1 and strength a are: length 1/a, energy a^2 of ours."""
import json
import os
os.environ["OMP_NUM_THREADS"] = "1"
import sys
import time
import numpy as np
from pyscf import dft, fci, gto, lib, mp, scf
from pyscf.geomopt.geometric_solver import optimize
lib.num_threads(1)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "SUMS2-1043.json")
TMP = os.path.join(HERE, "..", "tmp")
A0, C0, CM = 0.529177210903, 137.035999084, 219474.6313
S6 = (0.30, 0.45, 0.65, 1.0, 1.25, 1.6)


def field(m, xc, a=None):
    """a: light's strength over ours; None leaves light-speed effects out"""
    f = dft.RKS(m) if m.spin == 0 else dft.UKS(m)
    f.xc, f.conv_tol, f.grids.level = xc, 1e-10, 3
    if a is not None:
        lib.param.LIGHT_SPEED = C0 / a
        f = f.sfx2c1e()
    return f


def E(atoms, basis, xc="b3lyp", a=None, spin=0):
    f = field(gto.M(atom=atoms, basis=basis, spin=spin, verbose=0), xc, a)
    e = f.kernel()
    assert f.converged
    return e


def low(f, x, h, n=4):
    """the lowest point of f along a line, by parabolas"""
    mem = {}
    g = lambda u: mem.setdefault(round(u, 6), None) or mem.__setitem__(round(u, 6), f(round(u, 6))) or mem[round(u, 6)]
    for _ in range(n):
        y = g(x - h), g(x), g(x + h)
        s = h * (y[0] - y[2]) / (2 * (y[0] - 2 * y[1] + y[2]))
        x += max(-2 * h, min(2 * h, s))
        if abs(s) < h / 12:
            break
    return x, g(x), (g(x - h) - 2 * g(x) + g(x + h)) / h ** 2


def unc(s, b):
    return gto.uncontract(gto.basis.load(b, s))


def h2(basis="cc-pvtz", R=None):
    out = []
    for r in R or np.concatenate([np.arange(0.40, 1.5, 0.05), np.arange(1.5, 4.01, 0.25)]):
        m = gto.M(atom="H 0 0 0; H 0 0 %f" % r, basis=basis, verbose=0)
        out.append([float(r), float(fci.FCI(scf.RHF(m).run()).kernel()[0])])
    return out


def xh(x, basis, xc, a, r0):
    b = {x: unc(x, basis), "H": unc("H", "def2-tzvp")}
    r, e, k = low(lambda r: E([(x, (0, 0, 0)), ("H", (0, 0, r))], b, xc, a), r0, 0.03)
    return [r, e, k]


def xh2(x, basis, xc, a, r0, t0):
    b = {x: unc(x, basis), "H": unc("H", "def2-tzvp")}
    def at(r, t):
        t = np.radians(t) / 2
        return E([(x, (0, 0, 0)), ("H", (r * np.sin(t), 0, r * np.cos(t))), ("H", (-r * np.sin(t), 0, r * np.cos(t)))], b, xc, a)
    r, t = r0, t0
    for _ in range(2):
        r = low(lambda u: at(u, t), r, 0.02, 2)[0]
        t, e, k = low(lambda u: at(r, u), t, 3.0, 2)
    return [r, t, e, (at(r, 180.0) - e) * 2625.5]


def nh3(xc, a, betas):
    """along the umbrella: angle of the arms from the axis; the arm's length set free at each"""
    out, r = [], 1.01
    for b in betas:
        s, c = np.sin(np.radians(b)), np.cos(np.radians(b))
        f = lambda r: E([("N", (0, 0, 0))] + [("H", (r * s * np.cos(p), r * s * np.sin(p), r * c)) for p in (0, 2 * np.pi / 3, 4 * np.pi / 3)],
                        "def2-tzvpd", xc, a)
        r, e, _ = low(f, r, 0.015, 2)
        out.append([b, r, e])
    return out


def h2o2(xc, t):
    """twist t: 180 opposite, 0 same side, else set free"""
    o, c = np.radians(100), np.radians(t)
    X = [("O", (0, 0, 0)), ("O", (0, 0, 1.45)), ("H", (0.97 * np.sin(o), 0, 0.97 * np.cos(o))),
         ("H", (0.97 * np.sin(o) * np.cos(c), 0.97 * np.sin(o) * np.sin(c), 1.45 - 0.97 * np.cos(o)))]
    q = optimize(field(gto.M(atom=X, basis="def2-tzvpd", verbose=0), xc), maxsteps=30, prefix=os.path.join(TMP, "o"))
    R = q.atom_coords() * A0
    b1, b2, b3 = R[0] - R[2], R[1] - R[0], R[3] - R[1]
    n1, n2 = np.cross(b1, b2), np.cross(b2, b3)
    tw = np.degrees(np.arctan2(np.dot(np.cross(n1, n2), b2 / np.linalg.norm(b2)), n1 @ n2))
    an = np.degrees(np.arccos(-(b1 @ b2) / np.linalg.norm(b1) / np.linalg.norm(b2)))
    return [abs(float(tw)), float(field(q, xc).kernel()), float(np.linalg.norm(b2)), float(np.linalg.norm(b1)), float(an)]


W1 = [("O", (0, 0, 0)), ("H", (0.757, 0.587, 0)), ("H", (-0.757, 0.587, 0))]
W2 = [("O", (0, 0, 0)), ("H", (0, 0, 0.965)), ("H", (0.933, 0, -0.245)),
      ("O", (-0.08, 0, 2.91)), ("H", (-0.35, 0.757, 3.42)), ("H", (-0.35, -0.757, 3.42))]


def waters():
    """two waters and one: place of rest, and the shaking of each in mass-weighted form, for any weights of the cores"""
    from pyscf.hessian import thermo
    out = {}
    for n, X in (("one", W1), ("two", W2)):
        q = optimize(field(gto.M(atom=X, basis="def2-svpd", verbose=0), "b3lyp"), maxsteps=40, prefix=os.path.join(TMP, "w"))
        h = field(q, "b3lyp").run().Hessian().kernel()
        k = h.shape[0]
        out[n] = {"Z": [int(z) for z in q.atom_charges()], "X": q.atom_coords().tolist(), "H": h.transpose(0, 2, 1, 3).reshape(3 * k, 3 * k).tolist()}
    return out


def tie():
    """two waters' pull at that place, each kind with the other's functions beside it (MP2)"""
    d = json.load(open(OUT))["waters"]
    X = [(("H", "O")[z == 8], tuple(np.array(x) * A0)) for z, x in zip(d["two"]["Z"], d["two"]["X"])]
    g = lambda i: [("ghost-" + s if k in i else s, x) for k, (s, x) in enumerate(X)]
    e = []
    for at in (X, g((3, 4, 5)), g((0, 1, 2))):
        m = gto.M(atom=at, basis="def2-tzvpd", verbose=0)
        f = scf.RHF(m).run(conv_tol=1e-10)
        e.append(float(mp.MP2(f, frozen=(2 if at is X else 1)).run().e_tot))
    return (e[1] + e[2] - e[0]) * CM


def planar():
    """methane flat: what it costs to turn a carbon's hand over without letting go; and a C-H join let go"""
    f = lambda r: E([("C", (0, 0, 0)), ("H", (r, 0, 0)), ("H", (-r, 0, 0)), ("H", (0, r, 0)), ("H", (0, -r, 0))], "def2-tzvp")
    u = 1.0892 / np.sqrt(3)
    t = E([("C", (0, 0, 0))] + [("H", (u * i, u * j, u * i * j)) for i in (1, -1) for j in (1, -1)], "def2-tzvp")
    c3 = E([("C", (0, 0, 0))] + [("H", (1.08 * np.cos(p), 1.08 * np.sin(p), 0)) for p in (0, 2 * np.pi / 3, 4 * np.pi / 3)], "def2-tzvp", spin=1)
    return [(low(f, 1.09, 0.03)[1] - t) * 2625.5, (c3 + E([("H", (0, 0, 0))], "def2-tzvp", spin=1) - t) * 2625.5]


def jobs():
    yield "h2", h2
    for xc in ("b3lyp", "pbe0"):
        for a in S6 if xc == "b3lyp" else (0.30, 1.0, 1.6):
            yield "HI %s %.2f" % (xc, a), lambda xc=xc, a=a: xh("I", "dyall-v2z", xc, a, 1.615)
    for xc in ("b3lyp", "pbe0"):
        yield "NH3 " + xc, lambda xc=xc: nh3(xc, None, (60, 64, 68, 72, 76, 80, 85, 90))
        for t in (112, 180, 0):
            yield "H2O2 %s %d" % (xc, t), lambda xc=xc, t=t: h2o2(xc, t)
    yield "waters", waters
    yield "tie", tie
    yield "planar", planar
    for a in (0.30, 1.0, 1.6):
        yield "NH3 ridge %.2f" % a, lambda a=a: nh3("b3lyp", a, (68, 90))
    for a in (0.30, 1.0, 1.6):
        yield "H2S b3lyp %.2f" % a, lambda a=a: xh2("S", "def2-tzvp", "b3lyp", a, 1.343, 92.5)
        yield "H2O b3lyp %.2f" % a, lambda a=a: xh2("O", "def2-tzvp", "b3lyp", a, 0.962, 105.2)
    # added after the first look: cc-pvtz gave home's join 1.3 in 100 too weak, over the limit laid down
    yield "h2 big", lambda: h2("cc-pvqz", (0.40, 0.50, 0.58, 0.66, 0.74, 0.82, 0.92, 1.05, 1.2, 1.45, 1.8, 2.3, 3.0, 4.0))
    for a in (0.30, 1.0, 1.6):
        yield "H2Te b3lyp %.2f" % a, lambda a=a: xh2("Te", "dyall-v2z", "b3lyp", a, 1.661, 90.5)


def main():
    os.makedirs(TMP, exist_ok=True)
    D, t0 = (json.load(open(OUT)) if os.path.exists(OUT) else {}), time.time()
    for n, go in jobs():
        if n in D:
            continue
        if time.time() - t0 > 40:
            print("more to do")
            return 1
        t = time.time()
        try:
            D[n] = go()
        except Exception as e:
            D[n] = "failed: %s %s" % (type(e).__name__, str(e)[:80])
        D[n + " s"] = round(time.time() - t)
        json.dump(D, open(OUT + ".n", "w")); os.replace(OUT + ".n", OUT)
        print(n, str(D[n])[:200], D[n + " s"], "s", flush=True)
    print("all done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
