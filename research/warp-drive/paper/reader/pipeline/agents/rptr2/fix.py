#!/usr/bin/env python3
"""Apply the replacement texts proposed in R2-P-TR to a scratch copy of P-TR.md (never to the repository)."""
import os, re, sys
S = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(S, "tree2/research/warp-drive/paper/reader/proofs/P-TR.md")
OUT = os.path.join(S, "P-TR-fixed.md")
t = open(SRC, encoding="utf-8").read()
lines = t.split("\n")
BAD = ("+ ", "- ", "* ", "> ", "#", "=", "|", "− ")


OPS = {">", "<", "≥", "≤", "=", "−", "+", "∖", "∈", "×", ":=", "⊂", "→", "≠"}


def wrap(par, width=121, indent=""):
    words = par.split(" ")
    out, cur = [], []
    def ln(ws):
        return indent + " ".join(ws)
    k = 0
    while k < len(words):
        cand = cur + [words[k]]
        if len(ln(cand)) <= width or not cur:
            cur = cand; k += 1; continue
        # break before words[k]; back off while the break sits next to an operator
        j = len(cur)
        while j > 1 and (cur[j - 1] in OPS or (j < len(cur) and cur[j] in OPS) or (j == len(cur) and words[k] in OPS)):
            j -= 1
        out.append(ln(cur[:j]))
        cur = cur[j:]
    out.append(ln(cur))
    for kk, l in enumerate(out[1:], 2):
        assert not l.lstrip().startswith(BAD), (kk, l)
        assert len(l) <= width, l
    return out


def rep_lines(a, b, new):
    """replace lines a..b (1-based, of the ORIGINAL file) by new lines; collected and applied bottom-up."""
    REPL.append((a, b, new))


REPL = []
J = lambda a, b: " ".join(x.strip() for x in lines[a - 1:b])
FIX = {}

# --- opening paragraph, lines 18-35 (m4, m5, m6) ---
p = J(20, 35)
p = p.replace("([[def:tr-exceptional]]), with their values at the computational point.",
              "([[def:tr-exceptional]]), in the form in which the proof uses them at the computational point.")
p = p.replace("and the count grows like h^(−1/2) ([[sec:tr-lambda]]).",
              "and the count has a bound that grows like h^(−1/2) ([[sec:tr-lambda]]).")
p = p.replace("μ(h) tends to 0, so no upper bound for d holds uniformly in h near h_μ ([[prop:tr-mu-small]]).",
              "μ(h) tends to 0 and the lower bound tends to infinity ([[prop:tr-mu-small]]).")
assert p.count("in the form in which") == 1 and p.count("has a bound that grows") == 1 and p.count("tends to infinity") == 1
FIX["opening"] = wrap(p)
rep_lines(20, 35, FIX["opening"])

# --- rem:tr-scope, lines 83-100 (m4, nit 1) ---
p = J(90, 95)
old1 = ("elsewhere this paper proves 0 < μ(h) ≤ μ_G and nothing more, and μ(h) has no positive lower bound on "
        "(h_μ, 10⁻⁶] ([[prop:tr-mu-small]]). The count N̄(h) is explicit, and")
new1 = ("elsewhere this paper proves only 0 < μ(h) ≤ μ_G and, on (h_μ, 10⁻⁶], an upper bound for μ(h) that tends to 0 at "
        "h_μ, so that μ(h) has no positive lower bound there ([[prop:tr-mu-small]]). The count N̄(h) is bounded "
        "explicitly, and")
old2 = "(a)–(d) carry over with their values at h = 10⁻⁶,"
new2 = "(a)–(d) carry over in the form the proof uses at h = 10⁻⁶,"
assert p.count(old1) == 1 and p.count(old2) == 1
p = p.replace(old1, new1).replace(old2, new2)
FIX["scope"] = wrap(p)
rep_lines(90, 95, FIX["scope"])

# --- proof of thm:tr-transfer (iii): lines 600-602 (m2) and 611 (m3) ---
p = J(600, 602)
old3 = ("and the rows of type s1 that the generator 1 + 𝒵 adds have real part equal to that of a root ι ≠ 2 of P_1, "
        "which exceeds 2 + 3e ([[lem:tr-small]] (a)), so that the part of real part below 2 is unchanged.")
new3 = ("and the rows that the generator 1 + 𝒵 adds have exponents λ ∈ Λ ∖ Λ_ℬ, of real part greater than "
        "2 + 1.4646·10⁻¹⁰ ([[prop:tr-lambda]] (a)), so that the part of real part below 2 is unchanged.")
