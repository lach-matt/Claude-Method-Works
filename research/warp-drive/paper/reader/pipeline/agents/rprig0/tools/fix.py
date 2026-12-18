#!/usr/bin/env python3
"""Apply the fixes of R-P-RIG0 to a copy of proofs/P-RIG0.md.

usage: fix.py IN OUT
Chapter text: each old text is matched in the paragraph it lies in (lines joined by single spaces), must occur exactly
once, and only the changed paragraphs are re-wrapped, by the greedy rule of the writer's reflow.py (width 121, no line
starting with + - * > # = |); the writer's reflow is idempotent on the unchanged file. Displays are edited line by line.
Placement: the changed items and bullets are re-wrapped at width 121. Crosswalk rows: line numbers regenerated.
"""
import re, sys

W = 121
src, dst = sys.argv[1:3]
L = open(src, encoding="utf-8").read().split("\n")
trail = L[-1] == ""
if trail:
    L = L[:-1]
ip = L.index("### Placement")
iw = L.index("### Crosswalk rows")
body, place, rows = L[:ip - 1], L[ip:iw], L[iw:]
assert L[ip - 1] == ""


def bad(word):
    return word[:1] in "|=#>" or word in ("+", "*", "-")


def wrap(words, first="", cont=""):
    lines, cur, pre = [], [], first
    for w in words:
        if cur and len(pre + " ".join(cur + [w])) > W:
            nxt = [w]
            while bad(nxt[0]) and len(cur) > 1:
                nxt.insert(0, cur.pop())
            lines.append(pre + " ".join(cur)); cur = nxt; pre = cont
        else:
            cur.append(w)
    if cur:
        lines.append(pre + " ".join(cur))
    for l in lines:
        assert len(l) <= W, l
    return lines


def blocks(lines, kind):
    """split into (is_para, [lines]); kind 'body': prose = non-empty, not 4-space, not '###';
    kind 'place': prose = non-empty and not starting with a space; bullets '   - ' with '     ' continuations."""
    out, i = [], 0
    while i < len(lines):
        l = lines[i]
        if kind == "place" and l.startswith("   - "):
            j = i + 1
            while j < len(lines) and lines[j].startswith("     "):
                j += 1
            out.append(("bullet", lines[i:j])); i = j; continue
        prose = l.strip() and not l.startswith(" ") and not l.startswith("###")
        if prose:
            j = i + 1
            while j < len(lines) and lines[j].strip() and not lines[j].startswith(" ") and not lines[j].startswith("###"):
                j += 1
            out.append(("para", lines[i:j])); i = j; continue
        out.append(("raw", [l])); i += 1
    return out


def apply(lines, kind, reps, dreps):
    bl = blocks(lines, kind)
    used = {o: 0 for o, _ in reps}
    res = []
    for k, ls in bl:
        if k == "raw":
            l = ls[0]
            for o, n in dreps:
                if o in l:
                    used.setdefault(("d", o), 0)
                    used[("d", o)] = used.get(("d", o), 0) + l.count(o)
                    l = l.replace(o, n)
            res.append(l); continue
        if k == "bullet":
            text = " ".join([ls[0][5:]] + [x[5:] for x in ls[1:]])
        else:
            text = " ".join(ls)
        new = text
        for o, n in reps:
            c = new.count(o)
            if c:
                used[o] += c
                new = new.replace(o, n)
        if new == text:
            res.extend(ls)
        elif k == "bullet":
            res.extend(wrap(new.split(), "   - ", "     "))
        else:
            res.extend(wrap(new.split()))
    for o, c in used.items():
        assert c == 1, ("occurrences", c, o)
    for o, n in dreps:
        assert used.get(("d", o)) == 1, ("display", o)
    return res


