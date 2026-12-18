# R2-S: second reading of batch S

- **Brief:** S/fullread/BRIEF-RR2.md, md5 aa9d85e75675496d48db9b5e0c1b4ddc.
- **Unit in this batch:** RR44 (Chapter 51, P/chapters/81-class-system.md, lines 1–1291).
- **Source read:** P/chapters/81-class-system.md, md5 71e1dd94224011717ea238b377a534eb (the md5 the referee read).
  Read in full: lines 370–1291 (sec:class-kato to the end of the unit), and lines 262–284 (the setting of the
  augmented system). Searched across P/chapters/ for every use of lem:class-kato-history, lem:class-mixed-product,
  thm:class-kato-memory, C_E, C_E′, C_X and S_A, and read the uses in 83-localised-data.md (l. 3555–3600, 3640–3665)
  and 82-vlasov.md (l. 990–1048). P/STYLE.md read whole. Nothing under P/notes/, P/proofs/, P/pipeline/, P/STATUS.md
  or P/OPEN-WORK.md was read.
- **Referee's files:** RR44/FINDINGS.md (md5 c6e9d4c69358fadfad6f6badbe869fc2), RR44/patches.json
  (md5 ef936b90fe38722b92029765c39e8caa, 14 entries), RR44/checks/c1_algebra.py, c2_numeric.py, c3_patches.py.
- **Time:** started Fri Dec 18 07:24:26 UTC 2026; review written from 07:44 UTC (by `date -u`).

## RR44 — CONFIRMED WITH CHANGES

patches.final.json keeps 12 of the referee's 14 entries unchanged, drops one (the first RR44n4 entry) and corrects
one (the second RR44n4 entry). All four m findings and n1–n3 stand. n4 stands as a finding, but its first patch
would break Step 6, which still uses the name it removes.

### Per-finding verdicts

**RR44m1 (m) — CONFIRMED.**

- 81:933–934 asserts uniqueness among all w ∈ C(J_+; L²) with ∂_t w ∈ C(J_+; L²). The proof (81:954) cites
  lem:class-kato-linear (a), which at 81:477 needs "w ∈ C¹([0, T]; L²) with w(t) ∈ H¹ for every t".
- Step (5) of that proof (81:550–552) uses w(t) ∈ H¹: it needs ⟨𝐀^j w, w⟩ ∈ W^(1,1) to integrate ∂_j⟨𝐀^j w, w⟩ to 0.
  The class in the statement does not give H¹. 𝐀^j ∂_j w ∈ L² does not control ∂w, and in part (d) the matrices A^j
  have zero blocks.
- The wider claim is true by Friedrichs' lemma: 𝐀^j(t, ·) is Lipschitz in x, since v(t) ∈ H^s ⊂ W^(1,∞). The paper
  does not prove it.
- Every use lies inside the narrowed class, and I checked each one.
  - 81:1008 (the split step) and 81:1024–1026 (the iterates of (a)).
  - 81:1028: w := u^(n+1) − u_*, with u^(n+1) ∈ 𝒳^s and u_* ∈ 𝒳^(s+1), so w(t) ∈ H^s.
  - 81:1056: z = u − u_* in (b), with u ∈ 𝒫 ⊂ 𝒳^s.
  - 81:1064–1066: (c).
  - 81:1094 and 81:1110: these appeal only to the construction.
  - Every existence statement of the lemma gives w(t) ∈ H^s: on J by its proof, and on J_− because a member of 𝒳^s
    takes values in H^s at every time (81:888–889).
  - No other chapter cites the lemma.
- **Grade.** Literally this is "a statement stronger than what is proved", which BRIEF-RR grades M. The referee's m is
  right in substance. One clause closes the gap, either the restriction in the patch or a citation of Friedrichs'
  lemma. No result needs the wider class.
- **Patch:** correct and complete.

**RR44m2 (m) — CONFIRMED.**

- **Hypothesis and uses.** lem:class-mixed-product (b) has 0 ≤ a ≤ s − 1 (81:911). The two uses named need a = s,
  because the space-time norm H^s([t1, t]) contains ∂_t^s:
  - 81:1028–1029: ∂_t^s[A^μ(u^n)] times ∂_μ u_*.
  - 81:1052–1053: ∂_t^s of A^μ(u) − A^μ(u_*) = Ψ^μ(u, u_*) z, with Ψ^μ := ∫_0^1 ∂_u A^μ(u_* + ηz) dη, applied to the
    pair (u, u_*) ∈ 𝒳^s.
  - The other uses have a ≤ s − 1: 81:959 (a ≤ j − 1 ≤ s − 1) and 81:1032 (i ≤ s − 1, at the single time t1).
  - No other chapter cites the lemma.
