# R-P-GRD22: an independent review of proofs/P-GRD22.md (sec:tl5-hfpsi)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-GRD22.md at 91d9a9ec (branch ccr-af9edcf6-9a60sz), md5
fa6d82514526ab0514db324eb22f7be7, 531 lines. Its parts are:
- the chapter text, P:1–300, with P:301 blank (14 labels);
- the Placement, P:302–329;
- the Comparison, P:331–514;
- the crosswalk rows, P:516–531.

The writer's report is notes/reports/P-GRD22.md, with the drafts under scratchpad/reader/pgrd22/ and the program and
records under scratchpad/p22n/. R-P-GRD20 gives the form of this reading, and notes/reports/P-GRD15-handoff.md the
conventions it enforces.

**Base.** chapters/87-ten-l5.md, md5 431c1a7b68db9b78042c2d3b9257cad8, 9163 lines. It is the same at d07578ff, the base
the Placement names, and at 91d9a9ec (that commit adds only the proof and the report). Citations below are P:n for the
proof file and 87:n for the chapter.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 2 minor, 8 nits.
- **The central claim is a real find, not a misclassification.** I checked every monomial class of the second
  expansion, and the couplings, against the old step (§3).
  - 87:5882–5887 already distinguishes the factor D̂²Ψ_(C′) with |C′| = |J| − b. It then applies that worse case to
    every monomial and keeps only μ^(b/2).
  - A factor carries at most the |J| − b letters that the background leaves. A jet needs μ^(−|K|/2) 𝒥_g, and a second
    derivative the bound of its own word, of length at most |J| − b − 1 unless it is exceptional. So every
    non-exceptional factor has μ^(1/2) to spare, beside μ^(b/2) and μ^((|C|−|J|)/2).
  - The exceptional monomials are exactly the leading terms D̂²Ψ_K of H₁D̂²h and H₂D̂²h with letterless h and
    background-only blocks of g⁻¹. That list is complete.
  - The terms H^(αβ)D̂_αD̂_βΨ_J gain nothing, and keep their count 1.
  - A brute-force enumeration reproduces eq:tl5-hfpsi-count to 1.6 × 10⁻¹⁴ relative (§2).
  - The records give 𝔵^ψ/𝔵^z = 1.02–1.18 μ^(1/2) at the level-six optima (§6).
- **lem:tl5-hfpsi-nl and lem:tl5-hfpsi-point are right.** The part with ϱ correctly keeps 𝔵^z. Changing the numerators
  leaves every absorption intact: the denominators 1 − 𝔵^z come from the bound of the shorter words, which is unchanged.
- **The definition reaches every site, both theorems have complete hypotheses, and the containment holds**, including
  the factors (1 − 𝔵)⁻¹, which only multiply maxima of nonnegative entries.
- **Every figure of the Comparison was reproduced from the records.** That includes the two level-six D* runs of the
  writer's incident: their tagged records (18:44) are valid, and no cited figure comes from their overwritten logs.
- **The minor findings.**
  - m1: the Remark states the gain without the letter count that makes it exist beside the weights already kept, and in
    the bounds at a point it gives the order bound o ≤ |B| + 1, which does not reach 𝔵^ψ. The Comparison has the same
    slip.
  - m2: G0v's figure for the zeroth-order forms, 0.000 / +0.001, is a level-four figure cited in a level-six sentence.
- **The nits.**
  - Three in the chapter text: X also holds 𝒟_g (opening); ε_M is not entered by the new numbers (Definition); and the
    Remark's reason for option (a).
  - Five in the notes: the case where P-GRD21 is merged first, the uses of ψ in 87, the level-four optima, what binds
    where the recovery's absorption was priced, and the next cap of the threshold.
- A tested fixed copy applies all ten fixes. No crosswalk line moves.

## 1. Mechanics

The scratch tree is `git archive 91d9a9ec` of paper/reader. The Placement is applied by my merge script
(scratchpad/reader/rpgrd22/tools/merge.py, adapted from rpgrd20). It reads item 2's old and new text from the proof file
itself, and checks that the old text occurs once and ends the chapter.

- **Placement.**
  - Item 2's two old lines occur once, at 87:9162–9163, and they are the last lines of the chapter.
  - The new pointer line has 116 characters, as stated, and 105 once its labels resolve. It follows the pattern of
    87:8904.
  - The section then goes after a blank line, so "line 9164, as changed by item 2" is right.
  - The chapter becomes 9465 lines. Its lines 9166–9465 are P:1–300 byte for byte, and its lines 1–9163 are unchanged.
- **Checks.**
  - `lint.py --chapters`: 62 files, 5408 labels, 0 hits.
  - `assemble.py --check`: labels 5408, 0 problems.
  - In-memory check: `[] 0`. I did not run plain `assemble.py`.
- **Numbering.**
  - 0 of the 5,394 existing printed numbers change; 14 are added.
  - The section is Section 57.36, with Lemmas 57.282–57.284 (count, nl, point), Definition 57.285, Theorems 57.286
    (N = 4) and 57.287 (N ≥ 6), Remark 57.288 and displays (57.201)–(57.206). The report agrees.
- **Crosswalk.**
  - 14 of 14 rows give the line of their label: 1, 29, 36, 78, 84, 96, 127, 174, 205, 207, 213, 257, 264, 283.
  - Each row is indented by 4 spaces, has 4 tab-separated columns and is ASCII. The labels are lowercase.
- **Format.**
  - The longest chapter-text line has 120 characters (P:4), also with every label resolved.
  - Apart from the crosswalk rows, the notes are at most 121.
  - No wrapped chapter-text line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|".
  - The chapter text names no file or program, and has no code and no AI language. The only pattern hit is the word I
    of P:30 and P:57, which is a variable.
- **Sources.** The writer's sources (pgrd22/src.md, rest.md, ptr.txt) and tools (wrap.py, pad.py, build.py) rebuild the
  file to md5 fa6d8251, and reflow.py is idempotent on rest.md. I made the fixed copy the same way (§9).
- **Numerical checks** (mine, nice 19, one at a time, under scratchpad/reader/rpgrd22/tools/):
  - spot22.py, independent of the writer's code;
  - copies of the writer's sumZ.py and prY.py (sumZ_r.py, prY_r.py), and direct reads of the levelV_*.json records in
    scratchpad/p22n/ and scratchpad/g0v/.
  I started no run of the writer's program and changed nothing under p22n/.

## 2. lem:tl5-hfpsi-count (P:29–76) holds

