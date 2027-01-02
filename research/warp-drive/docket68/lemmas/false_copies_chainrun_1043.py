"""false copies of ChainRun1043.lean: each has to be refused. Run: python3.11 -B false_copies_chainrun_1043.py"""
import os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); t = open(os.path.join(H, "ChainRun1043.lean"), encoding="utf8").read()
F = [("told + N ≤ M + F := by omega", "told + N + 1 ≤ M + F := by omega"), ("(out : N + P ≤ G) : told ≤ F := by omega", "(out : N ≤ G) : told ≤ F := by omega"),
     ("N ≤ F := by omega", "N + 1 ≤ F := by omega"), ("told + N + M0 ≤ 2 * M + F := by omega", "told + N + M0 ≤ M + F := by omega"),
     ("(back : ours = took) : ns = 0", "(back : ours ≤ took) : ns = 0"), ("(h2 : b = b') (h3 : a + b + g = a' + b' + g')", "(h2 : b = b')"),
     ("(x - k) + b + (g + k) := by omega", "(x - k) + b + g := by omega")]
bad = 0
for a, b in F:
    assert t.count(a) == 1, a
    with tempfile.NamedTemporaryFile("w", suffix=".lean", dir=H, delete=False, encoding="utf8") as o: o.write(t.replace(a, b))
    r = subprocess.run(["/root/sci/bin/lean/lean", o.name], capture_output=True, text=True, timeout=100); os.unlink(o.name)
    print("refused" if r.returncode else "TAKEN", "|", b[:70]); bad += r.returncode == 0
print("%d of %d refused" % (len(F) - bad, len(F))); sys.exit(bad)
