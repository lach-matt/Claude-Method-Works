#!/usr/bin/env python3
"""Apply P-LB placements to a scratch copy of the chapters. Usage: r2plb_merge.py PLB SCRATCH [--check-only]"""
import sys, os

plb, scratch = sys.argv[1], sys.argv[2]
check_only = "--check-only" in sys.argv
L = open(plb, encoding="utf-8").read().split("\n")


def rng(a, b):  # 1-based inclusive
    return "\n".join(L[a - 1:b])


TEXTS = [
    ("2", "71-explicit-constants.md", (274, 283), (287, 299)),
    ("3", "71-explicit-constants.md", (306, 314), (318, 334)),
    ("4", "71-explicit-constants.md", (339, 341), (345, 350)),
    ("5", "71-explicit-constants.md", (354, 354), (358, 359)),
    ("6", "71-explicit-constants.md", (363, 365), (369, 374)),
    ("7", "00-front.md", (378, 383), (387, 393)),
    ("8", "01-introduction.md", (397, 401), (405, 411)),
    ("9", "03-theorems.md", (415, 421), (425, 432)),
    ("10", "90-scope.md", (436, 437), (441, 446)),
    ("12", "33-s14-constraint-damping.md", (459, 460), (464, 466)),
]
ok = True
for name, f, o, n in TEXTS:
    p = os.path.join(scratch, "chapters", f)
    t = open(p, encoding="utf-8").read()
    old, new = rng(*o), rng(*n)
    c = t.count(old)
    # line number of occurrence
    ln = t[:t.find(old)].count("\n") + 1 if c else None
    print("text %s: %s old (%d lines) occurs %d time(s), at line %s; new %d lines" %
          (name, f, o[1] - o[0] + 1, c, ln, n[1] - n[0] + 1))
    if c != 1:
        ok = False
        continue
    if not check_only:
        t = t.replace(old, new)
        open(p, "w", encoding="utf-8").write(t)

# section insertion
p = os.path.join(scratch, "chapters", "71-explicit-constants.md")
t = open(p, encoding="utf-8").read().split("\n")
idx = [i for i, x in enumerate(t) if x.startswith("### An upper bound for the accounted loss {#sec:ec-upper}")]
print("sec:ec-upper heading at lines", [i + 1 for i in idx])
i = idx[0]
print("line before heading:", repr(t[i - 1]), "two before:", repr(t[i - 2][-40:]))
sec = L[0:254]
assert sec[0].startswith("### The lower bound for the loss"), sec[0]
assert sec[-1].endswith("is stated at that point only."), sec[-1]
if not check_only and ok:
    assert t[i - 1] == "" and t[i - 2].endswith("stop.")
    t = t[:i] + sec + [""] + t[i:]
    open(p, "w", encoding="utf-8").write("\n".join(t))
print("ALL OK" if ok else "SOME OLD TEXT NOT FOUND EXACTLY ONCE")
