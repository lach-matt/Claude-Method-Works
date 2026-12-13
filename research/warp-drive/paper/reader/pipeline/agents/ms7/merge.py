#!/usr/bin/env python3
"""Apply P-S7-1..19 and the crosswalk operations of proofs/P-S7.md to a target reader tree.

usage: merge.py PROOF_FILE TARGET_DIR [--dry]
Stops (exit 1) without writing anything if any old text does not occur exactly once as whole lines.
"""
import re, sys, os

proof, target = sys.argv[1], sys.argv[2]
dry = "--dry" in sys.argv
L = open(proof, encoding="utf-8").read().split("\n")

# label lines at commit 9580b39f (verified separately with git show; the file there has the same md5)
LABEL_LINE = {}
for i, ln in enumerate(L, 1):
    m = re.search(r"\{#(lem:ii-a-3-1|lem:ii-f-2-phase)\}", ln)
    if m and ln.startswith("**Lemma"):
        LABEL_LINE[m.group(1)] = i


def blocks(start, end):
    """text blocks (```text ... ```) between lines start (incl) and end (excl), 0-based"""
    out, i = [], start
    while i < end:
        if L[i] == "```text":
            j = i + 1
            while L[j] != "```":
                j += 1
            out.append((i, L[i + 1:j]))
            i = j + 1
        else:
            i += 1
    return out


# ---- section 5 items
sec5 = L.index("## 5. The new chapter texts (placement)")
sec6 = L.index("## 6. Notes for the readers (not chapter text)")
heads = [i for i in range(sec5, sec6) if L[i].startswith("### P-S7-")]
items = []
for k, h in enumerate(heads):
    e = heads[k + 1] if k + 1 < len(heads) else sec6
    m = re.match(r"### (P-S7-\d+)\. chapters/([0-9a-z\-]+\.md),", L[h])
    bl = blocks(h, e)
    assert len(bl) == 2, (L[h], len(bl))
    # check the labels "Old (n line(s)):" and "New (n line(s)):" precede the blocks
    for (bi, body), word in zip(bl, ("Old", "New")):
        lab = L[bi - 2]
        mm = re.match(r"%s \((\d+) lines?\):" % word, lab)
        assert mm, (L[h], lab)
        assert int(mm.group(1)) == len(body), (L[h], word, mm.group(1), len(body))
    items.append((m.group(1), "chapters/" + m.group(2), bl[0][1], bl[1][1]))

# ---- section 7 crosswalk
sec7 = L.index("## 7. Crosswalk")
sec8 = L.index("## 8. Checks (on a scratch copy)")
xheads = [i for i in range(sec7, sec8) if L[i].startswith("**crosswalk/")]
xitems = []
for k, h in enumerate(xheads):
    e = xheads[k + 1] if k + 1 < len(xheads) else sec8
    m = re.match(r"\*\*(crosswalk/[0-9a-z\-]+\.tsv), row (\S+)\*\*", L[h])
    bl = blocks(h, e)
    assert len(bl) == 2, (L[h], len(bl))
    old, new = bl[0][1], bl[1][1]
    assert len(old) == 1, L[h]
    new2 = []
    for row in new:
        if "@COMMIT:" in row:
            key = row.split("\t")[0]
            row = re.sub(r"paper/reader/proofs/P-S7\.md@COMMIT:\d+-\d+",
                         "paper/reader/proofs/P-S7.md@9580b39f:%d" % LABEL_LINE[key], row)
            assert "COMMIT" not in row
        new2.append(row)
    xitems.append(("xw " + m.group(2), m.group(1), old, new2))

print("label lines:", LABEL_LINE)
print("items:", len(items), "crosswalk ops:", len(xitems))

files = {}
ok = True
plan = []
for name, path, old, new in items + xitems:
    p = os.path.join(target, path)
    if path not in files:
        files[path] = open(p, encoding="utf-8").read().split("\n")
    lines = files[path]
    n = len(old)
    hits = [i for i in range(len(lines) - n + 1) if lines[i:i + n] == old]
    if len(hits) != 1:
        print("STOP: %s: old text occurs %d times as whole lines in %s" % (name, len(hits), path))
        ok = False
        continue
    plan.append((name, path, hits[0], n, new))
if not ok:
    sys.exit(1)

# overlap check, then apply bottom-up per file
byfile = {}
for name, path, i, n, new in plan:
    byfile.setdefault(path, []).append((i, n, new, name))
for path, ops in byfile.items():
    ops.sort()
    for a, b in zip(ops, ops[1:]):
        assert a[0] + a[1] <= b[0], ("overlap", path, a[3], b[3])
    lines = files[path]
    for i, n, new, name in sorted(ops, reverse=True):
        print("%-10s %-40s old lines %d-%d (%d) -> %d lines" % (name, path, i + 1, i + n, n, len(new)))
        lines[i:i + n] = new
    if not dry:
        open(os.path.join(target, path), "w", encoding="utf-8").write("\n".join(lines))
print("written" if not dry else "dry run")
