# SLAB-G: the τ-slab machinery of work package G, built on stub letters

> **Fixed copy, by the reader R-SLAB-G** (from notes/reports/SLAB-G.md, md5 f65b9294). Every change is marked
> [R-SLAB-G] and is listed with its reason in the review, S/reader/reviews/R-SLAB-G.md; nothing else differs. The code
> fixes are in S/rslabg/code_fix/, the reader's runs in S/rslabg/.

Builder SLAB-G, 2026-12-06, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". Scope: work package G of SCOPE-R (`S/reader/reports/SCOPE-R.md`, md5 3b66c0ee), that is, the face
integrals S_F, S_M, 𝔯, ε and ε_M on τ-slabs, with the options fixed per slab and interval arithmetic per cell. It is
built now with stub letters so that it is ready when the proved letters arrive. S is the session scratchpad; everything
lives in `S/slabg/` (§7). No repository file was edited. PREFLIGHT.md did not exist at any check.

Inputs read: `chapters/87-ten-l5.md` (md5 6a21e38a, level four, index ℵ); the evaluator `S/comb27/levelM_dz.py` (md5
38c26247, read only) and its record `S/comb27/levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json` (md5 957e33e6, 78a135c4,
cd280b4c, 69c73bb4 for (1, D_A), (2, D_A), (1, D*), (2, D*)); rig5w's `phi.py` and `ball.py` (copied); PORT-B's boxes
(§6).

## Summary

1. **Transcription (§1).** The five integrals and every factor of S_M and 𝔯_M are written out with their lines and
   classified as letter, coupling, rate or letter-free.
   - **lem:tl5-hfomega-mixed requires** only that each option be assigned on a Borel set. Its bounds hold for every
     option at every t, and admissibility enters only the comparison with Π.
   - **lem:tl5-hflambda-mixed adds** admissibility in products, again only for the comparison. A choice fixed per slab
     satisfies both.
   - 𝔲_M is not an option: the text asks it to be continuous, which a per-slab value is not. It is reached as a limit
     (§6, item 5).
2. **Machinery (§2).** The τ-slab incidence of cells is exact (Fractions). Per-slab maxima are refined by branch and
   bound, and every operation is rounded outward [R-SLAB-G: but for three sites of `integrals.py` where a value rounded
   to nearest entered a bound, by about an ulp; fixed in S/rslabg/code_fix/, §2.3]. The weight e^(φ/2) is factored out
   of the brackets and integrated exactly per slab. The options are fixed per slab by the least refined upper bound,
   with ∘ winning ties. Every letter, coupling and rate enters through one provider interface. The FLOAT stub
   interpolates the evaluator's arrays. A Ball provider (the RIG-FAST layer) is taken without any change to the
   machinery.
3. **Selftests (§3).** 51 checks pass: closed forms at two u*, and negative controls that the code must and does reject
   (κ′ of the wrong sign, e^(−φ/2), an incidence shifted by a slab, halved line heights, a leaf maximised before the
   bracket is formed). The two incidence controls are each set beside their correct twin. [R-SLAB-G: They do not test
   𝔯_w, 𝔯_M or ε_M, S_M's 𝔠^Mq₂ part, the stub's interpolation and clamp, mode `uv` or equal-mass slabs (§3).]
4. **Validation (§4), S_F and S_M in all four cases.**
   - The dump reproduces the record exactly (E′ = E).
   - **Every slab sum lies above the text's τ-integral of the stub**, by 0.0017 to 0.050 decades, against a quadrature
     error of at most 9·10⁻⁵.
   - **Where the text's integral is larger than the record, the slab sum is at or above the record.** That covers S_F
     and S_M at (1, D_A), and S_F at (2, D_A); the bound lies 0.024 to 0.077 above the record there.
   - Elsewhere the text's integral is the smaller and the slab sum may lie below the record, and does: S_M at (2, D_A),
     and 7 of the 8 leaves in D*.
   - The differences, by size and side:
     - (i) The evaluator sums separately maximised terms where the text maximises the sum. The text is smaller, by up to
       0.036 decades on S_M.
     - (ii) The text's face is slanted and stops at τ₂ = v*. With the evaluator's weight the text is smaller, by up to
       0.75 decades on S_F in D*. The strip the evaluator's grid omits in D_A goes the other way, by up to +0.034.
     - (iii) The text's φ(τ₁, τ₂) is larger than the evaluator's φ(u, v), by 0.07 to 0.09 decades in D_A and 0.29 to
       0.73 in D*. On S_F it nearly cancels (ii) in D*.
     - (iv) The slab slack.
   - **In D* the record's leaves overstate the text's integrals of the same stub**, by up to 0.06 decades on S_F and 0.18
     on S_M.
   - [R-SLAB-G] **In D_A they understate them, and there the closing binds.** Holding the text's integrals of the same
     stub in place of the record's leaves, log₁₀(S_F + S_M) rises by 0.040 at (1, D_A) and 0.019 at (2, D_A) (0.048 and
     0.027 at the slab bounds), and 𝒮₀[s₄] by at most 0.009 at (1, D_A). The closing's need of f falls by 0.040 to 0.057
     at (1, D_A) and by 0.019 to 0.027 from S_F + S_M at (2, D_A), so the f targets of proofs/P-APPC2.md there are about
     1/8.8 to 1/9.6 of the need, not one tenth. They still close. This is a finding against the record, to be carried
     into the proved run. (§4.6)
5. **Costs and slack (§5).**
   - S_F costs seconds: K = 800 runs in at most 91 s with a slack at or below 0.005 decades.
   - S_M is the cost: K = 200 takes 14 to 20 minutes for a slack at or below 0.015.
   - Equal-mass slabs are the largest lever. In D* uniform slabs leave 0.14 to 0.19 on Σ₁ even at K = 200.
6. **Found and fixed on the way.** The stub's first cell enclosure took each point function over the whole leaf, which
   cost 3 % on the S_M option brackets. The first quadrature was too coarse for D*'s steep end: it was 0.073 decades high
   and showed a negative slack that was not the bound's. A selection on unrefined bounds missed the best 𝔜₂ option.
7. **Left (§6).**
   - Providers of the proved letters, couplings and rates. PORT-B's |D̂∂_γ| and ϰ₀ boxes are the first source, and
     mapping their coordinates is the remaining work.
   - [R-SLAB-G] **𝔯, ε and ε_M are built**; ε's S-norms are selftested against closed forms, 𝔯_w, 𝔯_M and ε_M are
     not. R-SLAB-G has since validated 𝔯_w, 𝔯_M, ε and ε_M against the evaluator at (1, D_A) and (1, D*): every leaf
     reads exactly from the dump, and the only one the text's integral exceeds beyond the slab slack is 𝒮₀[s₄[2R̂ic]] at
     (1, D_A), by at most 0.009 decades. (§6, item 7).

## 1. Transcription (chapters/87-ten-l5.md, md5 6a21e38a, level four, index ℵ)

Kinds: **L** letter (a quantity bounded through the stubs/proved letters: C_P^♮ and its entries, 𝔎^ℵ, the k's, the 𝔩's,
ϖ₁, ϖ₂, 𝔨_dir^Λ, k₂^z, 𝔵^z, s_N[2R̂ic]); **C** coupling (a number built from the letters and counts: 𝔤, 𝔠^Mq_r,
C_(E,r)(𝔶), 𝔗(𝔶), ϱ, η₀, 𝔰₁^v); **R** rate (a_o, a_i, hence φ); **F** letter-free (geometry and the forms: Ω̂, c, R,
|T|, ϰ₀, 𝔳₀, 𝔴₀, |D̂∂_γ|, |∂_γ|, 𝔨₂, 𝔨₂′, 𝔨₀^j, 𝔨₂^j, 𝔨_γ, the face areas, κ, κ′). [·]_t is the supremum over
Σ₁(t, v*) of a point function (RIG-S3 Q1 reading: the forms 𝔳₀, 𝔴₀ are functions on D̄ fixed per face).

### 1.1 The chain to level four, index ℵ

- 11920: S_F^ℵ, 𝔯^ℵ, ε^ℵ are S_F^Λ, 𝔯^Λ, ε^Λ "so formed" (with α_𝔄^(j,ν′,ℵ), 11836, in the k₁'s, and 𝔎^ℵ, 11917, in
  place of 𝔎^D); S_M^ℵ, ε_M^ℵ are S_M^Λ, ε_M^Λ so formed (N = 4).
- 11600 (Λ) ← 11305 (Ω) ← Π (10914) ← … ← l (7566) ← u (7136) ← p/z/v ← s (5822–5848): each index re-forms the
  constants and keeps the integral shapes; the shapes are those of def:tl5-hfs-constants (S_F, 𝔯_w, ε_w) and of the
  mixed lemmas (S_M, 𝔯_M, ε_M).
- Closing (thm:tl5-hfaleph4, 11929): η_ℵ := 1 − max(ϑ₁, ϑ₂) − 𝔯^ℵ, A_ℵ := η_ℵ^(−1/2) δ_w + η_ℵ⁻¹(ε^ℵ + ε_M^ℵ), B_ℵ :=
  η_ℵ⁻¹(S_F^ℵ + S_M^ℵ) (11923); 4A_ℵB_ℵ < 1 (11934). It holds **for every choice of options** (11929 ff.).

### 1.2 The five integrals

**S_F** (shape 5832–5833; base form 4616–4617 with 𝔞_o C_∞, μ^(−N/2)):

    S_F^ℵ = μ^(−3/2) ( ∫_(−10)^(u*) sup_(Σ₁(t,v*)) (𝔞_o e^(φ/2)) dt + ∫_(1/2)^(v*) sup_(Σ₂(u*,t)) (𝔞_i e^(φ/2)) dt ),
    𝔞_o = 𝔣₀ C_P^♮ + 𝔣₂ 𝔤_(𝒥,s) 𝔎^ℵ,   𝔞_i = 𝔣₁ C_P^♮ + 𝔣₂ 𝔤_(𝒥,s) 𝔎^ℵ                    (5829, 11917)
    𝔣₀ = ϰ₀/c + ½|T|‖𝒞_(·0)‖(1/z̲ + 1/c),  𝔣₁ = ϰ₀ + ½|T|‖𝒞_(·0)‖,  𝔣₂ = 2Ω̂(1 + 1/z̲ + 1/c)^(1/2)  (5822–5823)
    ϰ₀ = (√5 + ½)|T|𝔤₀² + |D̂T| + ½|div T| + (√5 + ½)𝔡|T|                                         (4613)

"the functions of p being evaluated at the point of the supremum" (5837): the integrand is one point function.
Kinds: 𝔣₀, 𝔣₁, 𝔣₂, ϰ₀ F; C_P^♮, 𝔎^ℵ L; 𝔤_(𝒥,s) C; e^(φ/2) R; the face sup F. Σ₂(u*, t) has τ₁ ≤ u*.

**𝔯** = 𝔯_w + 𝔯_M (𝔯_s, 5848; at ℵ the Λ form with 𝔯_M^Λ in place of 𝔯_M^Ω, 11597):

    𝔯_w = μ^(−3/2) ( ∫ sup_(Σ₁(t,v*)) 𝔟_o dt + ∫ sup_(Σ₂(u*,t)) 𝔟_i dt )                                  (5834)
    𝔟_o = 𝔣₀ (C_(P,ϱ)^♮ ϱ + C_(P,0)^♮ η₀) + 𝔣₂ 𝔤_(𝒥,s) (𝔎_ϱ ϱ + 𝔎₀ η₀),  𝔟_i the same with 𝔣₁        (5830–5831)
    𝔯_M^Λ = μ^(−3/2) ∫_(−10)^(u*) w_t ( 𝔠^Mq₁ 𝔛^Λ_(1,t) (𝔜′_(o_t,t) ϱ + 𝔜″^u_(1,t) η₀)
            + 𝔠^Mq₂ (𝔛^Ω_(2,t) 𝔜″^u_(2,t) η₀ + 𝔛′^u_(2,t) 𝔜^Ω_(2,t) ϱ) ) dt                            (11242, 11525)

No e^(φ/2) in 𝔯_w. ϱ, η₀ C (numbers); C_(P,ϱ)^♮, C_(P,0)^♮, 𝔎_ϱ, 𝔎₀ L.

**ε** (route 𝔰, 7933: ε^f := ε^l; ε^ℵ = ε^Λ = ε^Ω = ε^Π so formed [R-SLAB-G: through every index between, each of
which restates ε so formed: 6443, 6735, 7744, 8144, 8340, 8648, 8970, 9234, 9536, 10921]):

    ε^l = 𝒮[s_N[2R̂ic] + 𝔰₁^v (1 − 𝔵^z)⁻¹ 𝔤_ϱ^l k₂^z ϱ]                                                    (7599)
    𝒮[s] = ∫_(−10)^(u*) ‖2Ω̂² s‖_(1,t) dt + ∫_(1/2)^(v*) ‖2√c Ω̂² s‖_(2,t) dt,
    ‖f‖²_(1,t) = ∫_(Σ₁(t,v*)) e^(−φ) f² dμ dτ₂/(1 − κκ′),  ‖f‖²_(2,t) = ∫_(Σ₂(u*,t)) e^(−φ) f² dμ dτ₁/(1 − κκ′)
    (3930–3932)

L² face norms, not suprema. s_N[2R̂ic], k₂^z, 𝔵^z L; 𝔰₁^v, 𝔤_ϱ^l, ϱ C; e^(−φ) R; Ω̂, c, dμ F.

