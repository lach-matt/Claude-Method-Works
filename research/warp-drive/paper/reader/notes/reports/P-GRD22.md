# P-GRD22: writer's report (sec:tl5-hfpsi, the nonlinear terms of the recovery at the orders of their factors)

(Saved by the coordinator from the writer's hand-back, which the harness would not let the writer write as a file.)

**In short:** the lever holds, and in a stronger form than the brief asked for. It is drafted at both levels, N = 4 and
N ≥ 6, together with a second use of the same bound.

## 1. What each part became

**(1) The ℓ² bound of the nonlinear part over the words: settled, proved and drafted.**
- **The uniform bound of one pair is itself loose by about μ^½.** At every site (87:5569–5572, 5882–5887, 6037–6041,
  used at 6522, 6751–6754, 6952–6956, 7928–7930, 8089–8091, 8358–8360), the factor of a monomial that is not bounded by
  𝔰 is bounded by 2μ^(−(|C|+1)/2)𝒥_g or by the bound of the length-|C| words.
- That factor carries at most the |C| − b letters the background leaves. μ^(|K|/2)|Ψ_K| and μ^(|K|/2)|D̂Ψ_K| are each at
  most 𝒥_g. A second derivative D̂²Ψ_K has |K| ≤ |C| − b − 1, unless K carries every letter the background leaves.
- So every monomial gains μ^½ beyond the μ^(b/2) and μ^((|C|−|J|)/2) already kept in k₃^♮(μ). The exception is the
  "exceptional" monomials: they come only from H₁D̂²h and H₂D̂²h, have b ≥ 1, and their other factors carry no letter.
  Their part of the count is 𝔠^(H)_n(ν′) ≤ ν′^½𝔠^(H)_n (lem:tl5-hfpsi-count).
- **The constant proved** (eq:tl5-hfpsi-x):
  - 𝔠^ψ_n := μ^½𝔠^♮_n(μ) + (1 − μ^½)𝔠^(H)_n(μ);
  - k₃^ψ := (8/5)max(𝔠^ψ + Σμ^((|C|−|J|)/2)‖𝔔_CJ‖(𝔠^ψ + 1));
  - 𝔵^ψ := 𝔰₁^v sup(5/8)(1 − 𝔰₁^v)⁻¹k₃^ψ ≤ 𝔵^z.
- **What it gives** (lem:tl5-hfpsi-nl): (1 − 𝔰₁^v)⁻¹|𝔑′_C| ≤ 𝔵^ψμ^(−(|C|+1)/2)(2𝒥_g + X) + 𝔵^zP. The part with ϱ keeps
  𝔵^z.
- **What it replaces:** 𝔵^z in the numerators of the nonlinear parts of 𝔩_D(𝔚), 𝔩_J(𝔚) (87:6659–6660) in all their
  forms, and of 𝔩(𝔙) (87:6934). The denominators 1 − 𝔵^z and the counts (43n)^½ stay.
- **The ratio 𝔵^ψ/𝔵^z at the optima (computed):**
  - level six: 0.0032 / 0.0058 / 0.0011 / 0.0020, that is 2–18 % above μ^½;
  - level four: 0.0033 / 0.0062 / 0.0011 / 0.0023.
- **Answer to the brief's question:** Σ_(J,B)𝔬_J²|𝔑′_(JB)|² is at most 43n·(𝔵^ψ/𝔵^z)² times the old square in its
  𝒥_g/𝒟_g part. That is about 10⁻⁵ smaller.
- P-GRD19's finding (the weights 𝔬_J alone give 43^½) stands: the gain is in the factors, not in the weights.

**(1′) The same orders in the bounds at a point: proved and drafted (lem:tl5-hfpsi-point).**
- The step on second derivatives at low levels has the same monomials. A factor of order o enters 𝔰_g^(m) with weight
  μ^((o+2)/2) ≥ μ^((|B|+3)/2), whereas the text uses "at least μ^((|B|+4)/2)" (87:5190–5192, 5888, 6055).
- So the factor (1 − 𝔵^z)⁻¹ in front of every entry of 𝔰_*, C_P and their parts with ϱ and η₀ becomes:
  - (1 − 𝔵^ψ)⁻¹ at N ≥ 6 with option (b);
  - (1 − 𝔵^ψ_q)⁻¹ at N = 4, where 𝔵^ψ_q is formed with ν = μ^θ and also covers the argument with t.
- With option (a) nothing changes.

**(2) The count of the pairs sharing a subword: scoped, not drafted.**
- For fixed positions S the map (J, B) ↦ (C_S, C_(S^c)) is injective.
- Group (i) counts a subword 6^(s₁)7^(s₂) times, or once if S^c = ∅. Group (ii) counts one at least 6 times. Both gain
  extra powers of μ.
- After (1) this pays at most +0.002 at level six and +0.001 at level four (computed: the numerators × 0 against the
  first change).

**(4) The secondary item (P-GRD21's (d)): not priced.** It needs the column split of the recovery at the face points,
and no record holds that. It would need a new program part, not a scaling.

**(e) Found on the way, not drafted.**
- **The recovery's own absorption, (k₁ + 2𝔵)/(1 − 𝔵):** the same orders would apply, but it pays +0.000 (computed
  scaling, at level six seed 1 D_A and level four seed 2 D_A).
- **The thresholds 𝔰₀ = min(𝔰_♭, 1/(2 sup k₃)):** this is what binds 𝔰₁^v in D_A. Freeing it needs every absorption
  (the parts with ϱ and η₀ included) redone at the orders of its factors. Deduced: at most +0.17 at the seed 1 D_A pair,
  where the ϑ-cap 𝔰_θ = 5.9 × 10⁻⁵ is next. Not priced.

## 2. File, labels, containment, checks

**File:** research/warp-drive/paper/reader/proofs/P-GRD22.md, md5 fa6d82514526ab0514db324eb22f7be7, 531 lines, copied
once.
- Layout: chapter text 1–300 (14 labels); Placement 302; Comparison 331; Crosswalk rows 516.
- Merged, the chapter has 9,465 lines and the section is 87:9166–9465. Lines 1–9163 are unchanged, and the section
  equals P:1–300 byte for byte.
- Assembled numbering: Section 57.36; Lemmas 57.282 (count), 57.283 (nl) and 57.284 (point); Definition 57.285;
  Theorems 57.286 (N = 4) and 57.287 (N ≥ 6); Remark 57.288; displays (57.201)–(57.206).
- 0 of the 5,394 existing numbers change; 14 are added.
- Pointer line, appended to rem:tl5-hfj-what (116 characters): "[[sec:tl5-hfpsi]] bounds the nonlinear terms at the
  orders of their factors ([[thm:tl5-hfpsi4]], [[thm:tl5-hfpsi]])." Resolved, it is 105 characters.

**Index ψ, prefix tl5-hfpsi.** ψ is the only lowercase Greek letter (χ reserved, omicron aside) absent after 87:3596; it
occurs only at 87:207–3427. b̄^♮_g and 𝔠^(H) are new.
- I first wrote 𝔠^(D²) and renamed it to 𝔠^(H), because 𝔠^D_n and 𝔠^(D,7)_n already exist (87:7144).
- Near-clashes a reader may flag: Ψ (upper case) everywhere; the ψ_t maps of the earlier sections; P-GRD21's
  proof-local ψ_t.

**Labels (14):** sec:tl5-hfpsi, lem:tl5-hfpsi-count, eq:tl5-hfpsi-count, lem:tl5-hfpsi-nl, eq:tl5-hfpsi-x,
eq:tl5-hfpsi-nl, lem:tl5-hfpsi-point, def:tl5-hfpsi-constants, eq:tl5-hfpsi-constants, thm:tl5-hfpsi4,
eq:tl5-hfpsi-closing4, thm:tl5-hfpsi, eq:tl5-hfpsi-closing, rem:tl5-hfpsi-what.

**Containment.** The theorems keep every choice of sec:tl5-hfj and add none.
- 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^z, and every index-j constant is nondecreasing in the numerators and the factors.
- So each new constant is at most the one it replaces, η_ψ ≥ η_j, A_ψ ≤ A_j, B_ψ ≤ B_j, Y_ψ ≤ Y_j and 𝔰_*^ψ ≤ 𝔰_*^j.
- With 𝔵^z in place of 𝔵^ψ and 𝔵^ψ_q the constants are exactly those with index j. So the hypotheses of thm:tl5-hfj4
  and thm:tl5-hfj imply those of the new theorems.
- No earlier text is edited, so the present closing conditions stay valid. Both levels are kept, with the routes and
  options.

**Checks** (fresh scratch tree from d07578ff, section merged):
- `lint.py --chapters`: 62 files, 5,408 labels, 0 hits.
- `assemble.py --check`: 0 problems.
- In-memory check: `[] 0`.
- Lines: chapter text at most 120 characters, also resolved; the notes at most 121.
- No wrapped line starts with a forbidden marker; no file or program names in the chapter text.

**Crosswalk rows** (P-GRD22.md@PENDING:<line>): 4-space indent, ASCII, four tab-separated columns.

| label | line |
|---|---|
| sec:tl5-hfpsi | 1 |
| lem:tl5-hfpsi-count | 29 |
| eq:tl5-hfpsi-count | 36 |
| lem:tl5-hfpsi-nl | 78 |
| eq:tl5-hfpsi-x | 84 |
| eq:tl5-hfpsi-nl | 96 |
| lem:tl5-hfpsi-point | 127 |
| def:tl5-hfpsi-constants | 174 |
| eq:tl5-hfpsi-constants | 205 |
| thm:tl5-hfpsi4 | 207 |
| eq:tl5-hfpsi-closing4 | 213 |
| thm:tl5-hfpsi | 257 |
| eq:tl5-hfpsi-closing | 264 |
| rem:tl5-hfpsi-what | 283 |

## 3. Gains

**How they were computed:** my runs, G0v's grids and headline settings. The program is scratchpad/p22n/levelZ.py, built
by mkZ.py from p21n/levelY.py. With its switches off it reproduces G0v in every rule key (difference 0, level six and
level four, seed 1 D_A). **Assumption: every supremum at one point.**

Order is seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*. Gains are against G0v's headline: −28.006 / −25.762 / −36.850
/ −32.345 at level six and −20.963 / −19.744 / −28.164 / −25.009 at level four.

| | s1 D_A | s2 D_A | s1 D* | s2 D* |
|---|---|---|---|---|
| **L6, through the theorems (both changes)** | **+0.312** | **+0.271** | **+0.376** | **+0.441** |
| L6, the 𝔩 change alone | +0.231 | +0.191 | +0.331 | +0.376 |
| L6, upper figure for the 𝔩 change (numerators × 0, computed) | +0.231 | +0.191 | +0.331 | +0.378 |
| L6, both changes with the zeroth-order forms L₀ = 0.3 (already allowed by thm:tl5-hfj) | +0.462 | +0.450 | – | – |
| **L4, through the theorems** | **+0.066** | **+0.148** | **+0.351** | **+0.376** |
| L4, the 𝔩 change alone | +0.037 | +0.112 | +0.288 | +0.314 |
| L4, upper figure for the 𝔩 change | +0.037 | +0.112 | +0.289 | +0.315 |

- **Deduced upper figures for the factor change, at a fixed optimum:** −log₁₀(1 − 𝔵^z) = 0.074 / 0.074 / 0.043 / 0.062
  at level six and 0.031 / 0.021 / 0.050 / 0.063 at level four.
  - The computed figures at level six exceed these by at most 0.007, because the program rounds x up to its grid.
  - At level four, seed 2 D_A and seed 1 D*, re-optimisation moves to a larger 𝔵^z (0.101 and 0.156).
- **What binds afterwards:** 𝔰_* binds everywhere.
  - L6 D_A: C_P⁰ now leads, by 0.173 / 0.199. With L₀ = 0.3 the lead falls to 0.025 / 0.021.
  - L6 D*: the entry still leads, by 0.027 / 0.010.
  - L4 D_A: C_P⁰ leads, and the closing is 0.21 / 0.02 away. L4 D*: 𝔨_rec leads by 0.005 / 0.001.
  - L4 seed 2 D*: on a μ grid widened to 10⁻⁶ the optimum 3 × 10⁻⁶ is interior and the target is the same.
- P-GRD21's × 0 prices (record) are matched at level six. At level four seed 2 D_A this section gives more (+0.112
  against +0.088), because it also takes 𝔩(𝔙₂).

## 4. What is left open

- **The thresholds** (the largest remaining lever found; §1 (e)).
- **The recovery's own absorption:** provable, but pays 0.000.
- **The count over the pairs:** at most +0.002.
- **P-GRD21's (c) and (d).**
- **C_P⁰ in D_A** is now the next ceiling at both levels. The zeroth-order forms already lower it (computed above).

## Process

- No repository file other than proofs/P-GRD22.md was written, and nothing was committed.
- My jobs ran under scratchpad/p22n/ at nice 19, at most two at a time. Every job took under 10 minutes; the chain shells
  ran at most about 85 minutes. Nothing was killed, and no other process was touched. g0v/, p20n/ and p21n/ were not
  modified.
- **One incident:** I edited runZ.sh while two jobs' shells were running it, and the shells re-read the script from a
  shifted point. The two level-six D* jobs re-ran without their settings: they wrote untagged junk JSONs, which I
  deleted, and overwrote their logs. The tagged records of the first runs are valid and were checked. I did not edit any
  script again while jobs ran.
- Drafts and notes are in scratchpad/reader/pgrd22/: src.md, chapter.md, the comp_*.md files, gains.md, rest_head.md,
  rest.md, tools/, orig/, tree/ and NOTES.md.
