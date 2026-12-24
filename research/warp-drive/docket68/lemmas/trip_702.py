#!/usr/bin/env python3
"""trip_702.py -- item 702: a body's trip with two things put right at once: how many bits a body is (body_bits.py), and
a write that lets in nothing with rest mass (write_massless.py).

  T0 (imported) The old figures come back: 1.088e29 bits, and the register's 26 minutes and 11 hours.
  T1 (computed) The hole, its energy and its write with light alone, for the new count N = 2.5e28 (structure and what
     lies against what), for the same body without the arrangement of its water, 2.9e27, and for the old count beside
     them.
  T2 (computed; estimate) At the largest l a body's hole needs magnetic charges (684), and then the heat goes out along
     their lines.  The write with light alone for the number of charges each count needs.
  T3 (computed) The whole bill: the energy at the opening, and what the write sends through.

ASSUMED.  Everything the two instruments assume.  The charges are 684's, at the largest l, an estimate; at the smallest
l a body needs none.  The new count is a code that was written and read back on model networks, not on simulated water.

python3 trip_702.py [--selftest | --mutants | --table]
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import alike_sides as al  # noqa: E402
import write_massless as wm  # noqa: E402

MUT = {}
COUNTS = {"old": 1.088e29, "new": 2.5e28, "dry": 2.9e27}
LOW, TOP = 0.667e-9, wm.TOP


def need(bits):
    """T2: 684's charges for a hole of `bits` at the largest l: the record's own figure, scaled as its root law has it"""
    if "body" not in al.__dict__.get("_c702", {}):
        al._c702 = {"body": 24700.0}
    return al._c702["body"] * (bits / COUNTS["old"]) ** (1 / 3)


def trip(bits):
    bits = COUNTS["old"] if MUT.get("old") else bits
    out = {}
    for tag, ell in (("low", LOW), ("top", TOP)):
        w = wm.write(bits, ell)
        out[tag] = {"rh": w["hole"]["rh"], "E": w["hole"]["E"], "record": w["s"]["record"], "least": w["s"]["floor"],
                    "light": (w["s"]["light"], w["s"]["no echo"]), "through": w["energy"]}
    out["charges"] = need(bits)
    ln = wm.lines(count=out["charges"], bits=bits, ell=TOP)
    out["lines"] = (min(ln[k]["guided"] for k in (1, 12)), max(ln[k]["no echo"] for k in (1, 12)))
    out["lines through"] = (min(ln[k]["energy"] for k in (1, 12)), max(ln[k]["energy"] for k in (1, 12)))
    return out


def compute():
    return {k: trip(v) for k, v in COUNTS.items()}


def span(a, b=None):
    def one(s):
        for u, d in (("d", 86400), ("h", 3600), ("min", 60)):
            if s >= d:
                return "%.3g %s" % (s / d, u)
        return "%.3g s" % s
    return one(a) if b is None else "%s to %s" % (one(a), one(b))


def table(o):
    for k, v in o.items():
        print("%s: %.3g bits, %.3g charges at the top" % (k, COUNTS[k], v["charges"]))
        for tag in ("low", "top"):
            q = v[tag]
            print("  %s: r_h %.3g m, E %.3g J, register's way %s, least %s, light alone %s, %.2f E through the write" % (
                tag, q["rh"], q["E"], span(q["record"]), span(q["least"]), span(*q["light"]), q["through"]))
        print("  top with charges: %s, %.2g to %.2g E through" % ((span(*v["lines"]),) + v["lines through"]))


def checks(o):
    r = [("T0", "imported", "the register's way gives %s and %s for the old count" % (
        span(o["old"]["low"]["record"]), span(o["old"]["top"]["record"])),
        abs(o["old"]["low"]["record"] / 1582 - 1) < 0.01 and abs(o["old"]["top"]["record"] / 39786 - 1) < 0.01)]
    n = o["new"]
    r.append(("T1", "computed", "the new count: %.2g to %.2g J, light alone %s at the smallest l" % (
        n["top"]["E"], n["low"]["E"], span(*n["low"]["light"])),
        0.36 < n["low"]["E"] / o["old"]["low"]["E"] < 0.40 and n["low"]["light"][0] < o["old"]["low"]["light"][0] / 4))
    r.append(("T2", "computed; estimate", "with %.3g charges at the largest l: %s" % (n["charges"], span(*n["lines"])),
              10 < n["lines"][0] < n["lines"][1] < 3600))
    r.append(("T3", "computed", "through the write goes %.2f to %.2f of the energy of the opening, and %.2g to %.2g "
              "with the charges" % (n["top"]["through"], n["low"]["through"], n["lines through"][0], n["lines through"][1]),
              0.5 < n["top"]["through"] < n["low"]["through"] < 2))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """old: the old count used for every body"""
    MUT["old"] = True
    bad = [x[0] for x in checks(compute()) if not x[3]]
    MUT.clear()
    print("  [%s] old: %s\nmutants: %d/1" % ("caught" if "T1" in bad else "MISSED", ", ".join(bad), "T1" in bad))
    return "T1" in bad


if __name__ == "__main__":
    if "--table" in sys.argv:
        table(compute())
        sys.exit(0)
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
