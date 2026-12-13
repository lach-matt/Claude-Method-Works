import os, sys, re
P = os.path.dirname(os.path.abspath(__file__)) + "/"
os.chdir(P); sys.path.insert(0, P)
from wrap import wrap
SRC = P + "../padm-src3/research/warp-drive/paper/reader/chapters/"
exec(open("edit_items.py", encoding="utf-8").read())
def L(f, a, b):
    return "\n".join(open(SRC + f, encoding="utf-8").read().split("\n")[a-1:b])
def setrange(key, a, b, title=None):
    global s
    i = s.index('("%s",' % key)
    m = re.compile(r'\("%s", "([^"]+)", (\d+), (\d+), ' % key).match(s, i)
    s = s[:m.start(2)] + str(a) + s[m.end(2):m.start(3)] + str(b) + s[m.end(3):]
    if title is not None:
        j = s.index('"),', i); k = s.rfind('\n  "', i, j)
        s = s[:k] + '\n  "' + title + s[j:]
for line in open("map3.txt"):
    k, ok, old, new = line.split()
    if new.startswith("FOUND"): continue
    a, b = map(int, new.split("-")); setrange(k, a, b)
setrange("71b", 55, 77, title="[[rem:ec-point-outside]]")
assert L("71-explicit-constants.md", 55, 55).startswith("**Remark {#rem:ec-point-outside}**")
assert L("71-explicit-constants.md", 77, 77).endswith("[[thm:ec-lb-proved]]).")
def item(key, f, a, b, pairs, title, after, first="", cont="", tail_check=None):
    old = L(f, a, b)
    pre = old.split("\n")[0][:60]
    t = " ".join(x.strip() for x in old.split("\n"))
    for x, y in pairs:
        assert t.count(x) == 1, (key, x)
        t = t.replace(x, y)
    new = wrap(t, first=first, cont=cont)
    additem(after, key, f, a, b, pre.replace('"', '\\"'), new, title)
    return old, new
CH = "33-s14-constraint-damping.md"
item("33c", CH, 126, 126,
     [("uses these values, and so do all later chapters. The",
       "uses these values, and so do all later chapters, which hold as well with γ_C = h⁻¹ at every admissible point ([[def:vi-c-admissible]], [[thm:vi-c-adm-holds]]). The")],
     "[[sec:iv4-0]], the sentence after the 1-form c_C", after="90b")
item("33d", CH, 3130, 3130,
     [("on which the theorems of this paper are stated, and", "on which [[thm:iii-e-1-1]] is stated, and")],
     "[[sec:s14-pa]], the opening paragraph", after="33c")
item("33e", CH, 3532, 3534,
     [("The theorems of this paper take h in 𝖧 = (0, h_*) ∖ 𝖹 ([[eq:iv4-0-1]]), and h_* = min(10⁻⁶, h_0, h_tf) ≤ 10⁻⁶; so h = 10⁻⁶ is not in 𝖧, and [[prop:s14-damping-distance]] and [[cor:s14-eps-ind-point]] are used by none of them.",
       "[[thm:iii-e-1-1]] and [[prop:vi-c-adm-exist]] take h in 𝖧 = (0, h_*) ∖ 𝖹 ([[eq:iv4-0-1]]), and h_* = min(10⁻⁶, h_0, h_tf) ≤ 10⁻⁶; so h = 10⁻⁶ is not in 𝖧. [[prop:s14-damping-distance]] and [[cor:s14-eps-ind-point]] are used by no step of the proof of [[thm:settling]]; the first shows that (P2) of [[def:vi-c-admissible]] holds at h = 10⁻⁶ ([[rem:ec-point-outside]]).")],
     "[[rem:s14-eps-ind-scope]], its first sentence", after="33d")
item("33a", CH, 3582, 3582,
     [("(d) Z_exc ([[prop:iii-f1-2-3]] (e)), written 𝖹_exc in row u5 of [[sec:vi-c-1]], is defined",
       "(d) Z_exc ([[prop:iii-f1-2-3]] (e)) is defined")],
     "[[rem:t49-sets]], its part (d)", after="33e")
old = L(CH, 3866, 3872)
assert old.startswith("**Remark {#rem:t49-scope}**") and old.endswith("The set 𝖹 meets I")
new = wrap(" ".join("""**Remark {#rem:t49-scope}** (What this decides.) At the damping point the exclusions of [[eq:iv4-0-1]] and
[[prop:iii-f1-2-3]] (e) are met, although [[def:vi-c-admissible]] does not ask them: h = 10⁻⁶ ∉ 𝖹, (C1)–(C4) hold, and
Z_exc = ∅ at h = 10⁻⁶, so z = 4·10⁻⁶ ∉ Z_exc ([[thm:t49-point]]); every indicial root of L̂_b(0) at the computational
point is simple. The computational point is not in 𝖧, because 𝖧 ⊂ (0, h_*) and h_* ≤ 10⁻⁶, and whether it is
admissible is decided by the conditions that [[rem:ec-point-outside]] lists as open. Away from the point, 𝖹₂ is empty
and (C3) holds at every h ∈ (0, 10⁻⁶], and Z_exc is empty at every h at which (C2) holds ([[thm:t49-uniform]]); so
𝖹 = 𝖹₁ ∪ 𝖹₃, and, as (C2) holds at every h ∈ 𝖧, the choice of [[prop:vi-c-adm-exist]] meets no exclusion in z. The set
𝖹 meets I""".split()))
additem("33a", "33b", CH, 3866, 3872, "**Remark {#rem:t49-scope}** (What this decides.) At the damping", new,
        "[[rem:t49-scope]], from its first line through the sentence on the order of choices")
open("texts.py", "w", encoding="utf-8").write(s)
print("ok")
