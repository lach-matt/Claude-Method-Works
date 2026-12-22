#!/usr/bin/env python3
"""cwmerge.py OUT: write the merged crosswalk files of the edited chapters to OUT/crosswalk/.

New rows: P-I11 section 7 (one), P-UB1 section 7 (ten, given rows), P-UB2 (two, composed: the file asks for them in its
section 7 but gives no rows). Notes: P-I11 section 7 (eight), P-UB1 section 7 (twelve), P-UB2 (composed from its
blocks), J1-J3 of R-P-I11. Each new row goes where the chapter's label order puts it; the stated "after" row is
checked against that.
"""
import os, re, sys

READER = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
OUT = sys.argv[1]
STAGE = os.path.join(os.path.dirname(OUT.rstrip("/")), "stage")
PIN = "cfe8d049"
DEF = re.compile(r"\{#((?:thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):[a-z0-9][a-z0-9\-]*)\}")


def proofline(name, n):
    return open(os.path.join(READER, "proofs", name), encoding="utf-8").read().split("\n")[n - 1]


# ---- new rows: (crosswalk stem, row, the row it is stated to follow or None)
new = []
# P-I11 section 7
l = proofline("P-I11.md", 864)
assert l.startswith("lem:s22-c-roots\t")
new.append(("41-s22-kerr-face", l.replace("@PENDING:", "@%s:" % PIN), "lem:iii-i11-2-1"))
# P-UB1 section 7 (rows at lines 2834-2843; their "goes after" table at 2822-2831)
after = {}
for k in range(2822, 2832):
    c = [x.strip() for x in proofline("P-UB1.md", k).strip("|").split("|")]
    after[c[0]] = (c[1].replace("crosswalk/", "").replace(".tsv", ""), c[2])
for k in range(2834, 2844):
    l = proofline("P-UB1.md", k)
    lab = l.split("\t")[0]
    new.append((after[lab][0], l.replace("@PENDING:", "@%s:" % PIN), after[lab][1]))
# P-UB2 (composed; lines verified at the pin)
assert "{#eq:uc-levels}" in proofline("P-UB2.md", 643)
assert "{#prop:uc-dependence}" in proofline("P-UB2.md", 774)
new.append(("71-explicit-constants",
            "eq:uc-levels\tpaper/reader/proofs/P-UB2.md@%s:643\tP-UB2, display: L_<, L_> and R_b\tnew; at most L_< levels "
            "in (2, 3) and L_> in (3, α], and R_b > N_b, at the choice of def:uc-choice (in prop:uc-explicit)" % PIN, None))
new.append(("71-explicit-constants",
            "prop:uc-dependence\tpaper/reader/proofs/P-UB2.md@%s:774\tP-UB2, Proposition (The bound as a function of the "
            "choice.)\tnew; D_acc and D_NM as functions of ε_K, ε_+, N̄_Λ, k̄_0, J_*, l_*, non-decreasing in N̄_Λ, k̄_0, J′, "
            "ε_+ and non-increasing in ε_K; hypothesis 4k̄_max + 24 > I_base + 22,119 (T_11 < T_12)" % PIN, None))