- **The proof covers a = s.** I checked the proof (81:924–929) line by line.
  - The l = 1 term with a1 = s is a bounded multiplier times ∂_t^s v(t). This lies in L² with norm at most 𝔐 for
    almost every t, since ⟦·⟧ takes an ess sup.
  - For l ≥ 2 every a_i ≤ s − 1. Applying (a) l − 1 times with the partial targets s − (a_1 + … + a_k) needs only
    targets ≥ 0, and each step has σ1 + σ2 − σ = s > d/2. My own check confirms this over all 967 compositions for
    s = 2…8 and a ≤ s.
  - So the clause "s − a ≥ 1" is not used, and "s − a ≥ 0" is what the iteration needs.
  - The multiplier statement holds for every t.
- **"Almost every t" suffices at both uses.** Both bound norms of H^s(J), which are L² integrals in t of
  pointwise-in-time quantities, so a bound at almost every t integrates to the same result. At 81:1052–1053 the bound
  stays linear in z: the term ∂_t^s[Ψ] z is at most C(𝔐) ‖z(t)‖_(L^∞) ≤ C ‖z(t)‖_(H^(s−1)) at almost every t.
  Integrated, this is at most C ‖z‖_(H^s([τ1,τ])).
- **Grade.** Literally "a result used outside its hypotheses" (M in BRIEF-RR). It is m in substance, because the
  extension is a change to one clause.
- **Patch:** both entries are correct. One optional tidy, not patched: the two uses say "at each time" (81:1028,
  81:1053), where "at almost every time" would now match the lemma. It changes nothing, since only integrals in t are
  used.

**RR44m3 (m) — CONFIRMED.**

- **The identity.**
  - From A(u)∂u = F(u) and A(u_*)∂u_* = F(u_*) + R: A(u)∂z = F(u) − F(u_*) − R − (A(u) − A(u_*))∂u_*.
  - That right side is f_z as defined at 81:1052. So f_z = A^μ(u)∂_μ z, and "f_z + R = …" at 81:1054 is off by R.
  - The identity holds on [τ1 − m, τ1], because τ1 ≥ 0 and both equations hold on [−m, T_m).
- **The bound that follows.** The bound ‖∂_t^i f_z(τ1)‖ ≤ C X(τ1) follows as in (a) at 81:1031–1032. The value at τ1
  is the limit of a continuous function, so it is bounded by the ess sup of the Leibniz expansion over
  [τ1 − m, τ1].
- **R in the estimate.** R still enters the display at 81:1058 through ‖f_z‖_(H^s([τ1,τ])) in (i) and (iii). The
  display and every conclusion of (b) and (c) are unchanged.
- **Patch:** correct. Dropping "by [[eq:class-trace]] for R" removes nothing that is needed.

**RR44m4 (m) — CONFIRMED.**

- **The constant.** From 81:1110–1112 and ⟦w′ − u′_*⟧ ≤ B(ηρ + X), with X := T^(1/2)(T + m)^(1/2) and B ≥ 1:
  ⟦w − u_*⟧_(s,J) ≤ ηρ + (1 + (1 + T)|Π|) B (ηρ + X) ≤ (2 + (1 + T)|Π|) B (ηρ + X). The printed (2 + |Π|)B drops the
  factor T. T* ≤ m is the only restriction on T (81:983), so T need not be small against 1/|Π|.
- **The repaired constant, proved exactly.**
  - Put B̃ := (2 + (1 + m)|Π|)B, η := 1/(4B̃) and B̃X ≤ ρ/4.
  - The bound 2ηρ + (1 + (1 + T)|Π|)B(ηρ + X) increases in T, so its worst case is T = m.
  - At T = m it equals ρ − ρ(B̃ + B − 1)/(2B̃) ≤ ρ/2. This is exact in sympy.
  - Control: with the printed constant, B = 1, |Π| = 1, m = 100, ρ = 1000 and T = 47, the bound is 25000/3 > ρ.
- **The referee's own computation.** I reproduced it: T* = 47.183 and a bound of 8363.8.
- **Downstream.** B appears only here. The statement of (d) lets the constants depend on |Π|, and (a)'s constants
  already depend on m. The only other chapter that uses (d), 83:3563–3580 and 83:3654–3660, uses the statement only.
  No result changes.
