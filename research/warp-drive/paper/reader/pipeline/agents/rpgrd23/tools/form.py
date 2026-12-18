#!/usr/bin/env python3
"""Form checks for P-GRD23. Usage: form.py PROOF BASE_READER_DIR MERGED_READER_DIR"""
import sys, re, os, importlib
proof, base, merged = sys.argv[1:4]
P = open(proof, encoding="utf-8").read().split("\n")
if P and P[-1] == "":
    P = P[:-1]
end = P.index("### Placement")

def numbers(root):
    sys.path.insert(0, root)
    cwd = os.getcwd(); os.chdir(root)
    for m in ("assemble", "lint"):
        sys.modules.pop(m, None)
    a = importlib.import_module("assemble")
    n, l, p1 = a.number(a.load())
    os.chdir(cwd); sys.path.pop(0)
    return l, n

nb, lb = numbers(base)
nm, lm = numbers(merged)
def flat(n):
    # n may be a dict label -> printed number (or tuple); normalise to str
    if isinstance(n, dict):
        return {k: str(v) for k, v in n.items()}
    return n
fb, fm = flat(nb), flat(nm)
if isinstance(fb, dict):
    changed = [k for k in fb if k in fm and fb[k] != fm[k]]
    added = [k for k in fm if k not in fb]
    print("existing numbers:", len(fb), "changed:", len(changed), changed[:5])
    print("added:", len(added))
    for k in added:
        print("  ", k, fm[k])
else:
    print("number() returned", type(fb))

# resolved lengths of chapter text
res = fm if isinstance(fm, dict) else {}
def resolve(line):
    def rep(m):
        lab = m.group(1)
        v = res.get(lab)
        if v is None:
            return m.group(0)
        return v
    return re.sub(r"\[\[([^\]]+)\]\]", rep, line)

mx = (0, 0); mxr = (0, 0)
bad_start = []
for i, l in enumerate(P[:end], 1):
    if len(l) > mx[0]: mx = (len(l), i)
    r = resolve(l)
    if len(r) > mxr[0]: mxr = (len(r), i)
    if len(l) > 121: print("LONG", i, len(l))
    if len(r) > 121: print("LONG RESOLVED", i, len(r))
for i in range(1, end):
    l = P[i]
    prev = P[i - 1]
    if l and prev.strip() and not l.startswith("    "):
        if re.match(r"(\+ |- |\* |> |#|=|\|)", l):
            bad_start.append((i + 1, l[:40]))
print("chapter text max", mx, "resolved max", mxr)
print("forbidden wrapped starts in chapter text:", bad_start)
mn = max(len(l) for l in P[end:])
print("notes max", mn, [i + 1 for i, l in enumerate(P) if i >= end and len(l) > 121])
# labels
labs = [(i + 1, m) for i, l in enumerate(P[:end]) for m in re.findall(r"\{#([^}]+)\}", l)]
print("labels", len(labs), [x for x in labs if x[1] != x[1].lower()])
# crosswalk rows
rows = [(i + 1, l) for i, l in enumerate(P) if "@PENDING:" in l]
order = [m for _, m in labs]
ok = True
for (i, l), lab in zip(rows, order):
    if not l.startswith("    ") or l.startswith("     "):
        print("indent", i); ok = False
    cols = l[4:].split("\t")
    if len(cols) != 4: print("cols", i, len(cols)); ok = False
    if cols[0] != lab: print("order", i, cols[0], lab); ok = False
    n = int(cols[1].split("@PENDING:")[1])
    if "{#" + cols[0] + "}" not in P[n - 1]: print("line", cols[0], n); ok = False
    if any(ord(c) > 127 for c in l): print("non-ascii", i); ok = False
print("rows", len(rows), "labels", len(order), "ok", ok and len(rows) == len(order))
# names, code, AI words in chapter text
txt = "\n".join(P[:end])
for pat in [r"\.py\b", r"\.md\b", r"`", r"\bAI\b", r"\bClaude\b", r"\bmodel\b", r"\bLLM\b", r"\bscript\b", r"\bcode\b",
            r"\bG0[a-z]\b", r"P-GRD", r"\bwriter\b", r"\breader\b", r"\bI\b"]:
    hits = [i + 1 for i, l in enumerate(P[:end]) if re.search(pat, l)]
    if hits: print("pattern", pat, hits[:10])
