#!/usr/bin/env python3
"""GAPS-971: the pages of item 971 held together. Counts from ROWS-971.tsv against the second readers' tables, the
register, the two lists and the page; every change of words carried. --selftest, --mutants, --words (stdlib only)."""
import collections
import csv
import glob
import os
import re
import sys

P68 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda n: open(os.path.join(P68, n), encoding="utf8").read()
tab = lambda n: list(csv.DictReader(rd(n).splitlines(), delimiter="\t"))
flat = lambda t: " ".join(re.sub(r"\n> ?", "\n", t).split())
KEEP = "the sentence that is left"
SEVEN = "E2us E2u E2xs E2x E3 CLOSEs CLOSE".split()          # no L186 once they say "in the end"


def load():
    """the tables, once"""
    return dict(rows=tab("ROWS-971.tsv"), drop={r["id"]: r for r in tab("DROPPED-971.tsv")},
                stand={r["id"] for r in tab("STANDS-971.tsv")}, words=tab("WORDS-971.tsv"), laws=tab("CHECK-971-T.tsv"))


def pick(T, kind, verdict=None): return [r for r in T["rows"] if r["kind"] == kind and verdict in (None, r["verdict"])]
def on(T, law): return [r["row"] for r in pick(T, "row", "leans") if law in r["dropped laws"].split()]


def g01(T):
    """99 rows: 4 stand, 7 on open premises, 80 lean, 8 names; 19 pieces: 0, 4, 14, 1"""
    c = lambda k: tuple(len(pick(T, k, v)) for v in ("stands", "open premises", "leans", "a name"))
    return c("row") == (4, 7, 80, 8) and c("piece") == (0, 4, 14, 1)


def g02(T):
    """the 99 are the register's rows, each once"""
    reg = rd("WARPTHEOREM.md").split("## The register as it stands (item 331)")[1].split("\n## ")[0]
    names = [l.split("|")[2].split()[0] for l in reg.split("\n") if l[:2] == "| " and l[:8] != "| clause"]
    mine = [r["row"] for r in pick(T, "row")]
    return len(names) == len(mine) == 99 and set(mine) == set(names)


def g03(T):
    """each verdict is the second reader's"""
    says = {}
    for n in ("AC", "DE", "F"):
        for r in tab("CHECK-971-%s.tsv" % n):
            v = (r.get("mine") or r.get("my verdict")).replace("*",
                ""); says[r["row"]] = "a name" if v[:6] == "a name" else v
    return says == {r["row"]: r["verdict"] for r in T["rows"]}


def g04(T):
    """L088 is under 69 of the 80, the board's own, 37 by its first half; with it back 35 would stand"""
    L = pick(T, "row", "leans"); h = sum(r["uses the wider room"] == "first half only" for r in L)
    back = sum(r["if the wider room were given back"].startswith("yes") for r in L)
    return len(on(T, "L088")) == 69 and T["drop"]["L088"]["whose"] == "board" and h == 37 and back == 35


def g05(T):
    """who leans names a dropped law, and who doesn't names none"""
    bad = [r["row"] for r in T["rows"] if r["verdict"] == "leans" and not r["dropped laws"].split()
        and r["row"] != "(B) n's offset"]
    bad += [r["row"] for r in T["rows"] if r["verdict"] != "leans" and r["dropped laws"].strip()]
    named = {l for r in T["rows"] for l in r["dropped laws"].split()}
    return not bad and named - set(T["drop"]) == {"L026"} and not set(T["drop"]) & T["stand"] and len(T["drop"]) == 133


def g06(T):
    """the lists: 133 dropped, 23 of them M's; 174 stay"""
    return sum(r["whose"] == "M" for r in T["drop"].values()) == 23 and len(T["drop"]) + len(T["stand"]) == 307


def g07(T):
    """the counts of the page's second table"""
    u = lambda *l: len({x for i in l for x in on(T, i)})
    c = (u("L186"), u("L034", "L091", "L121"), u("L189"), u("L188"), u("L190"), u("L114", "L215"))
    return c == (20, 14, 12, 3, 4, 6) and len(set(on(T, "L186")) - set(SEVEN)) == 13


def g08(T):
    """every row leaves a sentence; of the pieces only the offset leaves none"""
    return [r["row"] for r in T["rows"] if r[KEEP].strip() in ("", "Nothing.")] == ["(B) n's offset"]