body_reps = [
    # n2: the names in the order of the maps
    ("let ℳ_(m,ϰ), ℱ_(m,ϰ) and ℋ_m be the operator norms at p of the maps",
     "let ℳ_(m,ϰ), ℋ_m and ℱ_(m,ϰ) be the operator norms at p of the maps"),
    # n1: the range j' < j only for q and Q
    ("all four are 0 when j′ > j, and for j ≥ 1, with the binomial coefficients",
     "all four are 0 when j′ > j, and for j ≥ 1 and j′ ≤ j, for 𝔮^Ξ and 𝒬^Ξ only j′ < j, with the binomial coefficients"),
    # m1: the closures cover
    ("(c) Let V₁, …, V_L be open sets of the kind above with closures in 𝒪 that cover the set of the (u, v) of D^κ,",
     "(c) Let V₁, …, V_L be open sets of the kind above whose closures lie in 𝒪 and cover the set of the (u, v) of D^κ "
     "(the sets themselves need not cover it),"),
    # n4: a symmetric matrix
    ("any matrix of upper bounds on 𝒰_ℓ ∩ D^κ of the entries of 𝔅_N serves as 𝔐̄_ℓ",
     "any symmetric matrix of upper bounds on 𝒰_ℓ ∩ D^κ of the entries of 𝔅_N serves as 𝔐̄_ℓ"),
    # n3: the norm of the weighted map, and the quotients by K_sharp^upsilon
    ("K_rec^r, 𝔷₁^υ, 𝔷₂^υ and 𝔨_Γ^υ of [[lem:tl5-hfr-rec]] and [[lem:tl5-hfr-fam]] formed with 𝔥 = 𝔰₁^Ξ,",
     "K_rec^r, 𝔷₁^υ, 𝔷₂^υ, 𝔨_Γ^υ and 𝔞_𝔄^υ(ΓB) of [[lem:tl5-hfr-rec]] and [[lem:tl5-hfr-fam]] formed with 𝔥 = 𝔰₁^Ξ,"),
    ("K_♯^υ, 𝔷₁^υ, 𝔷₂^υ and 𝔨_Γ^υ are nondecreasing in 𝔨_T(υ) and 𝔨_R(υ),",
     "K_♯^υ, 𝔷₁^υ, 𝔷₂^υ, 𝔨_Γ^υ and 𝔞_𝔄^υ(ΓB), the norm of a map whose components are multiplied by 𝔨_T(υ) |T(p)|⁻¹ or "
     "𝔨_R(υ) λ_M(p)^(−1/2), are nondecreasing in 𝔨_T(υ) and 𝔨_R(υ),"),
    ("as in the proofs of the last claims of [[thm:tl5-hfpsi4]] and of the theorems it extends. So 𝔰₁^Ξ enters",
     "as in the proofs of the last claims of [[thm:tl5-hfpsi4]] and of the theorems it extends; in C₁^υ(ΓB) of "
     "[[lem:tl5-hfr-fam]], K_♯^υ(p) times a constant formed with 43^(1/2) 𝔨_Γ^υ/K_♯^υ(p) and 𝔞_𝔄^υ(ΓB)/K_♯^υ(p), the "
     "factor K_♯^υ(p) is multiplied in, as in the proof of [[lem:tl5-hfk-fam]], which leaves K_♯^υ(p), 𝔨_Γ^υ and "
     "𝔞_𝔄^υ(ΓB) with nonnegative coefficients. So 𝔰₁^Ξ enters"),
    # m2: what the proofs use of the continuity; n5: the range of upsilon in lem:tl5-hfr-low
    ("are used only through their values at single points and through the continuity of the functions of the point "
     "formed from them;",
     "are used only through their values at single points and through the continuity of the functions formed from them "
     "on the curves, the leaves and the faces;"),
    ("they are applied with the number υ(p), and they hold for every number υ > 0;",
     "they are applied with the number υ(p), and they hold for every number υ > 0, [[lem:tl5-hfr-low]], used for N ≥ 6, "
     "for every υ ∈ [1/7, 7];"),
    ("and that the functions of the point formed with them are continuous, as the definitions of the constants, which "
     "take suprema and integrals of them, presuppose.",
     "and that the functions of the point formed with them are bounded, as the suprema in the definitions of the "
     "constants need; these need not be continuous (𝔣₂^(o,j) and 𝔣₂^(i,j) of [[lem:tl5-hfj-conv]] are formed with 𝔫 by "
     "a choice at each point), and no step uses their continuity."),
]
body_dreps = [
    ("𝒬^Ξ_(j−1−m,j′)      (j′ < j).          {#eq:tl5-hfxi-recursion}",
     "𝒬^Ξ_(j−1−m,j′).                        {#eq:tl5-hfxi-recursion}"),
]
place_reps = [
    ("and their labels, index letters (Ξ here, Θ there) and symbols do not meet.",
     "and their labels and index letters (Ξ here, Θ there) do not meet; of the symbols only 𝒫 and 𝒬 occur in both, in "
     "P-GRD23's draft proof-locally, in its lemma on the quasilinear term, and with other decorations."),
    ("is B^Ξ of [[lem:tl5-hfxi-residual]] for the element's chart, k₀ = 4: the largest over the eight f̃_ab and |β| ≤ 4 "
     "of μ^(|β|/2) B^(ab)_(ij,β).",
     "is B^Ξ of [[lem:tl5-hfxi-residual]] for the element's chart, with V the interior of the use interval U_ij, k₀ = 4: "
     "the largest over the eight f̃_ab and |β| ≤ 4 of μ^(|β|/2) B^(ab)_(ij,β). Its certificates bound suprema over U_ij, "
     "and the U_ij, the closures of these V, cover the region, as (c) asks. The name B_ij is also that of the element's "
     "box in its def:appc-layout."),
    ("the capital Ξ occurs only at 87:1773–1794 (the map Ξ of sec:tl5-cip-existence), none after the heading of "
     "sec:tl5-hf;",
     "the capital Ξ occurs only at 87:1827–2619 (23 lines, the maps Ξ of sec:tl5-cip-existence and "
     "sec:tl5-wg-first-stage), none after the heading of sec:tl5-hf;"),
    ("(𝒜, 𝒢, 𝒩, 𝒫 and 𝒰 occur only in proofs of sec:tl5-cip, far before)",
     "(𝒜, 𝒢, 𝒩, 𝒫, 𝒬 and 𝒰 occur only before it, at 87:1175–3491)"),
]

