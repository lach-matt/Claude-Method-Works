### 4.4 The differences, one by one

Mode E leaves no difference above rounding in any case (§4.3). Every difference below appears only when one of the
evaluator's choices is replaced by the text's, and each is signed (positive: the evaluator is above), sized and
attributed.

**(a) 𝔤₁ in C_P⁰ and C_(P,0)⁰. Attributed to the evaluator; the evaluator is above the text.**
- The text: C_P⁰ := max(𝔤₁C_S^h, C_S^f) and C_(P,0)⁰ := max(𝔤₁C_(0,0)^h, C_(0,0)) (7968–7969), with 𝔤₁ := 1 + 2𝔰_♭
  (5623) at the case's 𝔰_♭: 1.0006, 1.0002, 1.002 and 1.0002 in the four cases.
- The evaluator: `G1X = 1 + 2*max(SBLIST)` = 1.02 (levelM_dz 1378), formed once per μ outside the loop over 𝔰_♭ and used
  in `CP0v` and `CP00v` (1732). Its 𝔨_B uses the loop's own 𝔤₁ (2106–2108), so only the zeroth-order entries carry 1.02.
- The size is exactly G1X/𝔤₁ − 1 wherever 𝔤₁C_S^h is the larger branch, and at every node of every case it is:
  +1.939 %, +1.980 %, +1.796 % and [[2D*]] on C_P⁰ and C_(P,0)⁰.
- It passes unchanged to every product whose maximum takes the C_P⁰ branch at a node: C_P^v, C_(P,0)^v, C_P′, 𝔎, 𝔎₀,
  𝔎′, 𝔎^D, 𝔎^D₀, 𝔎^ℵ, 𝔞_o, 𝔞_i and the η₀ coefficients 𝔟_o, 𝔟_i. C_(P,ϱ)^v, 𝔎_ϱ, 𝔎^D_ϱ and the ϱ coefficients do not
  contain C_P⁰ and do not move.
- At the suprema, which are what the closing reads, it moves 𝔎^ℵ, 𝔞_o and 𝔞_i by +0.0047 to +0.0066 decades, 𝔎′ by
  +0.0083 at (1, D_A) only, and C_P⁰ itself by +0.0077 to +0.0085. The suprema of C_P^v, 𝔎 and 𝔎^D do not move: there
  the C₁ or 𝔨_rec branch is the larger.
- On the triples of P3 only 𝔰_P⁰ moves at its supremum (by the factor 𝔤₁/G1X), and 𝔓′'s first entry at (1, D_A).
- **Consequence.** The evaluator's figures are upper bounds of the text's on this count, so nothing it printed is
  undercut. A proved run with the text's 𝔤₁ gains up to 0.0085 decades on C_P⁰ and up to 0.0066 on 𝔞_o and 𝔞_i.

**(b) 𝔵^ψ in 𝔨_A. Attributed to the evaluator; the evaluator is above the text.**
- The text: 𝔵^ψ of eq:tl5-hfpsi-x (9465), formed with the case's 𝔰_♭ and 𝔰₁^v; it enters 𝔨_A as
  (k₁^μ + 2𝔵^ψ)/(1 − 𝔵^ψ) (6578–6579 with index Θ, 9827–9829).
- The evaluator: x·R22, where R22 is the largest of the record's ratios over the run's grid of (𝔰_♭, θ) at the case's
  μ. The choice is one point of that grid, so x·R22 is at least x times the ratio at the choice.
- At the choice the ratio gives 𝔵^ψ = 3.38 × 10⁻⁴, 4.29 × 10⁻⁴, 3.25 × 10⁻⁴ and [[2D*]], against x·R22 =
  6.60 × 10⁻⁴, 1.54 × 10⁻³, 7.28 × 10⁻⁴ and [[2D*]].
- Mode R: 𝔨_A moves by +0.056 to +0.060 %, +0.19 to +0.21 %, +0.058 to +0.076 % and [[2D*]]; its supremum by +0.00024,
  +0.00082, +0.00025 and [[2D*]] decades.
- No product supremum moves. 𝔎, 𝔎′ and 𝔎^ℵ do not move at any node: there C_P^v𝔨_B, resp. C_P′𝔨_B, is the larger
  branch. At (1, D*) 𝔎₀, 𝔎^D₀ and the η₀ coefficients move at some nodes, by up to +6.4 × 10⁻⁴ relative, below their
  suprema. [[2D*]]
- **Consequence.** The text's 𝔨_A is the smaller; on the products read at the suprema the choice costs nothing.