def g09(T):
    """the 65 laws: 6 solid, 34 lean, 25 open; with the wider room given back 8, 16, 41"""
    L = [r for r in T["laws"] if not r["their word"].startswith("solid (in the list)")]
    c = lambda k: collections.Counter(re.sub(r"leans on .*", "leans",
        r[k]) for r in L); a, b = c("my word"), c("my word if [bulk] is given back")
    f = lambda x: (x["solid"], x["leans"], x["open premises"])
    return len(L) == 65 and f(a) == (6, 34, 25) and f(b) == (8, 16, 41)


def g10(T):
    """every change of words is carried: the new text stands in its page, the old one doesn't"""
    P = {n: flat(rd(n)) for n in {w["page"] for w in T["words"]}}
    for f in glob.glob(os.path.join(P68, "WORDS-9[89]?.tsv")):      # changed since: the list has what stood
        for l in open(f, encoding="utf-8").read().split("\n"):
            c = l.split("\t"); n = c[0].split(",")[0]
            if n in P and len(c) > 2: P[n] = P[n].replace(flat(c[2]), flat(c[1]))
    bad = []
    for w in T["words"]:
        new, old = flat(w["new"]).replace("|", "/"), flat(w["old"]).replace("|", "/"); p = P[w["page"]].replace("|", "/")
        bad += [w["page"] + ": " + old[:60]] * (new not in p or (old not in new and old in p))
    T["bad"] = bad
    return not bad and len(T["words"]) == 91


def g11(T):
    """the offset's line is struck in the statement, and only there"""
    return rd("WARPTHEOREM.md").count("[Struck 2026-12-29 (971): \"Position 2's offset is 2.625e-10 J/m³ (322).\"") == 1


CHECKS = [g01, g02, g03, g04, g05, g06, g07, g08, g09, g10, g11]


def selftest():
    T = load(); bad = 0
    for f in CHECKS:
        ok = f(T); bad += not ok; print("[%s] %s %s" % ("ok" if ok else "FAIL", f.__name__, f.__doc__))
    for b in T.get("bad", [])[:12]: print("   not carried:", b)
    print("selftest %d/%d" % (len(CHECKS) - bad, len(CHECKS))); return bad


def mutants():
    """one false table for each check"""
    def row(T, n): return next(r for r in T["rows"] if r["row"] == n)
    M = [(g01, lambda T: row(T, "G2").update(verdict="leans")), (g02, lambda T: row(T, "QB").update(row="QBx")),
         (g03, lambda T: row(T, "H1").update(verdict="open premises")), (g04, lambda T: row(T,
             "M1").update({"dropped laws": ""})),
         (g05, lambda T: row(T, "B9").update({"dropped laws": "L088"})), (g06,
             lambda T: T["drop"]["L088"].update(whose="M")),
         (g07, lambda T: row(T, "RL").update({"dropped laws": "L088"})), (g08, lambda T: row(T,
             "MB").update({KEEP: ""})),
         (g09, lambda T: T["laws"][0].update({"my word": "solid"})), (g10,
             lambda T: T["words"][3].update(new="no such words"))]
    left = []
    for f, change in M:
        T = load(); change(T)
        if f(T): left.append(f.__name__)
    print("mutants caught %d/%d" % (len(M) - len(left), len(M)), left); return len(left)


def words():
    """the page's numbers and its form"""
    p = rd("GAPS-971.md"); t = flat(p); L = p.rstrip("\n").split("\n"); T = load()
    say = ["4 stand by themselves (G2, B2, B9, B10)", "7 stand on premises that are named (QB, Z3a, Z3d, B5pu, B5px, "
                                                      "B5b, I2)",
           "80 lean on a law that is dropped, 8 are names", "One dropped law is under 69 of the 80", "35 of the 80 "
               "would stand",
           "its first half alone in 37 rows, the inward bend or the fit, too, in 32", "| 20, of them 13 about the "
               "README |",
           "(L034, L091, L121) | 14 |", "(L189) | 12 |", "(L190) | 4 |", "(L188) | 3 |", "(L114, L215) | 6 |"]
    bad = [s for s in say if s not in t] + ["long %d" % (i + 1) for i,
        l in enumerate(L) if len(l) > 121 and l[:1] != "|"]
    stands = {v: [r["row"] for r in pick(T, "row", v)] for v in ("stands", "open premises")}
    bad += [r for v in stands.values() for r in v if r not in t]
    n = len(t.split("**For M, in plain words.**")[1].split())
    print("words:", bad or "right", "| lines", len(L), "| last paragraph", n, "words"); return len(bad)


if __name__ == "__main__":
    a = (sys.argv[1:] or ["--selftest"])[0]
    sys.exit(1 if {"--selftest": selftest, "--mutants": mutants, "--words": words}[a]() else 0)
