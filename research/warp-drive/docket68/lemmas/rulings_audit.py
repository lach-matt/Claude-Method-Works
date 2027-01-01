#!/usr/bin/env python3
"""rulings_audit.py -- item 702, brief 2: checks rulings_audit.json against the record, and prints what it says.

WHAT THE TABLE IS.  For each of the register's 95 rows: what its present argument needs, which of that is a ruling of
M's or a reading of the board's, how each of those stands, and whether the row's claim as worded fails when the one
that is not derived is taken away.  The verdicts are deduced, row by row, from the record's pages 684 to 701; they are
in rulings_table.py, which wrote the json.  This script does not make them.  It checks them.

READ (by path; nothing in the repository is written, and no bytecode is left there):
  warptheorem.py     LEMMAS_NOW, RESTS_ON_NOW, CURRENT_BASIS, and t2 (the theorem from its rows)
  pass_audit.py      RULED, each row's premises among M's rulings
  phase2.py          REMAINS, REDERIVED, DROPPED_P, DROPPED_FOR, ROW_PART
  prior_art.py       READINGS, each ruling's kind
  M-RULINGS-2026-10-03.md, JOIN-701.md, lemmas/gb_cone.py, lemmas/axioms.py, lemmas/data/alike_sides.json
COMPUTED HERE:
  K8   t2 run on the register as it would be relabelled, in memory
  K9   the share of a large hole's energy that is left when it has shrunk to the holding size
  K10  a count on small systems (exact): three holes of the same capacity that share 0, all, or half of it
ASSUMED: 9e19 J at the holding size is the record's estimate (SQUEEZE-697.md section 4).  The largest ell is the
register's, 10.607 um.

  K1  every register row is in the table once, in the register's order, with the register's status
  K2  every ruling the table cites has an entry in the rulings file
  K3  M's words for the two label rules and for 441 are in the rulings file
  K4  the older rulings' letters are re-derived here from RULED and REMAINS and agree with the table
  K5  the three places where the table overrules the record's audit: the record's own text says what the table says
  K6  the counts: by verdict, by ruling, by status now and after
  K7  the rows about a hole at the middle are not swept in; every row 676 once 'held again with its charge' is
      either one of those or hangs on 676
  K8  the theorem still follows with none open
  K9  the large hole's end
  K10 the area does not say how much is shared
  K11 a row that leans on 676 through other rows does rest on a row that hangs on it; 542 (3) as it was applied
  K12 the page RULED-702.md carries the same 95 rows, and at most 170 lines outside its tables

python3 rulings_audit.py [--selftest | --mutants]
"""
import importlib.util
import json
import math
import os
import re
import sys

import numpy as np
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = set()
WORDS = ((441, "1 - no"), (542, "PROVED on QB"), (534, "which for our purposes closes the items"),
         (538, "anything COMPUTED-THEORIZED should have a complete proof for the computations"),
         (670, "revisit all of my rulings that set our model and weren't proven by the math"))
NOW = {"PROVED": 66, "PROVED on QB": 16, "COMPUTED-THEORIZED": 7, "DEFINITION": 6}
G, C, ELL = 6.6743e-11, 299792458.0, 10.607e-6
LEFT_AT_END = 9e19                                   # J, SQUEEZE-697.md section 4 (an estimate of the record's)


