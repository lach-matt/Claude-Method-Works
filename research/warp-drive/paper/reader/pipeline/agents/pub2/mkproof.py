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
assert not errs, errs
for R_ in (rep,):
    assert not R_['errs'] and R_['lint_chapters'].endswith(" 0 hit(s)") and R_['lint_paper'].endswith(" 0 hit(s)"), R_
    assert R_['assemble_check'].endswith("problems 0") and R_['assemble'].endswith("problems 0"), R_
main = open(os.path.join(HERE, "blocks-main.md"), encoding="utf-8").read()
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
line numbers are of those files. The texts were merged with P-UB1's texts T1–T14 on a scratch copy made from a git
archive of HEAD and checked there, through the assembled paper (section 7).

The numbers in the drafted texts are evaluated at **{status}** (proofs/P-UB1.md, md5
{md5("proofs/P-UB1.md")}):
ε_K = {g('EPSK')}, ε_+ = {g('EPSP')}, N̄_Λ = {g('NL')}, k̄_0 = {kb0}, J_* = {Js:,}, l_* = {ls}.
Every number that depends on them is recomputed by the one evaluation step of section 3. Section 8 lists what changed
since md5 69990efadbb064fb43ca5679c0b9d705 (the version read in R-P-UB2) and, briefly, before it.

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
   lem:cs-fourier use; and lem:cs-fourier needs only (G) and that the elements of Λ of real part 2 are real, which
   P-UB1's prop:is-lambda gives (every element of real part at most 2.514 is real). The counts N_ι and
   n_K ≤ N_Λ + N_ι keep their form.
2. **Nothing else in the chain uses a numerical value of an input except through the formulas of 1.2**, and one
   inequality between them: T_11 < T_12, that is 4k̄_max + 24 > I_base + 22,119, which lem:uc-small-orders (d) and
   rem:uc-small-reading use (Steps 4′ and 4 read at an order below T_12). At the choice it holds with a factor
   above {g('T1112')}: X_12 = {g('X12')}, against
   I_base + 22,119 = {g('IB22')}. At N̄_Λ = {g('NL')} it fails for ε_K below about
   {g('EPSFAIL')}. prop:uc-dependence assumes it (block M12); block M23c prints it at the choice. I_lev, W, the
   level-2 and level-3 counts, the per-step charges, d_BG and ℓ⁺_tf do not involve ε_K or N_Λ; R_b is ⌊1/Δβ_0⌋ + 2
   (exact) instead of a rounded constant.
3. **Slack, proved (new): the levels split.** lem:cs-sharp charged every one of the K ≤ K̄ levels C_lev, but at most
   L_< ≈ 1/Δβ_0 levels lie in (2, 3), where lem:cs-levels (a) gives 497; only the at most L_> levels in (3, α] cost
   C_lev (lem:ec-counts (a)). The same split applies to the recursion ρ_k ≤ ρ_(k+1) + 2 + (charge of step k) of
   rem:uc-small-reading, a step below 3 costing at most 20,565,308,335 with its iterations (the count in the proof of
   lem:uc-small-orders (d)). This halves D_♭ and D′_*. The crude form D_e + M_c C_* of the old thm:uc-integer is
   dropped: thm:uc-integer states the sharp D_acc := D_♭ and D_NM := D_♭ + D′_* + d̄_Φ, which covers both readings of
   the fixed seminorms, and prop:uc-data-order (d) uses D_NM.
4. No other proved improvement was found that changes the order: C_lev ≈ 2N_ι comes from two counts (n_ι ≤ N_ι in Step 0
   and n_K ≤ N_ι + N_Λ in Step 7) taken at the bound k̄(λ) for every logarithmic order, which this paper proves no
   better; the first line D_e is within the factor {g('RATIO')} of the lower bound 3R.
5. **The lower bounds for the index sets as constructed** are raised to P-UB1's cor:is-lower (3R > 1.2250·10²⁷,
   N_NM > 2.5725·10²⁸ at every admissible choice; confirmed by P-UB1's reader): blocks M1, M7, M12, M26a, M26b, O1,
   O2, L2–L5 (section 4.2). Bounds that hold at every point of the proved set, and the bounds at the computational
   point that do not assume the index sets as constructed, stay (section 4.2). Unchanged and true: cor:uc-two-offsets
   and rem:uc-offset-d0 (upper bounds on admissible ε_K).