**S_M** (index ℵ = Λ, N = 4; lem:tl5-hflambda-mixed 11512–11525 over lem:tl5-hfomega-mixed 11221–11243):

    S_M^Λ = μ^(−3/2) ∫_(−10)^(u*) w_t ( 𝔠^Mq₁ 𝔛^Λ_(1,t) 𝔜^Λ_(1,t) + 𝔠^Mq₂ 𝔛^Ω_(2,t) 𝔜^Ω_(2,t) ) dt,
    w_t = e^(φ(t,v*)/2) [2Ω̂² (1 + c/κ′)^(1/2)]_t 𝔪(t)                                                       (5839)
    𝔪(t) = [max(1, 𝔴)⁶ R^(3/2)]_t,  𝔵_r(t) = [𝔳^(2r) R⁻³]_t                                                 (4870)

**ε_M** (ε_M^ℵ = ε_M^Λ := ε_M^Ω := ε_M^Π, 11600, 11305; the form of ε_M^u, 7156):

    ε_M = μ^(−3/2) ϱ η₀ ∫_(−10)^(u*) w_t 𝔠^Mq₂ 𝔛′^u_(2,t) 𝔜″^u_(2,t) dt,
    𝔛′^u_(2,t) = 301^(1/2) 𝔗(𝔶) (μ/ν)² C_(E,4)(𝔶) 𝔵₄(t)^(1/2) ς_t,  𝔜″^u_(2,t) = μ^(3/2) π (686 [𝔳₀⁴]_t)^(1/2),
    ς_t = [k₂^z]_t (1 − 𝔵^z)⁻¹ (∫_(Σ₁(t,v*)) dμ dτ₂/(1 − κκ′))^(1/2)                                      (7142, 7147,
    7149)

### 1.3 The factors of S_M and 𝔯_M (eq:tl5-hfomega-factors 11229–11235, eq:tl5-hflambda-factors 11517–11519)

| factor | line | definition | kind |
|---|---|---|---|
| 𝔛^Λ_(1,t) | 11517 | C_(E,3)(𝔶) 𝔵₃(t)^(1/2) [(𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2)]_t | C × F × [F + L·F] |
| 𝔛^Ω_(2,t) | 11230 | C_(E,4)(𝔶) 𝔵₄(t)^(1/2) [𝔩_D^Ω(𝔙_Γ) 𝔨₂′^(1/2) + (𝔩_J^Ω(𝔙_Γ) + μ^(1/2) ϖ₂^(1/2)) (𝔨₂^j)^(1/2)]_t | C × F × [L·F] |
| 𝔜_(o,t) (Ω) | 11231 | [𝔳₀⁶ R⁻³ (μ c₀ 𝔨₂′ + c₁ (𝔨_dir^(1/2) + 𝔩_D^(Ω,∂)(𝔙₂) 𝔨₂′^(1/2) + 𝔩_J^(Ω,∂)(𝔙₂) (𝔨₂^j)^(1/2))²)]_t^(1/2) | [F·(F + L)] |
| **𝔜^Λ_(o,t)** | 11518–11519 | the same with (𝔨_dir^Λ)^(1/2) (eq:tl5-hflambda-kdir 11442) | [F·(F + L)] |
| 𝔜′_(o,t) | 11232 | 7 (μ/ν)^(3/2) [𝔳₀⁶ R⁻³ c₁ (∂_γ¹)²]_t^(1/2) ς_t | C × [F] × L |
| 𝔜^Ω_(2,t) | 11233–11235 | min(𝔜_(2,t) [𝔨₂]_t^(1/2), min_(r=2 options) [𝔳₀⁴ R⁻³ max(c₀ 𝔨₀^j, c₁ 𝔨_γ)]_t^(1/2)) | F (letter-free) |
| 𝔜_(∘,t) = 𝔜^Λ_(∘,t) | 11236, 11521 | 𝔜^l_(1,t) [𝔨₂]_t^(1/2), 𝔜^l_(1,t) = (μ 𝔱_(3,0)(t;𝔲_M) + 𝔱_(3,1)(t;𝔲_M) [𝔩(𝔙₂)]_t²)^(1/2) (7581) | F, L ([𝔩(𝔙₂)]) |
| 𝔜′_(∘,t) | 11236 | 𝔜′^l_(1,t) = 7 (μ/ν)^(3/2) 𝔱_(3,1)(t;𝔲_M)^(1/2) ς_t (7582) | C × F × L |
| 𝔜_(2,t) | 7150 | 𝔱₂(t)^(1/2), 𝔱_r(t) = [𝔳^(2r) R⁻³ max(1 + 2r²|D̂∂_γ|², 2|∂_γ|²)]_t (4871) | F |
| 𝔱_(r,0)(t;𝔲), 𝔱_(r,1)(t;𝔲) | 7477–7478 | [𝔳₀^(2r) R⁻³ (𝔲 + 2r²𝔲⁻¹|D̂∂_γ|²)]_t, [2𝔲⁻¹ 𝔳₀^(2r) R⁻³ |∂_γ|²]_t | F |
| 𝔜″^u_(1,t), 𝔜″^u_(2,t) | 7149 | μ^(3/2) π (98 [𝔳₀⁶]_t)^(1/2), μ^(3/2) π (686 [𝔳₀⁴]_t)^(1/2) | F |
| 𝔛′^u_(2,t) | 7147 | 301^(1/2) 𝔗(𝔶) (μ/ν)² C_(E,4)(𝔶) 𝔵₄(t)^(1/2) ς_t | C × F × L |
| options | 11225–11227, 11143–11145 | o = (𝔲, (c₀, c₁)), 𝔲 ∈ U_Ω, r = 3: (𝔲 + 18𝔲⁻¹|D̂∂_γ|², 2𝔲⁻¹) or (𝔲 + 6|D̂∂_γ|, 𝔲⁻¹); r = 2 inside 𝔜^Ω_(2,t): (𝔲 + 8𝔲⁻¹|D̂∂_γ|², 2𝔲⁻¹) or (𝔲 + 4|D̂∂_γ|, 𝔲⁻¹); and ∘ | F (U_Ω: 97 weights, levelM_dz 351) |

𝔜^Λ_(1,t) := 𝔜^Λ_(o_t,t), 𝔜′^Λ_(1,t) := 𝔜′_(o_t,t) (11238, 11525). The letters in the option factors: 𝔨_dir^Λ (L
through λ_Λ: the 𝔨's are F, 𝔨_ℓ^Λ F), 𝔩_D^(Ω,∂)(𝔙₂), 𝔩_J^(Ω,∂)(𝔙₂) (L); c₀, c₁ F; the rest F.

### 1.4 What the choice must satisfy

- **lem:tl5-hfomega-mixed (11236–11238).** "A choice of options assigns an option o_t to each t ∈ [−10, u*], each option
  being assigned on a Borel set." That is all the bounds (a) need: (a) holds **for every option** at every t, so
  t ↦ o_t only has to make the integrands measurable. It is *admissible* if 𝔜_(o_t,t) ≤ 𝔜_(∘,t) and 𝔜′_(o_t,t) ≤
  𝔜′_(∘,t) for every t; admissibility is used only in (b), the comparison S_M^Ω ≤ S_M^Π and 𝔯_M^Ω ≤ 𝔯_M^Π.
- **lem:tl5-hflambda-mixed (11521–11523)** adds *admissible in products*: 𝔛^Λ_(1,t) 𝔜^Λ_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2)
  𝔜_(∘,t) and 𝔛^Λ_(1,t) 𝔜′_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜′_(∘,t), used only for S_M^Λ ≤ S_M^Π and 𝔯_M^Λ ≤ 𝔯_M^Π;
  an Ω-admissible choice is admissible in products. thm:tl5-hfaleph4 holds for every choice.
- **A choice fixed per slab** is constant on each [s_k, s_(k+1)) (and on the last closed slab): a finite union of
  intervals, so each option is assigned on a Borel set. One option per slab enters **both** 𝔜^Λ_(1,t) (S_M) and
  𝔜′_(o_t,t) (the part of 𝔯_M with ϱ): the same o_k in both. The inner r = 2 minimum of 𝔜^Ω_(2,t) is part of the
  factor's definition at each t (no choice), so per slab any option is a valid upper bound at every t of the slab.
- [R-SLAB-G] **Measurability of the brackets in t: a narrow gap in the text.** A face supremum of an upper
  semicontinuous function over the faces Σ₁(t, v*), which vary continuously with t, is upper semicontinuous in t, hence
  Borel, and the L² face norms are measurable by Fubini. But the forms 𝔳₀, 𝔴₀ are set per face by the numbers α, β, ρ
  of lem:tl5-hft-face (5992–5993), which the text leaves free from one t to the next; a wild choice makes
  t ↦ [𝔳₀⁶R⁻³ …]_t, 𝔵_r(t), 𝔪(t) non-measurable and the text's dt-integrals undefined. On slabs every bracket is replaced
  by a constant upper bound per slab, which bounds every choice, measurable or not; the text needs one clause (§6,
  item 6).
- **𝔲_M is not an option.** The ∘ factor carries 𝔲_M, which def:tl5-hfe-constants (7566) takes to be a positive
  continuous function on D̄, used only through point values and continuity (10253–10260; multilinear on finitely many
  cells is explicitly allowed). The machinery picks 𝔲_M per slab among 49 values (the evaluator picks it per u-row);
  that is piecewise constant in τ₁, hence not continuous, and is reached as a limit of continuous choices, or admitted
  directly by one sentence in the text (§6, item 5) [R-SLAB-G].

## 2. Machinery and interfaces

All code is in `S/slabg/` (stdlib + numpy; Fractions for every geometric and summed quantity). Files and md5 prefixes are
listed in §7.

### 2.1 Geometry and incidence (`slabg.py`)

- τ₁ = u + κ′(v − ½), τ₂ = v + κ(u + 10), κ = κ′ = 1/100 as Fractions; D^κ = D̄ ∩ {τ₁ ≤ u*} ∩ {τ₂ ≤ v*} with u* = −2
  (D_A) or −11/10 (D*, exact; the evaluator's float −1.1 is not used for the domain), v* = 7/2.
- A cell is a box with binary64 ends (exact dyadics) times the whole leaf. Its part in D^κ is clipped **exactly** (a
  Sutherland–Hodgman pass in Fractions against τ₁ = u* and τ₂ = v*); τ₁, τ₂ are linear, so their ranges over the
  polygon are exact min/max over its vertices. A cell meets the face Σ₁(t, v*) iff t is in its τ₁-range (the polygon is
  convex), so it meets a slab I_k iff its τ₁-range meets I_k: **the incidence is exact**, and for t ∈ I_k the face is
  covered by the cells meeting I_k. The same in τ₂ for Σ₂(u*, t) and J_l.
- Slabs: I_k = [s_k, s_(k+1)] in τ₁ over [−10, u*], J_l in τ₂ over [½, v*], with exact Fraction edges. Any increasing
  edges give a valid bound; where they sit decides the slack. `Slabs.uniform` gives equal widths; `Slabs.by_density`
  (used by the validation) gives slabs of equal mass of the density mix/L + (1 − mix) e^(Φ/2)/Z, Φ = Φ_o on τ₁ and Φ_i
  on τ₂, mix = 0.2: the quantiles are computed in floats on 20,001 points and rounded to binary64, and the ends are
  exact. The weight e^(Φ/2) multiplies each slab's maximum, and in D_A it rises by about two decades over the last unit
  of τ₁, so equal widths spend most slabs where they do not matter (§5).
- The base cells are the evaluator's grid rectangles; where the grid stops short of u* (in D_A its last node is
  −2.0228, 0.0228 short of u* = −2) a column [u_last, u*] is added and the stub there is the provider's clamp, counted
  and labelled (§4.4).

### 2.2 Per-slab maxima with branch and bound (`slabg.SlabMax`)

M_k[f] := max over the cells meeting I_k of an upper bound of f on the cell's part. A heap per slab; while the arg-max
cell straddles the slab (its τ-range is not inside I_k), is clipped by ∂D^κ, or its bound exceeds a value it attains by
more than rtol = 10⁻³ relative, and its depth is below dmax = 6 and its binary64 box can still be halved
(`Cells.splittable`: the D* extension column, §4.4, is 8.9·10⁻¹⁷ wide and cannot), it is replaced **in that slab** by
those of its four children that still meet the slab. Children are created once and shared by every slab and every
bracket (the boxes are kept as one growing array, so a bracket's cost does not grow with the number of cells already
made). The loop also stops after 400 refinements per slab and bracket (`iters`), and after 12 refinements in a row of
cells whose bound was already within rtol of the value they attain that lowered the slab's maximum by less than rtol
(`patience`; a flat bracket otherwise refines to depth 6 everywhere; a loose cell never counts toward it). Every stop
only leaves a larger bound. M_k only decreases and stays an upper bound (a child covers its part of the parent; a child
that misses I_k meets no face of I_k). The value "attained" is the largest point value at the cell's corners and leaf
nodes (`provider.corners`): it decides refinement only and never enters a bound.

The slab integral is ∫_(I_k) sup_Σ F ≤ |I_k| M_k (or ≤ W_k M_k with the weight factored, §2.3); the sum over k is
formed exactly in Fractions and rounded up once (`iv_sum_up`).

### 2.3 Interval arithmetic and labels

`slabg.IV`: every binary64 operation followed by one `nextafter` step outward (round-to-nearest is within half an ulp).
Labels PROVED < MIXED < FLOAT; every result carries the weakest label that entered it (R-PORT-B: a value formed through
a FLOAT stub is FLOAT, however proved its other parts). [R-SLAB-G: S_F and S_M carry it; `r_M` (𝔯_M, ε_M) and
`S_norm` (ε) return no label (§6). Three sites of `integrals.py` round to nearest inside a bound: the ∘ bracket's square
at 276–277 (μ𝔱_(3,0) and the product added unrounded, the sum rounded up once), 𝔜′'s c₁ = 2/𝔲 or 1/𝔲 at 502, and
√q · ς_t at 504. Each can fall below the exact value of its expression by about an ulp; S/rslabg/code_fix/integrals.py
rounds every step up (tested by S/rslabg/code_fix/test_round.py on 200,000 random binary64 inputs per site against exact
rationals: the original falls below in 76 (276) and 977 (504) cases and in none at 502, the fixed code in none; the S_M
selftest passes on the fixed code with the same figures).]

