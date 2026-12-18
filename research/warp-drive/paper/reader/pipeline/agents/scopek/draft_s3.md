## 3. What would be needed to draft each candidate

Each candidate below either changes a definition so that every choice admissible before stays admissible, or takes at
each point the smaller of the new bound and the one it replaces; so containment holds and no theorem changes its
statement. The evaluator is `levelK.py` (§5); its switches are named in brackets. Lines are chapter 87 at b5a3b43b.

**P, the admissible rule in products, level four [SK_YP, with SK_YT].** One definition rewritten and one proof sentence:
1. *The definition* (87:11237–11238). A choice is admissible if, for every t,
   𝔛^Ω_(1,t) 𝔜_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜_(∘,t) and 𝔛^Ω_(1,t) 𝔜′_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜′_(∘,t).
   By (b)'s first inequality every choice admissible in the present sense is admissible in this one, so every statement
   "for an admissible choice" (87:11046, 11250, 11324, 11345, 11408) keeps its truth.
2. *The proof of (b)* (87:11293–11295). Replace "𝔜^Ω_(1,t) ≤ 𝔜^l_(1,t) [𝔨₂]_t^(1/2) and 𝔜′^Ω_(1,t) ≤ 𝔜′^l_(1,t)" by
   the two products. 𝔛^Ω_(1,t) multiplies exactly 𝔜^Ω_(1,t) in S_M^Ω and (𝔜′^Ω_(1,t) ϱ + 𝔜″^u_(1,t) η₀) in 𝔯_M^Ω
   (87:11241–11244); the part with η₀ is compared through (b)'s first inequality, as now. The term-by-term comparison
   then goes through unchanged.
3. *rem:tl5-hfomega-what* (87:11397–11398 and 11407–11408): "the containment needs both at most those of ∘" becomes "the
   containment needs both, multiplied by 𝔛^Ω_(1,t), at most those of ∘ multiplied by 𝔛^u_(1,t) [𝔨₂]_t^(1/2)"; for (d),
   𝔛^Ω_(1,t) does not involve 𝔰₁, 𝔵^z or 𝔵^ψ, so its forms with Ξ are itself and the sentence stands with "in products".
4. *Nothing for SK_YT.* The condition is already written in the text's forms (eq:tl5-hfomega-factors, 87:11232, against
   eq:tl5-hfe-constants, 87:7582, with 𝔱_(3,1)(t; 𝔲_M) := [2𝔲_M⁻¹ 𝔳₀⁶ R⁻³ |∂_γ|²]_t, lem:tl5-hfe-face (c),
   87:7476–7478). Only the evaluator's test was coarser: it formed both sides with dgam ≥ |∂_γ|, which pins 𝔲 at 𝔲_M.
   What the writer must change is the program: the test in the text's forms on both sides (P5 of mkK.py does it).
   Alone, with the definition as it stands, this is P′: +0.113 / +0.114 at s1 / s2 (§2.1), most of P, at no cost in text.
5. *The 𝔜 half in the text's forms (checked, P10).* The text's old 𝔜^l_(1,t) is (μ 𝔱_(3,0)(t; 𝔲_M) + 𝔱_(3,1)(t; 𝔲_M)
   [𝔩(𝔙₂)]_t²)^(1/2) with separate face suprema, so 𝔜^l_(1,t) ≥ (μ 𝔲_M [𝔳₀⁶ R⁻³]_t)^(1/2), dropping the term with
   |D̂∂_γ|² and the term with 𝔱_(3,1). The evaluator's new 𝔜_(o,t) bounds the text's from above. Where this lower bound
   exceeds the evaluator's new one, the 𝔜 half holds in the text's forms; P10 records the margin (§2). This answers
   R-P-GRD25 n3 for the runs measured, and needs no text: it is a check of the record.

**X, the zeroth-order remainders of 𝔛₁, level four [SK_X1 = 2].** One clause, one bound, one sentence, one definition:
1. *lem:tl5-hfj-face (a) split* (statement 87:9150–9154, proof 87:9172–9174). Its proof already shows |Ψ|² = 𝔨₀^j P₀[Ψ] and |D̂Ψ|² ≤ 𝔨₂′ P₁[Ψ]
   with P₀ + P₁ ≤ e_o[Ψ] + κ′ e_i[Ψ] at every point (the statement keeps only the maximum). State it: "in particular, at
   every point, for all a, b ≥ 0, (a |D̂Ψ| + b |Ψ|)² ≤ (a² 𝔨₂′ + b² 𝔨₀^j)(e_o[Ψ] + κ′ e_i[Ψ])", by Cauchy–Schwarz on the
   split.
2. *lem:tl5-hfomega-fam (c)* (87:11188, proof 87:11211–11215). Add 𝒵_g := (Σ_C 𝔬_C² |Ψ_C|²)^(1/2), with the words and weights of 𝒟_g,
   and (𝒟_g + b 𝒵_g)² ≤ (𝔨₂′ + b² 𝔨₀^j)(1 − κκ′) ε_g, from 1 by Minkowski over the words.