### 1.4 What these texts take from P-UB1 (all met by proofs/P-UB1.md)

- R1. def:uc-choice and lem:uc-admissible keep eq:uc-deltas (Δβ_0 = 0.999²ε_K = 1.6713522747·10⁻¹⁷, Δτ_0 = 0.999ε_Υ),
  ε ≤ 10⁻³ε_g, ε_Υ = 1.4619·10⁻¹⁰, a♭_K − 2 ≥ Δβ_0, ε_K = 1.6747·10⁻¹⁷ < ε_+ = 1.67478·10⁻¹⁷ < 10⁻¹³, and give (G),
  (G⁺) and the hypotheses of prop:ec-upper.
- R2. prop:is-count (a) gives N_Λ ≤ 909,507,124,095,312 (lem:uc-lambda (a)); (b), (c) give k̄_0 = 3, η_0 = 𝔡₁,
  J_* = 15,000,015, and l_* = 50 stands (cor:sp-lstar): so lem:uc-lambda (b), block M6 and block M8 keep their values.
- R3. prop:is-lambda: every element of Λ of real part at most 2.514 is real (block M15a cites exactly this).
- R4. thm:is-gap (label kept): (G) holds if and only if ε_K < μ_Z, 1.6747856·10⁻¹⁷ < μ_Z < 1.6747859·10⁻¹⁷
  (eq:is-mu-z). Blocks M5–M8 and L2 cite it.
- R5. The repaired def:iii-i10-1-1 of chapter 41 names the generators 1 + 𝒵 (blocks M6, M7, M13), as P-UB1's T1, T2,
  T7, T13 do; if that chapter's text names the set otherwise, all these take its name.
- R6. cor:is-lower (P-UB1's T9): blocks M1, M7, M12, M25b, M26a, M26b, O1, O2, L2–L5 and L4b cite it.
- P-UB1's texts and these do not overlap; thm:uc-reduction is blocks M8 ((iii)), L4 (closing paragraph) and L4b (end
  of the proof) only. V-I11 §5.1–5.5 are not applied.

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
| 9 | k̂_0, D_* (lem:uc-small-orders, M23) | steps 5–7 | checks 2R_base + 16 < T_12, X_12 > R_base + 22 |
| 10 | D′_* (rem:uc-small-reading, M24) | steps 1, 5, 6, 9 | recursion, split of the levels (new) |
| 11 | d_NM ≤ D_b, D_NM; N_NM (prop:uc-d-small, M25) | steps 8–10 | eq:uc-d-small |
| 12 | D_acc, D_NM, 3R, D_e < {g('RATIO')}·3R, eq:uc-lower (thm:uc-integer, M12) | steps 8–11 | cor:is-lower |
| 13 | the formulas, monotonicity (prop:uc-dependence, M12) | all | inputs of 1.1 and T_11 < T_12 |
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

### 4.1 The upper bound and the chain (drafted in section 5)

