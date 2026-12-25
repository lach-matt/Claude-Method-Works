#!/usr/bin/env python3
"""release_rows.py -- item 722: the rows that need the README's release, held against the register.

M, 722: "Yes" (M-RELEASE-ROW).  RELEASE-ROWS-722.md reads each of the 96 rows with 702's test: without the release, does
the row still stand?  The verdicts are deduced, by reading.  This checks that the register says what the page says.
  Q1 one verdict for each row the register had before RL, none twice, none for a row that isn't there
  Q2 a row carries RL in its label if and only if the page has it as NEEDS IT, but for M's definitions
  Q3 every row with RL in its label rests on RL, no other does, and RL rests on QB alone
  Q4 each row's older label is kept beside it
  Q5 the counts
Run: python3 release_rows.py | --selftest | --mutants
"""
import collections
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(HERE), HERE]
# [item 726] three rows more name RL, since the release lasts as long as the write (RELEASE-ROWS-725.md)
SINCE_726 = {"O1a", "M1P2xs", "M1P2x"}
JOINED = {"RL", "B9", "B10"}                                         # rows that joined at 722, 728 and 730
COUNTS = {"PROVED": 44, "PROVED on QB": 9, "PROVED on MB": 6, "PROVED on like sides": 3, "PROVED on RL": 9,
          "PROVED on QB and RL": 7, "PROVED on MB and RL": 3, "DEFINITION": 6, "COMPUTED-THEORIZED": 12}


def page():
    s = open(os.path.join(os.path.dirname(HERE), "RELEASE-ROWS-722.md"), encoding="utf-8").read()
    return re.findall(r"^\| ([A-Z][A-Za-z0-9']*) \| (NO|ONLY CITES IT|USES ITS SHORTNESS|NEEDS IT) \|", s, re.M)


def checks(mut=None):
    import warptheorem as w
    now = {n.split()[0]: s for _, n, s, _ in w.LEMMAS_NOW}
    if mut == "label": now["H2"] = "PROVED on QB and RL"
    if mut == "missing": now["R5"] = "PROVED"
    rows = page()
    if mut == "row": rows = rows[1:]
    need = {k for k, v in rows if v == "NEEDS IT"} | SINCE_726
    rl = {k for k, s in now.items() if s.endswith("RL")}
    rests = {k: v.split() for k, v in w.RESTS_ON_NOW.items()}
    old = lambda s: "PROVED" if s == "PROVED on RL" else s.replace(" and RL", "")
    count = dict(collections.Counter(now.values()))
    return [
        ("Q1 %d rows read, one verdict each" % len(rows), sorted(k for k, _ in rows) == sorted(set(now) - JOINED)),
        ("Q2 %d rows carry RL's label: %s; and the definition %s keeps its own" % (
            len(rl), ", ".join(sorted(rl)), ", ".join(sorted(need - rl))),
         rl == {k for k in need if now[k] != "DEFINITION"} and need - rl == {"R1"}),
        ("Q3 those rows and no others rest on RL, and RL on QB",
         {k for k, v in rests.items() if "RL" in v} == rl and rests["RL"] == ["QB"]),
        ("Q4 the older label kept: %s" % ", ".join("%s %d" % kv for kv in sorted(
            collections.Counter(old(now[k]) for k in rl).items())),
         all(old(now[k]) == w.STATUS_BEFORE_722[k] for k in now if k not in JOINED)),
        ("Q5 %d rows: %s" % (len(now), ", ".join("%d %s" % (v, k) for k, v in COUNTS.items())), count == COUNTS)]


def selftest():
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r)))
    return all(ok for _, ok in r)


def main():
    if "--mutants" in sys.argv:
        ms = [("label", "a row labelled that doesn't need it"), ("missing", "a row that needs it left unlabelled"),
              ("row", "a row left out of the page")]
        n = 0
        for m, why in ms:
            bad = [t.split()[0] for t, ok in checks(m) if not ok]; n += bool(bad)
            print("mutant %s (%s) %s %s" % (m, why, "caught by" if bad else "NOT CAUGHT", ", ".join(bad)))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    sys.exit(not selftest())


if __name__ == "__main__":
    main()
