# P-GRD23: writer's report (sec:tl5-hftheta: the thresholds of the smallness and the least factors of the quasilinear term)

(Saved by the coordinator from the writer's hand-back.)

**In short:** all three levers hold, lever 1 more simply than the record expected. Drafted at both levels, N = 4 and N ≥
6: one section with three lemmas, a definition, two theorems and a remark. Line numbers are at HEAD 56924576 (rebased by
text after the coordinator's merge). Nothing committed.

## 1. What each lever became

**(1) 𝔰₀'s term 1/(2 sup k₃): proved and drafted (lem:tl5-hftheta-small, lem:tl5-hftheta-rec).**
- What it serves, line by line: it closes the absorptions with k₃𝔰 ≤ 1/2 — second derivatives and bounds at a point at
  87:4512–4514, 4532; 5331–5343, 5363–5366; 5736–5746, 5762; lem:tl5-hft-small 6052–6053, 6059–6062; lem:tl5-hfq-theta
  (induction and argument with t) 6207–6215, 6228–6230; lem:tl5-hfv-rec 6384. Until thm:tl5-hfx these lemmas are applied
  in Step 1 under 𝔰 ≤ 𝔰₀ (87:4641–4647).
- Since thm:tl5-hfy they no longer are: Step 1 forms Σ_* with 𝔰₁^v itself (87:6554–6558), and lem:tl5-hfy-abs lists the
  only uses of the smallness (87:6541–6543): 𝔰 ≤ 𝔰_♭, |H| ≤ 1/8, 𝔰 ≤ 1, and k₃𝔰 ≤ 𝔵 in the absorptions. Every absorption
  closes with 1/(1 − 𝔵) (from thm:tl5-hfz 1/(1 − 𝔵^z)) for any value below 1. So the term only kept 𝔵 ≤ 1/4 and 𝔵^z ≤
  1/6, used only in the "each constant ≤ the one it replaces" comparisons (87:6647–6648, 6723–6729), never in a bound.
  The level-four persistence P(4) (87:5064–5067) needs a pointwise bound of the second derivatives by const·(𝒥₁ + ϱ),
  which lem:tl5-hfz-abs gives when 𝔵^z < 1.
- **The condition replacing 𝔵 ≤ 1/4 is 𝔵^z < 1**; no smaller constant is needed for it.
- The absorption at the orders of its factors (the brief's k₃^ψ): proved. Every second derivative in the nonlinear terms
  of a word belongs to a shorter word (87:5338–5341, 5743), so the bound of the second derivatives is proved by
  induction on the length with lem:tl5-hfpsi-nl as the step. This puts 𝔵^ψ in place of 𝔵^z in the parts with 𝒟_g and
  𝒥_g, denominators included (𝔨_A, λ_t^μ, λ_t^(μ,2), the 𝔩 in all forms); the parts with ϱ keep 𝔵^z, because the factors
  of their monomials keep it.
- This corrects the record: P-GRD22's report §1 (e) and its Comparison §4 said freeing the threshold needs every
  absorption redone at the orders of its factors; it needs none. G0w flagged its threshold prices as needing 87:6357's 𝔵
  ≤ 1/4 dropped; under this section that is allowed.

**(2) 𝔰_θ: proved and drafted (lem:tl5-hftheta-quasi), with the least possible factor.**
- ϑ comes from the energy identity of Step 2 (87:4649–4663); it is already split into ϑ₁, ϑ₂ ∈ (0, 1) with η = 1 − max ϑ
  − 𝔯 (lem:tl5-hfv-close, 87:6328–6349), so ϑ cannot be made larger. The factor comes from lem:tl5-hf-quasilinear (b)
  (87:4546–4548, proof 87:4559–4566), which bounds the two terms of dτ(𝔟) separately (√2 + 1/2) and the density by 2
  min(c, κ′)Ω̂²|D̂Ψ|².
- Sharp form: flux and density are quadratic forms in D̂Ψ; reduction to rank one by Minkowski's inequality over an
  orthonormal basis, then an exact polynomial identity (eq:tl5-hftheta-identity) whose right side is a sum of
  nonnegative terms (two binary forms PSD by explicit discriminants). Factors θ̂₁ = (c² + κ′²)/(2cκ′) on Σ₁ and θ̂₂ = (1 +
  κ²c²)/(2κc) on Σ₂, attained at a point (cannot be lowered), each at most 1/(2√2 + 1) ≈ 1/3.83 of the old; so 𝔰_(θ,Θ)
  ≥ 3.83 𝔰_(θ,v). Identity checked in sympy; bound checked numerically on random full-rank data, attained.
- Pointwise form: not drafted (would move the cost into rates with functions ϑ_i(x); new program part).

**(3) 𝔰_♭'s cap: proved and drafted.** The 1/2 in 𝔰₀/2 only kept 𝔰 below the threshold of lem:tl5-hf-linfty in Step 1 of
prop:tl5-hf-bootstrap; after thm:tl5-hfy nothing uses 𝔰₁^v ≤ 𝔰_♭/2. The counts need only 𝔰 ≤ 𝔰_♭ (87:5289, 7545; 𝔤₁ at
87:5620, 7725–7728), so the cap is 𝔰_♭.

## 2. File, labels, containment, checks

**File:** research/warp-drive/paper/reader/proofs/P-GRD23.md, md5 78ac78bb46c5f1c6dc3b6b319504f097, 510 lines, copied
once.
- Layout: chapter text 1–250 (15 labels); Placement 252; Comparison 281; Crosswalk rows 494.
- Merged at HEAD 56924576: chapter 9,893 lines, section 87:9644–9893 = P:1–250 byte for byte; lines 1–9641 unchanged.
- Numbering: Section 57.37; Lemmas 57.291 (quasi), 57.292 (small), 57.293 (rec); Definition 57.294; Theorems 57.295 (N =
  4), 57.296 (N ≥ 6); Remark 57.297; displays (57.209)–(57.215). 0 of the 5,412 printed numbers change.
- Pointer line appended to rem:tl5-hfpsi-what (109 chars): "[[sec:tl5-hftheta]] enlarges the smallness 𝔰₁^v of the
  bootstrap ([[thm:tl5-hftheta4]], [[thm:tl5-hftheta]])."

**Index Θ, prefix tl5-hftheta.** Upper-case Θ occurs in 87 only at 87:969–3100, before the heading of sec:tl5-hf
(87:3650); it recalls θ_H. Proof-local 𝒫, 𝒬₀, 𝒬₁, ỹ and θ̂₁, θ̂₂ resemble names occurring only before 87:3650 (𝒫
87:1623, 𝒬 87:1175, ỹ 87:1742, coframe θ̂^A 87:2027); listed in the Comparison.

**Labels (15):** sec:tl5-hftheta, lem:tl5-hftheta-quasi, eq:tl5-hftheta-factors, eq:tl5-hftheta-identity,
lem:tl5-hftheta-small, lem:tl5-hftheta-rec, eq:tl5-hftheta-rec, def:tl5-hftheta-constants, eq:tl5-hftheta-s1,
eq:tl5-hftheta-constants, thm:tl5-hftheta4, eq:tl5-hftheta-closing4, thm:tl5-hftheta, eq:tl5-hftheta-closing,
rem:tl5-hftheta-what.

**Containment.** 𝔰₁ is free with 0 < 𝔰₁ ≤ min(𝔰_♭, c_*κ_m/2, 𝔰_(θ,Θ)) and 𝔵^z < 1 (eq:tl5-hftheta-s1); 𝔰₁^v satisfies
these. At 𝔰₁ = 𝔰₁^v each constant with index Θ is at most its index-ψ counterpart (𝔵^ψ ≤ 𝔵^z, monotone constants), with
equality when 𝔵^z replaces 𝔵^ψ; so η_Θ ≥ η_ψ, A_Θ ≤ A_ψ, B_Θ ≤ B_ψ, Y_Θ ≤ Y_ψ, 𝔰_*^Θ ≤ 𝔰_*^ψ, and the hypotheses of
thm:tl5-hfpsi4 and thm:tl5-hfpsi imply the new ones. No earlier text edited; present closing conditions stay valid; both
levels, routes and options kept.

**Checks** (fresh scratch tree from 56924576, section and rows merged): lint.py --chapters 62 files, 5,427 labels, 0
hits; assemble.py --check 0 problems; in-memory check `[] 0`. Chapter text lines ≤ 120 characters; no wrapped line
starts with a forbidden marker.

**Crosswalk rows** (paper/reader/proofs/P-GRD23.md@PENDING:<line>, 4-space indent, ASCII, tab-separated):
sec:tl5-hftheta 1; lem:tl5-hftheta-quasi 25; eq:tl5-hftheta-factors 28; eq:tl5-hftheta-identity 65;
lem:tl5-hftheta-small 84; lem:tl5-hftheta-rec 108; eq:tl5-hftheta-rec 113; def:tl5-hftheta-constants 131;
eq:tl5-hftheta-s1 136; eq:tl5-hftheta-constants 152; thm:tl5-hftheta4 154; eq:tl5-hftheta-closing4 161; thm:tl5-hftheta
209; eq:tl5-hftheta-closing 216; rem:tl5-hftheta-what 230.

## 3. Gains

Program: scratchpad/p23n/levelH.py, built by mkH.py from G0w's levelG.py, G0w's headline settings and μ grids. Switches
off: reproduces G0w's record at level six seed 1 D_A in all 6,648 leaves, difference 0. Switches: P23TH (new caps),
P23FREE (𝔰₁ free; true 𝔵^z used in every constant; 𝔵^z ≥ 1 skipped), P23SB (cap 𝔰_♭), P23REC (lem:tl5-hftheta-rec). 𝔵^z
grid extended to 0.95; 𝔰_♭ grid widened with 10⁻³, 3 × 10⁻⁴. **Assumption: every supremum at one point.**

Each lever alone, L6 seed 1 D_A, G0w's 𝔰_♭ grid (computed): term dropped alone +0.099 (𝔰₁ = 𝔰_♭/2); with cap 𝔰_♭ +0.171
(𝔰₁ = 𝔰_θ); with the new cap +0.400 (𝔰₁ = 𝔰_♭ = 10⁻⁴). Each equals the deduced log₁₀(𝔰₁/𝔰₁^v); G0w's "×2" and "freed"
prices are now theorem figures.

Order s1 D_A / s2 D_A / s1 D* / s2 D* (computed, gains on G0w's headline):
- **L6, thm:tl5-hftheta: −26.790 (+0.754) / −24.598 (+0.714) / −35.891 (+0.582) / −31.132 (+0.772).**
- L6 without lem:tl5-hftheta-rec: −26.884 / −24.711 / −35.894 / not run; so the lemma gives +0.094 / +0.113 / +0.003 / –.
- **L4, thm:tl5-hftheta4: −20.588 (+0.161) / −19.544 (+0.022) / −27.251 (+0.561) / −24.096 (+0.536).**

What binds: at L6, 𝔰_* in all four, closing 2.2–4.9 decades away; 𝔰₁ stops at the new cap at s1 D_A and at the 𝔵^z
grid's end 0.95 in the other three (at most +0.022 more as 𝔵^z → 1, deduced); C_P⁰ and 𝔐^(2) lead 𝔰_* within 0.05. At L4
the closing binds in D_A; in D*, 𝔰_* binds with the closing 0.01 / 0.16 away, 𝔨_rec leading.

Deduced upper figures for 𝔰₁ alone at G0w's optimum: L6 +0.756 / +0.640 / +0.583 / +0.583; new cap alone with threshold
kept 0 / 0 / +0.215 / +0.069; L4 at most +0.10 / 0 / +0.59 / +0.49 (computed exceeds this at s1 D_A and s2 D* as the
optimum and S_F move).

## 4. What is left open
- Pointwise form of the cap (rates with ϑ_i(x)): not priced, needs a new program part.
- Removing 𝔵^z < 1 by per-length geometric sums in the induction: worth at most +0.022.
- ϱ-parts under option (b) and at level four could also gain ω^½: not priced.
- lem:tl5-hftheta-rec at level four, and L6 s2 D* without it: not run, for time.
- Next ceilings: the closing at L4 in D_A; at L6, C_P⁰ and 𝔐^(2), which pay only together.

## Process
- No repository file other than proofs/P-GRD23.md written; nothing committed.
- Runs from scratchpad/p23n at nice 19, then under the coordinator's autogroup policy once announced. Records in p23n;
  g0w/ and p22n/ not modified; reference solver (PID 351) not touched.
- One incident: for about 12 seconds two of my jobs ran at once — a waiting script started a level-four run while a
  level-six run was going; I stopped the extra run and its script by exact PID (26082, 26078) and discarded its record.
  I also killed my own chain scripts 9759 and 10787 by exact PID to respect the 100-minute limit.
- Rebased to HEAD 56924576 by text; `git diff` shows shifts of +54 and +173 lines (not the coordinator's +53/+171); I
  used the diff's figures.
- Notes and drafts in scratchpad/reader/pgrd23/ (NOTES.md, src*.md, comp_src.md, scope.md, numbers*.md, tools2/, orig/
  archived from 56924576).