# ---- notes: (stem, label, note)
notes = [
    # P-I11 section 7, the tag written "text(s)"
    ("41-s22-kerr-face", "def:iii-i10-1-1", "the set Z of the indicial roots of L_b(0) with 0 < Re < 3 and the generator "
     "1 + Z added; the paragraph on 1 + Z (P-I11 texts 1, 2)"),
    ("41-s22-kerr-face", "lem:iii-i10-1-2", "(a)-(c) with the generator 1 + Z; a root met at level j enters at "
     "mu + j + 1; its order counted as a raise (P-I11 texts 3-6)"),
    ("41-s22-kerr-face", "sec:iii-i11-1", "eps also off the values at which 2 + eps_+ - eps or 1 + eps_+ - eps is the "
     "real part of an indicial root of L_b(0) (P-I11 text 6a)"),
    ("41-s22-kerr-face", "lem:iii-i11-2-1", "the roots iota^C - 1 below 3 of prop:iii-f1-2-3 kept, they lie in Z; "
     "u-exponents Lambda-valued through 1 + Z; q' - 2 assumed off the real parts of the roots (P-I11 text 7)"),
    ("41-s22-kerr-face", "prop:iii-i11-3-1", "Step 1 lists the roots of Z met at level 0; Step 6: their s1 towers are "
     "the rows (s1, 1 + mu, k) (P-I11 texts 8, 9)"),
    ("41-s22-kerr-face", "lem:iii-i12-2-3", "(a): p_1 in A^1 suffices for prop:iii-f3-4-1 (P-I11 text 10)"),
    ("42-s23-augmentation", "lem:iii-j1-1-1", "the order of the zero energy solve written q' (P-I11 text 11)"),
    ("43-s24-tame", "prop:iii-j3-4-3", "levels 0-1: no root at real part 2 + eps_+ or 1 + eps_+, by (Ex1) and 1 + Z in "
     "Lambda; orders written q, q' (P-I11 texts 12, 13)"),
    # P-UB1 section 7
    ("71-explicit-constants", "rem:gap-sums", "last sentence: (G) exactly for ε_K < μ_Z ≈ 1.6748·10⁻¹⁷ for the repaired "
     "Λ; μ_G for the part without 1 + 𝒵 (P-UB1 text T1)"),
    ("71-explicit-constants", "sec:is", "opening paragraph rewritten for the repaired Λ (Z₃, μ_Z, N_Λ, cor:is-lower, "
     "conditional cor:is-flat) (P-UB1 text T2)"),
    ("71-explicit-constants", "eq:is-mu", "kept; now the least excess of the part Λ_ℬ (P-UB1 text T2)"),
    ("71-explicit-constants", "def:uc-choice", "ε_K = 1.6747·10⁻¹⁷, ε_+ = 1.67478·10⁻¹⁷ (repaired Λ) (P-UB1 text T3)"),
    ("71-explicit-constants", "eq:uc-deltas", "Δβ_0 = 1.6713522747·10⁻¹⁷ (P-UB1 text T4)"),
    ("71-explicit-constants", "lem:uc-admissible", "(G), (G⁺) by thm:is-gap with μ_Z; ε′_0 = 4·10⁻²² (P-UB1 texts T5, "
     "T6)"),
    ("71-explicit-constants", "sec:is-lambda", "heading kept, after the new sec:is-z (P-UB1 text T7)"),
    ("71-explicit-constants", "prop:is-lambda", "Λ_ℬ and the families ι + p𝔡₀ + q𝔡₁, ι ∈ Z₃; non-real elements have "
     "real part > 2.514; replaces V-I11 §5.2 (P-UB1 text T7)"),
    ("71-explicit-constants", "thm:is-gap", "(G) ⟺ ε_K < μ_Z, (G⁺) ⟺ ε_+ < μ_Z; the old table is the part Λ_ℬ; "
     "replaces V-I11 §5.3 (P-UB1 texts T8, T9)"),
    ("71-explicit-constants", "prop:is-count", "(a) 1.85753·10¹⁴ < N_Λ ≤ 909,507,124,095,312; (b), (c) unchanged "
     "(P-UB1 texts T10, T11)"),
    ("71-explicit-constants", "cor:is-flat", "under c_b = 0 for the repaired Λ: μ♭_Z ∈ (3.548125563, 3.548125564)·10⁻¹⁰, "
     "N_Λ ≤ 3,683,190,611 (P-UB1 text T12)"),
    ("71-explicit-constants", "rem:is-summary", "the roots of Z below 3 enter Λ; μ_Z; c_b decides ε_K up to ε_Υ "
     "(P-UB1 text T13)"),
    # P-UB2 (composed from its blocks; the file gives no notes)
    ("71-explicit-constants", "ch:explicit-constants", "summary: at the choice d_acc < 3.78623 × 10⁵⁵, d_NM < "
     "7.57245 × 10⁵⁵, N_NM < 1.59022 × 10⁵⁷, K < 1.66594 × 10⁵⁷; lower bounds 1.2250 × 10²⁷ and 2.5725 × 10²⁸ for the "
     "index sets as constructed (cor:is-lower) (P-UB2 texts M1, M2)"),
    ("71-explicit-constants", "thm:loss-d", "closing paragraph: (G) asks ε_K < μ_Z, 3R > 1.2250 × 10²⁷ (cor:is-lower); "
     "last sentence: d_acc < 3.78623 × 10⁵⁵, d_NM < 7.57245 × 10⁵⁵, N_NM < 1.59022 × 10⁵⁷ (P-UB2 texts L2, M3)"),
    ("71-explicit-constants", "rem:ec-lb-unbounded", "d_NM above 7.57245·10⁵⁵ where h ≤ 6.46·10⁻²⁹; last sentence names "
     "both lower bounds, 1.2497·10²⁴ (cor:uc-two-offsets) and 1.2250·10²⁷ (cor:is-lower) (P-UB2 texts M4, L3)"),
    ("71-explicit-constants", "rem:ec-upper-point", "at ε_K = 1.6747·10⁻¹⁷: first line < 1.23382·10²⁷ < 1.0072 · 3R; "
     "levels below and above 3 counted apart; C_lev < 6.32812·10³⁸, C_* < 1.89844·10³⁹ (P-UB2 text M5)"),
    ("71-explicit-constants", "rem:ec-upper-open", "(1): (G) exactly for ε_K < μ_Z with the generators 1 + 𝒵, "
     "N_Λ ≤ 909,507,124,095,312; (3): C_lev, C_*, the levels above 3 carry the bound (P-UB2 text M6)"),
    ("71-explicit-constants", "sec:uc-close", "opening: every admissible ε_K below 1.6747859·10⁻¹⁷ by the generators "
     "1 + 𝒵; D_acc < 3.78623·10⁵⁵, D_NM < 7.57245·10⁵⁵; lower bound 1.2250·10²⁷ (cor:is-lower); names "
     "prop:uc-dependence (P-UB2 text M7)"),
    ("71-explicit-constants", "thm:uc-reduction", "(iii): (G) exactly for ε_K < μ_Z, N_Λ ≤ 909,507,124,095,312; closing "
     "paragraph and end of the proof: 3R > 1.2250·10²⁷ by cor:is-lower (P-UB2 texts M8, L4, L4b)"),
    ("71-explicit-constants", "lem:uc-lambda", "N̄_Λ := 909,507,124,095,312; (c) in an order of non-decreasing real "
     "part, Λ ∩ {Re < 3 + ε_+} having non-real elements; k̄_max, d̄_Φ recomputed (P-UB2 text M9)"),
    ("71-explicit-constants", "lem:uc-n-iota", "N_ι < 3.16406·10³⁸, written through N̄_Λ, k̄_0 and J′ (P-UB2 text M10)"),
    ("71-explicit-constants", "eq:uc-n-iota", "N_ι := (k̄_0 + 1)N̄_Λ + J′N̄_Λ(N̄_Λ + 1)/2 (P-UB2 text M10)"),
    ("71-explicit-constants", "prop:uc-explicit", "L_<, L_>, R_b of the new eq:uc-levels; at most L_< levels in (2, 3) "
     "and L_> in (3, α]; D_e = 1.23382·10²⁷ (P-UB2 text M11)"),
    ("71-explicit-constants", "eq:uc-counts", "N_<, N_>, N_b < 5.98318·10¹⁶, T_<, T_> < 2.04842·10²⁶, "
     "T_2 < 1.79496·10²³ (P-UB2 text M11)"),
    ("71-explicit-constants", "thm:uc-integer", "D_acc := D_♭ < 3.78623·10⁵⁵ and D_NM := D_♭ + D′_* + d̄_Φ < "
     "7.57245·10⁵⁵ in place of D_e + M_c C_*; lower bound from cor:is-lower; D_e < 1.0072 · 3R; the new "
     "prop:uc-dependence after it (P-UB2 text M12)"),
    ("71-explicit-constants", "eq:uc-integer", "D_NM no longer equal to D_acc (P-UB2 text M12)"),
    ("71-explicit-constants", "eq:uc-lower", "3R > 1.2250·10²⁷, N_NM > 2.5725·10²⁸ (P-UB2 text M12)"),
    ("71-explicit-constants", "rem:uc-missing", "the indicial roots of real part in (0, 3) enter Λ through 1 + 𝒵; the "
     "at most L_> levels above 3 carry the bound (P-UB2 text M13)"),
    ("71-explicit-constants", "sec:cs", "opening: C_lev = 2N_ι + N̄_Λ + 529, C_* < 1.89844·10³⁹; L_<, L_>, R_b of "
     "eq:uc-levels (P-UB2 text M14)"),
    ("71-explicit-constants", "lem:cs-fourier", "(b), proof: uses only (G) and that the elements of Λ of real part at "
     "most 2.514 are real (prop:is-lambda); n_K summed over the λ_i of lem:uc-lambda (c) (P-UB2 texts M15a, M15b)"),
    ("71-explicit-constants", "eq:cs-clev", "C_lev < 6.32812·10³⁸ (P-UB2 text M16)"),
    ("71-explicit-constants", "lem:cs-iterations", "R_b of eq:uc-levels (P-UB2 text M17)"),
    ("71-explicit-constants", "eq:cs-iterations", "I_base = 1,407,588,774,438,516,741,154,802 (P-UB2 text M17)"),
    ("71-explicit-constants", "lem:cs-rest", "statement and proof: d_Φ ≤ d̄_Φ = 56,389,441,693,909,346 (P-UB2 texts "
     "M18, M19)"),
    ("71-explicit-constants", "prop:cs-cstar", "proof recomputed at N̄_Λ = 909,507,124,095,312 (P-UB2 text M20)"),
    ("71-explicit-constants", "eq:cs-cstar", "c_* ≤ C_* < 1.89844·10³⁹ (P-UB2 text M20)"),
    ("71-explicit-constants", "rem:cs-sharpness", "the levels above 3 carry the bound; the dependence on N̄_Λ, J′ and ε_K "
     "stated by prop:uc-dependence (P-UB2 text M20)"),
    ("71-explicit-constants", "sec:cs-small", "notation: L_<, L_>, R_b in place of K̄; R_base = "
     "1,407,588,774,438,516,741,176,899 (P-UB2 text M21)"),
    ("71-explicit-constants", "lem:cs-sharp", "the levels in (2, 3) charged 497 and those in (3, α] C_lev (P-UB2 text "
     "M22)"),
    ("71-explicit-constants", "eq:cs-sharp", "D_♭ := D_e + 497L_< + L_>C_lev + 469R_b + 466(R_b + 1) + C_* < "
     "3.78623·10⁵⁵ (P-UB2 text M22)"),
    ("71-explicit-constants", "lem:uc-small-orders", "(b): k̂_0 := 20,602 + 466R_b, renamed from k̄_0 also in the proofs "
     "of (b), (c); proof of (e): T_11 < T_12 at the choice (P-UB2 texts M23a, M23c, M23d, M23e)"),
    ("71-explicit-constants", "eq:uc-small", "D_* < 6.32812·10³⁸ (P-UB2 text M23b)"),
    ("71-explicit-constants", "rem:uc-small-reading", "the recursion charges a level below 3 at most 20,565,308,337 and "
     "one above 3 C_lev + I_lev − 9; D′_* < 3.78623·10⁵⁵ (P-UB2 text M24)"),
    ("71-explicit-constants", "prop:uc-d-small", "(b) d_NM < 3.78623·10⁵⁵, (c) d_NM < 7.57245·10⁵⁵, (d) d_NM ≤ D_NM; "
     "cor:is-lower among the lower bounds; the paragraph after it names D_NM (P-UB2 texts M25a, M25b, M25c)"),
    ("71-explicit-constants", "prop:uc-data-order", "(d): K ≤ 22D_NM + 345 < 1.66594·10⁵⁷, K > 22d > 2.695·10²⁸, "
     "9.684·10⁵⁶ < K* < 1.11014·10¹¹⁵ (P-UB2 texts M26a, M26b)"),
    ("01-introduction", "sec:introduction-scope", "d > 1.2250 × 10²⁷ for the index sets as constructed (cor:is-lower) "
     "and d < 7.57245 × 10⁵⁵ at one admissible choice (P-UB2 text O2)"),
    ("03-theorems", "sec:settling-statement", "at the computational point d below 7.57245 × 10⁵⁵ and K below "
     "1.66594 × 10⁵⁷ (P-UB2 text O3)"),
    ("90-scope", "sec:scope-constants", "d > 1.2250 × 10²⁷ and N_NM > 2.5725 × 10²⁸ for the index sets as constructed "
     "(cor:is-lower); d < 7.57245 × 10⁵⁵, N_NM < 1.59022 × 10⁵⁷, K < 1.66594 × 10⁵⁷ (P-UB2 texts L5, O4)"),
    # J1-J3 of R-P-I11
    ("71-explicit-constants", "sec:uc-index-sets", "the generator 1 + 𝒵 added to the list of the generators of Λ "
     "(P-I11 review J1)"),
    ("71-explicit-constants", "lem:cs-fourier", "(b), proof: û_0 has also the exponents (μ, ·) of the roots μ ∈ 𝒵 below "
     "2 + ε_+ − ε, of real part above 1 (P-I11 review J2)"),
    ("71-explicit-constants", "cor:sp-lstar", "(d): 3, ι₁, the roots ι and the ι + 1 all lie in Λ (1 + 𝒵 and "
     "Λ + 1 ⊂ Λ); no bound depends on it (P-I11 review J3)"),
]