| site | block |
|---|---|
| chapters/00-front.md:37 | O1 (also the lower bound) |
| chapters/01-introduction.md:155–156 | O2 (also the lower bound) |
| chapters/03-theorems.md:318–319 | O3 |
| chapters/90-scope.md:77–79 | O4 |
| 71:23–28 and 33 (chapter summary) | M1 (also the lower bound), M2 |
| 71:1497–1499 (thm:loss-d, last sentence of the statement) | M3 |
| 71:1810 (rem:ec-lb-unbounded; h ≤ 4.48·10⁻²⁶ becomes h ≤ {g('H0')}) | M4 |
| 71:2206–2215 rem:ec-upper-point; 2217–2242 rem:ec-upper-open | M5, M6 |
| 71:2246–2263 sec:uc-close, opening paragraph | M7 (also the lower bound) |
| 71:2559–2564 thm:uc-reduction (iii); 2566–2568 and 2573–2574 its closing and proof | M8, L4, L4b |
| 71:2662–2680 lem:uc-lambda; 2682–2700 lem:uc-n-iota; 2702–2738 prop:uc-explicit | M9, M10, M11 |
| 71:2759–2796 thm:uc-integer (eq:uc-lower too), and the new prop:uc-dependence after it | M12 |
| 71:2798–2823 rem:uc-missing; 4094–4112 sec:cs, opening | M13, M14 |
| 71:4396–4398 and 4402–4406 lem:cs-fourier (b), proof (reality of Λ) | M15a, M15b |
| 71:4417 lem:cs-levels (b); 4488–4492 lem:cs-iterations; 4524 and 4573 lem:cs-rest | M16, M17, M18, M19 |
| 71:4592–4622 prop:cs-cstar, rem:cs-sharpness; 4635–4640 sec:cs-small notation (K̄ removed) | M20, M21 |
| 71:4652–4683 lem:cs-sharp | M22 |
| 71:4698–4700, 4715, 4769–4772, 4795, 4830–4842 lem:uc-small-orders (b), (e), proofs | M23a–e |
| 71:4844–4862 rem:uc-small-reading | M24 |
| 71:4876–4884, 4906–4920, 4922–4924 prop:uc-d-small and after | M25a–c |
| 71:5122–5130 and 5209–5230 prop:uc-data-order (d) | M26a, M26b (also the lower bounds) |

