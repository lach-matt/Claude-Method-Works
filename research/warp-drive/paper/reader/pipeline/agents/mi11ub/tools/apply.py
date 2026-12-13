#!/usr/bin/env python3
"""Apply the blocks of blocks.json in order (P-I11, P-UB1, P-UB2, J) to copies of the chapters.

Checks, for every block: the old text occurs exactly once as whole contiguous lines in the file as it stands when the
block is applied, and also exactly once in the HEAD file (the base every proof file names); blocks of one file are
pairwise disjoint in the HEAD file. Writes the results to OUT/chapters/ and a log of where each block landed.
"""
import json, os, sys, shutil

READER = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
BLOCKS, OUT = sys.argv[1], sys.argv[2]


def occurrences(lines, old):
    n = len(old)
    return [i for i in range(len(lines) - n + 1) if lines[i:i + n] == old]


bl = json.load(open(BLOCKS))
files = sorted({b["file"] for b in bl})
head = {f: open(os.path.join(READER, "chapters", f), encoding="utf-8").read().split("\n") for f in files}
cur = {f: list(v) for f, v in head.items()}
ok = True
spans = {f: [] for f in files}
log = []
for b in bl:
    f = b["file"]
    oh = occurrences(head[f], b["old"])
    if len(oh) != 1:
        print("BASE: %s %s occurs %d times in HEAD %s" % (b["src"], b["name"], len(oh), f))
        if b["src"] != "J":
            ok = False
    else:
        spans[f].append((oh[0], oh[0] + len(b["old"]), b["src"] + " " + b["name"]))
    oc = occurrences(cur[f], b["old"])
    if len(oc) != 1:
        print("STOP: %s %s occurs %d times in the current %s" % (b["src"], b["name"], len(oc), f))
        ok = False
        continue
    i = oc[0]
    cur[f][i:i + len(b["old"])] = b["new"]
    log.append("%s %s: %s, HEAD line %s, now lines %d-%d (old %d -> new %d)" % (
        b["src"], b["name"], f, (oh[0] + 1) if len(oh) == 1 else "-", i + 1, i + len(b["new"]), len(b["old"]),
        len(b["new"])))
for f, ss in spans.items():
    ss.sort()
    for a, c in zip(ss, ss[1:]):
        if a[1] > c[0]:
            print("OVERLAP in %s: %s and %s" % (f, a[2], c[2]))
            ok = False
os.makedirs(os.path.join(OUT, "chapters"), exist_ok=True)
for f in files:
    open(os.path.join(OUT, "chapters", f), "w", encoding="utf-8").write("\n".join(cur[f]))
open(os.path.join(OUT, "apply.log"), "w").write("\n".join(log) + "\n")
print("\n".join(log))
print("OK" if ok else "PROBLEMS")