**(c) 𝔵^ψ_q in the factor (1 − 𝔵^ψ_q)⁻¹. Bounded, not measured.**
- The evaluator's record keeps the ratio behind 𝔵^ψ_q (R22Q, the P22T3 branch) only as its maximum over the run, not per
  (𝔰_♭, θ). So mode R cannot put the text's value at the choice in its place.
- Bound: the factor lies between 1 and 1/(1 − x·R22Q), so replacing x·R22Q by any value in [0, x·R22Q] moves it, and
  every product it multiplies, by at most log₁₀(1/(1 − x·R22Q)): 0.00505, 0.00842, 0.00971 and [[2D*]] decades, with
  the evaluator above.
- Attributed to the evaluator if the value at the choice is smaller, which (b) makes likely but does not prove.

**(d) What is not a difference.**
- The second replacement of index ℵ (𝔎^ℵ in place of 𝔎^D wherever it enters, 11969–11972) is made by the evaluator
  too: after its P27 block the array `KD` that 𝔞_o and 𝔞_i read is `KDn_`, its 𝔎^ℵ, exactly (`KD = KDn_` in §4.3), and
  𝔞_o recomputed from the dumped C_P^v, 𝔎^ℵ, 𝔣₀ and 𝔣₂^o equals the dumped `e['ao']` exactly (`ao` recheck 0). WPP
  forms 𝔎^D (from `KDf`) and 𝔎^ℵ separately and reproduces both.
- The three reading points of §1.2 (𝔨_B as max(𝔷, 𝔤₁) in 𝔎′ and 𝔎^ℵ; 𝔮^Ξ for 𝔮; the triples as coefficients) are
  read the same way by the evaluator, so mode E cannot test them. They are stated as readings, not as checks.

## 6. What is left

1. **The proved inputs.** Every output here is labelled with its base's label, and on the evaluator's arrays that label
   is FLOAT. The products become bounds when their inputs are bounds:
   - the letters Λ_k, Λ^R_k and the couplings ℋ_m, from WP-D;
   - k₁^μ, C₁, C_(1,ϱ), C_(1,0), 𝔨_rec, 𝔨_rec^ϱ, 𝔨_rec^0 and k₂ with index ℵ, from WPF;
   - C_P⁰ and C_(P,0)⁰ per cell, from PORT-B's item 4, or C_S^h, C_S^f, C_(0,0)^h and C_(0,0) in text mode;
   - 𝔷, from PORT-B (G1); 𝔵^ψ and 𝔵^ψ_q per case, from WP-H with WP-D's k₃.

   The provider takes each through SLAB-G's interface and needs no change when they arrive.
2. **The rate factors 𝔣₀, 𝔣₁, 𝔣₂^o and 𝔣₂^i are not built** (§1.3). They are letter-free given ϰ₀, |T|, ‖𝒞_(·0)‖,
   z̲ and c. PORT-B encloses ϰ₀ per order-1 cell. What remains is the branch of 𝔣₂ (c/z̲² + 1/z̲ ≤ 2, 6397–6399) and the
   transcription. The evaluator's three later branches of 𝔣₂ (levelM_dz 661–698) are its own and would need a
   transcription of their own if a proved run is to use them.
3. **A decision for the closing: 𝔤₁ in C_P⁰.** The text's 𝔤₁ gives the smaller C_P⁰ (§4.4 (a)). A proved run should use
   it; the evaluator's 1.02 stays an upper bound and is not an error.
4. **The per-choice ratio behind 𝔵^ψ_q** is not in the evaluator's record (§4.4 (c)). Recording it would turn the bound
   of (c) into a measurement.
5. **The cost of the proved S_F is one build per refinement** (§5). Each of SLAB-G's refinements asks for the children of
   one cell, so each pays the fixed cost of a build. Batching refinements across slabs, or a cheaper count path for small
   batches, would cut it. Neither is built.
6. **The 𝔤's are offered but unused.** `gJs`, `grt`, `grq`, `grql` and `grhol` are provider names; SLAB-G's S_F and 𝔯_w
   do not take them. They enter the minimum of ε_(w,q) (7418–7419), which SLAB-G built but did not validate. If its ε
   asks for them, the store must keep them, and its builds are then full, not lean (the cost is in §5).
7. **SLAB-G's 𝔯, ε and ε_M** are not validated against the evaluator (SLAB-G §6). The end-to-end run here covers S_F
   and 𝔯_w only.
