import os, sys, re
P = os.path.dirname(os.path.abspath(__file__)) + "/"
os.chdir(P); sys.path.insert(0, P)
from wrap import wrap
SRC = P + "../padm-src2/research/warp-drive/paper/reader/chapters/"
exec(open("edit_items.py", encoding="utf-8").read())
def L(f, a, b):
    return "\n".join(open(SRC + f, encoding="utf-8").read().split("\n")[a-1:b])
def setrange(key, a, b, pre=None, title=None):
    global s
    i = s.index('("%s",' % key)
    m = re.compile(r'\("%s", "([^"]+)", (\d+), (\d+), ' % key).match(s, i)
    s = s[:m.start(2)] + str(a) + s[m.end(2):m.start(3)] + str(b) + s[m.end(3):]
    if title is not None:
        j = s.index('"),', i)  # end of this item
        k = s.rfind('\n  "', i, j)
        s = s[:k] + '\n  "' + title + s[j:]
def item(key, f, a, b, pairs, title, after=None, first="", cont=""):
    old = L(f, a, b)
    pre = old.split("\n")[0][:60].strip()
    t = " ".join(x.strip() for x in old.split("\n"))
    for x, y in pairs:
        assert t.count(x) == 1, (key, x)
        t = t.replace(x, y)
    new = wrap(t, first=first, cont=cont)
    if after: additem(after, key, f, a, b, pre.replace('"', '\\"'), new, title)
    else: setitem(key, f, a, b, pre.replace('"', '\\"'), new, title)

# ranges on the P-T78-merged chapters (7854b15c)
for line in open("map2.txt"):
    k, ok, old, new = line.split()
    if new.startswith("FOUND"): continue
    a, b = map(int, new.split("-")); setrange(k, a, b)
setrange("46d", 1730, 1741, title="[[sec:vi-c-1]], rows u2–u5")
setrange("46j", 1791, 1801, title="[[thm:vi-c-2-1]], steps (1)–(2)")
setrange("71b", 55, 75, title="[[rem:ec-point-outside]] (combined text: P-T49 text 7 and this file)")
setrange("71c", 5285, 5293, title="[[rem:ec-not-evaluated]]")
setrange("71h", 1786, 1790)
setrange("90b", 85, 88, title="[[sec:scope-constants]], the paragraph on explicit values")
# extended items
item("00a", "00-front.md", 33, 38,
     [("a lower bound at every point of the set on which settling is proved, which grows",
       "a lower bound at every point of the set on which settling is proved at which the damping parameter is at least 10⁶, which grows"),
      ("and, at a parameter point outside it,", "and, at a parameter point not shown to lie in it,")],
     "the abstract")
item("01a", "01-introduction.md", 152, 156,
     [("At every point of the set on which that theorem is proved, d >",
       "At every point of the set on which that theorem is proved at which γ_C ≥ 10⁶, d >"),
      ("At a point of the gauge and damping parameters outside it,",
       "At a point of the gauge and damping parameters not shown to lie in it,")],
     "[[sec:introduction-scope]]")
item("03a", "03-theorems.md", 359, 365,
     [("with explicit lower bounds at every point of the proved set, as functions",
       "with explicit lower bounds at every point of the proved set at which γ_C ≥ 10⁶, as functions"),
      ("at a parameter point that lies outside the proved set,", "at a parameter point that is not shown to lie in the proved set,")],
     "[[sec:further-results]], the item on the constants", first="  ", cont="  ")
item("35e", "35-s16-iota-plus.md", 53, 54,
     [("Throughout, condition (C1) of [[sec:iii-f1-1]] is assumed, which [[thm:iii-e-1-1]] (3) provides, and",
       "Throughout, condition (C1) of [[sec:iii-f1-1]] is assumed, which [[thm:iii-e-1-1]] (3) provides for h ∈ 𝖧 and (P0) of [[def:vi-c-admissible]] at every admissible point, and")],
     "the opening of [[ch:s16]], its last sentence", after="35d")
item("90c", "90-scope.md", 66, 67,
     [("At every point of the set on which [[thm:settling]] is proved, with z = 4e_Υγ_Υ² and γ_C the gauge and damping parameters,",
       "At every point of the set on which [[thm:settling]] is proved at which γ_C ≥ 10⁶, with z = 4e_Υγ_Υ² and γ_C the gauge and damping parameters,")],
     "[[sec:scope-constants]], the lower bound on the proved set", after="03a")
open("texts.py", "w", encoding="utf-8").write(s)
print("ok")