stems = sorted({s for s, _, _ in new} | {s for s, _, _ in notes})
os.makedirs(os.path.join(OUT, "crosswalk"), exist_ok=True)
counts = {}
ok = True
for s in stems:
    lines = open(os.path.join(READER, "crosswalk", s + ".tsv"), encoding="utf-8").read().split("\n")
    assert lines[-1] == ""
    header, rows = lines[0], lines[1:-1]
    byl = {}
    for r in rows:
        f = r.split("\t")
        assert len(f) == 4 and f[0] not in byl
        byl[f[0]] = f
    nn = 0
    for st, row, aft in new:
        if st != s:
            continue
        f = row.split("\t")
        assert len(f) == 4 and f[0] not in byl, f[0]
        byl[f[0]] = f
        nn += 1
    na = 0
    for st, lab, note in notes:
        if st != s:
            continue
        f = byl[lab]
        f[3] = f[3] + "; " + note if f[3] else note
        na += 1
    labs = DEF.findall(open(os.path.join(STAGE, "chapters", s + ".md"), encoding="utf-8").read())
    assert set(labs) == set(byl) and len(labs) == len(byl), s
    out = [header] + ["\t".join(byl[l]) for l in labs]
    # stated positions
    for st, row, aft in new:
        if st == s and aft is not None:
            lab = row.split("\t")[0]
            i = labs.index(lab)
            if labs[i - 1] != aft:
                print("POSITION: %s follows %s, not %s" % (lab, labs[i - 1], aft))
                ok = False
    # existing rows keep their order
    old = [r.split("\t")[0] for r in rows]
    if [l for l in labs if l in old] != old:
        print("ORDER of existing rows changed in", s)
        ok = False
    open(os.path.join(OUT, "crosswalk", s + ".tsv"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    counts[s] = (nn, na)
for s, (a, b) in counts.items():
    print("%-24s new rows %2d, notes appended %2d" % (s, a, b))
print("OK" if ok else "PROBLEMS")