**Where second derivatives can occur.**
- By (i)–(iv) of 87:4269–4290 and lem:tl5-hfs-quadratic (a), only ℒ^K D̂²h has a solution factor D̂²Ψ, in its leading
  term D̂²Ψ_K.
  - Its other monomials carry D̂Ψ_C or Ψ_C beside a background factor with at least one letter.
  - ℒ^K h, ℒ^K D̂h, ℒ^K g⁻¹ and ℒ^K ĝ⁻¹ carry none.
- In the second expansion (87:5094–5117), D̂²h occurs only in H₁D̂²h ∈ Q and H₂D̂²h ∈ R₃. The terms 2𝔠(H₁)h, 2𝔠(H₂)h,
  2𝔮̂ and 2𝔮 − 2𝔮̂ have no D̂²h.
- H is never a solution factor there. It is written through h, and a factor g⁻¹ costs 𝔤₁ (87:5518). ✓

**The exceptional monomials.**
- A solution factor carries the n − b letters off the background, disjointly (87:5527). So D̂²Ψ_K with |K| = n − b
  forces every other solution factor to be letterless:
  - the h of H₁ and the two h of H₂ are undifferentiated;
  - every block of ℒ^(K₁)g⁻¹ is ℒ^(B_i)ĝ.
- b = 0 leaves exactly H₁D̂²Ψ_I and H₂D̂²Ψ_I, which are subtracted. So b ≥ 1. ✓
- So the list "H₁D̂²h or H₂D̂²h, b ≥ 1, other factors letterless" is complete.

**The count.**
- In H₁D̂²h the product is (n!/Πk_i!) λ^♮(k₁)λ^♮(k₃)β₂^♮(k₄) (87:5110–5111). The exceptional parts are k₂ = 0 with
  the part 1 of β₂^♮. With the subtracted (0, 0, n) removed, they sum to Σ³_n λ^♮λ^♮ − 1. ✓
- In H₂D̂²h, q = 3 for these monomials, so 𝔰^(q−2) ≤ 𝔰_♭. Multiplying out (Λ_(a_i) + 1) in b^♮_g isolates b̄^♮_g(k)
  (with b̄^♮_g(0) = b^♮_g(0) = 𝔤₀). With −𝔤₀ for the subtracted term, this gives 𝔰_♭(Σ⁴_n b̄^♮_g λ^♮ λ^♮ − 𝔤₀). ✓
- Every part is nonnegative and bounds its own kind, so the remaining parts bound the other monomials, which gives both
  inequalities. ✓
- **The last claim.** The surviving parts have k₁ + k₂ ≥ 1 (resp. k₁ + k₂ + k₃ ≥ 1). λ^♮_k(ν′) = ν′^(k/2)λ^♮_k and
  b̄^♮_g(k)(ν′) = ν′^(k/2)b̄^♮_g(k) for k ≥ 1, with 𝔤₁ and 𝔤₀ free of ν′. So 𝔠^(H)_n(ν′) ≤ ν′^(1/2)𝔠^(H)_n. ✓

**Tests** (spot22.py; computed).
- Brute force over the Leibniz assignments, the ordered set partitions of ℒ^K ĝ⁻¹ and ℒ^K g⁻¹, and the background and
  solution blocks, for n ≤ 4 and 6 random (Λ, Λ^R, 𝔰_♭, ν′):
  - the exceptional sum equals eq:tl5-hfpsi-count to 1.6 × 10⁻¹⁴, relative.
- 300 random cases, N = 6, five values of ν′ each: no violation of
  - 0 ≤ 𝔠^(H)_n(ν′) ≤ ν′^(1/2)𝔠^(H)_n;
  - 𝔠^(H)_n(ν′) ≤ 𝔠^♮_n(ν′);
  - 𝔠^ψ ≤ 𝔠^♮(μ);
  - 𝔠^ψ_n(·) nondecreasing.
- The writer's program forms 𝔠^(H) with exactly the formula of eq:tl5-hfpsi-count (mkZ.py, `cE_`), and 𝔠^♮ with
  cg2.py, which matches eq:tl5-hfs-cn term by term.

## 3. lem:tl5-hfpsi-nl and eq:tl5-hfpsi-x (P:78–125) hold; the central claim

**The case analysis**, for a monomial of 𝔑_J, J = C or |J| < |C|.
- **The factor Φ.** It is the high factor, or any solution factor; the others are low (87:5124–5125). It carries
  K ⊂ the letters off the background, |K| ≤ |J| − b.
- **Jets.** μ^(|K|/2)|Ψ_K|, μ^(|K|/2)|D̂Ψ_K| ≤ 𝒥_g (87:5050, |K| ≤ N). So |Φ| ≤ μ^((|C|−|J|+b+1)/2)μ^(−(|C|+1)/2)𝒥_g.
  ✓
- **Second derivatives, non-exceptional.** |K| ≤ |J| − b − 1 < |C|, and the hypothesis gives the same factor on X and
  ω^((|C|−|J|+b+1)/2) on P. ✓
- **Exceptional.** |K| = |J| − b < |C|: by b ≥ 1 if J = C, and by |J| < |C| otherwise. The hypothesis gives
  μ^((|C|−|J|+b)/2) and ω^((|C|−|J|+b)/2). ✓
- An exceptional monomial whose Φ is a letterless jet is covered by the bound with e = 1, a fortiori.
- **The sums.**
  - eq:tl5-hfpsi-count with ν′ = μ gives μ^(1/2)(𝔠^♮(μ) − 𝔠^(H)(μ)) + 𝔠^(H)(μ) = 𝔠^ψ.
  - eq:tl5-hfs-sum with ν′ = ω bounds the part with P by 𝔠^♮(ω).
  - The couplings carry μ^((|C|−|J|)/2), and H^(αβ)D̂_αD̂_βΨ_J carries 𝔰 times the hypothesis (count 1).
  - That is (5/8)k₃^ψ on (2𝒥_g + X) and (5/8)k₃^♮(ω) on P, k₃^♮(ω) being (8/5)max(𝔠^♮(ω) + Σω^((|C|−|J|)/2)‖𝔔‖(𝔠^♮(ω)
    + 1)).
- **𝔵^z.** By def:tl5-hfz-constants (87:6440–6447), 𝔵^z = 𝔰₁^v sup(5/8)(1 − 𝔰₁^v)⁻¹k₃ with k₃ = k₃^♮, k₃^♮(μ) or
  k₃^♮(ν) by option and level (lem:tl5-hfy-abs, 87:6355–6357). So ω = 1, μ, ν is the right pairing, and k₃^♮(1) = k₃^♮.
  ✓
