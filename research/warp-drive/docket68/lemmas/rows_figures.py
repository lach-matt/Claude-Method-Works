#!/usr/bin/env python3
"""rows_figures.py -- item 720: the figures that the row drafts bring in, worked again from the record's own instruments.

read      the lemmas named below, imported by path and not changed
computed  R1 the part of a small hole's glow that goes into the bulk, and half of it, the far side's (like sides)
          R2 the large hole's bound (ell/4 pi r0)^2, its half, and what the last part of the life adds (estimate)
          R3 the horizon's excess at the large end, of the area and of the radius
          R4 the large end's write at the Earth cap: the register's 2.2e56 s, 671's rate, and the real glow's
          R5 the time by which information has to be leaving, for a hole whose charges stay in (estimate: that they do)
          R6 the charge's own lines against E      R7 the least write of the example, light alone, in lives and in N
          R8 the holding size and the most charges  R9 the write at the example with its one charge
assumed   what those instruments assume

python3 rows_figures.py [--selftest | --mutants]
"""
import contextlib
import io
import math
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alike_sides as al  # noqa: E402
import body_now as bn  # noqa: E402
import charges_in as ci  # noqa: E402
import face2_open as fo  # noqa: E402
import i3_free as i3  # noqa: E402
import write_massless as wm  # noqa: E402

MUT = {}
HB, C, G, LN2, PI = 1.054571817e-34, 299792458.0, 6.6743e-11, math.log(2), math.pi
OLD, NEW, EX, LIFE = 1.088e29, 2.5e28, 2742570311524972, 8.57e14
HALF = 0.5


def bulk_p():
    return sum(wm.heat(k, wm.TH)[0] for k in ("bulk tensor", "bulk vector", "bulk scalar"))


def r1():
    b, out, half = bulk_p(), {}, 1.0 if MUT.get("whole") else HALF
    for name, bits, ell, n in (("example, 10.6 um", EX, wm.TOP, 0), ("example, 0.667 nm", EX, wm.LOW, 0),
                               ("body, 0.667 nm", NEW, wm.LOW, 0), ("body, 46 nm", NEW, 4.6e-8, 0),
                               ("body, 10.6 um, none", NEW, wm.TOP, 0), ("body, 10.6 um, 15500 x 1", NEW, wm.TOP, 15500),
                               ("body, 10.6 um, 15500 x 12", NEW, wm.TOP, 186000)):
        p = wm.glow(bits, ell)["p"] + n * PI / 12 * wm.TH ** 2
        out[name] = (b / p, half * b / p, p)
    light, nu = 2 * wm.heat("vector", wm.TH)[0], 6 * wm.heat("spinor", wm.TH)[0]
    out["cold: light, bulk"] = (b / (b + light), half * b / (b + light), b + light)
    out["cold: light, neutrinos, bulk"] = (b / (b + light + nu), half * b / (b + light + nu), b + light + nu)
    return out


def r2(cold):
    wide = [(wm.TOP / (4 * PI * r)) ** 2 for r in (10 * wm.TOP, 8.87e-3)]
    # the last part: a hole r_h = ell wide holds 3 pi c^4 ell/(8 G) by the small end's law, against c^4 r0/2G
    last = [(3 * PI / 8) / (r / 2 / wm.TOP) for r in (10 * wm.TOP, 8.87e-3)]
    return wide, [HALF * x for x in wide], [x * cold for x in last]


def r3():
    f = 93 / 250
    return f / 6, f / 12, 100 * (math.sqrt(1 + f / 600) - 1)


def r4():
    with contextlib.redirect_stdout(io.StringIO()):
        w = fo.write_and_open()
    n = fo.N_STAR
    heat, per, slip, was = wm.large()
    page = (wm.waves()["page vector"][0], wm.waves()["page axial"][0])
    life = LN2 / (12 * PI * sum(page))
    return {"reg": w["tau_L"] * w["gm"], "clock": w["gm"], "per": was, "right": was[1] * n * w["gm"],
            "real": per * n * w["gm"], "per real": per, "life real": life, "r0": w["r0"]}


def r5():
    out = {"none": i3.deadline(4 / 3, 0.75)[1], "676, count as r_h^2": i3.deadline(2.0, 1.5)[1],
           "count kept, all heat along the lines": i3.deadline(2.0, 0.75)[1],
           "count as r_h": i3.deadline(2.0, 1.0)[1]}
    plain = wm.glow(NEW, wm.TOP)["p"]
    for k in (1, 12):
        line = k * 15470 * PI / 12 * wm.TH ** 2
        q = (4 / 3 * plain + 2 * line) / (plain + line)
        out["body, %d a step" % k] = i3.deadline(q, 0.75)[1]
        out["lines over plain, %d" % k] = line / plain
    return out


