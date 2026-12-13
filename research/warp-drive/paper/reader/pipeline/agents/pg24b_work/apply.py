import sys, re, os, importlib.util
W = os.path.dirname(os.path.abspath(__file__))
SRC = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/33-s14-constraint-damping.md"
DST = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pg24b/chapters/33-s14-constraint-damping.md"

def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(W, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.EDITS

text = open(SRC, encoding="utf-8").read()
lines = text.split("\n")
edits = []
for part in ["edits_a", "edits_b", "edits_c", "edits_d"]:
    edits += load(part)

# T20: the proof of prop:iv5-6-1, by its first and last lines
fixed = []
for (i, title, old, new) in edits:
    if old is None:
        a = next(k for k, l in enumerate(lines) if l.startswith("*Proof.* [Hin26a, (5.66)]. Take the multiplier"))
        b = next(k for k in range(a, len(lines)) if lines[k].endswith("H̄^k_b(X_0, r⁴|dr d𝑔̸|). ∎"))
        old = "\n".join(lines[a:b + 1])
    fixed.append((i, title, old, new))
edits = fixed

LBL = re.compile(r"^(.*?\S)\s+(\{#eq:[a-z0-9\-]+\})$")
def fmt(new):
    outl = []
    for l in new.split("\n"):
        m = LBL.match(l)
        if m and m.group(1).strip():
            c, lab = m.group(1), m.group(2)
            if len(c) + 2 + len(lab) <= 121:
                outl.append(c + " " * (121 - len(c) - len(lab)) + lab)
            else:
                outl.append(c); outl.append(" " * (121 - len(lab)) + lab)
        else:
            outl.append(l)
    return "\n".join(outl)
edits = [(i, t, o, fmt(n)) for (i, t, o, n) in edits]
import json
json.dump(edits, open(os.path.join(W, "edits.json"), "w"), ensure_ascii=False)

# checks: each old exactly once; no overlaps
spans = []
for (i, title, old, new) in edits:
    n = text.count(old)
    if n != 1:
        print("COUNT", i, n); sys.exit(1)
    s = text.index(old); spans.append((s, s + len(old), i))
spans.sort()
for (a, b, i), (c, d, j) in zip(spans, spans[1:]):
    if c < b:
        print("OVERLAP", i, j); sys.exit(1)
out = text
for (s, e, i) in sorted(spans, reverse=True):
    new = next(n for (k, t, o, n) in edits if k == i)
    out = out[:s] + new + out[e:]
open(DST, "w", encoding="utf-8").write(out)
print("applied", len(edits), "edits")
# line numbers of each old text in the source (first line)
for (s, e, i) in spans:
    l0 = text[:s].count("\n") + 1; l1 = text[:e].count("\n") + 1
    print(i, l0, l1)