- (1 − 𝔰₁^v)⁻¹ is the factor of 𝔣 in lem:tl5-hfz-rec, and in lem:tl5-hfr-rec (b), (c) for the forms with index r. ✓

**Against the old text.**
- 87:5882–5887 (lem:tl5-hft-small (b)) says that Φ has order at most |J| − b + 2, "and at most |J| − b + 1 unless Φ =
  D̂²Ψ_(C′) with |C′| = |J| − b". It then concludes μ^((|C|+1)/2)|Φ| ≤ μ^(b/2)(2𝒥_g + M_g^(j)) for every monomial,
  which is the exceptional case.
- 87:5569–5572 (option (a)) and 87:6037–6041 (level four) do the same. So the old constants lose μ^(1/2) on every
  non-exceptional monomial, at every site. The uses of the bound at 87:6522, 6751–6754, 6952–6956, 7928–7930, 8089–8091
  and 8358–8360 all take it from these steps.

**Every monomial class**, against the claim.

| class (second expansion) | factor not bounded by 𝔰 | gain beyond μ^(b/2) μ^((|C|−|J|)/2) |
|---|---|---|
| 2𝔮̂, 2𝔮 − 2𝔮̂ | D̂Ψ_K or Ψ_K (leading terms or R′) | μ^(1/2) |
| 2𝔠(H₁)h, 2𝔠(H₂)h | Ψ_K | μ^(1/2) |
| H₁D̂²h, H₂D̂²h with a remainder term of ℒ^K D̂²h | D̂Ψ_K or Ψ_K, or the h's, the blocks Ψ_(B_i) | μ^(1/2) |
| H₁D̂²h, H₂D̂²h with D̂²Ψ_K, some other factor lettered | D̂²Ψ_K, \|K\| ≤ \|J\| − b − 1 | μ^(1/2) |
| the same, every other factor letterless (exceptional) | D̂²Ψ_K, \|K\| = \|J\| − b, b ≥ 1 | none (e = 1) |
| couplings H^(αβ) D̂_αD̂_βΨ_J, J ≠ C | D̂²Ψ_J | none (count 1) |

So the find is real.
- The exceptional part is small, 𝔠^(H)_5(μ) = 0.28 against 𝔠^♮_5(μ) = 3,925 at seed 1 D_A, record. It is not a
  monomial class the writer missed.
- The second kind of loss, the "+1", is kept, correctly.

**The last claims.** 𝔠^ψ ≤ 𝔠^♮(μ), and k₃^ψ ≤ k₃^♮(μ) ≤ k₃^♮(ω), since k₃^♮(·) is nondecreasing; so 𝔵^ψ ≤ 𝔵^z. ✓

**The uses** (proof of thm:tl5-hfpsi4, P:223–240).
- In lem:tl5-hfp-words, X = (k₁^D 𝒟_g + (k₁^p − k₁^D + 2𝔵^z)𝒥_g)/(1 − 𝔵^z) and P_C = w_C k₂^z ϱ/(1 − 𝔵^z).
- The shorter words satisfy the hypothesis with w_(C′) = ω^((|C|−|C′|)/2) w_C (87:6739–6743; lem:tl5-hfu-fam's w_C,
  87:6936). ✓
- Then 𝔬_J(k₂^zϱ + 𝔵^ψ μ^(−(|C|+1)/2)(2𝒥_g + X) + 𝔵^z P_C) ≤ 𝔵^ψ(k₁^D𝒟_g + (k₁^p − k₁^D + 2)𝒥_g)/(1 − 𝔵^z) + 𝔬_J P_C,
  as 2(1 − 𝔵^z) + 2𝔵^z = 2. ✓ The same algebra gives 𝔩^ψ(𝔙) in lem:tl5-hfu-fam. ✓
- No absorption is touched. The face bound is a direct bound whose nonlinear part uses the already proved bound of the
  shorter words. The denominators 1 − 𝔵^z belong to that bound (lem:tl5-hfp-abs (b)), which keeps 𝔵^z. ✓
- lem:tl5-hfk-fam, lem:tl5-hfn-fam (87:7928–7930, 8089–8091) and lem:tl5-hfr-face (b) (87:8358–8360) take the per-pair
  bound, which does not depend on Z, and multiply it by their counts. ✓

## 4. lem:tl5-hfpsi-point (P:127–172) holds

**(a)** In the step on second derivatives at low levels (|B| ≤ m ≤ N − 4):
- A non-exceptional monomial of 𝔑_J has every solution factor of order ≤ |J| − b + 1. An exceptional one has Φ =
  D̂²Ψ_K of order |J| − b + 2, its other factors of order 0.
- So o ≤ |B| + 1 ≤ N − 3. Every factor is low, and Φ is a quantity of 𝔰_g^(m), as a second derivative has |K| ≤ o − 2 ≤
  m. ✓
- With the weight μ^((o+2)/2) (87:5061), μ^((|B|+4)/2)|Φ| ≤ μ^((|B|−|J|)/2) e μ^(b/2) 𝔰_g^(m). ✓
- **The brief's two statements are both true.**
  - The old "a weight at least μ^((|B|+4)/2)" (87:5190–5192) is true and loose. With o ≤ |B| + 1 the weight is at least
    μ^((|B|+3)/2), for every monomial. That bound alone gives μ^(1/2) against the unweighted count.
  - The gain beside μ^(b/2) and μ^((|B|−|J|)/2), which is what 𝔵^ψ records, needs o ≤ |J| − b + 1, and fails for the
    exceptional monomials. The lemma's proof uses exactly that.
  - The Remark and the Comparison state the first and conclude the second (m1).
- The later forms of the step change only its linear terms: lem:tl5-hfv-rec, lem:tl5-hfp-rec, lem:tl5-hfp-low, and
  lem:tl5-hfr-low, whose "residual and the nonlinear part are bounded as there" (87:8430). ✓
- At level four, B = ∅, b = 0 and no monomial is exceptional (𝔠^(H)_0 = 0), so 𝔰_P gains μ^(1/2) outright.

**(b)** In the argument with t (87:6044–6057):
- a_(Φ′) ≤ μ^((|B|−|J|)/2) e μ^(b/2) a_Φ and r_(Φ′) ≤ ν^((|B|−|J|)/2) e_ν ν^(b/2) r_Φ, by the orders of (a). ✓
- The count with ν′ = μ and ν′ = ν gives k₃^ψ and k₃^ψ(ν), and k₃^ψ ≤ k₃^ψ(ν). ✓
- t ≤ 1 + 𝔵^ψ_q t. ✓