**The weight is factored out of the brackets and integrated per slab.** Φ is the exact Fraction primitive of the
piecewise-linear rates (`phi.PLRate`, copied from rig5w). In mode `tau` (the text, φ = Φ_o(τ₁) + Φ_i(τ₂),
prop:tl5-hf-linear), on Σ₁(t, v*) the first factor is e^(Φ_o(t)/2), common to the whole face, so

  ∫_(I_k) sup_(Σ₁(t)) F e^(φ/2) dt ≤ M_k[F e^(Φ_i(τ₂)/2)] · W_k,  W_k = ∫_(I_k) e^(Φ_o(t)/2) dt,

and only e^(Φ_i(τ₂)/2) stays inside the bracket, bounded per cell by `exp_half_up(up(Φ_i(τ₂,hi)))` (Σ₂: o and i
exchanged, with τ₁,hi clipped to u*). W_k is bounded by `wint`: the slab is cut at the rate's nodes and into 8 pieces;
on a piece [x₀, x₁] the rate is linear, so Φ(t) ≤ Φ(x₀) + a_max(t − x₀) and the piece gives at most
e^(Φ(x₀)/2)(e^(a_max h/2) − 1)/(a_max/2), with outward rounding. For constant rates this is exact (the S_M selftest's
slack is 8·10⁻¹⁵). The S_M weight w_t = e^(φ(t,v*)/2) = e^(Φ_o(t)/2) e^(Φ_i(v*)/2) is handled the same way, and the
S-norm's e^(−φ) by `wint_neg` (e^(−Φ/2), a_min). The first version kept the whole weight in the bracket at the slab's
right end; that costs a factor up to e^(a_o |I_k|/2) per slab, which at K = 50 put S_F 0.19 decades above the record.
Mode `uv` (the evaluator's weight φ = Φ_o(u) + Φ_i(v)) keeps the weight inside the bracket, so the effect of the
argument is measured separately (§4). The rates must be ≥ 0 (asserted in `wint`; they are). [R-SLAB-G: the margins of
`exp_half_up`, `exp_neg_up`, `wint` and `wint_neg` (4u, 8u) assume libm's exp and expm1 faithful to about an ulp, as
glibc's are, and, for `wint`, x = a_max h/2 below about 4, since rounding the argument costs about u(1 + x); here x is
below 0.1 at equal-mass K = 50 and below 1.8 for uniform K = 50 slabs in D*.]

### 2.4 Providers (`provider.py`): the one interface every letter, coupling and rate passes through

    prov.label                       PROVED | MIXED | FLOAT (the weakest it supplies)
    prov.cell(name, C, ids)          -> IV: enclosure of the point function `name` on each cell's box, of shape (n,)
                                        over the box times the leaf, or (n, m) over the box times each of m leaf
                                        pieces covering the leaf
    prov.corners(name, C, ids)       -> (n, 4, m) point values at the box corners and leaf nodes (refinement only)
    prov.scalar(name)                -> (IV, label): couplings, counts, weights, option sets
    prov.rates()                     -> (PLRate a_o, PLRate a_i, label)
    prov.names(), prov.labels[name]

`integrals.py` and `slabg.py` see nothing else. **A bracket is formed per leaf piece and maximised over the pieces
afterwards** (`integrals.leafmax`): the sup over a cell times the leaf is the max over the pieces of the sup over the
cell times the piece, so this is a bound for any covering of the leaf, and with one piece it is the plain enclosure.
[R-SLAB-G: The pieces must cover the leaf. The stub's default `leaf='nodes'` takes the 15 x nodes, which do not: a
bracket of several factors formed per node is the interpolant's value at the nodes, not a bound of the interpolated
bracket between them (`t_leaf`: 0 at the nodes against x(1 − x) = 1/4 between). That is the evaluator's float reading
of the leaf supremum, and every validation run used it; `'intervals'` is the covering reading.] **A
Ball provider for the proved letters implements these four methods and the machinery takes it without change**: `cell`
returns its Ball enclosure (hi = mid + rad rounded up, lo likewise down), `corners` any values it attains (or the mids),
`scalar` its coupling Balls; per-name labels let a provider be MIXED (proved letters with FLOAT couplings, say), and the
result label follows.

- `GridFloatProvider` — **the FLOAT stub** of this package: each point function is the multilinear interpolant of the
  evaluator's node values on its (u, v, x) grid, piecewise linear in x between the 15 leaf nodes; its supremum over a box
  inside one grid rectangle times the leaf is the max over the four corners and the x nodes, so the stub's enclosure is
  exact **for the stub** (two outward steps) and a bound of nothing the text defines. Beyond the grid it is clamped.
  Everything it supplies is labelled FLOAT. Its leaf pieces are the 15 x nodes (`leaf='nodes'`), which is the stub's
  own reading of the leaf supremum and the evaluator's, a float reading and not a covering [R-SLAB-G]; `'intervals'`
  gives one piece per x interval (an upper bound of the piecewise-linear interpolant on it) and `'whole'` one piece for
  the whole leaf. **The first version used `'whole'`**: a bracket of several factors then multiplied maxima attained at
  different x. On the S_M option brackets at the top slabs of (1, D_A) that put the bound 3 % above the bracket's
  sampled maximum, and no (u, v) refinement could remove it, so the B&B refined loose cells to depth 6 for nothing. With
  `'nodes'` the same brackets lie 0.3 % above.
- `FuncProvider` — closed-form monotone functions with exact enclosures, labelled PROVED, used by the selftests.
- `BallProvider` — point functions written in Ball arithmetic (`ball.py`, the RIG-FAST layer copied from rig5w, md5
  379625b6): each cell's box enters as two Balls (mid, radius rounded up) and the result Ball's outward [lower, upper]
  is the enclosure; corners are the mids. Labelled PROVED. The selftest `t_ball` runs S_F through it unchanged and
  checks the result against the exact value and against `FuncProvider` (§3). This is the shape a provider of the proved
  letters takes.

Point functions and scalars by integral (names as in the code; the stub is fed from the evaluator's dump, §4.1):

| integral | point functions | scalars | rates |
|---|---|---|---|
| S_F | ao = 𝔞_o, ai = 𝔞_i | mu | a_o, a_i |
| S_M | Om = 2Ω̂²(1 + c/κ′)^(1/2), m = max(1, 𝔴)⁶R^(3/2), v6R3 = 𝔳₀⁶R⁻³, v8R3, v4R3, kk2 = 𝔨₂, k2p = 𝔨₂′, k0u = 𝔨₀^j, kmu = 𝔨₂^j, w1 = ϖ₁, w2 = ϖ₂, lG = 𝔩_D^Ω(𝔙_Γ), lJG = 𝔩_J^Ω(𝔙_Γ), LP2 = (𝔨_dir^Λ^(1/2) + 𝔩_D^(Ω,∂) 𝔨₂′^(1/2) + 𝔩_J^(Ω,∂) (𝔨₂^j)^(1/2))², D = \|D̂∂_γ\|, dg2 = 2\|∂_γ\|², kg = 𝔨_γ, l2 = 𝔩(𝔙₂) | mu, cA = 𝔠^Mq₁, cB = 𝔠^Mq₂, C3 = C_(E,3), C4 = C_(E,4), U_Om (97 weights), UM (49 values of 𝔲_M) | a_o, a_i |
| 𝔯_w | bro, bri (the ϱ parts of 𝔟_o, 𝔟_i), b0o, b0i (the η₀ parts) | mu, t0b (the η₀ level) | none (no e^(φ/2) in 𝔯_w) |
| 𝔯_M, ε_M | those of S_M and v6 = 𝔳₀⁶, v4 = 𝔳₀⁴, k2z = k₂^z, vol = leaf density (2π²R³) | rmn = μ/ν, Tq = 𝔗(𝔶), xz = 𝔵^z | a_o, a_i |
| ε (𝒮) | so, si = vol·(2Ω̂²s)², vol·(2√c Ω̂²s)² for s = s_N[2R̂ic] and for the ϱ part | none | a_o, a_i (e^(−φ)) |

### 2.5 The integrals (`integrals.py`)

- **S_F** = μ^(−3/2)(Σ_k W_k M_k[𝔞_o e^(Φ_i(τ₂)/2)] + Σ_l W′_l M_l[𝔞_i e^(Φ_o(τ₁)/2)]), W_k = ∫_(I_k) e^(Φ_o/2),
  W′_l = ∫_(J_l) e^(Φ_i/2) (§2.3).
- **S_M** = μ^(−3/2) Σ_k W_k e^(Φ_i(v*)/2) M_k[Om] M_k[m] (cA X1_k Y1_k + cB X2_k Y2_k), X1_k = C3 M_k[v6R3]^(1/2)
  M_k[k2p + w1 k0u]^(1/2), X2_k = C4 M_k[v8R3]^(1/2) M_k[lG k2p^(1/2) + (lJG
  + μ^(1/2) w2^(1/2)) kmu^(1/2)], Y2_k = min((M_k[v4R3 max(1 + 8D², dg2)] M_k[kk2])^(1/2), M_k[v4R3 max(c₀ k0u,
  c₁ kg)]^(1/2) for the r = 2 option of least bound in that slab, that bracket then refined), Y1_k = the
  chosen option's bound. 𝔜^Ω_(2,t) is itself a minimum at each t, so any one option per slab is a valid upper bound;
  no choice is involved there. Every factor is nonnegative and each
  bracket at t ∈ I_k is at most its slab maximum, so the product of slab maxima bounds the integrand on the slab.
- **Options fixed per slab**: each slab takes **the option of least upper bound, ∘ winning ties** (an option replaces
  the incumbent only if it is lower by more than 10⁻¹² relative (`TIE`); ∘ first, then ascending weight, form 1 before
  form 2: the evaluator's order). The bounds compared are refined ones. Refining 194 brackets (97 weights × the two
  r = 3 forms) and 49 values of 𝔲_M in every slab would cost 243 B&B runs, so each option's bracket is bounded by a
  fixed combination of nine **decomposed brackets** that do not depend on the option, and these are refined once:
  [𝔳₀⁶R⁻³𝔨₂′], [𝔳₀⁶R⁻³D²𝔨₂′], [𝔳₀⁶R⁻³D𝔨₂′], [𝔳₀⁶R⁻³LP2] for the r = 3 options (form 1: μ(𝔲[·] + 18[·D²]/𝔲) + 2[LP2]/𝔲;
  form 2: μ(𝔲[·] + 6[·D]) + [LP2]/𝔲), the four analogues with 𝔳₀⁴R⁻³, 𝔨₀^j and 𝔨_γ for the r = 2 options (form 1:
  max(𝔲[·] + 8[·D²]/𝔲, 2[𝔨_γ]/𝔲), form 2: max(𝔲[·] + 4[·D], [𝔨_γ]/𝔲)), and [𝔳₀⁶R⁻³D²] for 𝔱_(3,0)(𝔲_M) (the sup of a sum
  is at most the sum of the sups, that of a max the max of the sups). Each option's bound is the smaller of this and its
  own base-cell bound. ∘ = ((μ 𝔱_(3,0)(𝔲_M) + 𝔱_(3,1)(𝔲_M) M_k[l2]²) M_k[kk2])^(1/2) with 𝔲_M the least of the 49 for
  that slab. Once chosen, the option's own bracket is refined by B&B in its slabs (for ∘ its 𝔱_(3,0)(𝔲_M) bracket;
  𝔱_(3,1), [𝔩(𝔙₂)] and [𝔨₂] are refined plain brackets), and the r = 2 inner option of 𝔜^Ω_(2,t) likewise. Refinement
  only lowers the chosen bound. A selection on unrefined base-cell bounds, the first version, chose options whose
  refined bounds were up to 2 % above the best (§5). The same o_k (and 𝔲_M) is used in 𝔜′_(o_k) for 𝔯_M. A per-slab
  choice is constant on finitely many intervals, so each option is assigned on a Borel set (§1.4).
- **𝔯_w** = μ^(−3/2)(Σ|I_k| M_k[𝔟_o] + Σ|J_l| M_l[𝔟_i]) without weight; computed both for the two coefficients
  separately (the evaluator's split form, ϱR_ϱ + η₀R₀) and for the text's sup of the combination at the record's
  (ϱ, η₀).
- **𝔯_M, ε_M**: per slab with S_M's factors and ς_k = M_k[k₂^z](1 − 𝔵^z)⁻¹ A_k^(1/2), A_k the face-area bound below;
  𝔜′_(o_k) = 7(μ/ν)^(3/2)(c₁ M_k[v6R3 dg2]/2)^(1/2) ς_k ((∂_γ¹)² stubbed by \|∂_γ\|², as the evaluator does), 𝔜′_∘ =
  7(μ/ν)^(3/2)(M_k[v6R3 dg2]/𝔲_M)^(1/2) ς_k, 𝔜″₁ = μ^(3/2)π(98 M_k[𝔳₀⁶])^(1/2), 𝔜″₂ = μ^(3/2)π(686 M_k[𝔳₀⁴])^(1/2),
  𝔛′ = 301^(1/2) 𝔗 (μ/ν)² C4 M_k[v8R3]^(1/2) ς_k.
- **Face L² norms (ε) and face areas** (`Lines`, `face_sq_up`, `S_norm`): Σ₁(t, v*) is parametrised by v with
  dτ₂/(1 − κκ′) = dv (Σ₂ by u, dτ₁/(1 − κκ′) = du). A face of slab k meets grid row j only in cells of row j that meet
  slab k, in a v-set of measure at most the row's height h_j inside [½, v*]; so
  ∫_(Σ₁(t,v*)) g dv ≤ Σ_j h_j max_(cells of row j meeting I_k) [g]_cell for every t ∈ I_k, with g the squared integrand
  times the leaf density and e^(−Φ_i(τ₂)) bounded per cell from Φ_i(τ₂,lo) (Σ₂: e^(−Φ_o(τ₁)) from τ₁,lo), the face's
  common factor e^(−Φ_o(t)) taken out as above. The height of row j for slab k is the row's height cut to the largest
  extent any face of the slab has in that row (`top_k`: the face's v-range [½, v_top(t)] is concave in t, so its
  maximum over the slab is at an end or at the kink, exactly). The rows may be those of a regular sub-grid (`depth` d:
  every base cell split d times), which removes the partial-row slack. [R-SLAB-G: on the evaluator's grid, whose first
  node is one ulp above −10, an unsplittable one-ulp column stays at depth 0 and the rows keyed by v0 overlapped, so
  for d ≥ 1 the sum counted half of each split row twice: a valid but looser bound that grew with d. In
  S/rslabg/code_fix/ the rows are the partition refined by every cell's range, a cell in every row it covers. Every
  validation run used d = 0, which was exact. Re-run there: the S-norm selftests pass with unchanged figures, and at (1,
  D_A), K = 800, the bound falls with d: +0.047 / +0.026 / +0.015 / +0.009 decades above the record at d = 0 / 1 / 2 /
  3, where the original rose] ‖·‖_(1,t) ≤ e^(−Φ_o(t)/2)(that sum)^(1/2) and 𝒮 ≤ Σ_k W⁻_k (·)^(1/2) + Σ_l W′⁻_l
  (·)^(1/2), W⁻_k = ∫_(I_k) e^(−Φ_o/2) (`wint_neg`), rounded up.

## 3. Selftests (`selftest.py`)

51 checks, all PASS: 49 in the full run (463 s, log `selftest_leaf.log`) and the 2 leaf checks added after it
(`python3 selftest.py leaf`, 14 s, log `selftest_leafonly.log`; the full run now includes them).

The closed-form cases use a PROVED `FuncProvider`, which takes monotone functions and gives exact enclosures. The rates
are constant, a_o = 0.9 and a_i = 0.7, so φ = 0.9(τ₁ + 10) + 0.7(τ₂ − ½). The faces are cut by u = −10 for
t < −10 + κ′(v* − ½) = −9.97 on Σ₁, and by v = ½ for t < ½ + κ(u* + 10) on Σ₂.

The S_F tests and their controls use the integrand e^(γu). On a face, γu + φ/2 is linear in the face's parameter, so
the face supremum sits at one of the face's two ends. That end is computed per t; the outer integral uses Simpson's
rule on 400,001 points (`exact_SF_num`). The S-norm tests use the density 1, with the inner integral in closed form.
Every case is run at u* = −2 and at u* = −11/10.

| test | what it checks | result |
|---|---|---|
| geometry | 3,631 random points of the faces Σ₁(t, v*), with t in each of 37 slabs, on a random 11 × 9 grid: every point must lie in a cell of its slab's incidence | 0 missed |
| **negative control**, geometry | the incidence computed with κ′ of the wrong sign | 15 points missed: rejected |
| interval arithmetic | outward rounding on 1,000 random products, sums and square roots; slab widths must sum exactly to u* + 10 (= 89/10) and round up | pass |
| S_F | both face integrals of e^(0.3u) e^(φ/2) at n = 8, 32, 128 and 512 slabs, refined: every value at or above the exact one, with the slack falling at least 10× | Σ₁ slack 0.146 → 0.0033, Σ₂ 0.018 → 0.0015 (u* = −2); 0.160 → 0.0027 and 0.020 → 0.0016 (u* = −11/10). 4,200–4,600 refinements per face at n = 512 |
| **negative control** S_F | τ₁ = u − κ′(v − ½) for every cell, base and refined, at 512 slabs, refined | e^(−u): −4.1 %, −4.3 %, rejected. Its positive twin (the same run with the correct τ₁) gives +1.2 % and +1.6 % |
| **negative control** S_F | e^(−φ/2) in place of e^(φ/2) in the bracket | −62 %: rejected |
| **negative control** S_F | incidence shifted by one slab (cells meeting I_k credited to I_(k+1)); 8 slabs, so the shift moves whole cells | e^(u): −42 %, −46 %: rejected. The correct incidence on the same 8 slabs, unrefined, is a bound (+57 % to +111 %) |
| S_M, constant brackets | all brackets constant, U_Ω = {1, 4}: the sum must lie at or above √2 ∫ e^(φ(t,v*)/2) dt | slack 7.6·10⁻¹⁵ (256 slabs): the factored weight integral is exact for constant rates |
| S_M tie | ∘ and the option (𝔲 = 1, form 2) both give 𝔜 = √2, so ∘ must be taken | ∘ taken in 256 of 256 slabs |
| S_M least bound | 𝔲_M = 2 breaks the tie (∘ → √2.5), so the option (1, form 2) must be taken | taken in every slab |
| Ball provider | S_F of e^(0.3u) with the point functions written in Ball arithmetic (`BallProvider`, the RIG-FAST layer), 128 slabs: a bound, labelled PROVED, and equal to the `FuncProvider` run | slack 0.0104 (Σ₁) and 0.0034 (Σ₂) at u* = −2, 0.0105 and 0.0039 at −11/10; relative difference to `FuncProvider` 1.1·10⁻¹⁵; label PROVED |
| leaf reading | a(x) = (1, 0), b(x) = (0, 1) at the two x nodes of a `GridFloatProvider`: the bracket [a b] per x node must be 0; per whole leaf and per x interval it is 1 (valid bounds of the interpolant, whose a b = x(1 − x) peaks between the nodes) | 1.5·10⁻³²³ (nodes), 1.000 (intervals, whole) |
| control, leaf reading | [a] [b] as two brackets must be ≥ 1 in every reading | 1.000 in all three |
| S-norm with e^(−φ) | ∫ ‖1‖_(1,t) dt and ∫ ‖1‖_(2,t) dt at (n, line depth) = (16, 0), (64, 1), (256, 3): an upper bound, with the slack falling at least 3× | Σ₁ slack 0.049 → 0.0086, Σ₂ 0.081 → 0.011 (u* = −2); 0.049 → 0.0086 and 0.090 → 0.012 (u* = −11/10) |
| S-norm, weight 1 | the same without e^(−φ), which is the evaluator's form, at (16, 0), (64, 1), (1024, 3) | 1.7·10⁻³ → 4.0·10⁻⁴ (Σ₁) and 9.0·10⁻³ → 4.5·10⁻⁴ (Σ₂); the same at u* = −11/10 |
| **negative control** S-norm | every line height halved | −26 %: rejected |

[R-SLAB-G] **Re-run.** R-SLAB-G re-ran selftest.py whole on copies of these modules: 51 PASS, 0 FAIL, and the 51 PASS
lines are identical, to the last printed digit, to selftest_leaf.log and selftest_leafonly.log.

[R-SLAB-G] **What the selftests do not cover.** 𝔯_w, 𝔯_M and ε_M have no selftest: `r_w`, `r_M` and the ε_M
coefficient are never run against a closed form (they are validated against the evaluator in §6, item 7). S_M is
tested with constant brackets and 𝔠^Mq₂ = 0 (selftest.py:178), so its second part, 𝔜^Ω_(2,t) with its inner r = 2
minimum, 𝔛₂ and the decomposed 𝔜₂ brackets are never run, and with D = 0 the two forms differ only through 𝔲; the
comment at selftest.py:191 announces a negative control (a choice by the greatest bound) that is not implemented.
`GridFloatProvider` appears only in `t_leaf`: its interpolation, its clamp and the extension column are untested, since
every selftest grid ends at u*; and every one starts at −10 exactly, which is why the overlapping rows of the S-norm at
line depth ≥ 1 on the evaluator's grid (§2.5) went unseen. Mode `uv`, equal-mass slabs and `wint` with piecewise-linear
rates (the selftests use constant rates, for which `wint` is exact) are exercised only by the validation. The negative
control with e^(−φ/2) is set beside the refined 512-slab run, not beside an unrefined twin; its −62 % makes that
immaterial.

The selftests taught six things, and each is now in the code.

- **Ties need a tolerance.** The outward-rounded bounds of ∘ and of an option follow different rounding paths, so an
  exact tie was decided by an ulp in the option's favour: the first run took the option in 256 of 256 slabs. A tie is
  now a relative difference below 10⁻¹² (`TIE`), and ∘ wins it.
- **Flat brackets must stop refining.** With nothing to gain, the branch and bound refined the arg-max to depth 6 in
  every slab, and the S_M test ran for over ten minutes. It now stops after 12 refinements in a row that each lowered the
  slab's maximum by less than rtol (`patience`). Stopping early can only leave the bound larger.
- **Factoring the weight blinds a constant integrand.** Once e^(Φ_o(τ₁)/2) is integrated exactly per slab (§2.3), a
  constant integrand makes the Σ₁ bracket depend on τ₂ alone, so the earlier controls on the integrand 1 no longer see
  τ₁. The controls now use e^(±γu). A wrong incidence is wrong if some admissible input exposes it, and which sign of γ
  does so depends on the direction of the error.
- **A wrong incidence must be kept through refinement and not hidden in the cell slack.** With e^(±0.3u) on unrefined
  base cells, the wrong κ′ still passed as a bound (+3.4 % to +6.4 %): a base cell's supremum covers more than the face.
  Refining does not help on its own, because refined children recompute their τ-ranges correctly and heal the error.
  The control therefore patches `slabg.tau1` while the cells are built and refined, uses γ = ±1, and is set beside its
  correct twin.

- **A bracket must be maximised over the leaf after it is formed.** The stub first took each point function's range
  over all 15 x nodes, so a bracket of several factors multiplied maxima attained at different x. On real data this left
  the S_M option brackets 3 % above their sampled maxima at the top slabs of (1, D_A), and the B&B, finding those cells
  loose, refined them to depth 6 without gain. The provider now returns per-leaf-piece enclosures, the bracket is formed
  per piece, and `t_leaf` pins it.
- **The S_M test now costs more.** The nine decomposed brackets (§2.5) are refined in all 256 slabs of the
  constant-bracket test, where nothing can be gained, until `patience` stops them; the full run went from 139 s to 463 s.

There is also a geometric fact. On Σ₁ the faces for t ∈ [−10, −9.97] are cut by u = −10 and are short. With weight 1,
the first slab's supremum of the face length therefore exceeds its mean until the slabs are narrower than
κ′(v* − ½) = 0.03, which is why the weight-1 S-norm test runs at n = 1,024.

## 4. Validation against the evaluator (S_F, S_M), case by case

### 4.1 The inputs

The evaluator is S/comb27/levelM_dz.py (md5 38c26247), and it is read only. A copy of it, `ev/levelM_sg.py`, makes one
change: it writes every array the leaves are formed from to `ev/sgdump_*.npz`. It writes them at the record optimum of
COMB27's XSC table under the rule `1|-`, on the full grids of runC.sh, so the pair set, and with it the rates, is the
record's.

The four runs reproduce the record's json **on every key** (`ev/levelV_*_SG.json` against
`comb27/levelV_s*_4_*_vq_dDK_XSC.json`). A first attempt restricted to the optimum's (θ, s_b, …) did not reproduce
them: at (2, D_A) its lSF was 13.6132 against 13.6226, because the rates depend on the pair set. Those dumps are kept
in `ev/restricted/` and are not used.

The stub (`GridFloatProvider`) is fed the dumped point arrays on the evaluator's own (u, v, x) grid:
(nu, nv, nx) = (24, 37, 15) in D_A and (48, 37, 15) in D*. It is also fed the couplings. C_(E,3) and C_(E,4) are read
off the evaluator's FQ/F4 ratios, which spread by at most 1.6·10⁻¹⁶. The rates are the evaluator's a_o and a_i on its
nodes, as `PLRate`s.

Load checks: every face maximum the evaluator forms (Ω̂, 𝔨₂, 𝔪, 𝔵₃, 𝔵₄, 𝔩₂) is recomputed from the stub arrays to
within 7·10⁻¹⁶ relative, and φ to within 1.8·10⁻¹⁵.

### 4.2 What is compared

Each leaf is given in log10. The columns are differences between successive readings, so every difference in the
chain is named by the column that measures it, together with its sign.

| column | what it is | what the difference measures |
|---|---|---|
| E | the record's leaf (XSC json: SFoi, SMab) | |
| E′ − E | the leaf recomputed here from the dumped arrays by the evaluator's own formula (trapezoid over its u-rows) | the reading of the dump; 0 in every case |
| Et − E′ | the text's factors (§1.3) on the evaluator's rows: face maxima per u-row, and per row the option of least value with ∘ winning ties | **(i) the factor forms** (S_M only) |
| Tuv − Et | the text's face Σ₁(t, v*), sampled finely (t on the refined grid of §4.6, 200 to 300 points on each slanted face, stub interpolated) with the evaluator's weight φ(u, v), integrated to u* | **(ii) the face and the quadrature**: slanted face against grid column, fine t against 24 or 48 rows, and the strip up to u* |
| Ttau − Tuv | the same with the text's weight φ = Φ_o(τ₁) + Φ_i(τ₂) | **(iii) the argument of φ** (S_F only; S_M's w_t has φ(t, v*) = Φ_o(t) + Φ_i(v*) in both readings) |
| B(K) − Ttau | the slab bound with K slabs in each of τ₁ and τ₂ | **(iv) the slab slack**, which must be ≥ 0 (Ttau is a quadrature, so ≥ 0 holds up to its own error) |
| B − E | the slab bound at the largest K against the record | the side the bound errs on |

