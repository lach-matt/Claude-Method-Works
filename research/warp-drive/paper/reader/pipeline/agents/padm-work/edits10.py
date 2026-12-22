import os, sys, re
P = os.path.dirname(os.path.abspath(__file__)) + "/"
os.chdir(P); sys.path.insert(0, P)
from wrap import wrap, resolved
SRC = P + "../padm-src3/research/warp-drive/paper/reader/chapters/"
exec(open("edit_items.py", encoding="utf-8").read())
def L(f, a, b):
    return "\n".join(open(SRC + f, encoding="utf-8").read().split("\n")[a-1:b])
# m6: rename (P0)-(P4) -> (AP0)-(AP4) in texts.py
s = re.sub(r"\(P([0-4])\)", r"(AP\1)", s)
def sub_flat_in_block_or_item(locator, a, b, is_block=False):
    """replace a (flat) by b inside the triple-quoted body found by locator; return body index range"""
    global s
    if is_block:
        m = re.search(r'^%s = """(.*?)"""' % locator, s, re.S | re.M); i0, i1 = m.start(1), m.end(1)
    else:
        i = s.index('("%s",' % locator); i0 = s.index('"""', i) + 3; i1 = s.index('"""', i0)
    body = s[i0:i1]
    pars = body.split("\n\n"); hit = 0; out = []
    for p in pars:
        f = " ".join(p.split("\n"))
        if a in f:
            hit += 1; f = f.replace(a, b)
            if p.startswith("  "): p = wrap(" ".join(f.split()), first="  ", cont="  ")
            else: p = wrap(" ".join(f.split()))
        out.append(p)
    assert hit == 1, (locator, a[:50], hit)
    s = s[:i0] + "\n\n".join(out) + s[i1:]
# n12: (AP3) neighbourhood depends on the point
sub_flat_in_block_or_item("DEF_BLOCK", "(AP3) there is a neighbourhood ℬ(γ_(Υ,H)) of b₀ such that",
                          "(AP3) there is a neighbourhood ℬ(γ_(Υ,H)) of b₀ (depending on 𝗉) such that", True)
# n5: the neighbourhood in prop:vi-c-adm-exist
sub_flat_in_block_or_item("DEF_BLOCK", "with the neighbourhood ℬ(γ_(Υ,H)) of [[prop:iii-d1-4-1]] in (AP3).",
                          "with the neighbourhood ℬ(γ_(Υ,H)) of [[prop:iii-d1-4-1]], intersected with the ball ℬ_VI of [[thm:vi-b1-5-1]], in (AP3).", True)
sub_flat_in_block_or_item("DEF_BLOCK", "for b ∈ ℬ(γ_(Υ,H)), shrunk if necessary so that (Dyn) holds on it.",
                          "for b ∈ ℬ(γ_(Υ,H)), and (Dyn) holds on its intersection with ℬ_VI.", True)
# n6: thm (l)
sub_flat_in_block_or_item("THM_BLOCK", "[[prop:iii-f1-2-3]] and in [[lem:iii-g1-1-3]]. These follow from (AP0), as [[def:vi-c-admissible]] records.",
                          "[[prop:iii-f1-2-3]] and in [[lem:iii-g1-1-3]]. These follow from (AP0), as [[def:vi-c-admissible]] records; so do the other uses of these inequalities, of s_C > 100 and of the bound ℓ_I < 3/2 + s_C of row d2 in [[ch:s17]] to [[ch:s27]].", True)
# n8: Part C
sub_flat_in_block_or_item("REM_EC", "For h ∈ 𝖧 the theorems use only 0 < ε_ind(h) ≤ δ_50 ([[prop:np-10-52]] (iii)), and the lower bound",
                          "At every admissible point with (e_Υ, γ_Υ) = (1/100, 1/100) and h ≤ 10⁻⁶ the theorems use only 0 < ε_ind(h) ≤ δ_50 ((AP2) and [[prop:iii-f1-2-3]] (f) for the first inequality, [[prop:np-10-52]] (iii) for the second), and the lower bound", True)
# n1: block B2 (item 34d)
sub_flat_in_block_or_item("34d", "covers the roots with real part in (−3, 0] that [[ch:s16]] and [[ch:s17]] use.",
                          "covers the roots with real part in (−3, 0] that the later chapters use.")
# n4: 46a and 71h
sub_flat_in_block_or_item("46a", "γ_(Υ,H) ∈ (0, ε_0], e_Υ ∈ (0, min(ε_1, ½)] and γ_Υ ∈ (0, min(ε_1, ¼))",
                          "γ_(Υ,H) ∈ (0, ϵ_0], e_Υ ∈ (0, min(ϵ_1, ½)] and γ_Υ ∈ (0, min(ϵ_1, ¼))")
