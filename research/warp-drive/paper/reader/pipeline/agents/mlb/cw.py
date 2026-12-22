#!/usr/bin/env python3
"""M-LB: add P-LB's crosswalk rows and notes. Run from the reader directory."""
import os
P = open("proofs/P-LB.md", encoding="utf-8").read().split("\n")
i0 = P.index("### Crosswalk rows")
rows = [x[4:] for x in P[i0:] if x.startswith("    ") and "\tpaper/reader/proofs/P-LB.md:" in x]
assert len(rows) == 16 and all(len(r.split("\t")) == 4 for r in rows), len(rows)
NOTES = {
    "71-explicit-constants": [
        ("ch:explicit-constants", "opening states the lower bound on the proved set (P-LB text 2)"),
        ("rem:ec-point-outside", "rewritten: outside through h, gauge half undecided, γ_(Υ,H) not fixed and not used; "
                                 "last sentence cites thm:ec-lb-proved (P-LB text 3)"),
        ("thm:loss-d", "paragraph after the statement cites thm:ec-lb-proved (P-LB text 4)"),
        ("prop:ec-delta-cap", "cites cor:ec-lb-delta (P-LB text 5)"),
        ("rem:ec-not-evaluated", "the lower bound needs no numeric choice (P-LB text 6)"),
    ],
    "01-introduction": [("sec:introduction-scope", "lower bound on the proved set (P-LB text 8)")],
    "03-theorems": [("sec:further-results", "constants item: lower bounds on the proved set (P-LB text 9)")],
    "90-scope": [("sec:scope-constants", "lower bounds on the proved set, δ included (P-LB text 10)")],
    "33-s14-constraint-damping": [("rem:s14-eps-ind-scope", "cites lem:ec-lb-ind for ε_ind(h) < 40h/13 (P-LB text 12)")],
}
for nm, notes in NOTES.items():
    p = os.path.join("crosswalk", nm + ".tsv")
    T = open(p, encoding="utf-8").read()
    assert T.endswith("\n")
    T = T[:-1].split("\n")
    for lab, note in notes:
        idx = [i for i, r in enumerate(T) if r.split("\t")[0] == lab]
        assert len(idx) == 1, (nm, lab, idx)
        f = T[idx[0]].split("\t")
        assert len(f) == 4
        f[3] = (f[3] + "; " + note) if f[3] else note
        T[idx[0]] = "\t".join(f)
        print("%s:%d %s note appended" % (p, idx[0] + 1, lab))
    if nm == "71-explicit-constants":
        assert not any(r.split("\t")[0] == "sec:ec-lb-proved" for r in T)
        j = [i for i, r in enumerate(T) if r.split("\t")[0] == "sec:ec-upper"]
        assert len(j) == 1 and T[j[0] - 1].split("\t")[0] == "prop:ec-delta-cap"
        T = T[:j[0]] + rows + T[j[0]:]
        print("%s: 16 rows inserted at lines %d-%d" % (p, j[0] + 1, j[0] + 16))
    open(p, "w", encoding="utf-8").write("\n".join(T) + "\n")
