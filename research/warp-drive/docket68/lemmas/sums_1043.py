#!/usr/bin/env python3
"""Item 1043, G: the sums behind the cypher program's rungs 2.0 and 4d.  Run with a python that has pyscf 2.15, one thread.

  sums_1043.py            does the sums not yet in ../SUMS-1043.tsv, stops after 50 s (call it again until "all done")
One method, one set of functions (B3LYP, def2-TZVP, its own core for the heavy ones from tin on): no error of its own is
claimed, it is there to catch a wrongly recalled number (3 in 100, 2 degrees), and to ask if a doubtful list can stand."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import sys
import time
import numpy as np
from pyscf import dft, gto, lib
from pyscf.geomopt.geometric_solver import optimize
lib.num_threads(1)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "SUMS-1043.tsv")
HOME = os.path.join(HERE, "..", "HOME-1043.tsv")
TMP = os.path.join(HERE, "..", "tmp")
XC, BAS, A = "b3lyp", "def2-tzvp", 0.529177210903


def mol(atoms, charge=0, spin=0, basis=BAS):
    heavy = any(gto.charge(a[0]) > 36 for a in atoms)
    return gto.M(atom=atoms, basis=basis, ecp=basis if heavy else {}, charge=charge, spin=spin, verbose=0)


def field(m):
    f = dft.RKS(m) if m.spin == 0 else dft.UKS(m)
    f.xc = XC
    f.grids.level = 3
    f.conv_tol = 1e-9
    return f


def energy(m):
    f = field(m)
    e = f.kernel()
    if not f.converged:
        f = f.newton()
        e = f.kernel()
    return e


def two(a, b, r0, spin):
    """smallest energy of a two-atom thing along its length, and the shake there (harmonic)"""
    e = {}

    def E(r):
        r = round(r, 5)
        if r not in e:
            e[r] = energy(mol([(a, (0, 0, 0)), (b, (0, 0, r))], spin=spin))
        return e[r]
    c, h = r0, 0.03
    for _ in range(4):
        y = [E(c - h), E(c), E(c + h)]
        step = h * (y[0] - y[2]) / (2 * (y[0] - 2 * y[1] + y[2]))
        c += max(-0.06, min(0.06, step))
        if abs(step) < 0.002:
            break
    k = (E(c - h) - 2 * E(c) + E(c + h)) / (h / A) ** 2
    ma, mb = (gto.mole.atom_mass_list(mol([(s, (0, 0, 0))], spin=gto.charge(s) % 2), isotope_avg=False)[0] for s in (a, b))
    mu = ma * mb / (ma + mb) * 1822.888486
    return c, np.sqrt(k / mu) * 219474.6313


def hyd(x, n, r0, ang):
    """centre with n hydrogens round it: length and angle where it comes to rest"""
    t = np.radians(ang)
    if n == 4:
        v = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
        P = [tuple(r0 / np.sqrt(3) * np.array(u, float)) for u in v]
    elif n == 3:
        s = np.sqrt(2 * (1 - np.cos(t)) / 3)                          # sine of an arm's lean from the axis
        P = [(r0 * s * np.cos(f), r0 * s * np.sin(f), r0 * np.sqrt(1 - s * s)) for f in (0, 2 * np.pi / 3, 4 * np.pi / 3)]
    else:
        P = [(r0 * np.sin(t / 2), 0, r0 * np.cos(t / 2)), (-r0 * np.sin(t / 2), 0, r0 * np.cos(t / 2))]
    q = optimize(field(mol([(x, (0, 0, 0))] + [("H", p) for p in P])), maxsteps=25, prefix=os.path.join(TMP, "h"))
    X = q.atom_coords() * A
    d = [X[i] - X[0] for i in range(1, n + 1)]
    c = d[0] @ d[1] / np.linalg.norm(d[0]) / np.linalg.norm(d[1])
    return float(np.mean([np.linalg.norm(u) for u in d])), float(np.degrees(np.arccos(c)))


def checks():
    for l in open(HOME, encoding="utf-8"):
        f = l.rstrip("\n").split("\t")
        if f[0] == "two":
            n, s = f[1], []
            while n:
                e = n[:2] if len(n) > 1 and n[1].islower() else n[:1]
                n = n[len(e):]
                s.append(e)
                if n[:1] == "2":
                    s.append(e); n = n[1:]
            yield "two " + f[1], lambda s=s, f=f: two(s[0], s[1], float(f[5]), 2 if f[4] == "2" else 0)
        elif f[0] == "hyd" and f[3] != "17":
            n = {"14": 4, "15": 3, "16": 2}[f[3]]
            x = f[1].replace("H" + str(n), "").replace("H2", "") if f[1] != "H2O" else "O"
            yield "hyd " + f[1], lambda x=x, n=n, f=f: hyd(x, n, float(f[5]), float(f[6]))


def stand(atoms, charge, spin, parts):
    """let a doubtful thing go from near the drawn shape: [energy over its lightest parts in kJ/mol, longest join that
    any atom has to its nearest neighbour or to the centre, whole or apart]"""
    B = "def2-svpd"
    rng = np.random.default_rng(3)
    P = [(s, tuple(np.array(x, float) + rng.normal(0, 0.03, 3))) for s, x in atoms]
    q = optimize(field(mol(P, charge, spin, B)), maxsteps=60, prefix=os.path.join(TMP, "s"))
    X = q.atom_coords() * A
    far = max(np.linalg.norm(x - X[0]) for x in X[1:])
    e = energy(q)
    for at, c, s in parts:
        if at == "proton":
            continue
        if len(at) > 2:
            e -= energy(optimize(field(mol(at, c, s, B)), maxsteps=40, prefix=os.path.join(TMP, "p")))
        else:
            e -= energy(mol(at, c, s, B)) if len(at) == 1 else min(energy(mol([at[0], (at[1][0], (0, 0, r))], c, s, B))
                                                                   for r in (at[1][1][2] - 0.01, at[1][1][2], at[1][1][2] + 0.01))
    return e * 2625.4996, far, "whole" if far < 1.7 else "apart"


def doubtful():
    u = 1 / np.sqrt(3)
    T4 = [(u, u, u), (u, -u, -u), (-u, u, -u), (-u, -u, u)]
    arm = lambda r, V: [("H", tuple(r * np.array(v, float))) for v in V]
    c = lambda s: (s, (0, 0, 0))
    T3 = [(np.cos(f), np.sin(f), 0.35) for f in (0, 2 * np.pi / 3, 4 * np.pi / 3)]
    flat = [(np.cos(f), np.sin(f), 0) for f in (0, 2 * np.pi / 3, 4 * np.pi / 3)]
    H, prot = ([("H", (0, 0, 0))], 0, 1), ("proton", 1, 0)
    nh3, h2o = [c("N")] + arm(0.97, T3), [c("O"), ("H", (0.76, 0, 0.59)), ("H", (-0.76, 0, 0.59))]
    ch4, h2 = [c("C")] + arm(1.09, T4), [("H", (0, 0, 0)), ("H", (0, 0, 0.75))]
    five = [c("C")] + arm(1.1, flat) + [("H", (0, 0, 1.3)), ("H", (0, 0, -1.3))]
    bent = [c("C")] + arm(1.1, [(np.cos(f), np.sin(f), -0.25) for f in (0, 2 * np.pi / 3, 4 * np.pi / 3)]) + \
        [("H", (0.48, 0, 1.1)), ("H", (-0.48, 0, 1.1))]
    return [("NH4", [c("N")] + arm(1.04, T4), 0, 1, [(nh3, 0, 0), H]), ("NH4+", [c("N")] + arm(1.03, T4), 1, 0, [(nh3, 0, 0), prot]),
            ("OH3", [c("O")] + arm(0.96, T3), 0, 1, [(h2o, 0, 0), H]), ("OH3+", [c("O")] + arm(0.96, T3), 1, 0, [(h2o, 0, 0), prot]),
            ("CH5", five, 0, 1, [(ch4, 0, 0), H]), ("CH5+", bent, 1, 0, [([c("C")] + arm(1.09, flat), 1, 0), (h2, 0, 0)]),
            ("CH3", [c("C")] + arm(1.08, flat), 0, 1, [([c("C"), ("H", (0.99, 0, 0.4)), ("H", (-0.99, 0, 0.4))], 0, 2), H]),
            ("NH2", [c("N"), ("H", (0.8, 0, 0.64)), ("H", (-0.8, 0, 0.64))], 0, 1, [([c("N"), ("H", (0, 0, 1.04))], 0, 2), H]),
            ("OH", [c("O"), ("H", (0, 0, 0.97))], 0, 1, [([c("O")], 0, 2), H]),
            ("CO", [c("C"), ("O", (0, 0, 1.13))], 0, 0, [([c("C")], 0, 2), ([c("O")], 0, 2)])]


def jobs():
    yield from checks()
    for n, at, q, s, parts in doubtful():
        yield "stand " + n, lambda at=at, q=q, s=s, parts=parts: stand(at, q, s, parts)


def main():
    os.makedirs(TMP, exist_ok=True)
    have = {l.split("\t")[0] for l in open(OUT, encoding="utf-8")} if os.path.exists(OUT) else set()
    t0 = time.time()
    for name, go in jobs():
        if name in have:
            continue
        if time.time() - t0 > 35:
            print("more to do")
            return 1
        t = time.time()
        try:
            v = go()
        except Exception as e:                                        # told, not hidden
            v = ("failed: " + type(e).__name__ + " " + str(e)[:60],)
        with open(OUT, "a", encoding="utf-8") as f:
            f.write(name + "\t" + "\t".join(x if isinstance(x, str) else "%.4f" % x for x in v) + "\t%.0f s\n" % (time.time() - t))
        print(name, v, round(time.time() - t), "s", flush=True)
    print("all done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