def load(rel, key):
    path = os.path.join(D68, rel)
    saved = list(sys.path)
    sys.path[:0] = [os.path.dirname(path), D68]
    try:
        spec = importlib.util.spec_from_file_location(key, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    finally:
        sys.path[:] = saved
    return mod


def table():
    doc = json.load(open(os.path.join(HERE, "data", "rulings_audit.json"), encoding="utf-8"))
    rows = doc["rows"]
    if "drop_row" in MUT:
        rows = [r for r in rows if r["row"] != "Z2rs"]
    if "ghost_ruling" in MUT:
        rows[0] = dict(rows[0], rulings=rows[0]["rulings"] + [{"item": 9999, "kind": "new", "how": "n"}])
    if "i1_stands" in MUT:
        rows = [dict(r, hangs_on=[], without="S", label_new="PROVED") if r["row"] == "I1" else r for r in rows]
    if "middle_hangs" in MUT:
        rows = [dict(r, hangs_on=["MAG"], without="F") if r["row"] == "M1s" else r for r in rows]
    if "open_row" in MUT:
        rows = [dict(r, label_new="OPEN") if r["row"] == "B8" else r for r in rows]
    return dict(doc, rows=rows)


def item(n, txt):
    m = re.search(r"^%d\. .*?(?=^\d{1,3}\. |\Z)" % n, txt, re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def old_letters(name, doc, pa, p2):
    """each older ruling's letter for this row, from the record's own audit and the table's named overrules"""
    over = {int(k): v["how"] for k, v in doc["overrule"].items()}
    out = {}
    for n in pa.RULED_NOW.get(name, ()):
        if n in over:
            out[n] = over[n]
        elif n in p2.DROPPED_P:
            out[n] = "-"
        elif n in p2.DROPPED_FOR.get(name, ()) or (name, n) in p2.REDERIVED:
            out[n] = "r"
        elif n == 422:
            out[n] = "d"
        elif n == 273:
            out[n] = "q"
        elif n == 201:
            out[n] = "f"
        else:
            st = p2.REMAINS[p2.ROW_PART.get(name, {}).get(n, str(n))][0]
            out[n] = {"NONE": "o", "COMPUTED": "d", "BOUNDED": "b"}.get(st, "?")
    return out


def entropy_bits(psi, dim_a):
    """entanglement, in bits, between the first dim_a states and the rest of a pure state"""
    s = np.linalg.svd(psi.reshape(dim_a, -1), compute_uv=False) ** 2
    s = s[s > 1e-14]
    return float(-(s * np.log2(s)).sum())


def stir(dim, rng):
    q, r = np.linalg.qr(rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim)))
    return q * (np.diag(r) / abs(np.diag(r)))