**The monotonicity.**
- 𝔠^ψ_n(ν′) = 𝔠^(H)_n(ν′) + ν′^(1/2)(𝔠^♮_n(ν′) − 𝔠^(H)_n(ν′)) is a sum of nonnegative nondecreasing terms (tested, §2).
- So 𝔵^ψ ≤ 𝔵^ψ_q, as μ ≤ ν. And k₃^ψ(ν) ≤ k₃^♮(ν), the level-four constant, gives 𝔵^ψ_q ≤ 𝔵^z. ✓

**Option (a).** Its bound of 𝔰 (lem:tl5-hft-small (a)) absorbs k₃^♮𝔰(p)² unweighted, so the orders give nothing there,
and keeping that factor is right.
- But C_P^♮ := C_(∞,μ)^(m_P) (87:5648) is the weighted bound of 𝔰_P of lem:tl5-hfs-linfty, whose step the proof of (a)
  covers word for word.
- So the section is conservative there (deduced; not claimed), and the Remark's stated reason is not exact (n3).

## 5. The definition, the theorems, the containment, the opening and the Remark

**The sites.** The definition replaces the numerators in every form of 𝔩_D, 𝔩_J, 𝔩.
- These are k₁^(D,r) and k₁^r (lem:tl5-hfr-face, 87:8330–8333), and 43^(1/2)𝔨_Γ/K_rec(p) (87:7943–7944).
- Also 43^(1/2)𝔨_Γ^υ/K_♯^υ(p), with the norms of the maps (lem:tl5-hfr-fam).
- And [𝔩(𝔙_Γ)]_t and [𝔩(𝔙₂)]_t in 𝔛^u_(2,t) and 𝔜^l_(1,t) (87:6973, 87:7408).
- The factors are those in front of C_P^v, C_(P,ϱ)^v, C_(P,0)^v and eq:tl5-hfq-small at N = 4, and of C_(∞,μ)^(m) and its
  forms at N ≥ 6, option (b).
- Route (𝔯)'s C_P⁰ in 𝔯_ϱ^f and ε^f is the bound of 𝔰_P⁰, which carries no factor (87:5557, 5712), and is rightly
  untouched.
- The program agrees: its fx multiplies only the maxima, and 𝔎 = max(CP0v·kA, CP·kB) (levelZ.py:1461–1726).
- One over-inclusion: the list "S_F, S_M, ε_M, 𝔯 and 𝔰_*" (P:195–196). ε_M^u (87:6983) is formed from 𝔛′^u_(2,t),
  𝔜″^u_(2,t), w_t and 𝔠^Mq₂, none of which holds an 𝔩 or a factor of a bound at a point (n2).

**The theorems.**
- **Hypotheses.** Those of thm:tl5-hfj4 (route (𝔰)) and thm:tl5-hfj (either route) with index ψ. θ, ν = μ^θ and 𝔰₁^v
  come with the setting. Nothing is missing.
- **The closing conditions.** 4A_ψB_ψ = 4η_ψ^(−3/2)(δ_w + η_ψ^(−1/2)(ε^ψ + ε_M^ψ))(S_F^ψ + S_M^ψ), and with S_M = ε_M =
  0 at N ≥ 6. ✓
- **The two changes of the proofs** are as in §3 and §4. At N ≥ 6 the first applies at every level and for each
  option, and the second with option (b) only. ✓

**The containment.**
- 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^z < 1, so (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^ψ_q)⁻¹ ≤ (1 − 𝔵^z)⁻¹.
- The numerators enter with the nonnegative coefficients (43n)^(1/2)k₁^D/(1 − 𝔵^z), (43n)^(1/2)(k₁^p − k₁^D + 2)/(1 −
  𝔵^z) and n^(1/2)(k₁^(j,μ,p) + 2)/(1 − 𝔵^z), or their forms with index r. These are nonnegative, as k₁^r ≥ k₁^(D,r)
  (87:8354).
- The denominators are not touched. The factors (1 − 𝔵)⁻¹ multiply maxima of nonnegative entries, and every constant
  with index j is nondecreasing in them: through max, min, sums, products, integrals and suprema; η decreasing in 𝔯;
  and A, B nonincreasing in η.
- So η_ψ ≥ η_j, A_ψ ≤ A_j and B_ψ ≤ B_j. Y_ψ ≤ Y_j holds as Y = 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A and B,
  and 𝔰_*^ψ = 𝔰_*^ψ[Y_ψ] ≤ 𝔰_*^j[Y_j].
- With 𝔵^z for 𝔵^ψ and 𝔵^ψ_q, every replaced number is the old one. ✓ So the hypotheses of thm:tl5-hfj4 and thm:tl5-hfj
  imply these.

**The opening (P:3–27) and the Remark (P:283–300), word by word.**
- Correct: the uniform bound and its count (43n)^(1/2); |K| ≤ |C| − b and the gain μ^((b+1)/2); the exceptional
  monomials, b ≥ 1, H₁ and H₂; 𝔠^ψ; the part with ϱ keeping 𝔵^z; the numerators replaced and the denominators kept; the
  same orders at a point; option (b) and the level-four 𝔵^ψ_q; the closing conditions.
- Four statements differ from the proofs.
  - The opening's "X and P are the parts with 𝒥_g and with ϱ": X also holds the part with 𝒟_g (P:226) (n1).
  - The Remark's account of the gain omits the letter count, without which "in addition to μ^(b/2)" does not follow.
    Its "o ≤ |B| + 1, against μ^((|B|+4)/2)" would give μ^(1/2) only in place of the weights kept, and on the
    exceptional monomials too (m1).
  - The Remark's reason for option (a) (n3, §4).

## 6. The Comparison

**The figures, each checked against the report or record it names.**
- **G0v §G0v.0.** The headline is −28.006 / −25.762 / −36.850 / −32.345 and −20.963 / −19.744 / −28.164 / −25.009 ✓.
  The switched-off runs (p22n `_vFKC_w5`, seed 1 D_A) equal G0v's rule records in all 270 and 160 entries, difference
  0. ✓
- **P-GRD21 report.** §3 states the reproduction of G0v. §1 (b)'s × 0 prices are +0.231 / +0.191 / +0.331 / +0.378 and
  +0.037 / +0.088 / +0.289 / +0.315 ✓, and §1 (d)'s columns ✓.