- **Patch:** correct. "(as T ≤ T* ≤ m)" is the needed justification.

**RR44n1 (n) — CONFIRMED.**

- d/dt u(b − (t − b)/l) = −(1/l) u′(…). So the j-th derivative carries (−1/l)^j, which is what makes
  Σ_l c_l (−1/l)^i = 1 (81:900) match the derivatives.
- The bound C_E = Σ|c_l| is unchanged, since |(−1/l)^j| ≤ 1.
- **Patch:** correct, and it changes nothing else.

**RR44n2 (n) — CONFIRMED.**

- **The clash.** C_E is the bound of the spatial extensions E_t in thm:class-kato (b) (ii) (81:589–593, 658–659).
  It is used again at 81:747 and 81:1227, and in 82:1231–1242 and 83:498–515. The same name is used for Σ|c_l| at
  81:903 and 81:1022–1023, and at 81:1108 ("C_𝒞 in place of C_E", which refers to (a)'s u^0).
- **The patch.**
  - It renames exactly the five time-extension sites. Every C_E left (81:589, 590, 593, 658, 659, 747, 1227) is the
    spatial one.
  - No other chapter refers to the time-extension constant by name: 83:3573 writes "⟦u^0⟧_k ≤ C ⟦h⟧_k".
- **One note, no change.** 83:3575 and 83:3588 already use C_X, defined there for the bound of the Stein extension
  X_b, in the same proof that applies (d). Each is defined where it is used, so nothing breaks. If the coordinator
  prefers no shared name, the time-extension constant could take another letter.
- **Patch:** correct as is.

**RR44n3 (n) — CONFIRMED.**

- m is the memory at 81:979 and the dimension of u at 81:1005.
- The patch "u = (u_0, u′) with u_0 ∈ R^(m_0)" is correct and loses nothing: I in diag(I, A′^0) is the m_0 × m_0
  identity.
- The clash with 81:384 remains, as the referee says.

**RR44n4 (n) — MODIFIED.**

- **The finding stands.** At 81:1165 the differences are named U and then "∂^i ů" is subtracted from them.
- **The first patch is wrong.** The referee says "The U of line 1133 is not used again", and that is false. Step 6
  uses it:
  - 81:1198: "P_A(δΘ_A) = ζ_A (S_A(U) − S_A(ů)) − …".
  - 81:1201: "∂^α(ζ_A (S_A(U) − S_A(ů)))".
  - Here S_A(U) is S_A evaluated at the solution (g, p_A, Θ_A, q_A), "a smooth function of (g, dg, p_B, Θ_A, q_B)"
    (81:1200).
- **The two patches together would break Step 6.** The first removes "U =" at 81:1133. The second makes Step 1 define
  U := (w, ∂w, δp_A, δΘ_A, δq_A). Step 6 would then evaluate S_A at the differences.
- **Repair in patches.final.json.**
  - Drop the first entry, so 81:1133 keeps "U = (g, p_A, Θ_A, q_A)".
  - Replace the second entry's new text by "‖∂^i V‖_(L^∞) ≤ C 𝒩_k for the first-order differences V := (w, ∂w,
    δp_A, δΘ_A, δq_A)". V is not used anywhere in 81:1131–1291.
- **Residual, left as it stands.** Step 9 (81:1215) redefines U := the differences and uses it at 81:1218 and 1227.
  The redefinition is explicit. It is also referred to from the RR45 range ("the unknowns U of that Step 9",
  81:2395, 2400, 2439–2448), so renaming it would reach outside this unit. I flag it to RR45's second reader.

### My own findings

**RR44-r2-n1 (n): S_A names two different objects.**

- **The two meanings.**
  - Closed G-invariant sets S_A ⊂ Σ_τ0: 81:269, (H2) at 81:1153, 81:1157, 1176, 1265–1267 and 1285.
  - The right side of the Raychaudhuri equation in (Aug3), "S_A := −(Θ_A − κ_A1 − κ_A2)² − …": 81:278, 281, 283,
    292, 319 and 1195–1201.
- **Where they meet.**
  - 81:269 and 81:281 introduce the two meanings twelve lines apart.
  - The proof of thm:class-stability-off-axes uses the sets in Step 3 (81:1176) and the function in Step 6
    (81:1195–1201).
  - 82-vlasov.md repeats the clash: compact sets S_A at 82:990–1012 and the function "S_A as in [[eq:class-aug3]]"
    at 82:1023–1028.