3. *The proof of lem:tl5-hfomega-mixed (a), μ² X₁* (87:11258–11261). Each monomial of R′_(J,B) is at most Λ_a |Ψ_(σB)|
   (87:7171–7174, the same remainders), zeroth order, so the remainders give at most ϖ₁^(1/2) 𝒵_g, not ϖ₁^(1/2) 𝒥_g; then
   (Σ_(J,B) 𝔶_(|J|) μ⁴ |ℒ^J D̂Ψ_B|²)^(1/2) ≤ (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) ε_Σ^(1/2) at each point.
4. *The definition* (87:11229): 𝔛^Ω_(1,t) := C_(E,3)(𝔶) 𝔵₃(t)^(1/2) [(𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2)]_t. It is at most the
   present one at every point (𝔨₀^j ≤ 𝔨₂^j and √(a + b) ≤ √a + √b), so (b)'s first inequality and its proof stand.
   With P, this lowers the right side of no condition and the left side of both, so admissibility only gets easier.

The words must be checked once: 𝒟_g counts the words JB (lengths 2 to 4) and 𝒵_g the words σB (lengths 2 to 3), both
inside the set over which ε_g sums, each counted once, which is what 2 needs. 𝔛^Ω_(2,t)'s remainders R_(J,Z) carry first
derivatives too and are not touched; 𝔛₂𝔜₂ is 1.07 / 1.50 decade below 𝔛₁𝔜₁ (record), so nothing would be gained there.

**J, the joint 𝔨_dir, both levels [SK_JNT = 1].** One corollary, one constant:
1. *Corollary of lem:tl5-hfpi-column (c)* (87:10733–10734, proof 87:10758–10770): the five columns' Gram matrix in the
   metric dual to P₁ is block diagonal (§1.1), so (c) holds with 𝔨_dir^J := max(λ_max(|T|⁻² [[𝔨_γ, 1 − κ′/c],
   [1 − κ′/c, 𝔨̃_γ + |T|² 𝔨_ℓ′]]), 𝔨_γ λ_M⁻¹), 𝔨_ℓ′ := 𝔨_(E₁) (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ + 𝔨̃_γ tr M⁻¹. The proof is the
   five entries of §1.1, each one line from the definitions of lem:tl5-hfpi-dir (87:10654–10672); it uses k(∂_γ, v_ab) = 0,
   which needs k(∂_γ, E₁) = 𝔨_∥ ∂_γ^1 (87:10662).
2. *Its use.* 𝔨_dir enters only through (c): in 𝒟_γ(𝔙) of lem:tl5-hfomega-fam (c), in the transport of C₁ (eq:tl5-hfa-c1,
   87:8832–8840) and in 𝔜_(o,t). Put min(𝔨_dir, 𝔨_dir^J) in eq:tl5-hfpi-kdir (87:10718), or define 𝔨_dir by it; no
   other text changes. It is exact (attained by a frame), so nothing more can be had from (c).

**U, the range of υ, level six [SK_ULO = 0.11181].** One fact, one proof sentence and the range at fourteen sites:
1. *The fact* 𝔨_♯² ≥ 5𝔨_tr² for every 𝔥 ∈ [0, 1): from eq:tl5-hfk-rec's 𝔨_♯² = 1 + (2 + √2𝔥)²/(1 − 𝔥)² (87:6584) and
   𝔨_tr² (87:8430), 𝔨_♯² − 5𝔨_tr² = 𝔥 (3𝔥 + 3/√2 − 2)/(1 − 𝔥)² ≥ 0.
2. *The proof of lem:tl5-hfr-low* (87:8619–8622): with 1, (3υ + 6υ⁻¹ − 9) 𝔨_tr² ≤ 9𝔨_♯² wherever 3υ + 6υ⁻¹ ≤ 54, that is
   on [9 − √79, 9 + √79] ⊃ [0.1118, 7]; 𝔨_R(υ)² ≤ 8𝔨_♯² needs υ ≥ 1/36 and 𝔨_T(υ)² ≤ 8𝔨_♯² needs υ ≤ 38/3. So the
   proof holds on [9 − √79, 7]; [1/8, 7] is a round subset (3/8 + 48 = 48.375 ≤ 54).
3. *The range* "[1/7, 7]" at fourteen sites becomes the new one: 87:8590, 8622 (the lemma and its proof), 8633
   (def:tl5-hfr-constants), 8705, 9018, 9284, 9597, 9854, 10969 and 11356 (the hypotheses of the theorems at N ≥ 6), 8756,
   10256, 10263 and 10437 (remarks that restate it). Each of these states the range or cites lem:tl5-hfr-low for it; I
   found no other argument that uses the end 1/7 (grep of "1/7" over chapter 87).
