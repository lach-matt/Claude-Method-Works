"""false copies of CheckChainrun1043.lean: each has to be refused. Run: python3.11 -B false_copies_check_chainrun_1043.py"""
import os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); t = open(os.path.join(H, "CheckChainrun1043.lean"), encoding="utf8").read()
F = [("told + N ≤ M := by omega", "told + N + 1 ≤ M := by omega"), ("G = P ∧ told = N", "G = P + 1 ∧ told = N"), ("told + more ≤ N := by omega", "told + more + 1 ≤ N := by omega"),
     ("(out : P + more ≤ G) : N + more ≤ M", "(out : P ≤ G) : N + more ≤ M"), ("(left : rest + E = k * E)", "(left : rest = k * E)"), ("(hk : 1 < k)", "(hk : 0 < k)")]
bad = 0
for a, b in F:
    assert t.count(a) == 1, a
    with tempfile.NamedTemporaryFile("w", suffix=".lean", dir=H, delete=False, encoding="utf8") as o: o.write(t.replace(a, b))
    r = subprocess.run(["/root/sci/bin/lean/lean", o.name], capture_output=True, text=True, timeout=100); os.unlink(o.name)
    print("refused" if r.returncode else "TAKEN", "|", b[:70]); bad += r.returncode == 0
print("%d of %d refused" % (len(F) - bad, len(F))); sys.exit(bad)