- **P-GRD19 report §(c).** The 43^½ at 𝔶 at s = 1 ✓.
- **The writer's runs** (sumZ_r.py, prY_r.py over the levelV_*_w5*.json records). Every figure of P:457–493 is
  reproduced:
  - the targets and gains of both changes, the first change and the × 0 runs;
  - the closing distances 3.98 / 3.26 / 5.97 / 5.37 and 0.21 / 0.02 / 0.60 / 0.48;
  - the leads 0.173 / 0.199 over 𝔐^(2) with C₁ 0.239 / 0.250 below, and 0.027 / 0.010 with 0.267 / 0.329;
  - at level four 0.210 / 0.240 and 0.005 / 0.001;
  - L₀ = 0.3: +0.462 / +0.450 and +0.381 / +0.369, the lead 0.025 / 0.021;
  - 𝔵^z = 0.156 / 0.156 / 0.095 / 0.133 and 0.068 / 0.047 / 0.109 / 0.135, with x on its grid 0.17 / 0.17 / 0.10 /
    0.14, and the moved 0.101 and 0.156;
  - the widened grid, −24.695 at 3 × 10⁻⁶ interior; and the thresholds 3.98 × 10⁻⁵, 1.73 × 10⁻⁵, 5.9 × 10⁻⁵ and
    1.9 × 10⁻³.
- **R(μ)** (records `p22`).
  - Level six: 0.00323 / 0.00578 / 0.00105 / 0.00204, that is 1.023 / 1.055 / 1.050 / 1.179 μ^(1/2), so 2 / 5 / 5 / 18 %
    ✓. Level four: 0.0033 / 0.0062 / 0.0011 / 0.0023; R_q 0.058 / 0.077 / 0.034 / 0.044 ✓.
  - At the level-six optima k₃^ψ = 20.3 / 83.5 / 11.7 / 96.1, of which the exceptional part is 0.44 / 4.26 / 0.54 /
    14.47 and the couplings 0.008 / 0.003 / 0.019 / 0.068 ✓.
  - 𝔠^♮_5(μ) = 3,924.7, its part with b = 0 3,308.6, 𝔠^(H)_5(μ) = 0.275; group (i) 2,567.5 of 2,731.0 at the median
    (record `cD`) ✓.
- **The count of the pairs.** (43n)^(1/2)𝔵^ψ/(1 − 𝔵^z) is 0.004 at n = 1 and 0.08 at n = 343 at x = 0.17 ✓. U − Z is at
  most +0.002 / +0.001 ✓.
- **The deductions** −log₁₀(1 − 𝔵^z) = 0.074 / 0.074 / 0.043 / 0.062 and 0.031 / 0.021 / 0.050 / 0.063 ✓. The excess of
  0.007 is that of x rounded to its grid (−log₁₀ 0.83 = 0.081) ✓.
- **The chapter lines cited** all point at the passages named.

**The incident.** Two level-six D* jobs re-ran without their settings after runZ.sh was edited.
- Their tagged records levelV_s1_6_-1.1_vZ_w5.json and levelV_s2_6_-1.1_vZ_w5.json were written at 18:44:41 and
  18:44:27. Those are the end times of the first runs in runs.done; the re-runs ended at 18:51.
- Both records hold `p22.on = True` with their own μ grids (3 × 10⁻⁶, 10⁻⁶, 3 × 10⁻⁷ and 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶) and
  the rule weight w = ½ (`nrule.w = 0.5`). Their targets −36.519 / −31.969 lie between G0v's and both changes' and
  equal the × 0 run to 0.002.
- The overwritten logs (18:51) lack the "n rule w 0.5" line and end at −37.28, so they are the junk runs.
- The Comparison cites no figure from those logs. The leads at D* come from the `_vZ3_w5` records and logs (19:12),
  which are valid.

**The program** (p22n/mkZ.py, levelZ.py; read).
- The first switch scales the numerators of 𝔩_D, 𝔩_J and [𝔩(𝔙₂)]_t by R22 = max over 𝔰_♭ and θ of sup k₃^ψ/sup k₃.
- k₃ is k₃^♮(μ) at level six (θ = 1, option (b), as G0v §G0v.5 states) and k₃^♮(ν) at level four. So x R22 ≥ 𝔵^ψ, with
  the denominators keeping x, as the Comparison says.
- The second switch scales x only in fx, by R22 at level six and by R22Q (k₃^ψ(ν)/k₃^♮(ν)) at level four.
- The docstring of mkZ.py still describes the coarse variant (P22F = 0, `Zc`), which no cited figure uses.

**What is not as written.**
- m2, P:490–491: G0v's 0.000 / +0.001 for L₀ = 0.3 is its level-four row.
  - Its `_vFKCz_z3` records exist only at N = 4.
  - At level six G0v ran L₀ = 0.1 only (`_vFKCz_z1`, queue qD1), giving 0.000 / 0.000.
- n2, P:371–372: "so S_M, 𝔯_M and ε_M" — as in §5.
- n4, P:328–329: the case where P-GRD21 is merged first. Both sections append a pointer to rem:tl5-hfj-what, and the
  Placement does not say where this pointer goes then.
- n5, P:359–361: the uses of ψ in 87 are more than the two named.
- n6, P:473–477: the level-four optima.
  - The optimum also moves at seed 1 D_A, already with the first change: θ 13/16 → 3/4, x 0.06 → 0.07, the split
    0.95 → 0.99.
  - At seed 2 D_A the pair 0.0019 / 0.01 is G0v's.
  - At seed 1 D*, 𝔰_♭ moves too (0.01 → 10⁻⁴).
  - At seed 2 D*, "as in G0v" does not hold: G0v's headline has μ = 10⁻⁵, inside the same grid. 3 × 10⁻⁶ is G0u's μ,
    and that of three of G0v's variants (§G0v.6).
- n7, P:501–503: "where the closing binds". The records give 𝔰_* binding at both cases, the closing 3.98 and 0.02 away.
- n8, P:511–513: at the optimum's 𝔰_♭ = 10⁻⁴ the next cap is 𝔰_♭/2 = 5.0 × 10⁻⁵ (record `sbh`), below 𝔰_θ = 5.9 × 10⁻⁵.
  So the figure there is +0.10, and +0.17 needs 𝔰_♭ ≥ 1.18 × 10⁻⁴, above the level-six grid.