- **Effect.** The context always tells which is meant: the function appears as S_A(·) or beside ζ_A. No conclusion
  changes.
- **REPAIR NEEDED, notation only.** Rename the sets, for instance to 𝒮_A, at every set site in 81 and 82, and check
  83's 14 uses. This is a rename over about twenty sites in two or three chapters, not a local patch, so it is left
  out of patches.final.json. I am certain of the clash. The choice of the new name is the coordinator's.

**Nothing else found** in the twenty lines around 81:911, 933, 1054 and 1112, or in the statements those findings
cite: lem:class-kato-linear (a) and its step (5), lem:class-mixed-product (a), eq:class-trace, the extension E_b, and
thm:class-kato-memory (a)–(d). I re-derived the following:

- the contraction and limit of (a);
- the recursion of (b);
- the induction M_(i+1) = 2B′(M_i + δ) of (c);
- the higher-norm induction of (c);
- the j = 0 and j ≥ 1 bounds of the split step in (d);
- the exponent choice in the proof of (a) of lem:class-mixed-product, where 1/p > 0 holds strictly because α + β > d/2.

One remark that is not a finding: the extension uses N = σ + 1 conditions, where N = σ already matches the
derivatives up to order σ − 1. This is harmless.

### Patch checks

- **Each entry, for both patches.json (14) and patches.final.json (13):**
  - its old text occurs exactly once in the original chapter;
  - every new line, and every resulting line, is at most 120 characters (the maximum is 120);
  - no backticks, code or file names;
  - no new text carries a [[label]] reference. The m3 entry removes one, [[eq:class-trace]], whose label remains
    defined and cited elsewhere.
- **The build tools.** Both sets were applied to temporary copies of P/ (assemble.py, lint.py, OUTLINE.md, PAPER.md,
  STYLE.md, chapters/) under S/fullread/R2-S/RR44/.
  - P/assemble.py --check gave exit 0, "labels 5511, computations cited 0, problems 0" for the unpatched copy and for
    both patched copies.
  - P/lint.py --chapters gave exit 0, "62 file(s), 5511 label(s) defined, 0 hit(s)" for all three.
  - P itself was not touched, and plain assemble.py was never run.

### The referee's checks

All three were run with python 3.13.18, sympy 1.14.0 and mpmath 1.3.0, at nice 19 under the brief's limits.

- **c1_algebra.py: all blocks OK (58 s).**
  - Block 5 builds E_b from the Vandermonde solution and asserts that the derivatives match at b for N = 1…5. It
    would fail with the nodes +1/l, so it does test the sign. It prints the first derivative, −(1/l)u′, which is the
    evidence for n1.
  - Block 6 tests the exponent choice of lem:class-mixed-product (a) and can fail. It does not bear on m2, which is
    a reasoning matter.
- **c2_numeric.py: all blocks OK (92 s).**
  - Block 6 (m3) checks the f_z identity with noncommuting symbols. It is trivial but can fail.
  - Block 7 (m4) fails, as it should, for the printed constant, and passes for the repaired one on a 54-point grid.
    The grid is only corroboration; my exact argument above covers all parameters.
  - Blocks 1–5 check statements outside the findings.
- **c3_patches.py: OK.** The patch file it regenerated is byte-identical to RR44/patches.json. It checks that each
  old text is unique and the line lengths. It cannot see a use of a renamed symbol elsewhere, which is how the first
  n4 entry got through.
- **m1 has no computational check.** None is possible; the finding is about the class in which uniqueness is proved.

### My own scripts (S/fullread/R2-S/tools/)

- **apply_patches.py** (md5 539ace62642f9a086061526a1da4f97d): applies a patch file to a copy and checks
  uniqueness, line lengths, code and file names, and labels.
- **rr44_final.py** (md5 dd1cdf3a0b2ea9249632f1ea07dd9c2e): builds patches.final.json from patches.json.
- **rr44_checks.py** (md5 5a739077722d0724feb59a290c1653c9), sympy, all OK:
  - the m4 bound, exact and symbolic, with the control;
  - the m2 exponent bookkeeping at a ≤ s;
  - the m3 identity.

### Output

- S/fullread/RR44/patches.final.json, md5 8ab9f56128a204fc285ab55a2ec464f1, 13 entries:
  - RR44m1, RR44m2 ×2, RR44m3, RR44m4, RR44n1, RR44n2 ×5 and RR44n3, unchanged;
  - RR44n4 ×1, corrected to V as above.
