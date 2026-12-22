#!/usr/bin/env python3
"""M-LB: apply P-LB placements to the chapters. Usage: merge.py READERDIR [--apply]"""
import sys, os
R = sys.argv[1]
apply = "--apply" in sys.argv
L = open(os.path.join(R, "proofs/P-LB.md"), encoding="utf-8").read().split("\n")
def rng(a, b):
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
    ("12", "33-s14-constraint-damping.md", (460, 461), (465, 467)),
]
ok = True
for name, f, o, n in TEXTS:
    p = os.path.join(R, "chapters", f)
    t = open(p, encoding="utf-8").read()
    old, new = rng(*o), rng(*n)
    assert old.strip() and new.strip()
    c = t.count(old)
    # whole lines?
    whole = c == 1 and (t.find(old) == 0 or t[t.find(old) - 1] == "\n") and t[t.find(old) + len(old)] == "\n"
    ln = t[:t.find(old)].count("\n") + 1 if c else None
    print("text %s: %s old (%d lines) occurs %d time(s) at line %s, whole lines %s; new %d lines" %
          (name, f, o[1] - o[0] + 1, c, ln, whole, n[1] - n[0] + 1))
    print("   old first: %r" % L[o[0]-1][:70]); print("   old last : %r" % L[o[1]-1][-70:])
    print("   new first: %r" % L[n[0]-1][:70]); print("   new last : %r" % L[n[1]-1][-70:])
    if c != 1 or not whole:
        ok = False
        continue
    if apply:
        t = t.replace(old, new)
        open(p, "w", encoding="utf-8").write(t)
p = os.path.join(R, "chapters", "71-explicit-constants.md")
t = open(p, encoding="utf-8").read().split("\n")
idx = [i for i, x in enumerate(t) if x.startswith("### An upper bound for the accounted loss {#sec:ec-upper}")]
print("sec:ec-upper heading at lines", [i + 1 for i in idx])
i = idx[0]
print("line before heading:", repr(t[i - 1]), "two before:", repr(t[i - 2][-60:]))
sec = L[0:254]
assert sec[0].startswith("### The lower bound for the loss"), sec[0]
assert sec[-1].endswith("is stated at that point only."), sec[-1]
assert L[254] == "" and L[255] == "### Placement"
if apply and ok:
    assert len(idx) == 1 and t[i - 1] == "" and t[i - 2].endswith("stop.")
    t = t[:i] + sec + [""] + t[i:]
    open(p, "w", encoding="utf-8").write("\n".join(t))
    print("section inserted at line", i + 1)
print("ALL OK" if ok else "SOME OLD TEXT NOT FOUND EXACTLY ONCE")