**Not beyond what is proved.**
- "What was proved" (P:429–438) matches the chapter text.
- The recovery's own absorption, the thresholds, the count of the pairs and P-GRD21's (c), (d) are under "not drafted",
  each with what it needs.
- The assumption bullet carries "every supremum at one point" and limits the upper figures to these parameters. The
  computed and deduced figures are marked.

**On the report, not the file.**
- §1 calls the level-four 0.0033 / 0.0062 / 0.0011 / 0.0023 "the ratio 𝔵^ψ/𝔵^z at the optima". They are R(μ), the
  largest over θ and 𝔰_♭. At the level-four optima the ratio is 0.0021 / 0.0017 / 0.0005 / 0.0010 (θ = 3/4, 3/4, 3/4,
  7/8; record `p22.rec`). The Comparison labels them correctly.
- §1 (e) and §4 repeat "+0.17 ... where 𝔰_θ = 5.9 × 10⁻⁵ is next" (n8).

## 7. Form, the index ψ and the new names

- The form checks of §1 pass on the original and on the fixed copy.
- **The index ψ.** It does not occur in 87 after 87:3427.
  - The new names 𝔠^ψ, k₃^ψ, 𝔵^ψ, 𝔵^ψ_q, 𝔩_D^ψ, 𝔩_J^ψ, 𝔩^ψ, η_ψ, A_ψ, B_ψ, Y_ψ, S_F^ψ, 𝔯^ψ, ε^ψ, 𝔰_*^ψ, b̄^♮_g and
    𝔠^(H) occur nowhere in the chapters.
  - **I judge that none of the near-clashes confuses a reader, so no rename is proposed.**
    - **Ψ (upper case)** always carries a word subscript. ψ is always a superscript or subscript of a constant.
    - **The earlier ψ** are 5,700–9,000 lines before and in other sections: ψ_t of lem:tl5-dn-family, and the ones the
      writer did not list (n5). These are the warp-function index ψ ∈ {A, B} with h_ψ, M_ψ (87:866–915), ψ₁, ψ₂, the
      flow ψ_u, and the wave-gauge one-form ψ = div h − ½ d tr h (87:2044–2047).
- **𝔠^(H).** It sits beside the term 2𝔠(H)h of N(h) (87:4209, 87:5100), whose monomials are not exceptional, and the
  name could be read as "the count of 𝔠(H)h".
  - It is defined at once as the part of H₁D̂²h and H₂D̂²h, and no statement becomes false under the other reading.
  - So, by R-P-GRD20's standard (the local c, where "c′ = 0" became false), I propose no change. A rename to 𝔠^(E)
    ("exceptional"; it occurs nowhere, and has the same length) would be harmless if the coordinator prefers it.
- **b̄^♮_g** is defined as the background-only part of b^♮_g. It is clear.
- **Spots to watch, no finding.**
  - In lem:tl5-hfpsi-nl, b is both the letters on the background and τ₂(p) in Q(a, b). That is the precedent of
    87:5850–5883.
  - The writer renamed the background norm ν_m and the number of factors q′ to avoid ν = μ^θ and the point q. ✓
  - The proof-local e and e_ν (P:115, P:161) are defined at once. They stand beside e_o, e_i and e^(φ/2) elsewhere, but
    no formula of the section mixes them.
- **Placement.** After the last line of rem:tl5-hfj-what ("... for no background at 10 l5."), with the pointer line the
  Placement gives. ✓
- **Crosswalk rows.** 4-space-indented, tab-separated, each @PENDING:n at its {#label}. ✓

## 8. Findings

**m1 (minor), P:286–289 and P:294–295 (Remark), and P:402–405 (Comparison): the mechanism of the gain.**
- **The text.**
  - "A jet Ψ_(C′) or D̂Ψ_(C′) needs only μ^(−|C′|/2) 𝒥_g, and a second derivative of a word shorter than C only the bound
    of that word; so every factor except the exceptional second derivatives gains the factor μ^(1/2) against the bound
    used, in addition to μ^(b/2) and μ^((|C|−|J|)/2)."
  - "a factor of order o enters 𝔰_g^(m) with the weight μ^((o+2)/2), o ≤ |B| + 1, against μ^((|B|+4)/2); so the
    absorption of 𝔰_g^(m) carries 𝔵^ψ".
  - In the Comparison: "while its weight is μ^((o+2)/2) ≥ μ^((|B|+3)/2), with the same exception."
- **What is wrong.**
  - The gain "in addition to μ^(b/2)" exists because the factor carries at most |J| − b letters, and a non-exceptional
    second derivative at most |J| − b − 1 (lem:tl5-hfpsi-nl, P:106–110). The Remark omits that count. Its "a second
    derivative of a word shorter than C" holds of every second derivative, the exceptional ones included.
  - At a point, o ≤ |B| + 1 holds for every monomial. Against μ^((|B|+4)/2) it gives μ^(1/2) only in place of μ^(b/2)
    and μ^((|B|−|J|)/2), and on the exceptional monomials as well. So it does not reach 𝔵^ψ.
  - What lem:tl5-hfpsi-point uses (P:148–153) is o ≤ |J| − b + 1, except o = |J| − b + 2 in the exceptional monomials.
  - "With the same exception" is wrong for 87:5190–5192, whose count keeps no weights and where there is no exception.
- **Why it is minor.** The lemmas are right. The summaries describe a mechanism that would not give the constants proved
  (R-P-GRD12 m1).
- **Fix (applied).**
  - The first sentence of the Remark becomes: "The factor carries at most the |J| − b letters that the background
    factors leave, and a second derivative that does not carry all of them at most |J| − b − 1; a jet Ψ_(C′) or D̂Ψ_(C′)
    needs only μ^(−|C′|/2) 𝒥_g, and a second derivative only the bound of its own word; so every factor except the
    exceptional second derivatives gains the factor μ^(1/2) against the bound used, in addition to μ^(b/2) and
    μ^((|C|−|J|)/2)."
  - The second becomes: "... and a factor of order o enters 𝔰_g^(m) with the weight μ^((o+2)/2) against
    μ^((|B|+4)/2), with o ≤ |J| − b + 1 except in the exceptional monomials, where o = |J| − b + 2; so the absorption
    of 𝔰_g^(m) carries 𝔵^ψ ...".
  - The Comparison: "... while its weight is μ^((o+2)/2) ≥ μ^((|B|+3)/2); with μ^(b/2) and μ^((|B|−|J|)/2) kept, as at
    87:5888 and 87:6055, the bound used is o ≤ |J| − b + 1, except in the exceptional monomials, where o = |J| − b +
    2."

**m2 (minor), P:490–491, Comparison: the level of G0v's figure for the zeroth-order forms.**
- **The text.** "(L₀ = 0.3 on every face, a choice that thm:tl5-hfj already allows and that G0v §G0v.1 found worth
  0.000 / +0.001 on its headline; computed, level six, D_A)".