The T columns are quadratures of the stub, not bounds. They estimate the text's τ-integral of the stub, so that the
slab sum can be held against it. B is the outward-rounded slab sum, labelled FLOAT because the stub is.

### 4.3 The runs

Each case is run by `validate.py` with **equal-mass slabs** (§2.1, mix 0.2) at K = 50, 200 and 800 slabs in each of τ₁
and τ₂, refined (dmax 6, 400 refinements per slab and bracket, rtol 10⁻³, patience 12), in mode `tau` (the text). S_M is
run at K = 50 and 200 only: at K = 200 it already takes 14 to 20 minutes a case (§5), and K = 800 would take more than an
hour. Mode
`uv` (the evaluator's weight, unfactored) is run for S_F at K = 200 as a check of the weight factoring. Every number is
log10 of the leaf in the record's own normalisation (the json's SFoi and SMab, μ^(−3/2) included). The runs with
uniform slabs, made first with the first version of the code (whole-leaf reading, selection on base-cell bounds), are
kept in `*_val.json` and are used only in §5.

Each table is followed by these lines:
- the case's cost;
- (ii) split into its face part and its quadrature-and-strip part (§4.6);
- the quadrature's own error, and how far the first, uniform-t quadrature was off (§4.6);
- the refinement counts;
- the options the slabs took and the evaluator's row choices;
- the text-over-evaluator factor ratios per row (min, median, max), which column (i) comes from;
- the factor check `SMu_check` (§4.6) and the grid.

