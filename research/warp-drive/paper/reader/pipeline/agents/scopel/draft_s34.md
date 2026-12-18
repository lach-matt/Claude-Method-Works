## 3. What would be needed to draft each candidate

- **S3 and S3′, the n rule: nothing to draft.** lem:tl5-hfj-conv (87:9195–9221) holds for every 𝔫 (the remark at
  87:9104–9106; per point, with no continuity needed, 87:10272–10277), and its proof gives the second inequality of
  eq:tl5-hfj-conv with (𝔣^o, 𝔣^i) at every point (87:9216–9219), so the program may choose 𝔫 by any rule. It already
  chooses by w = 0.5; w = 0.6 is level with it and w = 0.76 loses, and at w = 0.5 the choice without domination is the
  dominated one at every point (computed, §2.1). The definition (87:9200–9201) and the comparison (87:9201–9202) stand.
- **Lemma A (one lemma, three bounds, one constant).**
  - Text: Lemma A beside lem:tl5-hfxi-couplings (87:10030–10060), with its proof (§1.2: three steps, the counts m′ = 12,
    7b or |B|, 14). The three family bounds take its form: lem:tl5-hfz-words (a) (87:6667, proof 87:6679–6681),
    lem:tl5-hfp-words (87:6909, 87:6930) and lem:tl5-hfu-fam (87:7115, 87:7131). The same-level part of α_𝔄 in k₁
    (87:4486–4487, and α_𝔄^(j,μ) at 87:5641) takes the l² form over Z, which needs ℳ′₀ defined with the Euclidean norm
    over Z (87:10025–10027).
  - Program: SL_SCH=2 and SL_K1L2=1 (levelL.py `aAf` at its five call sites and `k1weighted`).
  - The recursion 𝒜^Ξ itself is unchanged; the lemma splits its diagonal j ℳ′₀ from the rest.
- **S4′ and S2, 𝔓 by the kinds of Φ₁ and Φ₂ (one definition, one split, one proof sentence each).**
  - S4′ needs no new count. With m_P = 0 at N = 4 (87:5226), 𝔰_P = 𝔰_g^(0) holds the second-order quantity μ²|D̂²h|
    (87:5224–5225), which the program bounds by 𝔨_rec. The proof of lem:tl5-hfg-products uses it only for Φ₁ = D̂²Ψ_B,
    which forces q = 2 and Φ₂ = Ψ_C high (87:5398–5401); the second derivative comes only from ℒ^J D̂²h, that is from the
    first sum of 𝔠^(2♮)_n in eq:tl5-hfs-cn (87:5631), which the chapter already writes apart. So: define 𝔰_P′ as 𝔰_P
    without its second-order term and 𝔓′ with 𝔰_P′; in eq:tl5-hfd-words (87:7324) write 7^(n/2)((𝔠^♮_n − 𝔠^D_n −
    𝔠^(β)_n) 𝔓′ + 𝔠^(β)_n 𝔓) and 𝔠^(D,7)_n 𝔰_P′, 𝔠^(β)_n the first sum with its −1; one sentence in the proof of
    lem:tl5-hfs-products (87:5774–5786) and one in lem:tl5-hfd-words' (87:7339–7357), whose type-D Φ₁ is D̂Ψ_(I_P),
    first order. In the program, the fourth part of c2 apart and C_P^v without 𝔨_rec elsewhere.
  - S2 needs a count the chapter does not have: the second sum of 𝔠^(2♮)_n split by the order of its two factors (7/8 of
    its non-type-D part has Φ₂ = D̂Ψ_J, factor 1), with 𝔷 kept on the curvature sum, the cubic sum and the part with Φ₂ =
    Ψ_C. lem:tl5-hfs-products' proof already treats Φ₂ by kind (87:5779); 𝔓 becomes a sum over the kinds in
    eq:tl5-hfd-words and in 𝔎^D. In the program, c2's second part split by (k₃, k₄) and by the terms of β₁.