sub_flat_in_block_or_item("71h", "γ_(Υ,H) ≤ ε_0, e_Υ < ε_1, γ_Υ < ε_1 or z ∉ 𝖹_exc",
                          "γ_(Υ,H) ≤ ϵ_0, e_Υ ≤ ϵ_1, γ_Υ < ϵ_1 or z ∉ Z_exc")
# m7: 33c grammar (reader's words)
old = L("33-s14-constraint-damping.md", 126, 126)
t = old.replace("uses these values, and so do all later chapters. The",
                "uses these values, and so do all later chapters; the results that [[thm:vi-c-adm-holds]] (1) lists hold as well with γ_C = h⁻¹ at every admissible point ([[def:vi-c-admissible]]). The")
assert t != old
setitem("33c", "33-s14-constraint-damping.md", 126, 126, old[:60], wrap(t), "[[sec:iv4-0]], the sentence after the 1-form c_C")
# m5: 33b reader's text
new = wrap(" ".join("""**Remark {#rem:t49-scope}** (What this decides.) At the damping point the exclusions of [[eq:iv4-0-1]] and
[[prop:iii-f1-2-3]] (e) are met, although [[def:vi-c-admissible]] does not ask them: h = 10⁻⁶ ∉ 𝖹, (C1)–(C4) hold,
and Z_exc = ∅ at h = 10⁻⁶, so z = 4·10⁻⁶ ∉ Z_exc ([[thm:t49-point]]); every indicial root of L̂_b(0) at the
computational point is simple. The computational point is not in 𝖧, because 𝖧 ⊂ (0, h_*) and h_* ≤ 10⁻⁶, and
whether it is admissible is decided by the conditions that [[rem:ec-point-outside]] lists as open. Away from the
point, 𝖹₂ is empty and (C3) holds at every h ∈ (0, 10⁻⁶], and Z_exc is empty at every h at which (C2) holds
([[thm:t49-uniform]]); so 𝖹 = 𝖹₁ ∪ 𝖹₃. The set 𝖹 meets I""".split()))
setitem("33b", "33-s14-constraint-damping.md", 3866, 3872, "**Remark {#rem:t49-scope}** (What this decides.) At the damping", new,
        "[[rem:t49-scope]], from its first line through the sentence on the order of choices")
# m2: item 46b without the blank line
i = s.index('("46b",'); m = re.compile(r'\("46b", "([^"]+)", (\d+), (\d+), ').match(s, i)
assert m.group(2) == "1706" and m.group(3) == "1712"
s = s[:m.start(3)] + "1711" + s[m.end(3):]
assert L("46-s27-nonlinear.md", 1711, 1711).strip() != "" and L("46-s27-nonlinear.md", 1712, 1712) == ""
# n9: 70a extended by one line
old = L("70-resolvent-bounds.md", 1695, 1697)
assert old.endswith("of [[prop:iii-d1-4-1]], which are proved to exist without a value.")
new = wrap(" ".join("""those parameters. This point is not shown to lie in the set on which [[thm:settling]] is proved
([[rem:ec-point-outside]]): γ_C = 10⁶ is not of the form h⁻¹ with h as in [[eq:iv4-0-1]], where h < 10⁻⁶, so
[[thm:iii-e-1-1]] is not proved there, and the invertibility (AP3) of [[def:vi-c-admissible]] is not shown at
(γ_Υ, e_Υ) = (1/100, 1/100), the thresholds of [[prop:iii-d1-4-1]] being proved to exist without a value.""".split()))
setitem("70a", "70-resolvent-bounds.md", 1695, 1697, "those parameters. This point lies outside", new,
        "[[sec:rb-scalar-blocks]], the paragraph that fixes the parameters")
open("texts.py", "w", encoding="utf-8").write(s)
# report overflowing lines in new texts after the rename
import importlib.util
spec = importlib.util.spec_from_file_location("t", P + "texts.py"); T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
for it in T.ITEMS:
    for ln in it[5].split("\n"):
        if len(ln) > 121 or len(resolved(ln)) > 121: print("OVER", it[0], len(resolved(ln)), ln[:50])
for nm in ["DEF_BLOCK", "A1_ROW", "STEPS", "THM_BLOCK", "REM_EC", "C4P", "G_PROOF", "C1_ROW"]:
    for ln in getattr(T, nm).split("\n"):
        if len(ln) > 121 or len(resolved(ln)) > 121: print("OVER", nm, len(resolved(ln)), ln[:50])
print("done")