P-UB1's (not drafted here; they quote changed numbers): rem:gap-sums last sentence (71:169–170), the opening of sec:is,
prop:is-lambda, thm:is-gap (with cor:is-lower), prop:is-count, rem:is-summary, def:uc-choice, lem:uc-admissible.
Outside chapters/ (not part of the edition's text): PAPER.md (assembled; regenerate), STATUS.md and INTEGRATION.md
(records of the old bound), proofs/P-TR.md (thm:tr-transfer (ii) quotes C_* = 6.4368·10³⁵, D_acc < 1.57157·10⁵⁰ and
N_NM < 3.30029·10⁵¹; prop:tr-fail uses D_acc; its claim that N_Λ, k̄_0, J_*, η_0 do not move with h fails for the
repaired Λ, whose generators 1 + 𝒵 move with h).

### 4.2 The lower bounds: which change and which stay

cor:is-lower holds at the computational point, for the index sets as constructed, at every admissible choice of the
weights. Every site that quotes 1.2497·10²⁴, 2.624·10²⁵ (N_NM), 2.7493·10²⁵ (K) or 1.0078·10⁵¹ (K*) under those
hypotheses takes the new bound (3R > 1.2250·10²⁷, N_NM > 2.5725·10²⁸, K > 22d > 2.695·10²⁸, K* > 9.684·10⁵⁶):

| site (HEAD) | old | block |
|---|---|---|
| 00-front.md:37 | 1.2497 × 10²⁴ < d | O1 |
| 01-introduction.md:155 | d > 1.2497 × 10²⁴ at every admissible choice, index sets as constructed | O2 |
| 71:23–24 (summary) | larger than 1.2497 × 10²⁴ and 2.624 × 10²⁵ ([[cor:uc-two-offsets]]) | M1 |
| 71:1491–1492 (thm:loss-d, closing paragraph) | the lower bound rises to 3R > 1.2497 × 10²⁴; (G) asks ε_K < μ_G | L2 |
| 71:1814–1816 (rem:ec-lb-unbounded) | "The bound 1.2497·10²⁴ of [[cor:uc-two-offsets]] rests on …" | L3 |
| 71:2263 area (sec:uc-close) | "against the lower bound 1.2497·10²⁴" | M7 |
| 71:2566–2568 (thm:uc-reduction, closing) | raised to 3R > 1.2497·10²⁴ ([[cor:uc-two-offsets]]) | L4 |
| 71:2573–2574 (thm:uc-reduction, end of the proof) | "The last assertion is [[cor:uc-two-offsets]] (a) …" | L4b |
| 71:4919–4920 (prop:uc-d-small (d), proof) | the list of lower bounds carried to d_NM | M25b |
| 71:2797 eq:uc-lower and its proof (thm:uc-integer) | 3R > 1.2497·10²⁴, N_NM > 2.624·10²⁵ | M12 |
| 71:5122–5130, 5209–5230 (prop:uc-data-order (d)) | K > 22d > 2.7493·10²⁵, 1.0078·10⁵¹ < K* | M26a, M26b |
| 90-scope.md:73–74 | d > 1.2497 × 10²⁴ and N_NM > 2.624 × 10²⁵ | L5 |

These stay, and why:

- **cor:uc-two-offsets** (71:2368–2391: R > 4.1659·10²³, 1.2497·10²⁴, 2.624·10²⁵) and **rem:uc-offset-d0**: their
  hypothesis is weaker (both offsets increments, at every admissible choice); the statements are true, and L3 now
  names both bounds.
- **thm:loss-d (ii)** (1.403·10²⁰, 2.946·10²¹), **prop:ec-delta-cap** (log₁₀ δ < −1.351·10²¹), **rem:ec-lb-conditions**
  (1.4032·10²⁰), the summaries that quote them (71:21–23, 90:72–73), and **rem:ec-lb-unbounded**'s 1.4032·10²⁰:
  at the computational point but for every admissible choice and any index sets (only ε_K < ε_Υ), so cor:is-lower,
  which assumes the index sets as constructed, does not apply.
- **thm:ec-lb-proved, cor:ec-lb-delta, lem:ec-lb-gauge, lem:ec-lb-ind, lem:ec-lb-rounds** and every quote of them
  (d > 3(1 − 2·10⁻⁵) max(g(z)⁻², (13γ_C/40)²), d > 2.2456 × 10⁹ z⁻²(1 + 25.15z)⁻², d > 0.3168 γ_C², N_NM >
  4.7158 × 10¹⁰ z⁻²(1 + 25.15z)⁻², N_NM > 6.654 γ_C², the log₁₀ δ bounds; 00-front:31–35, 01:152–154, 03:313–316,
  90:66–71, 71:13–21, rem:ec-lb-unbounded's 0.3168h⁻²): they hold at every point of the proved set with h ≤ 10⁻⁶,
  not only at the computational point, so they stay as they are.
- The lower bound 3R > {g('R3x')} at the choice itself (thm:uc-integer, rem:ec-upper-point) is unchanged.

## 5. The main set of texts

The rule of the numbers: every number below that depends on ε_K, ε_+ or N̄_Λ was produced by the evaluation step of
section 3 at the inputs stated at the top of this file. Blocks M23d and M23e only rename k̄_0 to k̂_0 in two lines of
lem:uc-small-orders that no other block touches.

{main}

## 6. The fallback set: retired

The fallback set of the earlier versions (blocks F1–F9 and FO1–FO7, and a rule for the other blocks), which withdrew
the upper bound in case no admissible choice were proved, is **retired** by the coordinator's decision: P-UB1 proves an
admissible choice (proofs/P-UB1.md, its reader confirming it), and R-P-UB2 Major 2 found the set not usable as drafted
(its rule left about twenty blocks citing P-UB1's results, some sentences false and some definitions dangling). Its
texts are no longer part of this file; they remain in the history of this file (md5 69990efadbb064fb43ca5679c0b9d705
and earlier).

## 7. Checks (on scratch copies; nothing run in the repository)

- **The formulas reproduce the old chain.** Evaluated at the old inputs (ε_K = 1.6416·10⁻¹⁴, ε_+ = 1.64160217·10⁻¹⁴,
  N̄_Λ = 16,747,199,999,999, R_b = 61,038,200,000,000 as printed), they give exactly the printed N_ι, k̄_max, d_Φ, C_lev,
  I_lev, I_base, X_12, T_12, the c_0 bound of eq:cs-cstar, R_base, 2R_base + 16, K̄, D_♭, D′_*, the integers of
  prop:uc-d-small (b) and (c), D_acc = D_e + M_c C_*, and the first line below 1.2587·10²⁴ with windows below
  4.30775·10²¹. So no formula of section 1.2 is misread from the chapter.
- **Exact arithmetic.** Every value of section 3 and every number in the texts was computed with exact rationals; each
  decimal is checked to bound its quantity in the stated direction (upper bounds strictly above, lower strictly below),
  the floors L_<, ⌊(1 + ε_K)/Δβ_0⌋ by the printed integer products, the inequalities 2R_base + 16 < T_12,
  X_12 > R_base + 22 (T_11 < T_12), k̂_0 + 5 < R_base, k̄ > {g('KBE')} with 48k̄ + 109 < {g('KBF')}k̄² (the exponents
  derived from k̄), {g('RATIO')}·3R > D_e (the factor derived) and 0.3168h⁻² > D_NM at the printed h, the identity of
  lem:uc-n-iota (branching on the parity of N̄_Λ; N̄_Λ is even, so the display uses N̄_Λ/2 times N̄_Λ + 1), the
  identities C_* = 6N_ι + 3N̄_Λ + (seven numbers) and c_0-bound = 20,183 + 1,914 + T_11 + 2T_12 + 11 + d_Φ +
  (N̄_Λ + 2)(d_Φ + 30), and Option L's 22 · 1.2250·10²⁷ = 2.695·10²⁸, (2.695·10²⁸)² = 7.263025·10⁵⁶,
  (4/3) · 7.263025·10⁵⁶ > 9.684·10⁵⁶ and 21 · 1.2250·10²⁷ + 6 > 2.5725·10²⁸.
- **prop:uc-dependence** is R-P-UB2's replacement text, checked: its new hypothesis 4k̄_max + 24 > I_base + 22,119 is
  T_11 < T_12 (T_11 − T_12 = 20,183 + 1,914 + 22 + I_base − X_12 = I_base + 22,119 − 4k̄_max − 24); with it every order
  of the smallness conditions under the reading of lem:uc-small-orders (d) is at most max(2R_base + 16, T_12 + 14,
  C_lev + I_lev + R_base + 5), each term of which is at most D′_* = T_12 + 18 + 20,565,308,337L_< + (C_lev + I_lev −
  9)L_> + 2R_base (L_> ≥ 1), so D_NM covers both readings without 2R_base + 16 < T_12; and "the hypotheses of
  prop:ec-upper and of eq:ec-upper-counts hold with Δβ_0 := 0.999²ε_K" supplies the spacings the proof uses.
- **Form.** Every new line is at most 121 characters both as written and with every label resolved to its number in
  the merged assembly plus one character per label; no wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=", "|"
  or "− "; a number "a × 10ⁿ" is never split across lines; labels lowercase; no unfilled placeholder; each old text
  occurs exactly once as whole lines.
- **Scratch merge from a git archive of HEAD {HEADID}** (nothing run in the repository): P-UB1's 14 texts T1–T14
  (located by their old texts) and the {rep['n_mine']} main blocks applied together, disjoint. Results:
  lint --chapters: "{rep['lint_chapters']}";
  assemble --check: "{rep['assemble_check']}";
  assemble: "{rep['assemble']}";
  lint --paper on the scratch PAPER.md: "{rep['lint_paper']}".
- **Not checked here:** P-UB1's texts (sec:is, def:uc-choice, lem:uc-admissible, cor:is-lower) and their numbers; the
  crosswalk rows (crosswalk/71-explicit-constants.tsv needs rows for prop:uc-dependence and eq:uc-levels and notes for
  the blocks); the real PAPER.md (regenerate after the merge).

## 8. What changed

### 8.0 Since md5 75319d6e5051df9521c0a23f6fb6c3ff (the confirmation round of R-P-UB2)

1. **C1 (new block L4b):** the end of the proof of thm:uc-reduction (71:2573–2574), "The last assertion is
   [[cor:uc-two-offsets]] (a), whose hypothesis holds by (b) there, and [[thm:uc-integer]]. ∎", becomes "The last
   assertion is [[cor:is-lower]] and [[thm:uc-integer]]. ∎", so that the proof proves the closing assertion that L4
   raised to 3R > 1.2250·10²⁷. It occurs once and overlaps no other block (merge, section 7).
2. **C-n1 (M25b):** prop:uc-d-small (d)'s proof lists [[cor:is-lower]] among the lower bounds carried to d_NM and N_NM.
3. **C-n2:** the header gives P-UB1's md5 as read at this build. **C-n3:** §1.4's last bullet names M8, L4 and L4b for
   thm:uc-reduction; §1.4 R6 and the table of §4.2 list L4b and M25b.
4. No number changed.

### 8.1 Since md5 69990efadbb064fb43ca5679c0b9d705 (the version read in R-P-UB2)

1. **Major 1 (prop:uc-dependence, M12):** the statement and proof are R-P-UB2's replacement: the hypotheses now say that
   the hypotheses of prop:ec-upper and eq:ec-upper-counts hold with Δβ_0 := 0.999²ε_K, Δτ_0 := 0.999ε_Υ; that
   lem:uc-lambda (c) holds (not "(b) and (c)"); and that 4k̄_max + 24 > I_base + 22,119 (T_11 < T_12). The proof says
   where the inequality is used and why D_NM covers both readings without 2R_base + 16 < T_12. M23c (lem:uc-small-orders
   (e)) now ends "exceeds R_base + 22, so that also T_11 < T_12 in (d)" (the reader's optional change).
2. **Major 2:** the fallback set is retired (section 6); every reference to it is removed from §§1.4, 4, 7.
3. **minor 1 (M10):** N̄_Λ = 909,507,124,095,312 is even, so the display of lem:uc-n-iota now reads "where N̄_Λ/2 =
   {g('NLHALF')}" and

       4 · {g('NL')} + 765,000,816 · {g('NLHALF')} · {g('NLP1')} = N_ι;

   the generator branches on the parity. N_ι itself is unchanged.
4. **Nits.** M3: no number "a × 10ⁿ" is split across lines (the wrapper keeps " × 10" together; M3 now ends "and N_NM at
   most one below" / "1.59022 × 10⁵⁷."). M25a: "with D_NM := …" → "with D_NM = …". k̄_0 of lem:uc-small-orders (b),
   (c) renamed k̂_0 (M23a, and the new rename blocks M23d, M23e for its proof lines at HEAD 4769–4772 and 4795). The
   generator derives the exponents of M26b (k̄ > {g('KBE')}, {g('KBF')}) and the factor {g('RATIO')} of M5, M12 instead of
   printing fixed ones. Header md5s are those of HEAD {HEADID}. The FO-nits are moot (fallback retired); no kept block
   has the same defects.
5. **Option L applied** (cor:is-lower confirmed and kept): M12's eq:uc-lower "3R > 1.2250·10²⁷, N_NM > 2.5725·10²⁸",
   its proof "[[eq:uc-lower]] is [[cor:is-lower]]."; M7 "against the lower bound 1.2250·10²⁷ ([[cor:is-lower]])";
   M26a/M26b "K > 22d > 2.695·10²⁸", "9.684·10⁵⁶ < K*(a, M, k1)", proof "(4/3) · 7.263025·10⁵⁶ > 9.684·10⁵⁶". New or
   extended blocks for the other lower-bound sites (section 4.2): M1 now starts at 71:23 ("larger than 1.2250 × 10²⁷ and
   2.5725 × 10²⁸ … ([[cor:is-lower]])"), O1 ("1.2250 × 10²⁷ < d"), O2 now 01:155–156 ("d > 1.2250 × 10²⁷ …
   ([[cor:is-lower]])"), L2 (thm:loss-d: "(G) asks ε_K < μ_Z", "3R > 1.2250 × 10²⁷ ([[cor:is-lower]])"), L3
   (rem:ec-lb-unbounded: both bounds named, the second also at h = 10⁻⁶), L4 (thm:uc-reduction, closing), L5 (90-scope:
   "d > 1.2250 × 10²⁷ and N_NM > 2.5725 × 10²⁸ … ([[cor:is-lower]])").
6. **Numbers:** unchanged except those Option L sets; the upper bounds are the same integers as in 69990efa.

### 8.2 Before (eb5f55fc → 69990efa), in brief

Final inputs of P-UB1 instead of R-V-I11's placeholders; the gap bound sharpened to 1.6747859·10⁻¹⁷; M6, M7, M8 state
"(G) holds exactly for ε_K < μ_Z" ([[thm:is-gap]], [[eq:is-mu-z]]); M15a cites prop:is-lambda's "real part at most
2.514 are real"; lines measured with labels resolved; FO4's indentation and a line starting with "− " fixed.
"""
open(OUT, "w", encoding="utf-8").write(T)
print("wrote", OUT)
