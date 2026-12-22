"""Parse the coefficient tables z^F_ijk of the residual-bound approximants from Appendix B (chapters/96-tables.md).
Writes coeffs.npz with integer arrays (object dtype -> stored as int64 where they fit) and a pickle of exact ints."""
import re, sys, pickle
import numpy as np

SRC = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md"
lines = open(SRC, encoding="utf-8").read().split("\n")
# 0-based indices; section lines 2737 ("*First table.*") .. 10202
start = None; second = None; end = None
for i, L in enumerate(lines):
    if L.strip() == "*First table.*" and start is None:
        start = i
    elif L.strip() == "*Second table.*" and start is not None and second is None:
        second = i
    elif L.startswith("#### The constants of the fields") and second is not None:
        end = i; break
print("lines", start + 1, second + 1, end + 1)

def parse_block(a, b):
    data = {}
    cur = None
    for L in lines[a:b]:
        m = re.match(r"^([RmnWs]), i = (\d+):\s*$", L)
        if m:
            cur = (m.group(1), int(m.group(2)))
            data[cur] = []
            continue
        if cur is None:
            continue
        s = L.strip()
        if not s:
            continue
        toks = s.replace("−", "-").split()
        for t in toks:
            data[cur].append(int(t))
    out = {}
    for F in "RmnWs":
        arr = np.zeros((25, 31, 16), dtype=object)
        for i in range(25):
            v = data[(F, i)]
            assert len(v) == 496, (F, i, len(v))
            for idx, z in enumerate(v):
                j, k = divmod(idx, 16)
                arr[i, j, k] = z
        out[F] = arr
    return out

first = parse_block(start + 1, second)
secnd = parse_block(second + 1, end)
pickle.dump({"first": first, "second": secnd}, open(sys.argv[1] if len(sys.argv) > 1 else "coeffs.pkl", "wb"))
for kind, d in (("first", first), ("second", secnd)):
    for F in "RmnWs":
        a = d[F]
        print(kind, F, "C000 =", a[0, 0, 0], "max|z| =", max(abs(int(x)) for x in a.flat))
