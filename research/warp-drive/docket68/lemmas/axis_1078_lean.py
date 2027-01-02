#!/usr/bin/env python3.11
"""runs Axis1078.lean, then false copies of it, one at a time; each has to be refused.  Writes only beside itself."""
import os, subprocess, sys, tempfile
LEAN = "/root/sci/bin/lean/lean"; here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "Axis1078.lean")).read()
FALSE = [
 ("com S (P i) == P i", "com S (P i) == K i"),
 ("== lin (-1) (K i) 0 (K i)) = true", "== K i) = true"),
 ("lin (2 * eta i) S 0 S) = true", "lin 2 S 0 S) = true"),
 ("15 + 6 * 3 + 3 = 36", "15 + 6 * 3 + 6 = 36"),
 ("14 + 1 + 11 = 26", "15 + 1 + 11 = 26"),
 ("↔ d = 4 := by omega", "↔ d = 5 := by omega"),
 ("∀ i j, r i j = y j - y i :=", "∀ i j, r i j = y j + y i :="),
 ("(k == -3 || k == 5)", "(k == -5 || k == 3)"),
 ("2 * w = w) : w = 0", "1 * w = w) : w = 0"),
 ("before (0, n) (1, 0) :=", "before (1, 0) (0, n) :="),
 ("∃ w : W, worldOf w = true ∧ w.size = false", "∀ w : W, worldOf w = true → w.size = true"),
 ("(u 2 - u 0 ≠ v 2 - v 0)", "(u 2 - u 0 = v 2 - v 0 ∧ u 2 ≠ v 2)"),
 ("0 < f n ∧ f 0 < f (n + 1)", "0 < f n ∧ f (n + 1) < f 0"),
]
def go(text):
    with tempfile.TemporaryDirectory(dir=here) as d:
        p = os.path.join(d, "X.lean"); open(p, "w").write(text)
        q = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55)
        return q.returncode == 0 and "sorry" not in q.stdout, q.stdout[:600]
def light(t, a):
    """the copy without the other bracket sums (they take long)"""
    i, j = t.index("theorem size_on_steps"), t.index("/-! ## 2.")
    head, mid, rest = t[:i], t[i:j], t[j:]
    parts = ["theorem" + x for x in mid.split("\ntheorem")]
    parts[0] = parts[0][len("theorem"):]
    keep = [x.split("\n/--")[0] for x in parts if a in x]
    return (head + "\n".join(keep) + "\nend Axis1078\n") if keep else head + rest
ok, out = go(src); print("Axis1078.lean", "accepted" if ok else "REFUSED " + out, "| theorems:", src.count("\ntheorem "))
bad = 0
for a, b in FALSE:
    assert src.count(a) == 1, a
    if not go(light(src, a))[0]: print('the light copy is no copy', a); bad += 1
    if go(light(src, a).replace(a, b))[0]: bad += 1; print("ACCEPTED A FALSE COPY:", b)
print(f"{len(FALSE) - bad} of {len(FALSE)} false copies refused"); sys.exit(bool(bad) or not ok)