assert p.count(old3) == 1
p = p.replace(old3, new3)
FIX["proof3a"] = wrap(p)
rep_lines(600, 602, FIX["proof3a"])
p = lines[610]
old4 = "[[thm:is-d0]], [[cor:is-flat]] and [[lem:uc-two-offsets]] concern"
assert p.count(old4) == 1
FIX["proof3b"] = [p.replace(old4, "[[thm:is-d0]] and [[lem:uc-two-offsets]] concern")]
rep_lines(611, 611, FIX["proof3b"])

# --- prop:tr-fail, statement and first lines of the proof, lines 660-669 (m1) ---
p = J(660, 664)
old5 = ("suppose that the parameter point (h, 1/100, 1/100) is admissible. Every admissible choice of the weights at "
        "(h, 1/100, 1/100) gives d_NM ≥ d_acc > 3(1 − 2.1·10⁻⁸)/ε_ind(h)², which exceeds 7.5755·10⁵⁵, and so the "
        "bounds for d_acc and d_NM of [[thm:uc-integer]], when ε_ind(h) < 1.99·10⁻²⁸.")
new5 = ("suppose that the parameter point (h, 1/100, 1/100) is admissible and that ε_ind(h) < 1.99·10⁻²⁸. Every "
        "admissible choice of the weights at (h, 1/100, 1/100) gives d_NM ≥ d_acc > 3(1 − 2.1·10⁻⁸)/ε_ind(h)², which "
        "exceeds 7.5755·10⁵⁵, and so the bounds for d_acc and d_NM of [[thm:uc-integer]].")
assert p.count(old5) == 1, p
p = p.replace(old5, new5)
FIX["fail"] = wrap(p)
rep_lines(660, 664, FIX["fail"])
p = J(666, 669)
old6 = "and 5Θ_g + Θ_η < 2.1·10⁻⁸. It gives"
new6 = "and 5Θ_g + Θ_η < 10⁻²⁷ + δ̄ < 2.1·10⁻⁸. It gives"
old7 = "d_NM ≥ d_acc ≥ 3R > 3(1 − 2.1·10⁻⁸)/ε_ind(h)², which exceeds 7.5755·10⁵⁵ when ε_ind(h) < 1.99·10⁻²⁸."
new7 = "d_NM ≥ d_acc ≥ 3R > 3(1 − 2.1·10⁻⁸)/ε_ind(h)² > 3(1 − 2.1·10⁻⁸)/(1.99·10⁻²⁸)² > 7.5755·10⁵⁵."
assert p.count(old6) == 1 and p.count(old7) == 1
p = p.replace(old6, new6).replace(old7, new7)
FIX["failproof"] = wrap(p)
rep_lines(666, 669, FIX["failproof"])

# --- placement text 2 (new text lines 729-734) (m6, m8) ---
p = J(729, 734)
old8 = ("μ(h) the least excess above 3 that the roots of real part below 3 of the damping polynomials give to Λ, which "
        "tends to 0")
new8 = ("μ(h) the least excess above 3 that the roots of real part below 3 of the damping polynomials give to the set Λ "
        "of [[def:iii-i10-1-1]], which tends to 0")
old9 = "explicit functions of μ(h) and of a count that grows like h^(−1/2),"
new9 = "explicit functions of μ(h) and of a count bounded by a multiple of h^(−1/2),"
old10 = "under a condition on the roots of the degrees with hκ > 70 that is decided only at h = 10⁻⁶"
new10 = "under a condition on the roots of the damping polynomials of large degree that is decided only at h = 10⁻⁶"
for o in (old8, old9, old10):
    assert p.count(o) == 1, o
p = p.replace(old8, new8).replace(old9, new9).replace(old10, new10)
FIX["t2"] = wrap(p)
rep_lines(729, 734, FIX["t2"])

# --- placement text 3 (new text lines 744-750) (m4, m8) ---
p = J(744, 750)
old11 = "the inputs of [[thm:uc-integer]] that depend on h keep their values at the computational point, except"
new11 = "the inputs of [[thm:uc-integer]] that depend on h enter its proof as at the computational point, except"
old12 = "the gap of (G) and the count N_Λ move with h; at the admissible points among these at which the degrees\nwith hκ > 70"
old12 = old12.replace("\n", " ")
new12 = ("the gap of (G) and the count N_Λ of [[lem:uc-lambda]] move with h; at the admissible points among these at which "
         "the degrees l with hl(l + 2) > 70")
for o in (old11, old12):
    assert p.count(o) == 1, o
p = p.replace(old11, new11).replace(old12, new12)
FIX["t3"] = wrap(p)
rep_lines(744, 750, FIX["t3"])