- **Why.**
  - G0v's row "on top of all three, L₀ = 0.1 / 0.3 (FKCz)" (G0v.md:193) stands in its level-four block. Its L₀ = 0.3
    runs (`_vFKCz_z3`) exist only at N = 4, and G0v.md:403 reads "+0.001 on all three" at level four.
  - At level six G0v ran L₀ = 0.1 only (queue qD1, `_vFKCz_z1`): −28.0056 against −28.0057, and −25.7622 against
    −25.7622, that is 0.000 / 0.000.
- **Fix (applied).** "... found worth 0.000 / +0.001 on its headline at level four, and 0.000 / 0.000 at level six,
  where it ran L₀ = 0.1 only (its records); computed, level six, D_A)".

**n1 (nit), P:18, the opening: X.**
- **The text.** "where X and P are the parts with 𝒥_g and with ϱ of the bounds of the shorter words".
- **Why.** X = (k₁^D 𝒟_g + (k₁^p − k₁^D + 2𝔵^z)𝒥_g)/(1 − 𝔵^z) (P:226).
- **Fix (applied).** "the parts with 𝒟_g and 𝒥_g and with ϱ". The paragraph re-wraps in the same ten lines.

**n2 (nit), P:195–196 (Definition) and P:371–372 (Comparison): ε_M.**
- **The text.** "and through them, for N = 4, 𝔨_rec^j, C_P^v, 𝔎, 𝔎^D, S_F, S_M, ε_M, 𝔯 and 𝔰_*"; and "𝔩^ψ(𝔙_Γ), 𝔩^ψ(𝔙₂)
  enter 𝔛^u_(2,t) and 𝔜^l_(1,t), so S_M, 𝔯_M and ε_M."
- **Why.** ε_M^u (87:6983) is formed from 𝔛′^u_(2,t), 𝔜″^u_(2,t), w_t and 𝔠^Mq₂, and holds neither an 𝔩 nor a factor of
  a bound at a point. So ε_M^ψ = ε_M^j, harmlessly; the other entries are right. (R-P-GRD20 n9 met the same constant.)
- **Fix (applied).** "S_F, S_M, 𝔯 and 𝔰_*", and "so S_M and 𝔯_M (ε_M^u holds neither)". The definition re-wraps in the
  same lines.

**n3 (nit), P:296–297, the Remark: option (a).**
- **The text.** "With option (a) the low quantities are bounded without weights, and that absorption is kept."
- **Why.**
  - With option (a) the smallness is bounded without weights (lem:tl5-hft-small (a)).
  - But 𝔰_P is bounded through C_P^♮ := C_(∞,μ)^(m_P), the weighted step of lem:tl5-hfs-linfty (87:5648, 5712). The
    argument of lem:tl5-hfpsi-point (a) covers that step too (deduced). The theorem's choice to keep these factors is
    valid; its stated reason is not exact.
- **Fix (applied).** "With option (a) the bound of 𝔰 at a point is formed without weights ([[lem:tl5-hft-small]] (a)),
  and the factors are kept, also in front of C_P^♮, C_(P,ϱ)^♮ and C_(P,0)^♮."

**n4 (nit), P:328–329, Placement: P-GRD21 merged first.**
- **Why.** P-GRD21 appends its own pointer to the same two lines of rem:tl5-hfj-what. If it is merged first, item 2's
  old text no longer ends the chapter, and the order of the two pointers is not stated.
- **Fix (applied).** "If P-GRD21 is merged first, its section comes before this one: the pointer line of item 2 then goes
  after P-GRD21's pointer line and the section after the last line of rem:tl5-hfchi-what, and these numbers shift by its
  count; nothing in either section refers to the other." The chapter's size in the same item is updated to the fixed
  copy (9,468 lines, 87:9166–9468).

**n5 (nit), P:359–361 and P:364–365, Comparison: the uses of ψ.**
- **The text.** "in 87 it occurs only at 87:207–3427 (the angle of the Chebyshev nodes, T_k(cos ψ), and the maps ψ_t of
  lem:tl5-dn-family)".
- **Why.** The range is right, but ψ also occurs in several other uses:
  - the warp functions ψ ∈ {A, B}, with h_ψ and M_ψ (87:866–915);
  - ψ₁, ψ₂ (87:1274–1286);
  - the flow ψ_u (87:1687–1696);
  - the one-form ψ := div h − ½ d tr h (87:2044–2047);
  - and ψ(t), ψ̂_t (87:3265–3359).
- **Fix (applied).** The parenthesis lists them. The near-clashes add "A_ψ, B_ψ beside M_ψ, h_ψ with ψ ∈ {A, B} at
  87:866".

**n6 (nit), P:473–477, Comparison: the level-four optima.**
- **The text.** "At seed 2 D_A the optimum moves (x 0.12, θ = 3/4, the pair 0.0019 / 0.01). ... the optimum moves at seed
  1 D* (x 0.17, θ = 3/4, the pair 0.0044 / 0.1, the split 0.99), and at seed 2 D* it is at the end of its μ grid
  (3 × 10⁻⁶), as in G0v;".
- **Why** (records `_vZ_w5`, `_vZ3_w5` against `g0v/_vFKC_w5`).
  - At seed 1 D_A the optimum moves too (θ 13/16 → 3/4, x 0.06 → 0.07, the split 0.95 → 0.99), already with the first
    change.
  - At seed 2 D_A the pair is G0v's.
  - At seed 1 D*, 𝔰_♭ moves from 0.01 to 10⁻⁴.
  - G0v's headline at seed 2 D* has μ = 10⁻⁵, inside the same grid (G0v.md:139–146). 3 × 10⁻⁶ is G0u's μ.
