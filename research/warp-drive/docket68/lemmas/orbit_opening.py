#!/usr/bin/env python3
"""orbit_opening.py -- item 687: elements 119 to 122, and how something shared between two geometries opens.

M, 687: "look specifically at the spectra information of periodic elements 119-122. It almost looks like the table
starts over with a spectra signature within those elements that mimics hydrogen. Entanglement happens not between the
same geometry in two positions, but two different geometries that mimic each other".

An outer electron with angular momentum l = 4 (a g electron) meets two hollows in an atom: a wide shallow one far out,
and in a heavy atom a narrow deep one inside, with a wall between.

  O1 (read; computed) The index's own rows.  COORDINATES-2.13 gives all 3504 rows of elements 119 and 120 the shift 0
     and the bound 0, just as it gives hydrogen's.  They are blanks.  The record's channel equation gives 119 the shifts
     6.04, 5.68, 4.83 and 3.66 for s, p, d and f.  From l = 4 on it gives 0, for 119 as for hydrogen, and that zero is
     real.
  O2 (read; computed) The one-electron elements.  An outer s electron reads as a hydrogen level of number n*: 1.59 in
     lithium, rising to 1.87 in caesium, then turning back: 1.83 in francium and 1.69 in 119, below potassium.  With no
     limit to the speed of light it would be 2.28 (the walk table, Hartree-Fock).
  O3 (read, the walk table) The 5g level stands at hydrogen's own -1/50 in every element to 120.
  O4 (computed, local exchange, c = 137.036) The walk carried on past 120.  To 122 the 5g orbit is hydrogen's: level
     -0.0200 to -0.0204 and mean width 26 to 28, where hydrogen has -0.0200 and 27.5.  At 123 it is inside, 0.8 wide.
     So 119 to 122 are the last four before the opening, in this field.  In the walk's Hartree-Fock field it is still
     outside at 124, started from outside or from inside (data/orbit_hf_687.json).  Published fields put it at 125 (READ,
     2301.01740 and 2402.02609).  With no limit to the speed of light it comes at 120.
  O5 (computed) The two hollows at 122 are different geometries.  The outer has its bottom at 19 to 20 and 0.025 deep:
     hydrogen's, l(l + 1) = 20 and 1/40.  The inner has it at 0.32 and is more than 8 deep.  The wall is 0.68 high.
  O6 (computed) Turn the nuclear charge up smoothly from 122 to 123.  The inner hollow's level sinks, and it meets
     hydrogen's levels one by one from the top: 8, 7, 6 and at last 5.  Away from a meeting the electron is wholly on
     one side.  At the meeting it is in both, half and half, and the two states are 0.0005 apart.  The window is about
     0.002 of one unit of charge wide.
  O7 (computed) After it the outer hollow's levels are what they were, to 0.0001.  One level more is inside, and the
     outer ones have moved up one name: what was 5g is now 6g.  The outside still looks like hydrogen.
  O8 (computed, exact) What the meeting does, for any two hollows.  With half gap g and mismatch m the far side's most
     is g^2 / (g^2 + m^2), all of it at a match however thick the wall; the wall sets only the time, pi hbar / 2g.  And
     the same state seen still is half and half, one bit of "here or there".

WHAT THIS IS NOT.  No real element stands on the meeting, since charge comes in whole units.  The neutral atom's own
field makes the change sudden and not shared (READ, Griffin, Cowan and Pindzola 1986).  The field is local exchange, with
the spin's own part averaged out, and past 112 that part matters (the record's own domain clause).  O6 leaves out the
light correction to the outer electron's motion, which moves the meeting by a quarter of a unit and not its form.

python3 orbit_opening.py [--selftest | --mutants]
"""
import csv
import importlib.util
import math
import os
import sys

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402

MUT = {}
WORDS = ("mimics hydrogen", "two different geometries that mimic each other",
         "look specifically at the spectra information of periodic elements 119-122")
C = 137.035999
OG = "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6 7s2 5f14 6d10 7p6"
IONISATION = {3: 5.391715, 19: 4.340664, 55: 3.893906, 87: 4.072741, 119: 4.7839}   # eV: NIST; 119 from 2509.05509
RYDBERG = 13.605693


