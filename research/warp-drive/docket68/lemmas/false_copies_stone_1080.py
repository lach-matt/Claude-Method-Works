#!/usr/bin/env python3
"""false_copies_stone_1080.py -- six false copies of Stone1080.lean: Lean has to refuse each, and take the true one"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); LEAN = "/root/sci/bin/lean/lean"
S = open(os.path.join(HERE, "Stone1080.lean"), encoding="utf-8").read()
FALSE = [("law that heeds nothing isn't asked", "(deaf : ∀ m m', build m = build m') ", "(deaf : True) "),
         ("not every README met", "(met : ∀ s, name (build (come s)) = s) (s s' : Readme) (h", "(met : ∃ s, name (build (come s)) = s) (s s' : Readme) (h"),
         ("law alone is TAKER", "(Law name thing ∧ Lays name thing) ↔ Taker", "(Law name thing ∧ Law name thing) ↔ Taker"),
         ("law is enough", "Law id thing ∧ ¬ Taker id thing", "Law id thing ∧ Taker id thing"),
         ("LAYS is TAKER", "Lays id thing ∧ ¬ Taker id thing", "Lays id thing ∧ Taker id thing"),
         ("one N is best in both", "rise n < rise m ∨ fall n < fall m", "rise n < rise m ∧ fall n < fall m")]
def takes(t):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "x.lean"); open(p, "w", encoding="utf-8").write(t)
        r = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=60); return r.returncode == 0 and "sorry" not in r.stdout
ok = takes(S); n = 0
for what, a, b in FALSE:
    assert S.count(a) == 1, what
    no = not takes(S.replace(a, b)); n += no; print("refused" if no else "TAKEN", what)
print("true copy %s; %d of %d false copies refused" % ("taken" if ok else "REFUSED", n, len(FALSE))); sys.exit(not ok or n != len(FALSE))
