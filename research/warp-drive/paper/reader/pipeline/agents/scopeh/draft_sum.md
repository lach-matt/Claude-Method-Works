**Summary.**
- **Level six: what is wasted in the zeroth-order step of h (deduced).** C_P⁰ is 𝔤₁ C_S^(h,j) at every point, and
  C_S^(h,j) takes its second way at every point (record). The second way bounds the rotation words by
  |ℒ_ZΨ|² ≤ 𝔷²(|D̂Ψ|² + |Ψ|²), summed as 6 max, with |D̂Ψ|² ≤ 𝔨₂′ P₁. Four things are lost:
  - a full gradient where only the leaf gradient enters: 𝔨₂′/𝔨_∥ = 50(c + κ′) = 19–25;
  - six times the largest |Z|² where the leaf eigenvalue λ_max(M) suffices (Σ K_ab ⊗ K_ab = γ₀⁻¹, lem:tl5-hf-fields (a));
  - a Cauchy–Schwarz that puts the zeroth-order part on the gradient's weight;
  - sums where maxima suffice.

  A third way, Z1, removes all four. At the supremum point the class falls from 0.974 to 0.394, and over all nodes the
  integrand falls by 0.11–0.39 decade (computed). 𝔨_γ is already in both ways. 𝔨_dir and the direction-resolved
  recovery cannot enter a step with no second derivative; their leaf counterpart λ_max(M) 𝔨_∥ enters instead.
- **Level six, price (computed).** Z1 pays exactly C_P⁰'s lead in all four cases: **+0.209 / +0.134 / +0.065 /
  +0.029**. C_P⁰ falls 0.35–0.45 decade. Afterwards the entry 𝔐^(2) binds, leading C_P⁰ by 0.140 / 0.247 (D_A) and
  C₁ by 0.307 / 0.358 (D\*).
- **Level four: what bounds S_M (record), and what is wasted (deduced).** S_M is the Hölder products 𝔛𝔜 of
  lem:tl5-hfs-mixed, each factor converted to the energy with 𝔨₂, which is the zeroth-order weight plus the full
  first-order one (∝ 1/κ′). Three levers:
  - 𝔜_(2,t) needs only the column D̂_(∂_γ)Ψ_B (𝔨_γ ≈ 1.03), against a different energy from its zeroth-order part, so
    the larger of the two parts with a free weight (SMR);
  - route B for the first-derivative factors (SMR);
  - the column step for the second part of 𝔜^l_(1,t), by lem:tl5-hfpi-words for the 49 words 𝔙₂ (YCOL).

  **𝔛^u_(1,t) and 𝔛^u_(2,t) cannot take the column step.** They are leaf suprema in the (2, ∞) norm, with no transport
  along ∂_γ; they take route B only.
- **Level four, price (computed).** ZS (Z1 with the three levers): **+0.384 / +0.304 / +0.117 / +0.036**. S_M falls
  0.53–0.87 decade and S_F becomes the larger part. Afterwards the closing binds in D_A (𝔰_\* 0.018 / 0.027 away) and
  𝔰_\* binds in D\* (𝔨_rec leads C₁ by 0.297 / 0.347).
- **The writer's estimate does not hold, and the levers are super-additive (computed).** At seed 1 D_A:
  - Z alone gives +0.069;
  - S alone gives +0.179, not the 0.010 that the 𝔰_\* gap at round 24's thresholds allows. The writer's 0.010–0.017
    is right only at fixed thresholds: the rule triples ϑ₁ and ϑ₂, which lifts 𝔰_\*'s threshold, and S_M's fall pays
    for it;
  - together they give +0.384, more than the sum of the two.
  - at seed 1 D\*, likewise: Z alone +0.010, S alone +0.023 (the gap there was 0.017), together +0.117.

  Within S, the column carries 0.182 of the 0.384, and SMR adds 0.133 on top of Z1 (ZR, computed).
- **The two small items.**
  - The exact count of E₁'s column is already in the text (lem:tl5-hfpi-words, 87:10772–10789); only the evaluator
    lacked it, and it is worth under 0.001 decade (deduced: each change is a factor 1 + O(𝔥), with 𝔥 ≤ 7.6 × 10⁻⁴).
  - The joint 𝔨_dir at 0.75 adds **+0.014** at level six seed 1 D_A on top of Z1, **+0.012** at level four seed 1 D_A
    on top of ZS, and **+0.023** at level four seed 1 D\*, where 𝔨_rec (formed with 𝔨_dir) leads. This is an upper figure on
    the assumption that every supremum sits at one point where the joint ratio is 0.75; the reader's frames go from
    0.046 to 1.0.
- **RIG-S2's c_\* (applied, computed).** Round 24's program takes c_\* at the lattice's last node, as G0x's does
  (levelI.py:281, 480). Checked exactly against the proved caps:
  - round 24's level-four 𝔰₁ is below the cap in both D_A cases, so the targets move only by HMAX's fall, at 10⁻⁶–10⁻⁵
    decade;
  - round 24's level six (1, D_A) sat at the old cap: it falls from −26.706 to −26.710;
  - my two runs at the old cap, rerun, keep their gains (+0.209 at level six, +0.384 at level four).
- **Targets for Appendix C (record; rerun with c_\* at u\*).** At round 24's optimum, in the program's convention:
  - f/10: −21.544 / −24.952 / −28.150 / −20.475 in G0x's order (1, D_A), (2, D\*), (1, D\*), (2, D_A), equal to G0x's
    deduction to the last digit;
  - ϱ/10: −21.536 / −24.740 / −27.912 / −20.227, bound by ε in every case.

  f is the stricter target everywhere. At (2, D\*) ϱ does not become the stricter one: round 24's optimum took the
  split 0.9, not G0x's 0.95. RIG-S2's correction leaves all eight figures as printed (the largest move is 1.0 × 10⁻⁵
  decade).
- **Drafting (§3).** One section in the setting of sec:tl5-hfpi:
  - Z1: one new lemma (the rotation words at zeroth order), a corollary of lem:tl5-hfpi-dir (the joint eigenvalue) and
    a definition;
  - S: three lemmas (𝔜_(2,t) with a weight; route B in the products, a re-grouping; the column over 𝔙₂, a count), a
    definition and the theorem with a new index.

  Each new constant is a pointwise minimum with the old one, so no earlier text is edited.
- **Obstruction:** none in the mathematics. The joint 𝔨_dir needs the frame coefficients at each point before it can
  be priced or drafted.