body2 = apply(body, "body", body_reps, body_dreps)
place2 = apply(place, "place", place_reps, [])

# item 3: the merged chapter and the section's lines
n_sec = len(body2)
old3 = "the chapter has 10,034 lines, the section at 87:9644–10034."
tot = 9643 + n_sec
new3 = "the chapter has {:,} lines, the section at 87:9644–{}.".format(tot, tot)
txt = "\n".join(place2)
assert txt.count(old3) == 1 or old3.replace(" ", "\n", 0) in txt
j = "\n".join(place2)
flat = re.sub(r"\s+", " ", j)
assert flat.count(old3) == 1
place2 = apply(place2, "place", [(old3, new3)], [])

out = body2 + [""] + place2 + rows
# crosswalk rows: regenerate the line numbers and update the row of lem:tl5-hfxi-choices
lab_line = {}
for i, x in enumerate(out):
    for m in re.finditer(r"\{#([^}]*)\}", x):
        lab_line.setdefault(m.group(1), i + 1)
row_old = "continuity of what is formed from them; continuity and the ranges suffice"
row_new = "continuity of what is formed from them on curves, leaves and faces; continuity and the ranges suffice"
n_row = 0
for i, x in enumerate(out):
    if x.startswith("    ") and "\t" in x and "@PENDING:" in x:
        lab = x[4:].split("\t")[0]
        x = re.sub(r"@PENDING:\d+", "@PENDING:%d" % lab_line[lab], x)
        if row_old in x:
            x = x.replace(row_old, row_new); n_row += 1
        out[i] = x
assert n_row == 1
open(dst, "w", encoding="utf-8").write("\n".join(out) + ("\n" if trail else ""))
print("written", dst, "lines", len(out), "section lines", n_sec)