- **Fix (applied).**
  - "The optimum moves from G0v's at seed 1 D_A (θ = 3/4, x 0.07, the split 0.99; with the first change alone too) and
    at seed 2 D_A (x 0.12, θ = 3/4, the split 0.99; the pair 0.0019 / 0.01 is G0v's)."
  - "... the optimum moves at seed 1 D* (x 0.17, θ = 3/4, the pair 0.0044 / 0.1, 𝔰_♭ = 10⁻⁴, the split 0.99), and at
    seed 2 D* to the end of its μ grid (3 × 10⁻⁶, G0u's μ; G0v's is 10⁻⁵, inside the same grid), with 𝔰_♭ = 0.01, θ =
    7/8 and the split 0.95;".

**n7 (nit), P:501–503, Comparison: what binds where the recovery's absorption was priced.**
- **The text.** "+0.000 at level six seed 1 D_A and at level four seed 2 D_A, where the closing binds."
- **Why.** The `_vZ23_w5` records give 𝔰_* binding at both cases, the closing 3.98 and 0.02 away.
- **Fix (applied).** "..., where 𝔰_* binds, the closing 3.98 and 0.02 away."

**n8 (nit), P:511–513, Comparison: the next cap of the threshold.**
- **The text.** "Its next caps are 𝔰_θ, c_* κ_m/2 = 1.9 × 10⁻³ and 𝔰_♭/2, ...; deduced, at seed 1 D_A at the pair of the
  optimum, at most log₁₀(5.9/3.98) = +0.17."
- **Why.**
  - 𝔰₁^v ≤ 𝔰₀/2 ≤ 𝔰_♭/2. At the optimum's 𝔰_♭ = 10⁻⁴ that is 5.0 × 10⁻⁵ (record `sbh`), below 𝔰_θ = 5.9 × 10⁻⁵ (`capv`).
  - So the figure at that 𝔰_♭ is log₁₀(5.0/3.98) = +0.10. +0.17 needs 𝔰_♭ ≥ 1.18 × 10⁻⁴, which is above the level-six
    grid (10⁻⁴, 10⁻⁶, 10⁻⁸) and costs counts.
  - "+0.17" remains an upper figure at the pair. The report calls this the largest lever left, so the order matters.
- **Fix (applied).** "Its next caps are 𝔰_♭/2 (5.0 × 10⁻⁵ at the optimum's 𝔰_♭ = 10⁻⁴), 𝔰_θ and c_* κ_m/2 = 1.9 × 10⁻³
  (computed), the pair (ϑ₁, ϑ₂) costing η and the rates and 𝔰_♭ the counts; deduced, at seed 1 D_A at the pair of the
  optimum, at most log₁₀(5.0/3.98) = +0.10 at that 𝔰_♭, and log₁₀(5.9/3.98) = +0.17 with 𝔰_♭ ≥ 1.18 × 10⁻⁴, above the
  level-six grid of 𝔰_♭ (10⁻⁴, 10⁻⁶, 10⁻⁸)."

## 9. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd22/P-GRD22.fixed.md

- md5 d2a98741ab5e293d92534c719d6e846f, 545 lines. Its parts are:
  - the chapter text, P:1–303, with P:304 blank (14 labels);
  - the Placement, P:305–333;
  - the Comparison, P:335–528;
  - the crosswalk rows, P:530–545.
- **How it was made.**
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd22/tools/fix22.py
  applies the fixes to fresh copies of the writer's sources, in
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rpgrd22/fixbuild/.
  - Each old text occurs exactly once.
  - The chapter text is edited in src.md and re-wrapped by the writer's wrap.py and pad.py.
  - The Comparison is edited in rest.md, each old text matched across its line breaks. It is re-wrapped by the writer's
    reflow.py, which is idempotent on the result.
  - The Placement paragraph is re-wrapped at 120 by fix22.py.
  - build.py rebuilds the file with the rows at their labels.
- **Re-merged in a fresh tree** (`git archive 91d9a9ec`), it passes every check:
  - item 2 is found at 87:9162, and the pointer line has 116 characters (105 resolved);
  - the chapter becomes 9468 lines, its lines 9166–9468 are P:1–303, and its lines 1–9163 are unchanged;
  - lint: 0 hits, 5408 labels;
  - check: 0 problems;
  - `[] 0`;
  - 0 of 5394 existing numbers change, and the 14 added have the same numbers as before;
  - chapter-text lines are at most 120 characters, also resolved, and the notes at most 121 apart from the rows;
  - no forbidden line start in the chapter text, and no file or program name and no code there;
  - the 14 rows are in order, ASCII, 4 tab-separated columns.
- **Crosswalk lines that moved: none.**
  - The opening (n1) and the Definition (n2) re-wrap within their lines.
  - The Remark (m1, n3) grows by three lines after its label.
  - So every label keeps its line: 1, 29, 36, 78, 84, 96, 127, 174, 205, 207, 213, 257, 264, 283. The rows are
    regenerated and are byte-identical to the writer's.
  - The file grows by 14 lines: 3 in the chapter text and 11 in the notes.
- The repository was not touched, and nothing was committed. I started no run of the writer's program, and read its
  records only. scratchpad/p22n/, scratchpad/g0v/ and scratchpad/bsolv/ (PID 15912) were not touched.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 2 minor, 8 nits. All of them are applied in the fixed copy, md5
d2a98741ab5e293d92534c719d6e846f, and checked.
- **The sharpening is real.**
  - The old steps (87:5569–5572, 5882–5887, 6037–6041) apply the exceptional case's weight to every monomial.
  - Every monomial class of the second expansion, except the leading second derivatives of H₁D̂²h and H₂D̂²h with all
    other factors letterless, has μ^(1/2) to spare beside μ^(b/2) and μ^((|C|−|J|)/2).
  - The couplings' terms H^(αβ)D̂_αD̂_βΨ_J are kept at count 1.
  - 𝔠^(H) is exactly the exceptional part (brute force), and 𝔵^ψ/𝔵^z = 1.02–1.18 μ^(1/2) at the level-six optima
    (records).
- **lem:tl5-hfpsi-count, lem:tl5-hfpsi-nl and lem:tl5-hfpsi-point are correct.** The part with ϱ keeps 𝔵^z, the
  denominators 1 − 𝔵^z keep theirs, and no absorption is changed by the new numerators. The level-four argument with t
  carries 𝔵^ψ_q ≤ 𝔵^z.
- **The definition and both theorems are correct and complete, and the containment holds:** each new constant is at most
  the old, η_ψ ≥ η_j, A_ψ ≤ A_j, B_ψ ≤ B_j, Y_ψ ≤ Y_j and 𝔰_*^ψ ≤ 𝔰_*^j, with equality at 𝔵^z.
- **The summaries** state the mechanism as proved after m1, n1 and n3. With option (a) the section is conservative.
- **The Comparison.** Its figures are reproduced from valid records, the incident included. After m2 and n6–n8 its
  citations and statements about the records are exact.