def load(name, *path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def index_rows():
    """O1: the shifts and bounds of the rows of hydrogen, 118, 119 and 120; and the record's equation at 119 and 1"""
    path = os.path.join(ROOT, "drive", "The Method Materials", "COORDINATES-2_13.csv")
    seen = {}
    with open(path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if row["Z"] in ("1", "118", "119", "120"):
                n, zeros = seen.get(row["Z"], (0, 0))
                seen[row["Z"]] = (n + 1, zeros + (float(row["delta"]) == 0 and float(row["B"]) == 0))
    pop = load("populate_oo", "tools", "populate.py")
    return seen, {z: [pop.channel_delta(z, 1, l, "aufbau") for l in range(6)] for z in (1, 119)}


def table():
    """O2, O3: n* of the outer s electron, and the 5g level, from the walk table (Hartree-Fock)"""
    star, five = {}, []
    with open(os.path.join(ROOT, "LOWDIN-WALK.tsv"), encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["field"] != "hf":
                continue
            if row["Z"] == "119":
                star[row["c"]] = (-2 * float(row["D_ent"])) ** -0.5
            if row["c"] != "inf":
                five += [float(p[3:]) for p in row["spectrum"].split(";") if p.startswith("5g:")]
    return star, five


class Atom:
    """the record's walk instrument, on a grid twice as coarse, and the outer g electron's two hollows"""
    def __init__(self):
        self.lw = load("lowdin_walk_oo", "tools", "lowdin_walk.py")
        self.g = self.lw.Grid(h=0.01)
        self.r = np.array(self.g.r)

    def walk(self, last=123):
        """O4: the entrant, the 5g level and its mean width, element by element from 119"""
        lw, cfg, state, spec, out = self.lw, self.lw.parse_cfg(OG), None, None, {}
        c = None if MUT.get("no_limit") else C
        for z in range(119, last + 1):
            state, spec = lw.step(self.g, z, cfg, c, state, spec)
            level = {lw.ch_name(k): e for e, k in spec}
            sol = lw.solve(lw.Field(self.g, z, state["V_cand"]), 5, 4, c, level["5g"])
            wide = lw.integral([p * p * q for p, q in zip(sol[1], self.g.r2)], self.g.h)
            out[z] = (lw.ch_name(spec[0][1]), level["5g"], wide)
            cfg = dict(cfg)
            cfg[spec[0][1]] = cfg.get(spec[0][1], 0) + 1
        return out

    def field(self, z):
        """the ion's potential at a charge between 122 and 123, the last 6f electron there in part"""
        cfg = self.lw.parse_cfg(OG + " 8s2 7d1")
        if z > 122:
            cfg[(6, 3)] = z - 122
        return np.array(self.lw.scf(self.g, z, cfg, C)["V_cand"]) - z / self.r

    def levels(self, v, k=5, l=4):
        """the lowest k levels of l in the potential v, their share inside the wall, on x = ln r"""
        r, h, i0 = self.r, self.g.h, np.searchsorted(self.r, 1e-3)
        d = (1 / h ** 2 + 0.125 + l * (l + 1) / 2 + r ** 2 * v) / r ** 2
        e = -0.5 / h ** 2 / (r[:-1] * r[1:])
        val, vec = eigh_tridiagonal(d[i0:], e[i0:], select="i", select_range=(0, k - 1))
        return val, (vec[r[i0:] < 1.48] ** 2).sum(0)

    def hollows(self, v, l=4):
        """O5: the bottoms (place, depth) of the hollows and the height of the wall between"""
        i = (self.r > 0.1) & (self.r < 60)
        r, u = self.r[i], (v + l * (l + 1) / 2 / self.r ** 2)[i]
        low = np.where((u[1:-1] < u[:-2]) & (u[1:-1] < u[2:]))[0] + 1
        top = np.where((u[1:-1] > u[:-2]) & (u[1:-1] > u[2:]))[0] + 1
        return [(float(r[j]), float(u[j])) for j in low], max(float(u[j]) for j in top)

    def meeting(self):
        """O6, O7: from 122.6 to 122.7, where the inner level meets the outer ones"""
        a, b = self.field(122.6), self.field(122.7)

        def at(t):
            return self.levels((1 - t) * a + t * b)
        ts = np.linspace(0, 1, 201)
        share = [at(t)[1] for t in ts]
        met = [k + 5 for k in range(3, -1, -1) if any(0.3 < s[k] < 0.7 for s in share)]
        low = np.array([s[0] for s in share])
        k = int(np.argmax(low > 0.44))
        meet = brentq(lambda t: at(t)[1][0] - at(t)[1][1], ts[k - 3], ts[k + 2], xtol=1e-12)
        val, both = at(meet)
        whole = at(1)[1][0]                                         # an inner state's own share: its tail is outside
        edge = [brentq(lambda t: at(t)[1][0] - f * whole, ts[0], ts[-1], xtol=1e-9) for f in (0.25, 0.75)]
        return {"place": 122.6 + 0.1 * meet, "gap": val[1] - val[0], "share": both[:2] / whole, "met": met,
                "window": 0.1 * (edge[1] - edge[0]), "before": at(0), "after": at(1)}


def two_hollows():
    """O8: from the two-state equation itself: the far side's most, the time it takes, and the bits of the still state"""
    def most(g, m):
        val, vec = np.linalg.eigh(np.array([[m, g], [g, -m]]))
        t = np.linspace(0, math.pi / (val[1] - val[0]), 2001)
        amp = (np.exp(-1j * np.outer(t, val)) * vec[0] * vec[1]).sum(1)
        p = abs(amp) ** 2
        return float(p.max()), float(t[p.argmax()] * g / (math.pi / 2)), float(vec[0, 0] ** 2)
    out = {(g, m): most(g, m) for g in (1.0, 1e-3) for m in (0.0, g, 10 * g)}
    p = out[(1.0, 0.0)][2]
    return out, -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def compute():
    atom = Atom()
    text = " ".join(el._item(687).split())
    return {"words": all(w in text for w in WORDS), "index": index_rows(), "table": table(), "walk": atom.walk(),
            "hollows": atom.hollows(atom.field(122.0)), "meeting": atom.meeting(), "two": two_hollows()}


def checks(o):
    r = [("O0", "read", "M's words 687", o["words"])]
    seen, eq = o["index"]
    blanks = seen["119"][1] + seen["120"][1]
    r.append(("O1", "read; computed", "rows with shift 0 and bound 0: hydrogen %d of %d, 118 %d of %d, 119 and 120 %d "
              "of %d; the record's equation gives 119 %s" % (*seen["1"][::-1], *seen["118"][::-1], blanks,
                                                          seen["119"][0] + seen["120"][0],
                                                          ", ".join("%.2f" % v for v in eq[119])),
              blanks == 3504 and seen["1"] == (8, 8) and abs(eq[119][0] - 6.04) < 0.01 and eq[119][4:] == [0, 0]
              and eq[1] == [0] * 6))
    star = {z: (RYDBERG / e) ** 0.5 for z, e in IONISATION.items()}
    hf, five = o["table"]
    r.append(("O2", "read; computed", "n*: %s; the walk table's 119: %.2f, and %.2f with no limit to light's speed"
              % (", ".join("%d %.2f" % kv for kv in star.items()), hf["137.035999"], hf["inf"]),
        star[3] < star[119] < star[19] < star[87] < star[55] and abs(hf["137.035999"] - star[119]) < 0.02
        and hf["inf"] > 2.2))
    r.append(("O3", "read", "the 5g level in %d elements: %.6f to %.6f" % (len(five), min(five), max(five)),
              len(five) > 100 and max(abs(v + 0.02) for v in five) < 5e-6))
    w = o["walk"]
    r.append(("O4", "computed", "5g: " + "; ".join("%d %.4f, %.1f wide" % (z, v[1], v[2]) for z, v in w.items()),
              all(abs(w[z][1] + 0.02) < 5e-4 and 26 < w[z][2] < 27.6 for z in range(119, 123))
              and w[123][1] < -0.1 and w[123][2] < 1))
    low, top = o["hollows"]
    r.append(("O5", "computed", "at 122: bottoms at %s; the wall %.2f high" % (
        " and ".join("%.2f, %.3f deep" % (a, -b) for a, b in low), top),
        len(low) == 2 and low[0][0] < 0.4 and low[0][1] < -8 and abs(low[1][0] - 20) < 1
        and abs(low[1][1] + 0.025) < 2e-4 and top > 0.6))
    m = o["meeting"]
    r.append(("O6", "computed", "the inner level meets hydrogen's %s; the last at charge %.4f, the two states %.5f "
              "apart and %.0f and %.0f percent inside; the window %.4f wide" % (
                  ", ".join(map(str, m["met"])), m["place"], m["gap"], *(100 * m["share"]), m["window"]),
              m["met"] == [8, 7, 6, 5] and 3e-4 < m["gap"] < 7e-4 and all(0.47 < s < 0.53 for s in m["share"])
              and 1e-3 < m["window"] < 3e-3))
    (e0, s0), (e1, s1) = m["before"], m["after"]
    r.append(("O7", "computed", "the outer levels before %s and after %s; inside before %.4f, after %.2f" % (
        ", ".join("%.4f" % v for v in e0[:4]), ", ".join("%.4f" % v for v in e1[1:5]), s0[0], s1[0]),
        np.abs(e0[:4] - e1[1:5]).max() < 1e-4 and s0[0] < 1e-3 and s1[0] > 0.8))
    two, bits = o["two"]
    ok = all(abs(v[0] - g * g / (g * g + mm * mm)) < 1e-5 for (g, mm), v in two.items())
    r.append(("O8", "computed, exact", "across at a match %.4f and %.4f, at one gap off %.2f, at ten %.4f; the still "
              "state holds %.4f bit" % (two[(1.0, 0.0)][0], two[(1e-3, 0.0)][0], two[(1.0, 1.0)][0],
                                        two[(1.0, 10.0)][0], bits),
              ok and abs(bits - 1) < 1e-9 and abs(two[(1e-3, 0.0)][1] - 1) < 1e-3))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """no_limit: light's speed without a limit, so that the walk opens at 120 and not at 123"""
    MUT["no_limit"] = True
    bad = [x[0] for x in checks(compute()) if not x[3]]
    MUT.clear()
    print("  [%s] no_limit: %s" % ("caught" if "O4" in bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % ("O4" in bad))
    return "O4" in bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