# --- placement text 4 (new text lines 760-763) (m5, m8) ---
p = J(760, 763)
old13 = ("d_NM > 2.0517·10¹⁰/μ(h), μ(h) the least excess above 3 of the elements of Λ at h ([[thm:tr-transfer]]), which is "
         "unbounded at the admissible points near a point h_μ ∈ (5·10⁻⁷, 10⁻⁶) ([[prop:tr-mu-small]]).")
new13 = ("d_NM > 2.0517·10¹⁰/μ(h), with the least excess μ(h) of [[def:tr-excess]] ([[thm:tr-transfer]]); as h "
         "decreases to a point h_μ ∈ (5·10⁻⁷, 10⁻⁶), μ(h) tends to 0 and this bound to infinity ([[prop:tr-mu-small]]).")
assert p.count(old13) == 1
p = p.replace(old13, new13)
FIX["t4"] = wrap(p)
rep_lines(760, 763, FIX["t4"])

# --- placement text 5 (new text lines 771-774) (m7) ---
p = J(771, 774)
old14 = ("and upper bounds under a condition decided only at γ_C = 10⁶ ([[thm:tr-transfer]], [[prop:tr-mu-small]]);")
new14 = ("and, for γ_C ≤ 2.1 × 10¹⁰ outside a set of h of total length below 1.7 × 10⁻¹¹, upper bounds under a condition "
         "decided only at γ_C = 10⁶ ([[thm:tr-transfer]], [[prop:tr-mu-small]]);")
assert p.count(old14) == 1
p = p.replace(old14, new14)
FIX["t5"] = wrap(p, indent="  ")
rep_lines(771, 774, FIX["t5"])

# --- placement text 6 (new text lines 783-788) (m7, m8) ---
p = J(783, 788)
old15 = ("μ(h) the least excess above 3 of the exponents of the construction, which tends to 0")
new15 = ("μ(h) the least excess above 3 that the roots of real part below 3 of the damping polynomials give to the "
         "exponents of the construction, which tends to 0")
old16 = ("upper bounds there are explicit in μ(h) and h only under a condition on the roots of the damping polynomials of "
         "large degree that is decided only at h = 10⁻⁶,")
new16 = ("this paper proves upper bounds for d and N_NM there, explicit in μ(h) and h, only for h ≥ 4.76 × 10⁻¹¹ outside "
         "a set of total length below 1.7 × 10⁻¹¹ and under a condition on the roots of the damping polynomials of large "
         "degree that is decided only at h = 10⁻⁶,")
for o in (old15, old16):
    assert p.count(o) == 1, o
p = p.replace(old15, new15).replace(old16, new16)
FIX["t6"] = wrap(p)
rep_lines(783, 788, FIX["t6"])

new = list(lines)
for a, b, nl in sorted(REPL, reverse=True):
    new[a - 1:b] = nl
open(OUT, "w", encoding="utf-8").write("\n".join(new))
for k, v in FIX.items():
    print("==", k, max(len(x) for x in v))
    print("\n".join(v))

# ===== nits applied on top of P-TR-fixed.md (line numbers of the original file) =====
REPL2 = []
p = J(330, 335)
o = "ϖ̄ and 3ex̄/(2b²) for 10⁻⁶."
assert p.count(o) == 1
p = p.replace(o, "ϖ̄, and 3ex̄/(2b²) for 10⁻⁶ and its square for 10⁻¹².")
FIX["n4"] = wrap(p); REPL2.append((330, 335, FIX["n4"]))
p = J(362, 365)
o = "evaluating 𝒬 from below at the left end and A, B from above at the right end gives"
assert p.count(o) == 1
p = p.replace(o, "evaluating 𝒬 from below at the left end, and A, B from above with the majorants at the right end and the "
                 "factor 1/x of 10⁻⁶F̄^ϖ/x at the left end, gives")
FIX["n5"] = wrap(p); REPL2.append((362, 365, FIX["n5"]))
p = J(565, 567)
o = "real part at least 3 has real part above 3 + ε_Υ > 3 + ε_+,"
assert p.count(o) == 1
p = p.replace(o, "real part at least 3 has real part at least 3 + ε_Υ > 3 + ε_+,")
FIX["n6"] = wrap(p); REPL2.append((565, 567, FIX["n6"]))
new2 = list(lines)
for a, b, nl in sorted(REPL + REPL2, reverse=True):
    new2[a - 1:b] = nl
open(os.path.join(S, "P-TR-fixed2.md"), "w", encoding="utf-8").write("\n".join(new2))
for k in ("n4", "n5", "n6"):
    print("==", k, max(len(x) for x in FIX[k])); print("\n".join(FIX[k]))