def r6():
    out = {}
    for name, bits, n in (("old body", OLD, 25000), ("body", NEW, 15470), ("example", EX, 1)):
        w = wm.hole(bits, wm.TOP)
        lines = ci.bill(n, w["rh"])[3]
        out[name] = (lines, w["E"], lines / w["E"])
    return out


def r7():
    w = wm.write(EX, wm.TOP)["clocks"]
    return {k: (v, v / LIFE, v / EX) for k, v in w.items() if k in ("record", "floor", "light", "no echo")}


def r9():
    o = {}
    base = wm.glow(EX, wm.TOP)["p"]
    for k in (1, 12):
        t = {}
        for n in (0, 1):
            whole = base + n * k * PI / 12 * wm.TH ** 2
            t[n] = EX * LN2 / wm.bath(whole, ("vector",), (2,))[1]
        o[k] = (t[0], t[1], k * PI / 12 * wm.TH ** 2 / base)
    return o


def checks():
    a, r = r1(), []
    r.append(("R1", all(abs(a[k][1] - v) < 2e-4 for k, v in (("example, 10.6 um", 0.0029), ("body, 0.667 nm", 0.0036),
                                                            ("body, 10.6 um, none", 0.0148)))
              and abs(a["cold: light, bulk"][1] - 0.149) < 1e-3))
    b = r2(a["cold: light, bulk"][1])
    r.append(("R2", "%.1e" % b[0][0] == "6.3e-05" and "%.1e" % b[1][0] == "3.2e-05"))
    c = r3()
    r.append(("R3", "%.3f %.3f" % c[:2] == "0.062 0.031" and abs(c[2] / c[1] - 1) < 1e-3))
    d = r4()
    r.append(("R4", "%.1e" % d["reg"] == "2.2e+56" and "%.1e" % d["right"] == "5.5e+55" and 9e57 < d["real"] < 1.1e58))
    e = r5()
    r.append(("R5", abs(e["none"] - 0.526) < 5e-4 and abs(e["676, count as r_h^2"] - 0.237) < 5e-4
              and abs(e["body, 1 a step"] - 0.418) < 1e-3))
    f = r6()
    r.append(("R6", abs(f["body"][0] - 0.61) < 0.01 and 0.9e-18 < f["body"][2] < 1.1e-18))
    g = r7()
    r.append(("R7", "%.2g %.2g %.2g" % (g["light"][0], g["no echo"][0], g["floor"][0]) == "2.1e+15 2.7e+15 6.9e+14"))
    return r


def show():
    for k, v in r1().items():
        print("R1 %-30s bulk %.5f, far side %.2e, power %.4g" % (k, *v))
    cold = r1()["cold: light, bulk"][1]
    print("R2 (l/4 pi r0)^2 at 10 l and at 8.87 mm: %.3e %.2e; halves %.3e %.2e; the last part at most %.2e %.2e" % sum(
        (tuple(x) for x in r2(cold)), ()))
    print("R3 area %.4f, radius %.4f, by the root at r0 = 10 l %.4f" % r3())
    print("R4", {k: v if isinstance(v, list) else "%.4g" % v for k, v in r4().items()})
    print("R5", {k: "%.4g" % v for k, v in r5().items()})
    print("R6", {k: ["%.3g" % x for x in v] for k, v in r6().items()})
    print("R7 (clocks, lives, a bit)", {k: ["%.4g" % x for x in v] for k, v in r7().items()})
    print("R8 held with nothing added from (bits), and a body from ell (m):", al.limits()[:2])
    print("R9 example, light alone, clocks with 0 and 1 charge, lines over plain", {k: ["%.4g" % x for x in v]
                                                                                for k, v in r9().items()})


def main():
    if "--mutants" in sys.argv:
        MUT["whole"] = True
        bad = [n for n, ok in checks() if not ok]
        print("mutant whole (both sides counted as the far one):", "caught by " + ", ".join(bad) if bad else "MISSED")
        return bool(bad)
    if "--selftest" in sys.argv:
        r = checks()
        print("\n".join("  [%s] %s" % ("ok" if ok else "FAIL", n) for n, ok in r))
        print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r)))
        return all(ok for _, ok in r)
    show()
    return True


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