The T columns use the refined quadrature of §4.6.

#### (1, D_A)  (`sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1_valw.json`)

| leaf | E | E′−E | Et−E′ (i) | Tuv−Et (ii) | Ttau−Tuv (iii) | B(50)−Ttau | B(200)−Ttau | B(800)−Ttau | B(uv,200)−Tuv | B(800)−E |
|---|---|---|---|---|---|---|---|---|---|---|
| S_F, Σ₁ part | 14.4983 | 0 | — | -0.0177 | +0.0714 | +0.0112 | +0.0040 | +0.0023 | +0.0103 | +0.0560 |
| S_F, Σ₂ part | 14.8679 | 0 | — | -0.0203 | +0.0903 | +0.0139 | +0.0043 | +0.0017 | +0.0080 | +0.0717 |
| S_M, 𝔠^Mq₁ part | 13.5362 | 0 | -0.0202 | +0.0289 | +0.0000 | +0.0363 | +0.0154 | n/a | — | +0.0241 (K=200) |
| S_M, 𝔠^Mq₂ part | 12.9804 | 0 | -0.0007 | +0.0288 | +0.0000 | +0.0354 | +0.0149 | n/a | — | +0.0430 (K=200) |

cost: tau|50: S_F 5.5 s, S_M 297 s, cells 846 → 65028; tau|200: S_F 21.5 s, S_M 1218 s, cells 846 → 172809; tau|800: S_F
55.0 s, S_M —, cells 846 → 47337; uv|200: S_F 28.6 s, S_M —, cells 846 → 38920; quadratures T 40 s; total 1667 s (ii)
split: the face (T on the evaluator's own rows − Et): SF_o -0.0314, SF_i -0.0210, SM_A -0.0046, SM_B -0.0049; the
quadrature and the strip (Tuv − T on its rows): SF_o +0.0137, SF_i +0.0007, SM_A +0.0335, SM_B +0.0337 quadrature T:
refined t grid; its own error |T(NSUB 16) − T(NSUB 8)| (tau): SF_o 2.5e-06, SF_i 4.3e-07, SM_A 7.6e-06, SM_B 1.6e-08; T
− T on uniform t (first version): SF_o -0.0000, SF_i +0.0000, SM_A -0.0001, SM_B -0.0000 refinements: tau|50: S_F [1813,
617], S_M 126656; tau|200: S_F [9504, 2522], S_M 511543; tau|800: S_F [40795, 9844], S_M None options: tau|50: ∘ in 0
slabs, form 2 in 50; tau|200: ∘ in 0 slabs, form 2 in 200 | evaluator rows {'circ_rows': 0, 'eval_new_rows': 24, 'rows':
24} | text/eval factor ratios (min, median, max) {'X1': (1.0, 1.0, 1.0), 'Y1': (0.9452, 0.9677, 0.9768), 'X2': (0.9987,
0.9997, 0.9998), 'Y2': (1.0, 1.0, 1.0)} | SMu_check 6.0e-04 | grid {'nu': 24, 'nv': 37, 'nx': 15, 'u_last':
-2.022803752199952, 'u_first': -9.999999999999998}

#### (2, D_A)  (`sgdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1_valw.json`)

| leaf | E | E′−E | Et−E′ (i) | Tuv−Et (ii) | Ttau−Tuv (iii) | B(50)−Ttau | B(200)−Ttau | B(800)−Ttau | B(uv,200)−Tuv | B(800)−E |
|---|---|---|---|---|---|---|---|---|---|---|
| S_F, Σ₁ part | 13.4195 | 0 | — | -0.0096 | +0.0704 | +0.0192 | +0.0074 | +0.0051 | +0.0122 | +0.0659 |
| S_F, Σ₂ part | 13.6309 | 0 | — | -0.0098 | +0.0816 | +0.0452 | +0.0141 | +0.0047 | +0.0165 | +0.0766 |
| S_M, 𝔠^Mq₁ part | 12.5100 | 0 | -0.0362 | -0.0024 | +0.0000 | +0.0281 | +0.0111 | n/a | — | -0.0276 (K=200) |
| S_M, 𝔠^Mq₂ part | 11.7205 | 0 | -0.0030 | -0.0097 | +0.0000 | +0.0248 | +0.0089 | n/a | — | -0.0038 (K=200) |

cost: tau|50: S_F 2.2 s, S_M 206 s, cells 846 → 57577; tau|200: S_F 9.2 s, S_M 838 s, cells 846 → 145442; tau|800: S_F
40.0 s, S_M —, cells 846 → 24379; uv|200: S_F 16.0 s, S_M —, cells 846 → 15564; quadratures T 25 s; total 1137 s (ii)
split: the face (T on the evaluator's own rows − Et): SF_o -0.0230, SF_i -0.0117, SM_A -0.0197, SM_B -0.0253; the
quadrature and the strip (Tuv − T on its rows): SF_o +0.0135, SF_i +0.0019, SM_A +0.0173, SM_B +0.0156 quadrature T:
refined t grid; its own error |T(NSUB 16) − T(NSUB 8)| (tau): SF_o 1.3e-06, SF_i 1.2e-06, SM_A 2.2e-05, SM_B 2.2e-05; T
− T on uniform t (first version): SF_o +0.0000, SF_i +0.0000, SM_A -0.0001, SM_B -0.0001 refinements: tau|50: S_F [890,
583], S_M 115915; tau|200: S_F [4171, 2390], S_M 444744; tau|800: S_F [17086, 9517], S_M None options: tau|50: ∘ in 0
slabs, form 2 in 50; tau|200: ∘ in 0 slabs, form 2 in 200 | evaluator rows {'circ_rows': 0, 'eval_new_rows': 24, 'rows':
24} | text/eval factor ratios (min, median, max) {'X1': (1.0, 1.0, 1.0), 'Y1': (0.9166, 0.9426, 0.9635), 'X2': (0.9896,
0.9991, 0.9995), 'Y2': (1.0, 1.0, 1.0)} | SMu_check 2.0e-04 | grid {'nu': 24, 'nv': 37, 'nx': 15, 'u_last':
-2.022803752199952, 'u_first': -9.999999999999998}

#### (1, D*)  (`sgdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1_valw.json`)

| leaf | E | E′−E | Et−E′ (i) | Tuv−Et (ii) | Ttau−Tuv (iii) | B(50)−Ttau | B(200)−Ttau | B(800)−Ttau | B(uv,200)−Tuv | B(800)−E |
|---|---|---|---|---|---|---|---|---|---|---|
| S_F, Σ₁ part | 20.3277 | 0 | — | -0.6134 | +0.5565 | +0.0206 | +0.0058 | +0.0036 | +0.0150 | -0.0534 |
| S_F, Σ₂ part | 21.0888 | 0 | — | -0.7530 | +0.7294 | +0.0210 | +0.0063 | +0.0024 | +0.0121 | -0.0212 |
| S_M, 𝔠^Mq₁ part | 19.0414 | 0 | -0.0009 | -0.1827 | +0.0000 | +0.0162 | +0.0076 | n/a | — | -0.1759 (K=200) |
| S_M, 𝔠^Mq₂ part | 18.7655 | 0 | -0.0012 | -0.1561 | +0.0000 | +0.0174 | +0.0090 | n/a | — | -0.1482 (K=200) |

cost: tau|50: S_F 3.8 s, S_M 232 s, cells 1485 → 50677; tau|200: S_F 30.0 s, S_M 908 s, cells 1485 → 140043; tau|800:
S_F 77.8 s, S_M —, cells 1485 → 52448; uv|200: S_F 39.8 s, S_M —, cells 1485 → 33440; quadratures T 29 s; total 1320 s
(ii) split: the face (T on the evaluator's own rows − Et): SF_o -0.6080, SF_i -0.7525, SM_A -0.1752, SM_B -0.1483; the
quadrature and the strip (Tuv − T on its rows): SF_o -0.0054, SF_i -0.0005, SM_A -0.0075, SM_B -0.0077 quadrature T:
refined t grid; its own error |T(NSUB 16) − T(NSUB 8)| (tau): SF_o 7.3e-05, SF_i 1.1e-07, SM_A 8.7e-05, SM_B 9.0e-05; T
− T on uniform t (first version): SF_o -0.0126, SF_i -0.0000, SM_A -0.0732, SM_B -0.0752 refinements: tau|50: S_F [1862,
632], S_M 95500; tau|200: S_F [12354, 2575], S_M 365989; tau|800: S_F [53076, 10018], S_M None options: tau|50: ∘ in 0
slabs, form 2 in 50; tau|200: ∘ in 0 slabs, form 2 in 200 | evaluator rows {'circ_rows': 0, 'eval_new_rows': 48, 'rows':
48} | text/eval factor ratios (min, median, max) {'X1': (1.0, 1.0, 1.0), 'Y1': (0.9504, 0.9929, 1.0), 'X2': (0.9992,
0.9998, 1.0), 'Y2': (1.0, 1.0, 1.0)} | SMu_check 2.0e-03 | grid {'nu': 48, 'nv': 37, 'nx': 15, 'u_last': -1.1,
'u_first': -9.999999999999998}

#### (2, D*)  (`sgdump_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1_valw.json`)

| leaf | E | E′−E | Et−E′ (i) | Tuv−Et (ii) | Ttau−Tuv (iii) | B(50)−Ttau | B(200)−Ttau | B(800)−Ttau | B(uv,200)−Tuv | B(800)−E |
|---|---|---|---|---|---|---|---|---|---|---|
| S_F, Σ₁ part | 17.2773 | 0 | — | -0.3067 | +0.2894 | +0.0298 | +0.0081 | +0.0036 | +0.0150 | -0.0137 |
| S_F, Σ₂ part | 17.7242 | 0 | — | -0.3790 | +0.3754 | +0.0497 | +0.0151 | +0.0049 | +0.0184 | +0.0013 |
| S_M, 𝔠^Mq₁ part | 15.8074 | 0 | -0.0116 | -0.0842 | +0.0000 | +0.0286 | +0.0091 | n/a | — | -0.0868 (K=200) |
| S_M, 𝔠^Mq₂ part | 15.3371 | 0 | -0.0025 | -0.0734 | +0.0000 | +0.0318 | +0.0100 | n/a | — | -0.0659 (K=200) |

cost: tau|50: S_F 2.3 s, S_M 224 s, cells 1485 → 63418; tau|200: S_F 11.7 s, S_M 875 s, cells 1485 → 177551; tau|800:
S_F 91.1 s, S_M —, cells 1485 → 58294; uv|200: S_F 28.7 s, S_M —, cells 1485 → 29280; quadratures T 36 s; total 1269 s
(ii) split: the face (T on the evaluator's own rows − Et): SF_o -0.3026, SF_i -0.3812, SM_A -0.0808, SM_B -0.0703; the
quadrature and the strip (Tuv − T on its rows): SF_o -0.0041, SF_i +0.0022, SM_A -0.0035, SM_B -0.0031 quadrature T:
refined t grid; its own error |T(NSUB 16) − T(NSUB 8)| (tau): SF_o 4.5e-05, SF_i 4.1e-07, SM_A 3.9e-05, SM_B 3.6e-05; T
− T on uniform t (first version): SF_o +0.0000, SF_i +0.0000, SM_A +0.0000, SM_B +0.0000 refinements: tau|50: S_F [649,
610], S_M 102493; tau|200: S_F [6416, 2446], S_M 376279; tau|800: S_F [34342, 9361], S_M None options: tau|50: ∘ in 0
slabs, form 2 in 50; tau|200: ∘ in 0 slabs, form 2 in 200 | evaluator rows {'circ_rows': 0, 'eval_new_rows': 48, 'rows':
48} | text/eval factor ratios (min, median, max) {'X1': (1.0, 1.0, 1.0), 'Y1': (0.9305, 0.9844, 1.0), 'X2': (0.9924,
0.9981, 0.9999), 'Y2': (1.0, 1.0, 1.0)} | SMu_check 2.0e-04 | grid {'nu': 48, 'nv': 37, 'nx': 15, 'u_last': -1.1,
'u_first': -9.999999999999998}



### 4.4 The grid's end and the strip

In D_A the evaluator's last u row is −2.0228, so its trapezoid stops 0.0228 short of u* = −2. The base cells get an extra
column [−2.0228, −2] (`ext` u_hi = 0.0228 in the case lines), where the stub is the interpolant clamped to its last row.
The strip is where the weight is largest, so it matters: it is most of the +0.029 in column (ii) of S_M at (1, D_A). A
proved provider covers it by its own enclosure (§6, item 4(c)). In D* the evaluator's last row is the float −1.1, which
lies 8.9·10⁻¹⁷ below u* = −11/10: the extension column is one ulp (2.2·10⁻¹⁶) wide [R-SLAB-G], cannot be halved, and is
excluded from refinement by `Cells.splittable`; it changes nothing measurable.

### 4.5 The options

In every slab of every run the least bound was an option of **form 2**, never ∘, and the evaluator's rows agree: none
takes ∘ (`circ_rows` 0), and its new-option flag is set in every row. The weights chosen vary along τ₁. In the top slabs
of (1, D_A), where most of S_M sits, the r = 2 inner option is (𝔲 = 0.0750, form 2), and a fine sampling of every option
over the slab confirms it as the best single option there (`diag_y2.py`).

### 4.6 The differences, one by one

**The quadrature T had to be refined first.** The first T used uniform t: 1,200 points for S_F and 500 for S_M. In D*
that is too coarse. The evaluator's grid clusters at u* (its last u steps are 0.0026, 0.0015 and 0.0005), a_o reaches 159
at u* = −1.1, and the S_M integrand there e-folds over about 0.013 in t. A trapezoid with steps of 0.018 overestimates
such an integrand. At (1, D*) it put Ttau 0.073 decades too high on S_M and 0.013 on S_F's Σ₁, and so made B(K) − Ttau
**negative**: −0.057 at K = 50 and −0.066 at K = 200 on S_M, −0.009 at K = 800 on Σ₁. It is the quadrature's error and
not the bound's. T now runs on the uniform points together with every interval of the evaluator's own nodes cut into 16
(`validate.tgrid`). Its error, measured as |T(16 pieces) − T(8 pieces)|, is at most 9·10⁻⁵ decades in every case and on
every leaf, and with it every B(K) − Ttau is positive. In D_A the refinement moves T by at most 10⁻⁴. The old values are
kept in each json as `T_lin`.

**E′ − E = 0 in every case and on every leaf.** The dump is read exactly: the leaves recomputed from the dumped arrays by
the evaluator's own formula equal the record's json. As a further check of the factor reading, the evaluator's stored S_M
row integrands are rebuilt from its own dumped factors (`SMu_check`). They agree to 6·10⁻⁴ relative at (1, D_A), 2·10⁻⁴
at (2, D_A) and (2, D*), and 2·10⁻³ at (1, D*). This checks how I read the evaluator's factors, and it enters no column.

**(i) Et − E′, the factor forms (S_M only).** This is where the text and the evaluator differ in what they bound, not in
how they integrate. In the evaluator's r = 3 option the two terms μ c₀ 𝔨₂′ and c₁ LP2 are maximised **separately** over
the face and then added (p1 + p2, each a separate maximum, divided by 𝔨₂). The text bounds the supremum of the sum,
[𝔳₀⁶R⁻³(μ c₀ 𝔨₂′ + c₁ LP2)]_t (eq:tl5-hflambda-factors). The supremum of a sum is at most the sum of the suprema, so
**the text's 𝔜₁ is smaller**, by a factor of 0.92 to 1.00 per row (the ratio lines above). The column on the 𝔠^Mq₁ part
is −0.020 at (1, D_A), −0.036 at (2, D_A), −0.001 at (1, D*) and −0.012 at (2, D*). On the 𝔠^Mq₂ part only 𝔛₂ differs,
by at most 1 % (its terms are likewise summed as separate maxima in the evaluator), and 𝔜₂ agrees exactly. Per row,
neither the text's least option nor the evaluator's choice is ∘ in any row of any case (`circ_rows` 0, and the
evaluator's `tk` flag marks every row as the new option). Which option each picks was not compared row by row. **Side:**
the text is smaller.

**(ii) Tuv − Et, the face, the quadrature and the strip**, all with the evaluator's weight φ(u, v). The case lines split
it in two by running the same quadrature on the evaluator's own rows only (`T_rows`):
- **The face** (T_rows − Et). The evaluator's face is the grid column at fixed u, v ∈ [½, 7/2]. The text's Σ₁(t, v*) is
  slanted (u = t − κ′(v − ½)) and stops at τ₂ = v*, that is at v ≈ 3.41. With the evaluator's weight, the slant costs
  e^((Φ_o(t) − Φ_o(t − κ′(v − ½)))/2) at the top of the face. In D_A that is small: −0.005 to −0.031. In D*, where a_o
  near u* is 100 to 160, it is **−0.30 to −0.75 decades on S_F** and −0.07 to −0.18 on S_M. On S_M it is the shorter face
  alone, since w_t's weight is the same in both readings.
- **The quadrature and the strip** (Tuv − T_rows). This is the evaluator's trapezoid over its 24 or 48 rows against the
  fine t grid, together with the strip [−2.0228, −2] of D_A that the evaluator's trapezoid omits (§4.4). In D_A the strip
  dominates and the part is positive: +0.014 on Σ₁ and +0.016 to +0.034 on S_M (Σ₂ has no strip, +0.001 to +0.002). In
  D*, where there is no strip, it is −0.008 to +0.002.

**(iii) Ttau − Tuv, the argument of φ (S_F only).** The text's weight is φ = Φ_o(τ₁) + Φ_i(τ₂) (prop:tl5-hf-linear). On
D̄, τ₁ = u + κ′(v − ½) ≥ u and τ₂ = v + κ(u + 10) ≥ v. The rates are nonnegative, so Φ is nondecreasing and **the text's
weight is the larger at every point**. The column is +0.070 to +0.090 in D_A and +0.29 to +0.73 in D*. On Σ₁(t, v*), τ₁ =
t exactly, so the text's weight gives back what the slanted face cost in (ii), and in D* the two nearly cancel: (ii) +
(iii) is −0.057 and −0.024 at (1, D*), and −0.017 and −0.004 at (2, D*). The brief's "where the text's τ-integral is
larger" is this column. S_M's w_t has φ(t, v*) = Φ_o(t) + Φ_i(v*) in both readings, so the column is 0 there.

**(iv) B(K) − Ttau, the slab slack.** It is nonnegative on every leaf, at every K and in every case: the slab sum is an
upper bound of the stub's τ-integral, as it must be. It is at least 0.0017 decades, against a quadrature error of at most
9·10⁻⁵, and it falls with K (§5.2).

**B − E, the side.** The brief's test is that where the text's τ-integral is larger than the evaluator's leaf
(Ttau > E), the slab sum must lie at or above E. The table below applies it to every leaf at the largest K run. **It
holds wherever it applies.**
- **D_A.** On S_F the text is larger in both cases, (iii) being +0.07 to +0.09, and the bound lies above E by 0.056 to
  0.077. On S_M the sign of Ttau − E is the sum of (i) and (ii). At (1, D_A) the strip wins, the text is larger, and the
  bound lies above E. At (2, D_A) the factor forms and the shorter face win, the text is smaller on both parts, and the
  bound lies below E at K = 200 (−0.028 and −0.004) while still above Ttau.
- **D*.** **The text's integral is smaller than the evaluator's leaf on every leaf**. On S_F the slanted, shorter face
  outweighs the τ argument by 0.004 to 0.057 decades. On S_M the face alone costs 0.07 to 0.18. So the bound lies below E
  on 7 of the 8 leaves (down to −0.176 on S_M at (1, D*)), above Ttau on all 8.

That is allowed: it is the text's factor form and face that give less, not a slab sum that misses anything. It also means
that **in D* the record's leaves overstate the text's S_F and S_M of the same stub**, by up to 0.06 decades on S_F and
0.18 on S_M. There they are conservative, and a run of the text's own integrals can expect up to that much back.

[R-SLAB-G] **In D_A the record's leaves understate the text's integrals, and there the closing binds.** The record's 𝔰_*
is −0.011 at (1, D_A) and −0.009 at (2, D_A), so ε is set by log(0.1/K_c) − log(S_F + S_M) (levelM_dz.py 2571–2573), and
f = sp·ε/conv_s and ϱ (by rt1, 2584–2586) both follow it. With the text's integrals of the stub (Ttau, or the bound B)
in place of the record's, log₁₀(S_F + S_M) rises by +0.040 / +0.048 at (1, D_A) and +0.019 / +0.027 at (2, D_A);
𝒮₀[s₄[2R̂ic]], the weight-1 norm that proofs/P-APPC2.md forms f with, lies at most 0.009 above the record at (1, D_A) (K =
800, line depth 3, on the reader's fixed code), and its ϱ part at or below it. So the need of f falls by 0.040 to
0.057 at (1, D_A) and the printed target f = 10^(−20.62) is about 1/8.8 to 1/9.2 of it; at (2, D_A), from S_F + S_M
alone, 1/9.4 to 1/9.6 (1/9.2 if 𝒮₀ moves as at (1, D_A)). ϱ_t moves the same way if ε's ϱ part is formed with 𝒮₀ as the
evaluator forms it; with the text's 𝒮 (e^(−φ)) its need rises by about 0.83 decades instead. The targets still close;
"one tenth of the bound that its closing needs" is one tenth of the evaluator's need. The proved run should form the D_A
targets from the text's τ-integrals, or keep the factor 1.10 to 1.14 on f in hand. In D* nothing moves. (R-SLAB-G
review, §6 and M1.)

#### The side of every leaf at the largest K run

| case | leaf | Ttau − E | K | B − E | B − Ttau | reading |
|---|---|---|---|---|---|---|
| (1, D_A) | S_F, Σ₁ part | +0.0536 | 800 | +0.0560 | +0.0023 | text larger: B ≥ E required, holds |
| (1, D_A) | S_F, Σ₂ part | +0.0700 | 800 | +0.0717 | +0.0017 | text larger: B ≥ E required, holds |
| (1, D_A) | S_M, 𝔠^Mq₁ part | +0.0087 | 200 | +0.0241 | +0.0154 | text larger: B ≥ E required, holds |
| (1, D_A) | S_M, 𝔠^Mq₂ part | +0.0281 | 200 | +0.0430 | +0.0149 | text larger: B ≥ E required, holds |
| (2, D_A) | S_F, Σ₁ part | +0.0608 | 800 | +0.0659 | +0.0051 | text larger: B ≥ E required, holds |
| (2, D_A) | S_F, Σ₂ part | +0.0719 | 800 | +0.0766 | +0.0047 | text larger: B ≥ E required, holds |
| (2, D_A) | S_M, 𝔠^Mq₁ part | -0.0386 | 200 | -0.0276 | +0.0111 | text smaller ((i), (ii)): B < E, allowed |
| (2, D_A) | S_M, 𝔠^Mq₂ part | -0.0127 | 200 | -0.0038 | +0.0089 | text smaller ((i), (ii)): B < E, allowed |
| (1, D*) | S_F, Σ₁ part | -0.0569 | 800 | -0.0534 | +0.0036 | text smaller ((ii)): B < E, allowed |
| (1, D*) | S_F, Σ₂ part | -0.0236 | 800 | -0.0212 | +0.0024 | text smaller ((ii)): B < E, allowed |
| (1, D*) | S_M, 𝔠^Mq₁ part | -0.1836 | 200 | -0.1759 | +0.0076 | text smaller ((i), (ii)): B < E, allowed |
| (1, D*) | S_M, 𝔠^Mq₂ part | -0.1573 | 200 | -0.1482 | +0.0090 | text smaller ((i), (ii)): B < E, allowed |
| (2, D*) | S_F, Σ₁ part | -0.0173 | 800 | -0.0137 | +0.0036 | text smaller ((ii)): B < E, allowed |
| (2, D*) | S_F, Σ₂ part | -0.0036 | 800 | +0.0013 | +0.0049 | text smaller ((ii)): B ≥ E |
| (2, D*) | S_M, 𝔠^Mq₁ part | -0.0959 | 200 | -0.0868 | +0.0091 | text smaller ((i), (ii)): B < E, allowed |
| (2, D*) | S_M, 𝔠^Mq₂ part | -0.0759 | 200 | -0.0659 | +0.0100 | text smaller ((i), (ii)): B < E, allowed |

## 5. Costs and slack

All times are wall-clock on one thread at nice 19. The four cores carried a production run, a reference solve and other
builders throughout (load average about 7), so a job got roughly half a core. On an idle core the times would be about
half these.

### 5.1 Cost per case (equal-mass slabs, mix 0.2)

| case | base cells | K | S_F time | S_F refinements (Σ₁, Σ₂) | S_M time | S_M refinements | cells made in the step | quadratures T | case total (to its last step) |
|---|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 846 | 50 | 5.5 s | 1813, 617 | 297 s | 126,656 | 65,028 | 40 s | 1667 s |
|  | 846 | 200 | 21.5 s | 9504, 2522 | 1218 s | 511,543 | 172,809 |  |  |
|  | 846 | 800 | 55.0 s | 40795, 9844 | — | — | 47,337 |  |  |
|  | 846 | uv 200 | 28.6 s | 14593, 4813 | — | — | 38,920 |  |  |
| (2, D_A) | 846 | 50 | 2.2 s | 890, 583 | 206 s | 115,915 | 57,577 | 25 s | 1137 s |
|  | 846 | 200 | 9.2 s | 4171, 2390 | 838 s | 444,744 | 145,442 |  |  |
|  | 846 | 800 | 40.0 s | 17086, 9517 | — | — | 24,379 |  |  |
|  | 846 | uv 200 | 16.0 s | 5051, 3751 | — | — | 15,564 |  |  |
| (1, D*) | 1485 | 50 | 3.8 s | 1862, 632 | 232 s | 95,500 | 50,677 | 29 s | 1320 s |
|  | 1485 | 200 | 30.0 s | 12354, 2575 | 908 s | 365,989 | 140,043 |  |  |
|  | 1485 | 800 | 77.8 s | 53076, 10018 | — | — | 52,448 |  |  |
|  | 1485 | uv 200 | 39.8 s | 15398, 5555 | — | — | 33,440 |  |  |
| (2, D*) | 1485 | 50 | 2.3 s | 649, 610 | 224 s | 102,493 | 63,418 | 36 s | 1269 s |
|  | 1485 | 200 | 11.7 s | 6416, 2446 | 875 s | 376,279 | 177,551 |  |  |
|  | 1485 | 800 | 91.1 s | 34342, 9361 | — | — | 58,294 |  |  |
|  | 1485 | uv 200 | 28.7 s | 8816, 3857 | — | — | 29,280 |  |  |


"Cells made in the step" counts the base cells and every child the step's branch and bound created. Each step starts from
fresh base cells, so the K = 800 S_F step, which runs no S_M, makes fewer than the K = 200 step. The case total runs to
the last step that finished; the S_M step at K = 800 is not run (`SMKMAX = 200`).

- **S_F is cheap.** K = 200 takes 9 to 30 s a case and K = 800 takes 40 to 91 s, with 24,000 to 58,000 cells.
- **S_M is the cost.** It takes 206 to 297 s at K = 50 and 838 to 1,218 s at K = 200, with 140,000 to 178,000 cells and
  366,000 to 512,000 refinements. Three things drive it, and each was a choice for a smaller bound:
  - 26 brackets are refined in every slab: the 17 plain brackets and the 9 decomposed ones that give every option a
    refined bound (§2.5).
  - The chosen options' own brackets are refined after them.
  - Since the leaf fix every cell bound is formed on 15 x nodes, not once.

  §5.3 measures what the decomposition buys.
- **The grid's own cells are never the limit.** D_A has 846 base cells and D* 1,485; the refinement makes 30 to 200 times
  as many.
- **The quadratures T** take 25 to 40 s a case, and the refined ones of §4.6, at two resolutions, about a minute.
  They are not part of the machinery.
- [R-SLAB-G] **These are the stub's times**, whose cell enclosure is an array lookup. In a proved run each of the
  0.37 to 0.51 million S_M refinements at K = 200 calls the provider for 26 brackets on every leaf piece, so the
  provider's cost per cell, not the machinery, will set the time; it should be measured on PORT-B's boxes before K is
  fixed.

### 5.2 Slack against K

The slab slack B(K) − Ttau, in decades (column (iv) of §4.3), over all four cases:

| leaf | K = 50 | K = 200 | K = 800 |
|---|---|---|---|
| S_F, Σ₁ part | +0.011 to +0.030 | +0.004 to +0.008 | +0.0023 to +0.0051 |
| S_F, Σ₂ part | +0.014 to +0.050 | +0.004 to +0.015 | +0.0017 to +0.0049 |
| S_M, 𝔠^Mq₁ part | +0.016 to +0.036 | +0.008 to +0.015 | not run |
| S_M, 𝔠^Mq₂ part | +0.017 to +0.035 | +0.009 to +0.015 | not run |

The slack is nonnegative on every leaf at every K in every case, and falls with K. From K = 50 to 200 it falls by a
factor of 1.9 to 3.7, and from 200 to 800 (S_F) by 1.4 to 3.1. It flattens near 0.002 to 0.005 decades. At K = 800 a slab
of τ₁ in D_A is about 0.01 wide, and a cell at depth 6 is 0.005 wide in u: the cells that straddle a slab end can no
longer be cut finer than the slab, and rtol = 10⁻³ (0.0004 decades) also sets a floor. Going lower would need dmax
raised with K.

In D_A the first runs with **uniform** slabs and the first version of the code are kept for comparison:

#### Slack against K: uniform slabs against equal-mass slabs (mix 0.2), log10 B(K) − Ttau

| case | leaf | uniform 50 | weighted 50 | uniform 200 | weighted 200 | uniform 800 | weighted 800 |
|---|---|---|---|---|---|---|---|
| (1, D_A) | S_F, Σ₁ part | +0.0534 | +0.0112 | +0.0132 | +0.0040 | +0.0040 | +0.0023 |
| (1, D_A) | S_F, Σ₂ part | +0.0195 | +0.0139 | +0.0056 | +0.0043 | +0.0020 | +0.0017 |
| (1, D_A) | S_M, 𝔠^Mq₁ part | +0.1609 | +0.0363 | +0.0554 | +0.0154 | +0.0270 | n/a |
| (1, D_A) | S_M, 𝔠^Mq₂ part | +0.2005 | +0.0354 | +0.0983 | +0.0149 | +0.0734 | n/a |
| (2, D_A) | S_F, Σ₁ part | +0.0724 | +0.0192 | +0.0186 | +0.0074 | +0.0073 | +0.0051 |
| (2, D_A) | S_F, Σ₂ part | +0.0382 | +0.0452 | +0.0113 | +0.0141 | +0.0038 | +0.0047 |
| (2, D_A) | S_M, 𝔠^Mq₁ part | +0.0747 | +0.0281 | +0.0244 | +0.0111 | +0.0119 | n/a |
| (2, D_A) | S_M, 𝔠^Mq₂ part | +0.0777 | +0.0248 | +0.0366 | +0.0089 | +0.0257 | n/a |


### 5.3 What moved the slack

The four changes made during validation, measured at (1, D_A), K = 50, against the same Ttau:

| code | slabs | S_F Σ₁ | S_F Σ₂ | S_M 𝔠^Mq₁ | S_M 𝔠^Mq₂ | S_M time | source |
|---|---|---|---|---|---|---|---|
| first version: whole-leaf reading, selection on base-cell bounds | uniform | +0.053 | +0.020 | +0.161 | +0.201 | 80 s | `*_val.json` |
| first version | equal-mass | +0.011 | — | +0.042 | +0.088 | — | `diag_w.py`, NOTES 11:06 |
| + decomposed selection | equal-mass | — | — | +0.043 | +0.067 | 171 s | `diag_fac3_s1A.log`, against its own sampled T |
| + leaf per x node (current) | uniform | +0.053 | +0.020 | +0.154 | +0.151 | 334 s | `diag_smu.py` |
| current without the decomposed selection | equal-mass | (unchanged) | (unchanged) | +0.035 | +0.058 | 136 s | `diag_smu.py` |
| **current** | **equal-mass** | **+0.011** | **+0.014** | **+0.036** | **+0.035** | **297 s** | the validation |

Four things moved the slack.

- **The slab placement is the largest lever.** Uniform to equal-mass slabs takes S_M from 0.154 and 0.151 to 0.036 and
  0.035, and S_F's Σ₁ from 0.053 to 0.011, at the same K. The weight e^(Φ_o/2) rises by about two decades over the last
  unit of τ₁ in D_A, and by far more in D*, so equal widths spend most slabs where the integral is negligible. In D* the
  uniform Σ₁ slack is 0.24 at K = 50 and still 0.19 at K = 200 (below).
- **The leaf reading** matters for brackets of several point functions only, so it leaves S_F unchanged. On S_M it took
  the 𝔠^Mq₂ part from 0.067 to 0.035 with equal-mass slabs, and from 0.201 to 0.151 with uniform ones. The 𝔠^Mq₁ part
  moved by 0.007 in both.
- **The decomposed selection** (§2.5) is worth 0.023 on the 𝔠^Mq₂ part (0.058 against 0.035) and nothing on the 𝔠^Mq₁
  part (0.035 against 0.036). It costs 2.2 times the S_M time. Only the part with 𝔜₂ gains, so decomposing only 𝔜₂'s
  four brackets is the cheaper variant to try; it was not measured.
- **The weight factoring** (§2.3) came before all of these: with the whole weight in the bracket, S_F at K = 50 stood
  0.19 decades above the record.

**Where to put the slabs: S_F's slack against the mix**, K = 50 and 200 (`diag_mix.py`, current code; mix 0 is pure
e^(Φ/2) mass, mix 1 is uniform):

| case | face | K | mix 0 | mix 0.2 | mix 0.5 | uniform |
|---|---|---|---|---|---|---|
| (1, D_A) | Σ₁ | 50 / 200 | +0.011 / +0.004 | +0.011 / +0.004 | +0.015 / +0.005 | +0.053 / +0.013 |
| | Σ₂ | 50 / 200 | +0.017 / +0.006 | +0.014 / +0.004 | +0.014 / +0.004 | +0.020 / +0.006 |
| (2, D_A) | Σ₁ | 50 / 200 | +0.018 / +0.007 | +0.019 / +0.007 | +0.024 / +0.009 | +0.072 / +0.019 |
| | Σ₂ | 50 / 200 | +0.062 / +0.022 | +0.045 / +0.014 | +0.039 / +0.012 | +0.038 / +0.011 |
| (1, D*) | Σ₁ | 50 / 200 | +0.016 / +0.005 | +0.021 / +0.006 | +0.029 / +0.008 | +0.241 / +0.189 |
| | Σ₂ | 50 / 200 | +0.024 / +0.007 | +0.021 / +0.006 | +0.022 / +0.006 | +0.033 / +0.009 |
| (2, D*) | Σ₁ | 50 / 200 | +0.026 / +0.007 | +0.030 / +0.008 | +0.045 / +0.012 | +0.249 / +0.143 |
| | Σ₂ | 50 / 200 | +0.074 / +0.026 | +0.050 / +0.015 | +0.040 / +0.012 | +0.041 / +0.012 |

On Σ₁ the weight is the right density: mix 0 or 0.2 is best everywhere, and uniform slabs are unusable in D*. On Σ₂ it
is not, because Σ₂'s bracket still carries e^(Φ_o(τ₁)/2) along the face (§2.3), which e^(Φ_i/2)-mass does not see. There
mix 0.5 is the best or within 0.001 of it in every case. **Mix 0.2 on Σ₁ and 0.5 on Σ₂ would have been the better
choice** for the validation, which used 0.2 on both. At K = 200 it would lower the worst Σ₂ slack from 0.015 to 0.012. A
density built from the bracket's own slab maxima, from a first pass at small K, is the natural next step and was not
tried.

### 5.4 The slab and cell counts that keep the slack small

The slack has to be read against the differences the validation is about: (iii), +0.07 to +0.09 in D_A and up to +0.73
in D*, and the margins of the closing inequality, which are not known here [R-SLAB-G: in D_A the closing binds and the
targets carry a factor of 8.8 to 9.6 (§4.6), and a slack of 0.01 to 0.015 decades is a factor 1.02 to 1.04 against it;
in D* the closing does not bind, with 0.72 and 1.00 decades to spare (the record's 𝔰_* column)].
- **S_F:** K = 200 equal-mass slabs keep the slack at or below 0.015 decades (Σ₂) and 0.008 (Σ₁) in every case, in at
  most 30 s. K = 800 keeps it at or below 0.005, in at most 91 s and 60,000 cells. Σ₂ is where the slab
  placement can still gain (§5.3).
- **S_M:** K = 200 keeps it at or below 0.015 decades in every case, in 14 to 20 minutes and 140,000 to 180,000 cells.
  K = 50 gives at most 0.036 in 3.5 to 5 minutes.
- **The parameters:** dmax = 6, rtol = 10⁻³, 400 refinements per slab and bracket, patience 12. A slack below about 0.002
  needs dmax raised with K.

## 6. What is left for the proved letters

The machinery is complete for S_F, S_M, 𝔯 (𝔯_w and 𝔯_M), ε (the two S-norms) and ε_M in the sense that it takes any
provider of the interface of §2.4 and returns outward-rounded upper bounds of the text's τ-slab integrals of what it is
given, labelled by the weakest input [R-SLAB-G: S_F and S_M are; `r_M` and `S_norm` return no label and need one
before a proved run]. What it is given here is a FLOAT stub. What a proved run still needs:

1. **A provider of enclosures over cells for every point function of the table in §2.4**, each an upper bound of the
   text's quantity on the cell's part of D^κ times the whole leaf: 𝔞_o, 𝔞_i (through C_P^♮ and 𝔎^ℵ), the ϱ- and η₀-parts
   of 𝔟_o, 𝔟_i, the S_M brackets' point functions (𝔳₀, 𝔴₀ fixed per face, R, Ω̂, c, the 𝔨's, ϖ₁, ϖ₂, the 𝔩's, 𝔨_dir^Λ,
   |D̂∂_γ|, |∂_γ|, 𝔨_γ), k₂^z, s_N[2R̂ic] and the ϱ part of ε, and the leaf measure. Where a letter is proved as a
   supremum over a face rather than a point function, it enters as a point function constant on the cells of that face
   and the incidence does the rest. The `corners` method may return the Ball mids. `cell` may return its enclosures
   per leaf piece, shape (n, m), for m pieces covering the leaf; the machinery then forms every bracket per piece and
   maximises afterwards (§2.4). For brackets of several factors that is worth having: taking each factor's range over
   the whole leaf cost 3 % on the S_M option brackets of the stub. One such source already exists:
   PORT-B's `S/portb/pi2_s{1,2}_{A,S}.npz` hold outward enclosures `Ddg_lo`, `Ddg_up` of |D̂∂_γ| and `kap0_up` of ϰ₀
   per box: 18,220 three-dimensional boxes at (2, D_A), in PORT-B's own coordinates, each normalised to [−1, 1].
   A provider that maps a slab cell to the boxes it meets and takes their maximum would supply `D`, and ϰ₀ inside
   𝔣₀ and 𝔣₁, with no change to the machinery. That coordinate map is the remaining work, not the machinery.
2. **Proved couplings** as scalars: 𝔠^Mq₁, 𝔠^Mq₂ (here cMq·q from the evaluator), C_(E,3), C_(E,4) (here read off the
   evaluator's FQ/F4 ratios, spread ≤ 10⁻¹⁵), 𝔗(𝔶), μ/ν, 𝔵^z, ϱ, η₀, the levels of t = q₃𝔗 the evaluator picks for
   C_(P,ϱ)^p (it rounds the level up to the next of 57 values) and the η₀ factor t0b.
3. **The rates as PLRates with proved nodes** (here the evaluator's rates on its u and v nodes). Nothing else about
   them is needed; their nonnegativity is used for e^(−φ) in the S-norm and is checked at load.
4. **Three readings the stub makes that a proved provider must make explicitly or replace:**
   (a) (∂_γ¹)² in 𝔜′_(o,t) is bounded by |∂_γ|² (as the evaluator does) [R-SLAB-G: a bound, not a reading: a
       component is at most the norm, as the text itself uses at 10856; a proved provider needs an enclosure of |∂_γ|];
   (b) [R-SLAB-G] the leaf integral ∫ f² dμ, with dμ = R³ dω and ∫ dω = 2π² (3797, 3807), is at most
       2π² sup_leaf(R³ f²), which the code forms (vol·f² per x node); the evaluator's `Ro` takes the larger
       2π² max R³ · max f². Both are bounds. The float reading is the leaf supremum taken at the 15 x nodes, which do not
       cover the leaf; a proved provider bounds the leaf;
   (c) the strip of D_A between the grid's last node u = −2.0228 and u* = −2 (and the analogous gap in D* if any, §4.4)
       is covered by the provider's clamped value; a proved provider covers it by its own enclosure.
5. **𝔲_M per slab.** def:tl5-hfe-constants asks 𝔲_M to be a positive continuous function on D̄ (10253–10260); a value
   fixed per τ₁-slab is not continuous across slab ends. [R-SLAB-G, corrected:] The bound is still reachable. Take 𝔲_M
   continuous and **a function of τ₁ alone**, equal to the slab's value except on windows of width δ at the slab ends,
   where it moves monotonically between the two values; it is then constant on every face Σ₁(t, v*). 𝔲 ↦ 𝔲⁻¹ is
   convex, so 𝔱_(3,0)(t; 𝔲) and 𝔱_(3,1)(t; 𝔲) are suprema over the face of functions convex in 𝔲, and so is the ∘
   bracket μ𝔱_(3,0) + 𝔱_(3,1)[𝔩(𝔙₂)]²; on a window it is at most the larger of its values at the two neighbouring
   slab values (a decreasing 𝔱_(3,1) alone would not give this). The same 𝔲_M enters 𝔜′^l_(1,t) =
   7(μ/ν)^(3/2)𝔱_(3,1)(t; 𝔲_M)^(1/2)ς_t (7582), and through it 𝔯_M, η_ℵ and A_ℵ; it is decreasing in 𝔲, so on a window it
   too is at most the larger of its two neighbouring values. The excess of S_M, 𝔯_M and ε_M over the slab sums is at
   most (number of slab ends) × δ × (largest integrand), which → 0, and the closing's three conditions (η_ℵ > 0,
   4A_ℵB_ℵ < 1, 𝔰_* < 𝔰₁) are strict, so they survive the limit. The evaluator's per-row 𝔲_M is in the same position
   for continuity. **A shorter route the text could take:** 𝔲_M is used only through lem:tl5-hfe-face on the faces
   Σ₁(a, b) and the spheres S_a with a = τ₁(p) (7460–7470, 7634–7636), and in the constants formed with it as factors
   under suprema over such faces; on each τ₁ is constant. A sentence at the end of lem:tl5-hfxi-choices (10260) would
   admit the per-slab value directly: "For N = 4 the weight 𝔲_M may also be any positive function of τ₁ alone that is
   constant on each of finitely many intervals: it is used only on the faces Σ₁(a, b) and the spheres S_a, on which
   τ₁ = a, and there it is constant." Options in U_Ω need no continuity (assigned on Borel sets, 11236–11238).
6. **Measurability of the brackets in t** (§1.4) [R-SLAB-G]: the one freedom the text leaves is the numbers α, β, ρ of
   lem:tl5-hft-face, fixed per face with no condition from one t to the next (5992–5993). The slab bounds bound every
   choice; the text's own integral needs a clause there, for instance: "with numbers α, β, ρ fixed for each face
   Σ₁(a, b), in (c) the same for all the faces Σ₁(t, b) with one t, and Borel in t (constant on each of finitely many
   intervals suffices),". Read the dt-integrals as upper integrals otherwise.

Nothing in `slabg.py`, `integrals.py` or the selftests changes when a Ball provider replaces `GridFloatProvider`; the
validation script is the only place that knows the stub.

7. [R-SLAB-G] **𝔯 (𝔯_w, 𝔯_M), ε and ε_M are built; ε's S-norms are selftested, and R-SLAB-G has validated all three
   against the evaluator.** At (1, D_A) and (1, D*), on dumps of ev/levelM_sg2.py whose records equal XSC on every key,
   with equal-mass slabs: E′ = E on all seven leaves; 𝔯_w's bounds fall through the record as K grows to 800 (D_A: Rrho
   −0.002, R0 +0.003; D*: −0.20, −0.03), and 𝔯 stays below r = 10⁻³ with at least 41 % to spare (the η₀ side alone
   exceeds the evaluator's allotment r/2 by 4 % and 8 %; the text reads 𝔯 only through η_ℵ = 1 − max(ϑ₁, ϑ₂) − 𝔯, so 𝔯 ≤
   r is all the evaluator's η needs); ε's weight-1 S-norms come down on the record with K and the line depth (K = 800,
   depth 3, after the fix of the rows: conv_s +0.009 and conv_r −0.0007 at (1, D_A), −0.019 and −0.012 at (1, D*)), and
   with e^(−φ), the text's 𝒮, they lie 0.84 to 1.47 decades below it; 𝔯_M and ε_M, bounded at K = 50 only, lie up to
   0.21 above the record at (1, D_A), where they weigh under 1 % of 𝔯 and nothing in ε, and 0.08 to 0.20 below it at (1,
   D*). Details: the review, §7.

   SLAB-G's original item, superseded: **not validated against the evaluator.** The selftests check
   the S-norms of ε against closed forms (§3); `integrals.r_w`, `integrals.r_M` (which also returns ε_M) and
   `validate_r.py` exist, and `ev/chainE.sh` would produce the dumps they need (`ev/levelM_sg2.py`, a second patch of
   the evaluator copy that also writes the 𝔟, ϱ, η₀ and ε arrays). They were not run: the brief puts S_F and S_M with
   their validation first, and S_M's validation took the time (§5). That is the first thing to run next, about 25
   minutes for the dumps and a few minutes per case at K = 50.

## 7. Files (all in `S/slabg/`, S = the session scratchpad; md5 measured at assembly)

| file | what | md5 |
|---|---|---|
| `slabg.py` | geometry, exact incidence, slabs (uniform, by_density), IV, SlabMax B&B, iv_sum_up | `1b490b284950ce1b3ddd049866498690` |
| `integrals.py` | Assembly (weights, brackets, leafmax), S_F, S_M (options), Lines, S_norm, r_w, r_M (+ε_M) | `0111cec2527801e7dacb124d4857f388` |
| `provider.py` | the interface; GridFloatProvider (FLOAT stub, leaf pieces), FuncProvider, BallProvider | `1e8ab12f6d903c02e2c92a7fbe857f4e` |
| `phi.py` | PLRate: exact Fraction primitive of the piecewise-linear rates (copied from rig5w) | `82d0cd910565efdbca802075e59a26c4` |
| `ball.py` | Ball arithmetic (RIG-FAST layer, copied from rig5w) | `379625b6eb9f57ac736cd8fc5f3f0c2c` |
| `selftest.py` | the selftests of §3 | `d579ab4b7ada14d8d3731349cd48dbcc` |
| `validate.py` | the validation of §4 (S_F, S_M) | `7698b6af24d37d8a6e8bcfc95b8c40b2` |
| `validate_r.py` | 𝔯, ε, ε_M against the evaluator (needs ev/sgdump2_*; not run) | `d0fbe360bbc9429a89ec023f320df251` |
| `retroT.py` | the refined quadrature T, T at 8 and 16 pieces, and T on the evaluator's rows (§4.6) | `1efec07cbe1f9a404521e0cebfa1eac9` |
| `runvalW.sh` | the validation runner (one case per call, under a timeout) | `e91e7fc88dd5c0865fcf85ca7500c5e2` |
| `mk_tables.py` | the tables of §4 and §5 | `6ac8560cd0d8afbe4ca4e45c3fc0691b` |
| `assemble.py` | assembles this report from its parts | `92e4e920b81d2724a0b532bcc4b77ae2` |
| `diag_mix.py` | S_F slack against the slab placement (§5) | `f9b26c2a297804226adf034a6489853a` |
| `diag_smu.py` | S_M slack, uniform against equal-mass slabs, current code (§5) | `3a677cd2eefd3321a2a966c085b4e5c6` |
| `diag_y2.py` | the 𝔜₂ option diagnosis (§2.4, §5) | `e2f6c998a74d51049dd5da09dca047c3` |
| `diag_bb.py` | B&B depth limits on option brackets (§5) | `606db5a71aea9ce7759a1f17f22fd98c` |
| `diag_fac.py` | per-factor and per-slab slack (§5) | `07e852ed4ab5cd2f7045e69ee49a755a` |
| `diag_w.py` | the weight factoring at K = 50, first version (§5.3) | `61f61bf0eacee365df6f7e2c16966d2c` |
| `diag_fac3_s1A.log` | the decomposed selection at (1, D_A), K = 50 (§5.3) | `6e0c2155f6abb760554f473e26071dd8` |
| `ev/levelM_sg.py` | copy of S/comb27/levelM_dz.py (38c26247) that writes ev/sgdump_*.npz | `20c96f0511d66aad002b280e6423b519` |
| `ev/levelM_sg2.py` | second patch: also the 𝔯/ε arrays (for validate_r; not run) | `b736011ecaf2e6c6fa84853f3e18acba` |
| `ev/chainD.sh` | the four dump runs | `857b593eb924d6a19c679ab7b70710f0` |
| `ev/chainE.sh` | the 𝔯/ε dump runs (not run) | `c2796ec677f013598d62106bac7541c3` |
| `TRANSCRIPTION.md` | the transcription working file (§1 is its edited form) | `d9059e477c29a1e1632c49c0c84a959d` |
| `NOTES.md` | the build log | `fe182836ed58ed674f57c6d52c350491` |
| `selftest_leaf.log` | the full selftest run (49 checks) | `dc441ecc73335e7dc54d9c74dec408f4` |
| `selftest_leafonly.log` | the leaf checks (2) | `8749d83c71eea39ef8e56169cd0011b3` |
| `sgdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1_valw.json` | validation, equal-mass slabs | `61a7508b757715084bc149ea61bc3664` |
| `sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1_valw.json` | validation, equal-mass slabs | `25b21b01ad7a4bef6a65083ae6438c23` |
| `sgdump_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1_valw.json` | validation, equal-mass slabs | `41a2ddefefd4b8833e67e60b89bfa6f5` |
| `sgdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1_valw.json` | validation, equal-mass slabs | `78fa6b9da47b65d14bc18179c96b898a` |
| `sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1_val.json` | validation, uniform slabs, first version | `47dabbdcc0c85838151cac6778229b09` |
| `sgdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1_val.json` | validation, uniform slabs, first version | `31a247833512867147c77329da7b6a90` |
| `sgdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1_valw_mix.json` | S_F slab-placement sweep | `06e5f13104d5dba3dda69837dd93c4ac` |
| `sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1_valw_mix.json` | S_F slab-placement sweep | `979df897475fdf2170c78bb67813ae17` |
| `sgdump_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1_valw_mix.json` | S_F slab-placement sweep | `ab2baf4da2d165584ebab4e9e7382ed7` |
| `sgdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1_valw_mix.json` | S_F slab-placement sweep | `a76d164d84585488636d9de79ab83fc6` |
| `sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1_valw_smu50.json` | S_M uniform vs equal-mass, K = 50 | `432bc91f687156c5536a5fdea626e723` |
| `ev/sgdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz` | evaluator dump at the record key (used) | `08d8fc6fcdbdbffc1de127da69728ead` |
| `ev/sgdump_s1_-1.1_mu1e-06_t0.1_0.1_sb0.001_th0.75_x0.65_s1.npz` | evaluator dump at another t₁ of the same run (not used) | `5466ac1d5d00e8e218ab8eb55d775c1b` |
| `ev/sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | evaluator dump at the record key (used) | `f2f9841fe869d7fde423e26ee570269d` |
| `ev/sgdump_s1_-2.0_mu1e-05_t0.03_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | evaluator dump at another t₁ of the same run (not used) | `e122fc1a7869e95425367df394b62844` |
| `ev/sgdump_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1.npz` | evaluator dump at the record key (used) | `7b4273a49c3a6097ba12d82814add911` |
| `ev/sgdump_s2_-1.1_mu3e-06_t0.03_0.03_sb0.0001_th0.875_x0.45_s1.npz` | evaluator dump at another t₁ of the same run (not used) | `e8d66357841174226995470cd907acd5` |
| `ev/sgdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1.npz` | evaluator dump at the record key (used) | `e337f8cfb80fef862ad2dd6246272cc0` |
| `ev/sgdump_s2_-2.0_mu3e-05_t0.01_0.01_sb0.0001_th0.75_x0.25_s1.npz` | evaluator dump at another t₁ of the same run (not used) | `2c105031bcc3abe835e0d77f8f7449a7` |
