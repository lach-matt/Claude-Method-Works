#!/usr/bin/env python3
"""Assemble proofs/P-UB2.md from the hand-written parts and the generated blocks.
Usage: python3 mkproof.py EPSK EPSP NBAR [KB0 JSTAR LSTAR] [--final]"""
import sys, os
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, vals
OUT = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-UB2.md"

args = [a for a in sys.argv[1:] if not a.startswith("--")]
final = "--final" in sys.argv
import merge, subprocess, hashlib
REF = subprocess.run(["git", "-C", merge.REPO, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
SKIP = {"M1", "M2", "M3", "M4", "M5", "M12", "M26a", "M26b", "O1", "O2", "O3", "O4"}
v, errs, lint, _ = gen.run(args)                                    # pass 1: raw widths
rep1, labels, _ = merge.merge(list(gen.LAST_BLOCKS), ref=REF)
v, errs, lint, _ = gen.run(args, labels=labels)                     # pass 2: widths with labels resolved
mainblocks = list(gen.LAST_BLOCKS)
rep, labels2, _ = merge.merge(mainblocks, ref=REF)
assert labels2 == labels, "label numbers moved between passes"
vf, errsf, lintf, _ = gen.run(args + ["--set", "fallback"], labels=labels)
fbblocks = list(gen.LAST_BLOCKS)
repf, _, _ = merge.merge(fbblocks + [b for b in mainblocks if b['key'] not in SKIP], tag="merge-fallback", ref=REF)
assert not errs and not errsf, (errs, errsf)
for R_ in (rep, repf):
    assert not R_['errs'] and R_['lint_chapters'].endswith(" 0 hit(s)") and R_['lint_paper'].endswith(" 0 hit(s)"), R_
    assert R_['assemble_check'].endswith("problems 0") and R_['assemble'].endswith("problems 0"), R_
main = open(os.path.join(HERE, "blocks-main.md"), encoding="utf-8").read()
fb = open(os.path.join(HERE, "blocks-fallback.md"), encoding="utf-8").read()
status = "the proved inputs of P-UB1" if final else \
    "PROVISIONAL inputs (R-V-I11's placeholders)"
kb0, Js, ls = (int(x) for x in args[3:6]) if len(args) >= 6 else (3, 15000015, 50)
RD = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/"
def md5(f): return hashlib.md5(open(RD + f, "rb").read()).hexdigest()
HEADID = rep['head']
r = v['_r']
def g(k): return v[k]

T = f"""# P-UB2: the upper bound of chapter 71 as a function of the admissible choice

Proof file for the coordinator. Nothing in chapters/, crosswalk/ or elsewhere in the repository was edited; this is the
only file written there. Every old text below is copied from the chapter files at HEAD {HEADID} (equal to the
working tree for these files): 71-explicit-constants.md md5 {md5("chapters/71-explicit-constants.md")},
00-front.md {md5("chapters/00-front.md")}, 01-introduction.md {md5("chapters/01-introduction.md")},
03-theorems.md {md5("chapters/03-theorems.md")}, 63-own-data.md {md5("chapters/63-own-data.md")},
90-scope.md {md5("chapters/90-scope.md")}. Each old text occurs exactly once in its file as whole lines;
line numbers are of those files. Both sets of texts were merged with P-UB1's texts T1–T14 on a scratch copy made from
a git archive of HEAD and checked there, through the assembled paper (section 7).

The numbers in the drafted texts are evaluated at **{status}** (proofs/P-UB1.md, md5
a4e10a41efcf0b396490ffad095af7dd):
ε_K = {g('EPSK')}, ε_+ = {g('EPSP')}, N̄_Λ = {g('NL')}, k̄_0 = {kb0}, J_* = {Js:,}, l_* = {ls}.
Every number that depends on them is recomputed by the one evaluation step of section 3. Section 8 lists what changed
since the provisional version (md5 eb5f55fcc614dcad6625c8778ac03c70).

## 1. Summary

### 1.1 Which inputs the error changes

The chain from [[def:uc-choice]] to [[thm:uc-integer]], [[prop:uc-d-small]] and [[prop:uc-data-order]] (d) reads the
choice only through the following inputs ([[prop:uc-dependence]], new, proves that it reads nothing else).

| input | old value | changes? | where it enters |
|---|---|---|---|
| ε_K | 1.6416·10⁻¹⁴ | yes: every admissible ε_K < 1.67488·10⁻¹⁷ | Δβ_0 = 0.999²ε_K: L_<, L_>, R_b, D_e, everything |
| ε_+ | 1.64160217·10⁻¹⁴ | yes | only ε_+ < 10⁻¹³ (T_2, I_lev) and the factor 1 + ε_+ in T_2 |
| N̄_Λ ≥ N_Λ | 16,747,199,999,999 | yes: N_Λ ≈ 9.1·10¹⁴ | N_ι (quadratically), k̄_max, d̄_Φ, C_lev, C_* |
| k̄_0, J_*, l_* (J′) | 3, 15,000,015, 50 (765,000,816) | no (R-V-I11); P-UB1 to confirm | N_ι, k̄_max (linearly) |
| ε_Υ = ε_g, Δτ_0 = 0.999ε_Υ | 1.4619·10⁻¹⁰ | no | D_e (∝ 1/Δτ_0), I_lev |
| 𝔡₁ = η_0 = ε^ι_ind | lem:is-offsets (b) | no | W ≤ 1,470,302, T_2, I_lev |
| ℓ⁺_tf, d_BG, r_ι | 1, 11, 16 | no | the per-step charges |
| per-step charges | 497, 469, 466, 20,183, 1,914, 407, 30, 11 | no | C_lev, C_*, I_base |
| I_lev | 34,268,829,852 | no (needs only ε_+ < 10⁻¹³) | T_11, T_12, D′_* |

N_ι, C_lev, C_lev's coefficient 2, C_*'s coefficient 6, M_c, K̄ and D_e are not inputs; they are outputs.

### 1.2 How each output depends on the inputs (all proved in the texts of section 5)

With u := 1/Δβ_0 = 1/(0.998001ε_K) and N̄ := N̄_Λ:

| output | formula | order |
|---|---|---|
| L_<, L_>, R_b | ⌊u⌋, ⌊(1 + ε_K)u⌋ + 1, L_< + 2 | u |
| D_e (first line) | F_1 of [[prop:uc-dependence]] | 3u/Δτ_0 |
| N_ι | (k̄_0 + 1)N̄ + J′N̄(N̄ + 1)/2 | J′N̄²/2 |
| k̄_max, d̄_Φ | k̄_0 + J′N̄, 62N̄ + 2 | N̄ |
| C_lev | 2N_ι + N̄ + 529 | J′N̄² |
| I_base, R_base | 935R_b + 466 + 23,524,832(R_b + 3), 22,097 + I_base | 2.35·10⁷u |
| T_12, D_* | C_lev + I_lev + 4k̄_max + 24, T_12 + 14 | J′N̄² |
| C_* | 6N_ι + 3N̄ + 3I_lev + 8k̄_max + I_base + d̄_Φ + (N̄ + 2)(d̄_Φ + 30) + 45,862 | 3J′N̄² |
| D_acc = D_♭ | D_e + 497L_< + L_>C_lev + 469R_b + 466(R_b + 1) + C_* | J′N̄²u |
| D′_* | T_12 + 18 + 20,565,308,337L_< + (C_lev + I_lev − 9)L_> + 2R_base | J′N̄²u |
| D_b (seminorms of (d)) | D_acc + D_* + d̄_Φ | J′N̄²u |
| D_NM (both readings) | D_acc + D′_* + d̄_Φ | 2J′N̄²u |
| N_NM, K, d_1, N | 21D_NM + 6, 22D_NM + 345, 22D_NM + 331, 22D_NM + 348 | |
| K* (class ℰ_0^½) | < 4k̄² + 48k̄ + 109, k̄ := 22D_NM + 340 | 1936D_NM² |

Each is non-decreasing in N̄_Λ, k̄_0, J′ and non-increasing in ε_K ([[prop:uc-dependence]]). R-V-I11's scaling
(rounds like 1/ε_K, Fourier counts like N_Λ²) is right: the old level-by-level bound times
(1.6416·10⁻¹⁴/ε_K)·(N̄_Λ/16,747,199,999,999)² reproduces the new one to twelve digits.

### 1.3 What the check of every step found

1. **Two proofs used that Λ ∩ {{Re ≤ 3 + ε_+}} is real.** lem:uc-lambda (c) listed it "in increasing order", and the
   proof of lem:cs-fourier (b) used reality to decide which zf-terms lie below 1 + ε_K. With the generators 1 + 𝒵 of the
   repaired Λ that set has non-real elements (R-V-I11 §2). Both are repaired (blocks M9, M15a, M15b): the list is taken
   in an order of non-decreasing real part, so n(λ_i) ≤ i − 1 and k̄(λ_i) ≤ k̄_0 + J′i, which is all lem:uc-n-iota and
   lem:cs-fourier use; and lem:cs-fourier needs only that the elements of real part at most 2 are real (lem:iii-i10-1-2
   (a), and prop:is-iota: every ι ∈ Z has real part above 2) with (G). The counts N_ι and n_K ≤ N_Λ + N_ι keep their
   form.
2. **Nothing else in the chain uses a numerical value of an input except through the formulas of 1.2.** In particular
   I_lev, W, the level-2 and level-3 counts, R_b's role, the per-step charges, d_BG, ℓ⁺_tf and the rules of sec:cs
   do not involve ε_K or N_Λ; R_b becomes ⌊1/Δβ_0⌋ + 2 (exact) instead of a rounded constant.
3. **Slack, proved (new): the levels split.** lem:cs-sharp charged every one of the K ≤ K̄ levels C_lev, but at most
   L_< ≈ 1/Δβ_0 levels lie in (2, 3), where lem:cs-levels (a) gives 497; only the at most L_> levels in (3, α] cost
   C_lev (lem:ec-counts (a)). The same split applies to the recursion ρ_k ≤ ρ_(k+1) + 2 + (charge of step k) of
   rem:uc-small-reading, a step below 3 costing at most 20,565,308,335 with its iterations (the count in the proof of
   lem:uc-small-orders (d)). This halves D_♭ and D′_*. The crude form D_e + M_c C_* of the old thm:uc-integer is
   dropped: thm:uc-integer now states the sharp D_acc := D_♭ and D_NM := D_♭ + D′_* + d̄_Φ, which covers both readings of
   the fixed seminorms, and prop:uc-data-order (d) uses D_NM.
4. No other proved improvement was found that changes the order: C_lev ≈ 2N_ι comes from two counts (n_ι ≤ N_ι in Step 0
   and n_K ≤ N_ι + N_Λ in Step 7) taken at the bound k̄(λ) for every logarithmic order, which this paper proves no
   better; the first line D_e is within the factor 1.0072 of the lower bound 3R.
5. Unchanged and not drafted: thm:loss-d's "(G) asks ε_K < μ_G" (still true, Λ ⊃ Λ_ℬ); cor:uc-two-offsets and
   rem:uc-offset-d0 (upper bounds on admissible ε_K, still true); the lower bounds. A remark for the coordinator:
   [[prop:ec-rounds]] with ε_K < 1.67488·10⁻¹⁷ would raise the lower bound for the index sets as constructed from
   3R > 1.2497·10²⁴ to 3R > 1.2250·10²⁷ ((1 − 1.98·10⁻⁸)·3/(1.67488·10⁻¹⁷ · 1.46214·10⁻¹⁰) = 1.22502…·10²⁷); not
   drafted here. P-UB1 proves it as the optional cor:is-lower (3R > 1.2250·10²⁷, N_NM > 2.5725·10²⁸); these texts
   keep 1.2497·10²⁴ through cor:uc-two-offsets, and section 8 (Option L) gives the exact substitutions if cor:is-lower
   is kept.

### 1.4 What these texts take from P-UB1 (all met by proofs/P-UB1.md)

- R1. def:uc-choice and lem:uc-admissible keep eq:uc-deltas (Δβ_0 = 0.999²ε_K = 1.6713522747·10⁻¹⁷, Δτ_0 = 0.999ε_Υ),
  ε ≤ 10⁻³ε_g, ε_Υ = 1.4619·10⁻¹⁰, a♭_K − 2 ≥ Δβ_0, ε_K = 1.6747·10⁻¹⁷ < ε_+ = 1.67478·10⁻¹⁷ < 10⁻¹³, and give (G),
  (G⁺) and the hypotheses of prop:ec-upper.
- R2. prop:is-count (a) gives N_Λ ≤ 909,507,124,095,312 (lem:uc-lambda (a)); (b), (c) give k̄_0 = 3, η_0 = 𝔡₁,
  J_* = 15,000,015, and l_* = 50 stands (cor:sp-lstar): so lem:uc-lambda (b), block M6 and block M8 keep their values.
- R3. prop:is-lambda: every element of Λ of real part at most 2.514 is real (block M15a cites exactly this).
- R4. thm:is-gap (label kept): (G) holds if and only if ε_K < μ_Z, 1.6747856·10⁻¹⁷ < μ_Z < 1.6747859·10⁻¹⁷
  (eq:is-mu-z). Blocks M5–M8 and F1, F5, F6, FO3, FO5 cite it, with the sharpened 1.6747859·10⁻¹⁷.
- R5. The repaired def:iii-i10-1-1 of chapter 41 names the generators 1 + 𝒵 (blocks M6, M7, M13), as P-UB1's T1, T2,
  T7, T13 do; if that chapter's text names the set otherwise, all these take its name.
- P-UB1's texts and these do not overlap; thm:uc-reduction (iii) is block M8 only. V-I11 §5.1–5.5 are not applied.

## 2. The chain, step by step (where each statement is proved)

| step | statement (block) | depends on | proof |
|---|---|---|---|
| 1 | L_<, L_>, R_b, K ≤ L_< + L_>, N_b < R_b, D_e (prop:uc-explicit, M11) | ε_K, ε_+, ε_Υ, 𝔡₁ | lem:ec-counts |
| 2 | N̄_Λ, J′, k̄(λ_i) ≤ k̄_0 + J′i, k̄_max, d̄_Φ (lem:uc-lambda, M9) | N̄_Λ, k̄_0, J_*, l_* | def:iii-i10-1-1 |
| 3 | n(E, w) ≤ N_ι (lem:uc-n-iota, M10) | step 2 | sum over i of k̄_0 + 1 + J′i |
| 4 | n_K ≤ N_Λ + N_ι (lem:cs-fourier (b), M15a/b) | step 2, (G), R3 | zf-terms below 1 + ε_K |
| 5 | c(β) ≤ 497 below 3, ≤ C_lev above 3 (lem:cs-levels, M16) | steps 3, 4 | charges added (unchanged proof) |
| 6 | I_lev, I_base (lem:cs-iterations, M17) | R_b | unchanged proof |
| 7 | c_0 bound, C_* (lem:cs-rest, prop:cs-cstar, M18–M20) | steps 2, 5, 6 | eq:cs-c0 written out |
| 8 | d_acc, d_R ≤ D_♭ (lem:cs-sharp, M22) | steps 1, 5, 7 | split of the levels (new) |
| 9 | k_0, D_* (lem:uc-small-orders, M23) | steps 5–7 | unchanged proof, checks 2R_base + 16 < T_12, X_12 > R_base |
| 10 | D′_* (rem:uc-small-reading, M24) | steps 1, 5, 6, 9 | recursion, split of the levels (new) |
| 11 | d_NM ≤ D_b, D_NM; N_NM (prop:uc-d-small, M25) | steps 8–10 | eq:uc-d-small |
| 12 | D_acc, D_NM, 3R, D_e < 1.0072·3R (thm:uc-integer, M12) | steps 8–11 | prop:ec-rounds |
| 13 | monotonicity and the formulas (prop:uc-dependence, M12) | all | the proofs above use only the inputs of 1.1 |
| 14 | K, d_1, N, k1, K* (prop:uc-data-order (d), M26) | step 11 | eq:uc-data-order, eq:uc-kstar-own |
| 15 | h-threshold of rem:ec-lb-unbounded (M4) | step 12 | 0.3168h⁻² > D_NM |

## 3. The evaluation (the step to redo with P-UB1's inputs)

Given ε_K, ε_+, N̄_Λ (and k̄_0, J_*, l_*), in exact rational arithmetic: Δβ_0 = 0.998001ε_K; L_< = ⌊1/Δβ_0⌋,
L_> = ⌊(1 + ε_K)/Δβ_0⌋ + 1, R_b = L_< + 2; D_e a 6-digit decimal above F_1 (rounded through the decimals printed in
the proof of prop:uc-explicit); then the formulas of 1.2 in the order of section 2; then 3R and the h-threshold. Every
drafted text of sections 5 and 6 is produced from these values and rechecked (line widths, wrap rule, labels, lint) in
one pass. At the inputs of this file:

| quantity | value |
|---|---|
| Δβ_0 | {g('DB0')} |
| L_<, L_>, R_b | {g('LLT')}, {g('LGT')}, {g('RB')} |
| D_e (first line) | {g('DE')} (windows {g('WINX')}) |
| N_ι | {g('NI')} |
| k̄_max, d̄_Φ | {g('KMAX')}, {g('DPHI')} |
| C_lev | {g('CLEV')} |
| I_base, R_base | {g('IBASE')}, {g('RBASE')} |
| T_12 | {g('T12')} |
| C_* | {g('CS')} |
| D_acc = D_♭ | {g('DACC')} < {g('DACCx')} |
| D′_* | {g('DP')} |
| D_b | {g('DB')} < {g('DBx')} |
| D_NM | {g('DNM')} < {g('DNMx')} |
| 21D_NM + 6 | < {g('NNMx')} |
| K ≤ 22D_NM + 345 | < {g('Kx')} (seminorms of (d): < {g('KBx')}) |
| K* (class ℰ_0^½) | < {g('KSTARx')} |
| 3R at the choice | > {g('R3x')}, D_e < {g('RATIO')}·3R |
| rem:ec-lb-unbounded | d_NM > D_NM where h ≤ {g('H0')} |

The three forms of the bound at these inputs, for comparison (only the last is drafted):

| form | d_acc, d_R | d_NM (both readings) | K |
|---|---|---|---|
| old thm:uc-integer, D_e + M_c C_* | {g('Dcrude')} | {g('Dcrude')} | {g('Kcrude')} |
| old lem:cs-sharp and rem:uc-small-reading (K̄ C_lev) | {g('Dflat')} | {g('Dflatc')} | {g('Kflatc')} |
| split levels (drafted) | {g('DACCx')} | {g('DNMx')} | {g('Kx')} |

(R-V-I11's estimates 4.5·10⁵⁶, 7.6·10⁵⁵ and K ≈ 10⁵⁸ are the first two rows.) At the old inputs the split form would give
d_acc ≤ 1.30963·10⁴⁹ and d_NM ≤ 2.61926·10⁴⁹ against the printed 1.57157·10⁵⁰; the formulas reproduce every printed
integer of the old chain exactly (section 7).

## 4. Every site that quotes the upper bound or a changed number

Drafted here (main set, section 5; fallback, section 6):

| site | block (main / fallback) |
|---|---|
| chapters/00-front.md:37 (35–37) | O1 / FO1 |
| chapters/01-introduction.md:156 (155–156) | O2 / FO2 |
| chapters/03-theorems.md:318–319 (316–319) | O3 / FO3 |
| chapters/03-theorems.md:363–366 (qualitative; true in the main set) | — / FO4 |
| chapters/63-own-data.md:70–71, 298–299 ("bounded above only at the computational point") | — / FO6, FO7 |
| chapters/90-scope.md:77–79 (75–79) | O4 / FO5 |
| 71:24–28 and 33 (chapter summary) | M1, M2 / F1, F2 |
| 71:425 (rem:ec-other-losses, last sentence; true in the main set) | — / F9 |
| 71:1497–1499 (thm:loss-d, last sentence of the statement) | M3 / F3 |
| 71:1810 (rem:ec-lb-unbounded; h ≤ 4.48·10⁻²⁶ becomes h ≤ {g('H0')}) | M4 / F4 (1809–1810) |
| 71:2206–2215 rem:ec-upper-point | M5 / F5 |
| 71:2217–2242 rem:ec-upper-open | M6 / rule |
| 71:2246–2263 sec:uc-close, opening paragraph | M7 / rule |
| 71:2559–2564 thm:uc-reduction (iii) | M8 / rule |
| 71:2662–2680 lem:uc-lambda; 2682–2700 lem:uc-n-iota; 2702–2738 prop:uc-explicit | M9, M10, M11 / rule |
| 71:2759–2796 thm:uc-integer, and the new prop:uc-dependence after it | M12 / F6 |
| 71:2798–2823 rem:uc-missing | M13 / rule |
| 71:4094–4112 sec:cs, opening | M14 / rule |
| 71:4396–4398 and 4402–4406 lem:cs-fourier (b), proof (reality of Λ) | M15a, M15b / same |
| 71:4417 lem:cs-levels (b), C_lev | M16 / rule |
| 71:4488–4492 lem:cs-iterations; 4524 and 4573 lem:cs-rest | M17, M18, M19 / rule |
| 71:4592–4622 prop:cs-cstar, rem:cs-sharpness | M20 / rule |
| 71:4635–4640 sec:cs-small notation (K̄ removed) | M21 / rule |
| 71:4652–4683 lem:cs-sharp | M22 / rule |
| 71:4698–4700, 4715, 4830–4842 lem:uc-small-orders (b), (e) | M23a–c / rule |
| 71:4844–4862 rem:uc-small-reading | M24 / rule |
| 71:4876–4884, 4906–4920, 4922–4924 prop:uc-d-small and after | M25a–c / rule |
| 71:5122–5130 and 5209–5230 prop:uc-data-order (d) | M26a, M26b / F7, F8 |

P-UB1's (not drafted here; they quote changed numbers): rem:gap-sums last sentence (71:169–170), the opening of sec:is
(71:2827–2858: (G) "exactly for ε_K < μ_G", N_Λ bounds), prop:is-lambda (3216–3232), thm:is-gap (3250–3325),
prop:is-count (3327–3359), rem:is-summary (3469–3487), def:uc-choice (2583–2597), lem:uc-admissible (2599–2644); and
lem:uc-gaps (2646–2660) if η_0 changes.

Outside chapters/ (not part of the edition's text): PAPER.md (assembled; regenerate), STATUS.md and INTEGRATION.md
(records of the old bound), proofs/P-TR.md (thm:tr-transfer (ii) quotes C_* = 6.4368·10³⁵, D_acc < 1.57157·10⁵⁰ and
N_NM < 3.30029·10⁵¹ at lines 61–62; prop:tr-fail and lines 3–23, 471–490, 535–551, 636–686 use D_acc; its claim that
N_Λ, k̄_0, J_*, η_0 do not move with h (line 478) fails for the repaired Λ, whose generators 1 + 𝒵 move with h).

## 5. The main set of texts

The rule of the numbers: every number below that depends on ε_K, ε_+ or N̄_Λ was produced by the evaluation step of
section 3 at the inputs stated at the top of this file.

{main}

## 6. The fallback set: the upper bound withdrawn

If no admissible choice is proved, these texts state only what is proved: the lower bounds, and that the upper bound is
an explicit function (prop:uc-dependence) of inputs that are not evaluated. They replace the main blocks M1–M5, M12,
M26a, M26b, O1–O4. **Rule for the other main blocks (M6–M11, M13–M25):** apply them with every evaluated number
deleted together with the words that state it (for instance "N_Λ ≤ N̄_Λ := 910,000,000,000,000" becomes "N_Λ ≤ N̄_Λ",
"C_lev := 2N_ι + N̄_Λ + 529 = …" becomes "C_lev := 2N_ι + N̄_Λ + 529", "L_< = …, L_> = … and R_b = …" and the *The
integer.* paragraphs of lem:cs-sharp and prop:uc-d-small are deleted, the evaluated displays of prop:uc-explicit and its
*The counts.* paragraph are deleted), and with "at the choice of [[def:uc-choice]]" read as "at a choice as in
[[def:uc-choice]] at which the weights are admissible"; M15a and M15b are applied unchanged. Their formulas and proofs
are the proofs of prop:uc-dependence, so they stay true. def:uc-choice and lem:uc-admissible are P-UB1's. Since
P-UB1 proved an admissible choice, this set is not needed; it is kept as asked. Checked merged with P-UB1's texts and
the main blocks other than those replaced (section 7).

{fb}

## 7. Checks (on scratch copies; nothing run in the repository)

- **The formulas reproduce the old chain.** Evaluated at the old inputs (ε_K = 1.6416·10⁻¹⁴, ε_+ = 1.64160217·10⁻¹⁴,
  N̄_Λ = 16,747,199,999,999, R_b = 61,038,200,000,000 as printed), they give exactly the printed N_ι, k̄_max, d_Φ, C_lev,
  I_lev, I_base, X_12, T_12, the c_0 bound of eq:cs-cstar, R_base, 2R_base + 16, K̄, D_♭, D′_*, the integers of
  prop:uc-d-small (b) and (c), D_acc = D_e + M_c C_*, and the first line below 1.2587·10²⁴ with windows below
  4.30775·10²¹. So no formula of section 1.2 is misread from the chapter.
- **Exact arithmetic.** Every value of section 3 and every number in the texts was computed with exact rationals; each
  decimal is checked to bound its quantity in the stated direction (upper bounds strictly above, lower strictly below),
  the floors L_<, ⌊(1 + ε_K)/Δβ_0⌋ by the printed integer products, the inequalities 2R_base + 16 < T_12,
  X_12 > R_base, k_0 + 5 < R_base, k̄ > 10⁵⁷ with 48k̄ + 109 < 10⁻⁵⁵k̄², 1.0072·3R > D_e and 0.3168h⁻² > D_NM at the
  printed h, and the identities C_* = 6N_ι + 3N̄_Λ + (seven numbers) and c_0-bound = 20,183 + 1,914 + T_11 + 2T_12 + 11
  + d_Φ + (N̄_Λ + 2)(d_Φ + 30).
- **Form.** Every new block: lines at most 121 characters, no wrapped line starting with "+ ", "- ", "* ", "> ", "#", "="
  or "|", labels lowercase, no unfilled placeholder. Applied to a scratch copy of chapters/ (main set; and fallback set
  with the main blocks it does not replace), the edition's own lint in its --chapters mode reports 0 hits, with 4,667
  labels defined (two new: prop:uc-dependence, eq:uc-levels) and every reference resolved. The old texts each occur
  exactly once.
- **Scratch merge from a git archive of HEAD {HEADID}** (nothing run in the repository): P-UB1's 14 texts T1–T14
  (located by their old texts) and the {rep['n_mine']} main blocks applied together, disjoint. Results:
  lint --chapters: "{rep['lint_chapters']}";
  assemble --check: "{rep['assemble_check']}";
  assemble: "{rep['assemble']}";
  lint --paper on the scratch PAPER.md: "{rep['lint_paper']}".
  The same with the fallback set and the main blocks it does not replace:
  "{repf['lint_chapters']}";
  "{repf['assemble']}"; "{repf['lint_paper']}".
  The line widths of the new texts are measured with every label resolved to its number in that merged assembly, plus
  one character per label, so a shift of the numbering by a digit stays within 121 characters.
- **Not checked here:** P-UB1's texts (sec:is, def:uc-choice, lem:uc-admissible) and their numbers; the crosswalk rows
  (crosswalk/71-explicit-constants.tsv needs rows for prop:uc-dependence and eq:uc-levels and notes for the blocks);
  the real PAPER.md (regenerate after the merge).

## 8. What changed since md5 eb5f55fcc614dcad6625c8778ac03c70

For the reader checking the delta. The structure (formulas, repairs, split levels, prop:uc-dependence, eq:uc-levels,
fallback rule) is unchanged.

1. **Inputs.** Final, from P-UB1: ε_+ 1.67475·10⁻¹⁷ → 1.67478·10⁻¹⁷; N̄_Λ 910,000,000,000,000 → 909,507,124,095,312;
   ε_K = 1.6747·10⁻¹⁷, k̄_0, J_*, l_*, ε_Υ and the 0.999 factors unchanged. Every generated number is recomputed (the
   table of section 3); L_<, L_>, R_b, D_e, the decimals of prop:uc-explicit's proof and 3R depend on ε_K only and are
   unchanged, as are I_lev, W and the per-step constants.
2. **The gap bound sharpened** from 1.67488·10⁻¹⁷ (V-I11) to 1.6747859·10⁻¹⁷ (P-UB1's eq:is-mu-z) in M5 (twice), M7
   and in F1, F5 (twice), F6, FO3, FO5.
3. **M6** (rem:ec-upper-open (1)): "and the generators 1 + 𝒵 of Λ ask ε_K < 1.67488·10⁻¹⁷; [[thm:is-gap]] gives the
   admissible ε_K," → "and with the generators 1 + 𝒵 of Λ (G) holds exactly for ε_K < μ_Z, where μ_Z < 1.6747859·10⁻¹⁷
   ([[thm:is-gap]], [[eq:is-mu-z]]);".
4. **M7** (sec:uc-close): "With them [[thm:is-gap]] gives the admissible ε_K," → "With them (G) holds exactly for
   ε_K < μ_Z ([[thm:is-gap]]),".
5. **M8** (thm:uc-reduction (iii)): "every ε_K with which (G) holds is below 1.67488·10⁻¹⁷, and [[thm:is-gap]] gives the
   admissible ε_K;" → "(G) holds exactly for ε_K < μ_Z, where 1.6747856·10⁻¹⁷ < μ_Z < 1.6747859·10⁻¹⁷ ([[thm:is-gap]],
   [[eq:is-mu-z]]);" — the form of the old (iii) with μ_Z for μ_G.
6. **M15a** (lem:cs-fourier (b)): "As the elements of Λ of real part at most 2 are real ([[lem:iii-i10-1-2]] (a),
   [[prop:is-lambda]]: those of Λ ∩ {{Re ≤ 3 + ε_+}} that are not real have real part above 2)," → "As the elements of
   Λ of real part at most 2.514 are real ([[prop:is-lambda]])," — P-UB1's statement, which contains what the proof
   uses (real part at most 2).
7. **Rewrapping.** Lines are now measured with the labels resolved (section 7). This rewraps, among others, the four
   lines P-UB1 found over 121 characters in the assembled paper (M6, M7, M13 twice); the words are unchanged. Two
   defects of the wrapping in eb5f55fc are fixed: FO4 (a list item of 03-theorems) keeps its two-space indentation on
   every line, and no wrapped line starts with "− " (it did once, in M26a).
8. **This file:** header (final inputs, HEAD {HEADID}, md5s of 01, 03, 90, which changed at HEAD elsewhere, the quoted
   lines being unchanged and found once), §1.3 item 5 (cor:is-lower), §1.4 (requirements met), §6 (fallback not needed),
   §7 (the merge), §8.

**Option L (if cor:is-lower is kept).** Exact substitutions in these texts, all lower bounds that cor:is-lower implies:
in M12, the display "d_NM ≥ d_acc ≥ 3R > 1.2497·10²⁴,     N_NM > 2.624·10²⁵," becomes
"d_NM ≥ d_acc ≥ 3R > 1.2250·10²⁷,     N_NM > 2.5725·10²⁸," and "[[eq:uc-lower]] is [[cor:uc-two-offsets]] (a), whose
hypothesis holds by (b) there." becomes "[[eq:uc-lower]] is [[cor:is-lower]]."; in M7, "against the lower bound
1.2497·10²⁴" becomes "against the lower bound 1.2250·10²⁷"; in M26a and M26b, "K > 22d > 2.7493·10²⁵" becomes
"K > 22d > 2.695·10²⁸" (22 · 1.2250·10²⁷ = 2.695·10²⁸), "k1 > 22d > 2.74934·10²⁵" stays true, and
"1.0078·10⁵¹ < K*(a, M, k1)" may become "9.684·10⁵⁶ < K*(a, M, k1)" ((4/3)(2.695·10²⁸)² = 9.6840…·10⁵⁶), with the
proof's "(4/3) · 7.5588·10⁵⁰ > 1.0078·10⁵¹" → "(4/3) · 7.263025·10⁵⁶ > 9.684·10⁵⁶". The chapter summary (71:23),
00-front, 01, 03 and 90 quote 1.2497·10²⁴ in lines no block here touches; with Option L they may stay (true) or take
1.2250·10²⁷ — the coordinator's choice. Default: not applied.
"""
open(OUT, "w", encoding="utf-8").write(T)
print("wrote", OUT)