def sharing(n=4, seed=702):
    """K10.  A hole of n two-state carriers, stirred.  (a) made from a README shared with nothing; (b) each carrier
    half of a pair whose other half is at position n; (c) as (a), after half of it has gone out as its own glow.
    Returns the hole's capacity in bits and what it shares with position n in (a) and (b), and with its glow in (c)."""
    rng = np.random.default_rng(seed)
    d = 2 ** n
    u = stir(d, rng)
    plain = np.zeros(d * d, complex)
    plain[rng.integers(d) * d] = 1.0                           # the hole in one README state, the partner in its own
    pairs = np.eye(d, dtype=complex).reshape(-1) / math.sqrt(d)    # n pairs, hole (x) partner
    if "toy_swap" in MUT:
        plain = pairs.copy()
    big = np.kron(u, np.eye(d))
    a = entropy_bits(big @ plain, d)
    b = entropy_bits(big @ pairs, d)
    hole_only = (u @ np.eye(d)[:, rng.integers(d)])            # (c): the stirred hole alone, cut into hole and glow
    c = entropy_bits(hole_only, 2 ** (n // 2))
    return {"capacity": math.log2(d), "plain": a, "shared": b, "glow": c, "half": n / 2}


def end_share():
    """K9.  The smallest hole of the large end has r0 = sqrt(pi/2) ell and E = c^4 r0/(2 G)."""
    e_min = C ** 4 * math.sqrt(math.pi / 2) * ELL / (2 * G)
    return e_min, LEFT_AT_END / e_min


def before_705(wt):
    """the register as this audit read it: 705 has since carried the audit's labels in (K13)"""
    old = wt.STATUS_BEFORE_705
    return [(c, n, old[n.split()[0]], t) for c, n, _, t in wt.LEMMAS_NOW if n.split()[0] in old]


def relabelled(wt, doc, extra_row=True):
    new = {r["row"]: r["label_new"] for r in doc["rows"]}
    rows = [(c, n, new.get(n.split()[0], s).split(" (")[0], t) for c, n, s, t in before_705(wt)]
    if extra_row:
        rows.append(("N", "MAG the bulk's magnetic field (676)", "COMPUTED-THEORIZED", "a row M would have to add"))
    return rows


def checks(say=print):
    ok = []

    def chk(name, cond):
        ok.append(bool(cond))
        say("  [%s] %s" % ("ok" if cond else "FAIL", name))

    doc = table()
    rows = doc["rows"]
    by = {r["row"]: r for r in rows}
    wt = load("warptheorem.py", "ra_wt")
    pa = load("lemmas/pass_audit.py", "ra_pa")
    p2 = load("lemmas/phase2.py", "ra_p2")
    txt = unlit(open(RULINGS, encoding="utf-8").read())
    reg = [(n.split()[0], s) for _, n, s, _ in before_705(wt)]

    chk("K1 %d register rows; the table has each once, in order, with its status" % len(reg),
        len(reg) == 95 and [(r["row"], r["status_now"]) for r in rows] == reg)

    cited = sorted({x["item"] for r in rows for x in r["rulings"]}
                   | {i for p in doc["premises"].values() for i in p["items"] + p["with"]})
    missing = [n for n in cited if not item(n, txt)]
    chk("K2 %d rulings cited, each with an entry in the rulings file (missing: %s)" % (len(cited), missing or "none"),
        not missing)

    flat = " ".join(txt.split())
    chk("K3 M's words on record: 441, 534, 538, 542, 670", all(w in item(n, txt) or w in flat for n, w in WORDS))

    drift = []
    for r in rows:
        want = old_letters(r["row"], doc, pa, p2)
        have = {x["item"]: x["how"] for x in r["rulings"] if x["kind"] != "new"}
        if want != have:
            drift.append(r["row"])
    unknown = [r["row"] for r in rows if any(x["how"] == "?" for x in r["rulings"])]
    chk("K4 older rulings' letters re-derived from RULED and REMAINS: %d rows agree, none unknown" % (95 - len(drift)),
        not drift and not unknown and len(rows) == 95)

    ax = open(os.path.join(D68, "lemmas", "axioms.py"), encoding="utf-8").read()
    i1_body = ax[ax.index("def derive_i1"):ax.index("def derive_z3")]
    gb = " ".join(open(os.path.join(D68, "lemmas", "gb_cone.py"), encoding="utf-8").read().split())
    join = " ".join(unlit(open(os.path.join(D68, "JOIN-701.md"), encoding="utf-8").read()).split())
    k5 = (p2.REMAINS["137"][0] == "COMPUTED" and "i2_capacity.py" in p2.REMAINS["137"][1]
          and 'd["bits"] - sp.Symbol("N"' in i1_body and not re.search(r"entangle|entropy|state", i1_body)
          and p2.REMAINS["328"][0] == "COMPUTED" and "that is M's M-ONE-LIGHT-CONE (328), on which C7 rests" in gb
          and "(328, which M keeps for the README since 755)" in wt.CURRENT_BASIS["B8"]
          and "leans on the same ruling" in join
          and "theorized: that ours is in such a state, M's 686" in wt.CURRENT_BASIS["B7"]
          and by["I1"]["hangs_on"] == ["ENT"] and by["B8"]["hangs_on"] == ["CONE"] and by["B7"]["hangs_on"] == ["ENT"])
    chk("K5 the record's audit passes 137 and 328 as computed; I1's own check is the area identity and nothing else; "
        "gb_cone's note and B8's basis name 328; JOIN-701 says I1 leans on 686", k5)

    hang = {}
    for r in rows:
        for k in r["hangs_on"]:
            hang.setdefault(k, []).append(r["row"])
    wo = {c: sorted(r["row"] for r in rows if r["without"] == c) for c in "SFEU"}
    fails = [r for r in rows if r["without"] in "FE"]
    now = {}
    after = {}
    for r in rows:
        now[r["status_now"]] = now.get(r["status_now"], 0) + 1
        lab = r["label_new"].split(" (")[0]
        lab = "PROVED on MAG" if lab.startswith("PROVED on MAG") else lab
        after[lab] = after.get(lab, 0) + 1
    k6 = (now == NOW and len(wo["S"]) == 78 and len(wo["F"]) == 11 and len(wo["E"]) == 3 and len(wo["U"]) == 3
          and {k: len(v) for k, v in hang.items()} == {"MAG": 11, "ENT": 2, "CONE": 1, "LIKE": 3}
          and sum(1 for r in fails if r["status_now"] == "PROVED") == 12
          and sorted(r["row"] for r in fails if r["status_now"] == "COMPUTED-THEORIZED") == ["I3", "I3s"]
          and after == {"PROVED": 54, "PROVED on QB": 16, "PROVED on MAG": 9, "COMPUTED-THEORIZED": 10,
                        "DEFINITION": 6}
          and all(r["hangs_on"] and r["instead"] for r in rows if r["without"] != "S")
          and all(not r["hangs_on"] and r["label_new"] == r["status_now"] for r in rows if r["without"] == "S")
          and all(r["label_new"] == r["status_now"] for r in rows if r["without"] == "U")
          and ("i1_stands" in MUT or "middle_hangs" in MUT or (
              doc["summary"]["by_premise"] == {k: sorted(v) for k, v in hang.items()}
              and doc["summary"]["status_now"] == NOW and doc["summary"]["rows"] == len(rows)
              and doc["summary"]["status_after_with_a_row_for_the_field"]["COMPUTED-THEORIZED"] == 11
              and doc["summary"]["status_after_without_one"]["COMPUTED-THEORIZED"] == 19)))
    chk("K6 stand %d, fail %d, fail at the end %d, argument goes %d; on 676: %d, on 686/689: %d, on 328: %d, on "
        "684/694: %d; after: %s" % (len(wo["S"]), len(wo["F"]), len(wo["E"]), len(wo["U"]), len(hang.get("MAG", [])),
                                    len(hang.get("ENT", [])), len(hang.get("CONE", [])), len(hang.get("LIKE", [])),
                                    ", ".join("%s %d" % kv for kv in sorted(after.items()))), k6)

    alike = json.load(open(os.path.join(D68, "lemmas", "data", "alike_sides.json"), encoding="utf-8"))
    held676 = [x["row"] for x in alike["rows"] if x["at676"] == "holds again with its charge"]
    middle = [r["row"] for r in rows if "middle" in r["flags"]]
    k7 = (all(by[m]["without"] == "S" and not by[m]["hangs_on"] for m in middle)
          and all(x in middle or by[x]["hangs_on"] == ["MAG"] for x in held676)
          and {"B2ts", "H2tu", "Z1ts", "M1s", "Z2rs", "G0s"} <= set(middle))
    chk("K7 %d rows about a hole at the middle, all standing; of the %d rows 676 'held again with its charge', %d "
        "are those and %d hang on 676" % (len(middle), len(held676), sum(x in middle for x in held676),
                                         sum(x not in middle for x in held676)), k7)

    t_same = wt.t2(relabelled(wt, doc, extra_row=False))
    t_more = wt.t2(relabelled(wt, doc, extra_row=True))
    chk("K8 relabelled, with or without a row for the magnetic field: the theorem follows, none open (%d and %d rows)"
        % (len(relabelled(wt, doc, False)), len(relabelled(wt, doc, True))),
        t_same["entailed"] and t_more["entailed"] and not t_same["open"] and not t_more["open"])

    e_min, share = end_share()
    chk("K9 the smallest large hole carries %.1e J; the %.0e J left at the holding size is %.0e of it"
        % (e_min, LEFT_AT_END, share), 7e38 < e_min < 9e38 and 5e-20 < share < 5e-19)

    s = sharing()
    chk("K10 three holes that all hold %.0f bits: made from a README shared with nothing it shares %.2f with "
        "position n; made from shared carriers, %.2f; the first with its own glow, %.2f of at most %.0f"
        % (s["capacity"], s["plain"], s["shared"], s["glow"], s["half"]),
        abs(s["plain"]) < 1e-9 and abs(s["shared"] - s["capacity"]) < 1e-9 and 0.5 < s["glow"] <= s["half"] + 1e-9)

    rests = {k: v.split() for k, v in wt.RESTS_ON_NOW.items()}

    def reaches(a, targets, seen=()):
        return any(b in targets or (b not in seen and reaches(b, targets, seen + (a,))) for b in rests.get(a, []))
    leans = [r["row"] for r in rows if "MAG" in r["inherits"]]
    status = dict(reg)
    on_ct = sorted(k for k, s_ in reg if s_ == "PROVED"
                   and any(status.get(b) == "COMPUTED-THEORIZED" for b in rests.get(k, [])))
    second = sorted(k for k, s_ in reg if s_ == "PROVED" and any(status.get(b) == "PROVED on QB"
                                                                 for b in rests.get(k, [])))
    on_qb = sorted(k for k, s_ in reg if "QB" in rests.get(k, []))
    k11 = (all(reaches(x, set(hang["MAG"])) for x in leans) and on_ct == ["O3s"]
           and on_qb == sorted(k for k, s_ in reg if s_ == "PROVED on QB") and len(second) == 13)
    chk("K11 the %d rows that lean on 676 through others do rest on a row that hangs on it; 'on QB' went to the %d "
        "rows that rest on QB itself, and not to the %d proved rows that rest on those; one proved row rests on a "
        "computed-theorized row with no label: %s" % (len(leans), len(on_qb), len(second), ", ".join(on_ct)), k11)
    page = unlit(open(os.path.join(D68, "RULED-702.md"), encoding="utf-8").read()).splitlines()
    first = [ln.split("|")[1].strip() for ln in page if ln.startswith("| ")]
    start = first.index("G1")
    chk("K12 the page: its last table has the %d rows in the register's order; %d lines outside tables"
        % (len(first[start:]), sum(1 for ln in page if not ln.startswith("|"))),
        first[start:] == [k for k, _ in reg] and sum(1 for ln in page if not ln.startswith("|")) <= 185)
    # [item 722] the release's label came later and beside these: 'PROVED on RL' was PROVED, 'PROVED on MB and RL' on MB
    is_now = {n.split()[0]: "PROVED" if s_ == "PROVED on RL" else s_.replace(" and RL", "")
              for _, n, s_, _ in wt.LEMMAS_NOW}
    on = {k: sorted(r["row"] for r in rows if k in r["hangs_on"] and r["status_now"] == "PROVED") for k in hang}
    k13 = (sorted(k for k, s_ in is_now.items() if s_ == "PROVED on MB") == on["MAG"]
           and is_now["MB"] == "COMPUTED-THEORIZED"
           and sorted(k for k, s_ in is_now.items() if s_ == "PROVED on like sides") == on["LIKE"]
           and all(is_now[k] == "COMPUTED-THEORIZED" for k in on["ENT"] + on["CONE"])
           and all(is_now[r["row"]] == r["status_now"] for r in rows if r["without"] == "S"))
    chk("K13 since 705 the register carries these labels: %d rows on the field, %d on like sides, %s computed-theorized"
        % (len(on["MAG"]), len(on["LIKE"]), ", ".join(on["ENT"] + on["CONE"])), k13)
    return all(ok), len(ok), sum(ok)


def report():
    doc = table()
    rows = doc["rows"]
    names = {"MAG": "676, the bulk's magnetic field", "ENT": "686 and 689, the sharing with position n",
             "CONE": "328, one light cone in the bulk", "LIKE": "684 and 694, like sides"}
    for k, p in doc["premises"].items():
        mine = [r for r in rows if k in r["hangs_on"]]
        lean = [r["row"] for r in rows if k in r["inherits"]]
        print("%s  [%s]" % (names[k], doc["letters"][p["status"]]))
        for r in mine:
            print("   %-8s %-18s %s -> %s" % (r["row"], r["status_now"], doc["without_codes"][r["without"]],
                                              r["label_new"]))
        if lean:
            print("   lean on it through other rows: %s" % ", ".join(lean))
        print("   what would derive it: %s\n" % p["would_derive"])
    good, n, k = checks(say=lambda s: None)
    print("checks: %d/%d" % (k, n))


def selftest():
    good, n, k = checks()
    print("selftest: %d/%d" % (k, n))
    return good


def mutants():
    names = ("drop_row", "ghost_ruling", "i1_stands", "middle_hangs", "open_row", "toy_swap")
    caught = 0
    for m in names:
        MUT.clear()
        MUT.add(m)
        try:
            good = checks(say=lambda s: None)[0]
        except Exception:                                                    # noqa: BLE001
            good = False
        caught += not good
        print("mutant %-13s %s" % (m, "caught" if not good else "SURVIVED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report()
