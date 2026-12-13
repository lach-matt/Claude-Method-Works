#!/usr/bin/env python3
"""Checks of a merged tree against the base tree: numbers, line lengths (raw and resolved), line starts, patterns.

usage: check.py BASE_TREE MERGED_TREE PROOF
"""
import os, re, sys

base, merged, proof = sys.argv[1:4]


def labels_of(tree):
    sys.path.insert(0, tree)
    import importlib
    if "assemble" in sys.modules:
        del sys.modules["assemble"]
    a = importlib.import_module("assemble")
    a.HERE = tree
    n, l, p1 = a.number(a.load())
    f, c, o, p2 = a.resolve(n, l)
    sys.path.pop(0)
    return a, n, l, f, p1 + p2


ab, nb, lb, fb, pb = labels_of(base)
am, nm, lm, fm, pm = labels_of(merged)
print("problems base/merged:", len(pb), len(pm))
changed = [k for k in lb if k in lm and lb[k] != lm[k]]
gone = [k for k in lb if k not in lm]
new = [k for k in lm if k not in lb]
print("existing labels %d, changed %d, removed %d, new %d" % (len(lb), len(changed), len(gone), len(new)))
for k in new:
    print("   ", k, "->", lm[k])

# the section's lines in the merged chapter, raw and resolved
P = open(proof, encoding="utf-8").read().split("\n")
iplace = P.index("### Placement")
body = P[:iplace]
while body and body[-1] == "":
    body.pop()
nb_lines = len(body)
ch = open(os.path.join(merged, "chapters", "87-ten-l5.md"), encoding="utf-8").read().split("\n")
if ch[-1] == "":
    ch = ch[:-1]
assert ch[-nb_lines:] == body
start = len(ch) - nb_lines  # 0-based index of the section's first line
ptr = ch[start - 2]
# resolve the section lines with the merged labels
REF = am.REF_RX


def res(ln):
    return REF.sub(lambda mm: lm.get(mm.group(1) + ":" + mm.group(2), "[[??]]"), ln)


# numbered lines of chapter 87 in merged: find the file
num87 = dict(nm)["87-ten-l5.md"]
if num87 and num87[-1] == "":
    num87 = num87[:-1]
sec_num = num87[-nb_lines:]
sec_res = [res(x) for x in sec_num]
ptr_res = res(num87[start - 2])
print("pointer line: raw %d, resolved %d" % (len(ptr), len(ptr_res)))
mr = max(len(x) for x in body)
mres = max(len(x) for x in sec_res)
print("section: raw max %d (P:%d), resolved max %d (P:%d)" % (
    mr, 1 + max(range(nb_lines), key=lambda i: len(body[i])), mres,
    1 + max(range(nb_lines), key=lambda i: len(sec_res[i]))))
over = [(i + 1, len(x)) for i, x in enumerate(sec_res) if len(x) > 121]
print("resolved lines over 121:", over)
over_raw = [(i + 1, len(x)) for i, x in enumerate(body) if len(x) > 121]
print("raw lines over 121:", over_raw)
# forbidden wrapped line starts (not the first line of a paragraph and not an indented display)
bad = []
for i, x in enumerate(body):
    prev = body[i - 1] if i else ""
    if prev.strip() == "" or x.startswith("    "):
        continue
    for s in ("+ ", "- ", "* ", "> ", "#", "=", "|"):
        if x.startswith(s):
            bad.append((i + 1, x[:30]))
# also displays
for i, x in enumerate(body):
    if x.startswith("    ") and re.match(r"\s+(\+ |- |\* |> |#|=|\|)", x):
        bad.append((i + 1, "display: " + x.strip()[:30]))
print("forbidden starts:", bad)
# labels lowercase
labs = re.findall(r"\{#([^}]*)\}", "\n".join(body))
print("labels:", len(labs), "non-lowercase:", [x for x in labs if x != x.lower()])
# patterns: files, programs, code, AI language
pats = [r"\.py\b", r"\.md\b", r"\.json\b", r"\.npz\b", r"levelG", r"program", r"script", r"code\b", r"`",
        r"\bAI\b", r"\bClaude\b", r"\bmodel\b", r"\bLLM\b", r"assistant", r"\bI\b", r"\bwe\b", r"computation",
        r"scratchpad", r"proofs/", r"chapters/", r"PENDING", r"P-RIG0", r"P-GRD", r"P-APPC", r"Appendix C"]
for p in pats:
    hits = [(i + 1) for i, x in enumerate(body) if re.search(p, x)]
    if hits:
        print("pattern %r at P:%s" % (p, hits[:12]))
# rows
rows = P[P.index("### Crosswalk rows"):]
rr = [x for x in rows if x.startswith("    ") and "\t" in x]
lab_line = {}
for i, x in enumerate(P):
    for m in re.finditer(r"\{#([^}]*)\}", x):
        lab_line[m.group(1)] = i + 1
ok = True
for x in rr:
    cols = x.strip("\n")[4:].split("\t")
    lab = cols[0]
    m = re.search(r"@PENDING:(\d+)", cols[1])
    ln = int(m.group(1)) if m else None
    asc = all(ord(c) < 128 for c in x)
    if len(cols) != 4 or ln != lab_line.get(lab) or not asc:
        ok = False
        print("row problem:", lab, len(cols), ln, lab_line.get(lab), asc)
print("rows: %d, labels in section: %d, all rows ok: %s, order ok: %s" % (
    len(rr), len(labs), ok, [x[4:].split("\t")[0] for x in rr] == labs))
# notes width
iw = P.index("### Crosswalk rows")
nw = [(i + 1, len(P[i])) for i in range(iplace, iw) if len(P[i]) > 121]
print("notes lines over 121 (Placement):", nw)
