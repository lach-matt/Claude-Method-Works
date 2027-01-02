#!/usr/bin/env python3
"""thirtysix_864.py -- the numbers of the bulk map's section on the 36 places (items 864 and 865).  Page: bulkmap.html.

Nothing new is worked here.  It takes the periodic table's 36 from data/cells_864.json, gravity's 36 from
data/parts_864.json, both seated with a second reader each, and the trip, since item 1069, from
trip_holdcan_1069.json (the theorem's hole, on our plane alone; until then parts_864.json's own), makes them small, and puts them into the page as one block.

  t1  the block in the page is what the two seated files give                                              exact
  t2  25 shut, 10 real, 1 helium's; the three whose turn a real orbit takes                                exact
  t3  e(n)'s eleven are 0.093 as deep and 3.28 times as wide; c(n)'s and d(n)'s are ours                   exact
  t4  the ten in lines: a four and a six 0.050 apart without; seven steps with; 27 comes lowest            exact
  t5  hydrogen's 3d and 2s change places between 2.35e4 and 4.7e4 T                                        computed
  t6  gravity's: 8 on at rest, 28 nought; the trip lights three kinds of part and no more                  exact
  t7  the sentences of the section carry the same numbers as the data                                      exact

python3 thirtysix_864.py --selftest | --mutants | --put PAGE
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
PAGE = os.path.join(os.path.dirname(HERE), "bulkmap.html")
OPEN, SHUT = '<script type="application/json" id="data36">', "</script>"
MUT = set()


def seated():
    out = []
    for name in ("cells_864.json", "parts_864.json"):
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            out.append(json.load(f))
    with open(os.path.join(HERE, "trip_holdcan_1069.json"), encoding="utf-8") as f:
        out[1]["trip"] = [dict(moment=t["m"], where=t["w"], on={k: dict(what=v) for k, v in t["on"].items()}) for t in json.load(f)]
    return out


def build():
    c, p = seated()
    ten = lambda s: [x for x in s if 27 <= x["cell"] <= 36]
    us = []
    for u in c["universes"]:
        s = c["states"][u["id"]]
        he, d = s[0], ten(s)
        us.append(dict(id=u["id"], L=u["light"], he=[he["depth_eV"], he["width_nm"], he["own_element"]],
                       d=[d[0]["depth_eV"], d[0]["width_nm"], d[0]["host"]],
                       own=[[x["own_element"], x["own_eV"] or None, x["first_filled"]] for x in d],
                       asks=s[1]["chart asks"], off=[he["against_ours"], d[0]["against_ours"]]))
    if "deep e" in MUT:
        us[3]["d"][0] = 0.47
    ln = c["lines"]
    turn = lambda q: q and [q["by"], q["atom"], q["from_tesla"]]
    block = dict(
        u=us, cells=[[x["cell"], x["row"], x["column"], x["name"], x["m"], x["two_s"], turn(x["turn_taken"])]
                     for x in c["cells"]],
        z=ln["z_cm1"], x=round(ln["x_per_tesla"], 6), line=4.135667696e-15,
        h=[[r[0], r[1], r[2], r[3], r[5]] for r in ln["hydrogen_eV"]["rows"]],
        dir=p["directions"],
        parts=[[x["row"], x["col"], x["title"], x["does"], x["here"], x["data"], x["on_by"], int(x["size"])]
               for x in p["parts"]],
        reg={k: dict(by=r["held_by"], n=r["how_many"], io=[r["inside"], r["passages"], r["shut"]],
                     c=[[x["pushed_by"]["plane"], x["pushed_by"]["walls"]] if x["on"] else x["mirrors"]
                        for x in r["cells"]]) for k, r in p["regions"].items()},
        trip=[dict(m=t["moment"], w=t["where"], on={k: v["what"] for k, v in t["on"].items()}) for t in p["trip"]])
    if "a fourth turn" in MUT:
        block["cells"][6][6] = ["3d", "none", 1.0]
    if "no tie" in MUT:
        block["z"] = 0.0
    if "size off" in MUT:
        block["parts"][0][7] = 0
    if "2s sinks" in MUT:
        for r in block["h"]:
            r[4] += 3
    return block


def text(b):
    return json.dumps(b, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def split(page):
    i = page.index(OPEN) + len(OPEN)
    return page[:i], page[i:page.index(SHUT, i)], page[page.index(SHUT, i):]


def put(path):
    with open(path, encoding="utf-8") as f:
        a, _, z = split(f.read())
    with open(path, "w", encoding="utf-8") as f:
        f.write(a + text(build()) + z)
    print("put", path)


def ten(b, tesla):
    """the ten places' shifts, 1/cm; the lines run so that place 27 lies lowest; the page has the same few lines"""
    x, z, out = -b["x"] * tesla, b["z"], {}
    for no, _, _, name, m, s, _ in b["cells"]:
        if name == "3d":
            j = m + s / 2
            root = math.sqrt(x * x + 2 * x * j * z + 6.25 * z * z) / 2
            out[no] = s * m / 2 * z + x * (m + s) if abs(j) == 2.5 else -z / 4 + x * j - s * root
    return out


