"""False copies of CheckHoldCan1069.lean: each has to be refused. python3.11 -B false_copies_check_holdcan_1069.py"""
import os, subprocess, tempfile
H = os.path.dirname(os.path.abspath(__file__)); L = "/root/sci/bin/lean/lean"; T = open(os.path.join(H, "CheckHoldCan1069.lean"), encoding="utf8").read()
CH = [("p || z.contains p).length = 15", "p || z.contains p).length = 16"), ("(hv : v ≠ 0) :", "(hv : v = v) :"), ("⟨2, 0, 3, by decide⟩", "⟨2, 0, 2, by decide⟩"), ("(h : y - ring = s0 + s)", "(h : y - ring = s)"),
      ("c.1 != c.2).length = 2", "c.1 != c.2).length = 3"), ("(g : before = kept + push)", "(g : before = kept + flown)"), ("⟨1, 100, 100, by decide⟩", "⟨1, 2, 2, by decide⟩"), ("1620-150 = 1470", "1620-150 = 1600")]
def lean(t):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "x.lean"); open(f, "w", encoding="utf8").write(t); return subprocess.run([L, f], capture_output=True).returncode
if __name__ == "__main__":
    assert all(T.count(a) == 1 for a, b in CH); n = sum(lean(T.replace(a, b)) != 0 for a, b in CH); g = lean(T) == 0
    print("as it stands:", "passes" if g else "FAILS", "| refused %d of %d" % (n, len(CH))); raise SystemExit(not (g and n == len(CH)))
