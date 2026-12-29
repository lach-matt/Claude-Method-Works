"""Runs Gravity961.lean, then broken copies (one hypothesis or sign changed each), all of which Lean has to refuse."""
import os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))
L = "/root/sci/bin/lean/lean"
T = open(os.path.join(H, "Gravity961.lean"), encoding="utf-8").read()
B = [("(h2 : q < r)", "(h2 : q ≤ r)"), ("(e2 : q * q = r * r)", "(e2 : q * q ≤ r * r)"), ("(hs : 0 ≤ s)", "(hs : -j ≤ "
    "s)"),
     ("j * (2 * s + j) ∧", "j * (s + j) ∧"), ("(up : ∀ n, s n + 1 ≤ s (n + 1))", "(up : ∀ n, s n ≤ s (n + 1))"),
     ("a * b * g12 + a * c * g13", "g12 + a * c * g13"), ("(hp : 2 ≤ p)", "(hp : 1 ≤ p)"), ("(hy : 0 ≤ y)",
         "(hy : -1 ≤ y)"),
     ("(pos : ∀ n, 0 < e n)", "(pos : ∀ n, 0 ≤ e n)"), ("(hc : 0 < c)", "(hc : 0 ≤ c)")]


def run(t):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "a.lean")
        open(p, "w", encoding="utf-8").write(t)
        r = subprocess.run([L, p], capture_output=True, text=True, timeout=50)
    return r.returncode, (r.stdout + r.stderr)[:300]


ok, out = run(T)
print("the file:", "passes" if ok == 0 else out)
bad = 0
for a, b in B:
    assert T.count(a) == 1, a
    c, o = run(T.replace(a, b))
    bad += c != 0
    print("refused" if c else "ACCEPTED", "|", a, "->", b)
print("%d of %d refused" % (bad, len(B)))
sys.exit(0 if ok == 0 and bad == len(B) else 1)
