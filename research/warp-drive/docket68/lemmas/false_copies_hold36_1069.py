#!/usr/bin/env python3
"""False copies of Hold1069.lean: each has to be refused by Lean. python3.11 -B false_copies_hold36_1069.py"""
import os, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); LEAN = "/root/sci/bin/lean/lean"
S = open(os.path.join(HERE, "Hold1069.lean")).read()
BAD = [("(pairs.filter mixed).length = 16", "(pairs.filter mixed).length = 15"),
       ("(r.filter both).length = 4 ∧ (r.filter mixed).length = 4", "(r.filter both).length = 0 ∧ (r.filter mixed).length = 8"),
       ("(hm : 0 < m)", "(hm : 0 ≤ m)"), ("(ha : a 0 ≠ 0)", "(ha : a 0 = a 0)"), ("(h : p = -p)", "(h : p = p)"),
       ("-(2*r) ≤ sum (fun i => d (i+1) - d i) k ∧ sum (fun i => d (i+1) - d i) k ≤ 2*r",
        "-r ≤ sum (fun i => d (i+1) - d i) k ∧ sum (fun i => d (i+1) - d i) k ≤ r"),
       ("(h : y - ring = s0 + s)", "(h : y - ring = s)"), ("(h : ∀ k, 1 ≤ v k)", "(h : ∀ k, 0 ≤ v k)"), ("(h : ∀ a ∈ l, a.2 ≤ a.1) (spare", "(h : ∀ a ∈ l, a.1 ≤ a.2) (spare"),
       ("∀ k, ¬ (-1 ≤ d k ∧ d k ≤ 1)", "∀ k, (-1 ≤ d k ∧ d k ≤ 1)")]
def lean(text):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "x.lean"); open(f, "w").write(text); return subprocess.run([LEAN, f], capture_output=True).returncode
if __name__ == "__main__":
    good = lean(S) == 0; n = sum(S.count(a) >= 1 and lean(S.replace(a, b, 1)) != 0 for a, b in BAD)
    print("as it stands:", "passes" if good else "FAILS", "| false copies refused: %d of %d" % (n, len(BAD)))
    raise SystemExit(not (good and n == len(BAD)))