- **S1, products over the words for every monomial (a new lemma).** The word-by-word bound of the other monomials in the
  proof of lem:tl5-hfd-words (87:7339–7342) would be replaced by the argument it gives the type-D monomials
  (87:7344–7356) for each kind of non-type-D monomial: a decomposition of the letters into the subwords of every factor,
  the expansion terms of ℒ^K D̂h with their own letters, Minkowski over the decompositions, and the high factor in 𝒥_g.
  Each kind gets its own 𝔠^(·,7), and the comparison 𝔠^(·,7) ≤ 7^(n/2) 𝔠^· keeps the theorem's last clause. This is the
  largest text of the scope: as much as lem:tl5-hfd-words again, and its counts in the program.
- **The recovery (task 3).** No construction found (§1.3): nothing to draft.

## 4. Obstructions and caveats

- **DZ-FIX.** Every figure here is measured with the present DZ1, ZT, DZ2 and Gram 𝔷, which DZ-FIX is replacing.
  Exposed:
  - **S_F's level and S2's ceiling.** 𝔨_B = 𝔷 in S_F is the Gram 𝔷 (zfr = max((nX² + 4DT²)^(1/2), (K_max² + 4DZ1²)^(1/2))),
    and S2's ceiling (−0.459 / −0.576) is log₁₀ of 𝔷/(1 + 2𝔰_♭) at the peak, so it moves one for one with 𝔷. Through S_F
    the closing moves, and with it what binds at L4 D_A and every ceiling there (_LF0, _LF5, the S1–S4 prices).
  - **Lemma A's gains.** DZ1 enters 𝔷 and the coupling rows α_𝔄 (through ℳ′, and 3 max|D̂Z| in k₁); DZ2 enters α_𝔄 and
    𝔨_rec (𝔷₂^υ). The same-level shares (0.68 / 0.26) and hence the computed gains are DZ-exposed; the factor table of
    §1.2 is not (it is counts).
  - **The leads of the recovery entry**, slightly: 𝔨_rec carries 𝔷₁^υ, 𝔷₂^υ (1.6 / 2.3 % of it at D\*), so the leads
    and the upper figures from them move by about that much.

  Not exposed: K_♯^υ and its ratios (|T|, λ_M and 𝔥 only), the floor argument of §1.3, the counts of Lemma A and the
  structure of the n rule.
- **Ceilings are not levers, and the reaches are deduced at one point.** b_j → 0, 𝔨_B → 1 + 2𝔰_♭, 𝔨_rec → 0 and S_F → 0
  are ceilings: what a lever could reach if it took everything of that kind. The reaches of S2 and S4′ are deduced from
  the count's parts at the peak of S_F only, scaled to S_F by the ratio of the computed ceiling to the peak ceiling, and
  they rest on three readings: the high factor chosen by order (87:5389–5392), the j = 1 terms leading the second sum
  (72 against 69.0 measured at s1), and the cubic and fourth kinds kept whole at 𝔷 and 𝔨_rec, which errs low. The
  curvature terms' share moves along the integral (60 % of the word-by-word part at the s1 peak, 25 % at 𝔰_\*'s
  supremum), so S2's reach at s1 is the least certain figure here. S1 is deduced only under the assumption that the
  other monomials gain as the type-D ones did.
- **The cut is a model of S2 and S4′.** _LCT and _LLAc scale S_F uniformly by the deduced reach; the levers cut it by
  kind, so their price at other points of the rule differs. The figure responds convexly at s1 (0.55 per decade of S_F
  + S_M up to the cut, 0.96 beyond it), which is why an interpolation through K, _LF5 and _LF0 overstated the cut by
  0.017 there.
- **S1 and S2 overlap.** S2's 𝔨_B multiplies S1's word-by-word part; after S1 the part S2 acts on is about 5 % of what it
  is now, so their ceilings do not add.
- **The closing response is not linear.** A cut of S_F moves the optimum (x, θ₁, θ₂ and 𝔰_♭ all moved in _LF5 and _LK0),
  so prices between the measured points (S_F × 1, the cut, × 0.5, × 10⁻⁶) are interpolated in log₁₀(S_F + S_M) and
  labelled deduced.
- **The one-point measurements.** The term-by-term table and the same-level shares are at K's optimum and at five
  points; the ceilings are re-optimised runs.