def checks(page):
    b, r = build(), []
    have = split(page)[1]
    if "old block" in MUT:
        have = have.replace("1.5221", "1.5222", 1)
    r.append(("t1", have == text(b), "%d bytes of data" % len(text(b).encode())))
    kind = lambda n: sum(x[3] in n for x in b["cells"])
    turns = {x[0]: x[6][0] for x in b["cells"] if x[6]}
    r.append(("t2", (kind(("1p", "1d", "2d")), kind(("3d",)), kind(("1s",))) == (25, 10, 1) and
              turns == {2: "3d", 12: "2p", 17: "3d"}, "turns taken: %s" % turns))
    u = {x["id"]: x for x in b["u"]}
    r.append(("t3", abs(u["e"]["d"][0] / u["x"]["d"][0] - 0.093) < 5e-4 and
              abs(u["e"]["d"][1] / u["x"]["d"][1] - 3.28) < 0.01 and
              u["c"]["d"][:2] == u["x"]["d"][:2] == u["d"]["d"][:2],
              "e(n) %.4f, %.3f" % (u["e"]["d"][0] / u["x"]["d"][0], u["e"]["d"][1] / u["x"]["d"][1])))
    lo, hi = ten(b, 1e-9), ten(b, 300.0)
    at = sorted(round(v, 5) for v in lo.values())
    steps = sorted({round(v / (b["x"] * 300)) for v in hi.values()})
    r.append(("t4", [at.count(v) for v in sorted(set(at))] == [6, 4] and abs(at[-1] - at[0] - 0.0498) < 2e-4 and
              steps == list(range(-3, 4)) and min(hi, key=hi.get) == 27, "%s; steps %s" % (sorted(set(at)), steps)))
    over = [(q[0], q[3] > q[4]) for q in b["h"]]
    r.append(("t5", [v for _, v in over] == sorted(v for _, v in over) and
              2.8e4 < max(t for t, v in over if not v) < 3e4,
              "3d first deeper in the row after %.2g T" % max([t for t, v in over if not v] or [0])))
    lit = {k for t in b["trip"] for k in t["on"]}
    r.append(("t6", sum(q[7] for q in b["parts"]) == 8 and len(b["parts"]) == 36 and
              lit == {"ours 1 x depth", "time x ours 1", "time x depth"}, "lit: %s" % ", ".join(sorted(lit))))
    a, _, z = split(page)
    said = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", a[a.index('id="cells"'):] + z))
    want = ("Twenty-five", "Ten are real", "a tenth as deep", "3.3 times as wide", "14,000", "170,000", "29,000",
            "28 are nought")
    lack = [w for w in want if w not in said]
    r.append(("t7", not lack, "missing: %s" % (lack or "nothing")))
    return r


def run():
    with open(PAGE, encoding="utf-8") as f:
        page = f.read()
    r = checks(page)
    for tag, ok, say in r:
        print("[%s] %s %s" % ("ok" if ok else "FAIL", tag, say))
    print("selftest: %d/%d" % (sum(x[1] for x in r), len(r)))
    return all(x[1] for x in r)


def mutants():
    with open(PAGE, encoding="utf-8") as f:
        page = f.read()
    n, todo = 0, (("old block", "t1"), ("a fourth turn", "t2"), ("deep e", "t3"), ("no tie", "t4"), ("2s sinks", "t5"),
                  ("size off", "t6"), ("words", "t7"))
    for name, tag in todo:
        MUT.add(name)
        bad = [x[0] for x in checks(page.replace("14,000", "11,000") if name == "words" else page) if not x[1]]
        MUT.clear()
        n += tag in bad
        print("[%s] %s: %s" % ("caught" if tag in bad else "MISSED", name, " ".join(bad)))
    print("mutants: %d/%d" % (n, len(todo)))
    return n == len(todo)


if __name__ == "__main__":
    if "--put" in sys.argv:
        put(sys.argv[sys.argv.index("--put") + 1])
    else:
        sys.exit(0 if (mutants if "--mutants" in sys.argv else run)() else 1)
