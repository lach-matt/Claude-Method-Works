import os, sys
P = os.path.dirname(os.path.abspath(__file__)) + "/"
os.chdir(P); sys.path.insert(0, P)
from wrap import wrap
SRC = P + "../padm-src2/research/warp-drive/paper/reader/chapters/"
exec(open("edit_items.py", encoding="utf-8").read())
old = "\n".join(open(SRC + "00-front.md").read().split("\n")[32:36])
t = " ".join(old.split("\n"))
for x, y in [("a lower bound at every point of the set on which settling is proved, which grows",
              "a lower bound at every point of the set on which settling is proved at which the damping parameter is at least 10⁶, which grows"),
             ("and, at a parameter point outside it,", "and, at a parameter point not shown to lie in it,")]:
    assert t.count(x) == 1; t = t.replace(x, y)
new = wrap(t)
assert new.endswith("timelike")
setitem("00a", "00-front.md", 33, 36, "proof applies the Nash–Moser theorem, a lower bound at every", new, "the abstract")
open("texts.py", "w", encoding="utf-8").write(s)
print(new)
