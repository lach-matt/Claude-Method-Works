### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter text.
Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD 56924576, where sec:tl5-hfpsi is merged (Section 57.36,
the chapter 9,641 lines, md5 0061f4d3); proofs/P-GRD21.md (sec:tl5-hfchi) is not merged and is not used. Line numbers
serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hftheta) through the last line of
[[rem:tl5-hftheta-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfpsi-what]] (line
9642, as changed by item 2), with one blank line before it, as a sibling "###" section. No number already printed
changes.

*2. The last sentence of [[rem:tl5-hfpsi-what]] (lines 9640–9641).* Old:

unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] are
established in this paper for no background at 10 l5.

New (one line added, of @PTRLEN@ characters; the two old lines are unchanged):

unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] are
established in this paper for no background at 10 l5.
@PTR@

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, and the new
statements refer to them. Merged at HEAD 56924576 the section is Section 57.37, with Lemmas 57.291–57.293, Definition
57.294, Theorems 57.295 and 57.296, Remark 57.297 and the displays (57.209)–(57.215), and the chapter has 9,893 lines,
the section at 87:9644–9893; 0 of the 5,412 numbers already printed change. Nothing in this section refers
to P-GRD21; if that section is merged, only these numbers shift.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hftheta4 acts at N = 4 on thm:tl5-hfpsi4 (route (𝔰)); thm:tl5-hftheta acts at N ≥ 6 on
thm:tl5-hfpsi (either route of eq:tl5-hff-routes, either option of def:tl5-hft-constants). Both keep every choice of
sec:tl5-hfpsi (υ, 𝔲₀, 𝔲₁, 𝔲_M, 𝔶, the two families of forms per face, 𝔫, the pair (ϑ₁, ϑ₂)) and add one, the number 𝔰₁,
which the earlier theorems fix as 𝔰₁^v = min(𝔰₀/2, c_* κ_m/2, 𝔰_(θ,v)); and they bound the second derivatives at the
orders of their factors.

**Containment.** With the same choices and 𝔰₁ = 𝔰₁^v, each new theorem is the one it extends, and through it contains
every earlier theorem at its levels in the range where that one contains it. Exactly where:
- 𝔰₁^v satisfies eq:tl5-hftheta-s1: 𝔰₁^v ≤ 𝔰₀/2 ≤ 𝔰_♭/2 (def:tl5-hfv-constants, 87:6386–6397, through
  def:tl5-hft-constants, 87:6085, and def:tl5-hfq-constants, 87:6260); 𝔰₁^v ≤ c_* κ_m/2; 𝔰₁^v ≤ 𝔰_(θ,v) ≤ 𝔰_(θ,Θ) by
  lem:tl5-hftheta-quasi (c); and 𝔵^z ≤ 1/6 < 1 by lem:tl5-hfz-abs (87:6647–6648);
- the cap 𝔰_(θ,Θ) enters only eq:tl5-hftheta-s1, so with 𝔰₁ = 𝔰₁^v the constants with index Θ differ from those with
  index ψ only by 𝔵^ψ in place of 𝔵^z in the parts with 𝒟_g and 𝒥_g of the bound of the second derivatives; 𝔵^ψ ≤ 𝔵^z
  (lem:tl5-hfpsi-nl), (k + 2x)/(1 − x) and x/(1 − x) increase in x ∈ [0, 1), and every constant with index ψ is
  nondecreasing in 𝔨_A, λ_t^μ, λ_t^(μ,2) and the 𝔩 (through maxima, minima, sums, products, integrals and suprema with
  nonnegative coefficients, as P-GRD22's containment uses); so each constant with index Θ is at most the one it
  replaces, η_Θ ≥ η_ψ, A_Θ ≤ A_ψ, B_Θ ≤ B_ψ, Y_Θ ≤ Y_ψ and 𝔰_*^Θ ≤ 𝔰_*^ψ, with equality when 𝔵^z is taken for 𝔵^ψ (the
  last claims of the theorems and the last paragraph of the proof of thm:tl5-hftheta4).

The reduction is by inequality at 𝔰₁ = 𝔰₁^v, with equality when 𝔵^z is taken for 𝔵^ψ, which lem:tl5-hfpsi-nl allows as
an upper bound; the present closing conditions stay valid beside the new ones, as no earlier theorem is changed. Both
levels are kept, with the routes, the options and the υ ranges of sec:tl5-hfpsi. For other 𝔰₁ the new constants are not
compared with the old: each is nondecreasing in 𝔰₁ (through 𝔵^z, 𝔵^ψ, 𝔵^ψ_q, 𝔨_♯(𝔰₁), (1 − 𝔰₁)⁻¹ and the term with ϱ of
ε), while the condition 𝔰_*^Θ < 𝔰₁ gains with 𝔰₁; the theorem leaves 𝔰₁ free for that reason.

**The letter Θ.** Section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j and ψ; χ
is reserved by P-GRD21 (unmerged); l, h and ♯ are constant indices; b, i, m and o are not free as indices (P-GRD22's
note); ♭ and ♮ are taken. P-GRD22 found ψ the last lowercase Greek letter (χ and omicron aside) absent after the heading
of sec:tl5-hf (87:3650). The upper-case Θ occurs in 87 only before that heading, at 87:969–3100: the numbers Θ_γ,
Θ_n^(a) of the polynomial enclosure (87:969–1006), the maps Θ(c, λ, y) of the null geodesics (87:1841–1857, 2395–2401,
2605–2633) and Θ := (A² + B²)^(1/2) (87:3077–3100), all more than 6,400 lines before this section; it recalls θ_H, the
subject of the first change. No 𝔰_(θ,Θ), η_Θ, A_Θ, B_Θ, Y_Θ, S_F^Θ, S_M^Θ, ε_M^Θ, 𝔯^Θ, ε^Θ or 𝔰_*^Θ occurs, and no θ̂₁,
θ̂₂, 𝒬₀, 𝒬₁, 𝔪₀, 𝔪₁, ℓ₊, ℓ₋ or t_M (checked by grep); 𝒫, 𝒬, ỹ and θ̂ occur only before 87:3650 (the set 𝒫 := 𝒪 ∖ D_s at
87:1623, 𝒬 := ℝ² × S³ at 87:1175, the coordinates (u, ỹ) at 87:1742 and the coframe θ̂^A at 87:2027), and the new 𝒫, 𝒬₀,
𝒬₁, ỹ are local to the proof of lem:tl5-hftheta-quasi. The labels are ASCII, prefix tl5-hftheta (as tl5-hfpsi for ψ).
Near-clashes a reader may flag: θ (the option weight, ν = μ^θ) and θ_H, θ_H^(1), θ_H^(2) beside the index Θ; ϑ₁, ϑ₂; the
proof-local names of lem:tl5-hftheta-quasi: ℓ₊, ℓ₋ (ℓ_P, ℓ_E and ℓ_γ elsewhere carry other subscripts), t_M (t is the
face parameter elsewhere), y, ỹ, y_±, y′ and the basis (ξ_i) (ξ_K are families of jets in def:tl5-hfz-constants); 𝔪₀, 𝔪₁
beside the function 𝔪(t) of lem:tl5-hfs-mixed; 𝒫 beside P_ϱ, P_C, P₁, P₂; θ̂₁, θ̂₂ beside the coframe θ̂^A of 87:2027.

**Both constraints.** 𝔰₁ enters the smallness condition 𝔰_*^Θ < 𝔰₁ and (a), η₀ < 𝔰₁, directly; and every constant
through 𝔵^z (the parts with ϱ of the bound of the second derivatives and their forms, P_ϱ, C_(1,ϱ), ς_t, the terms with
ϱ of the products, and with option (a) the factor in front of the maxima of the bounds at a point), through 𝔵^ψ and
𝔵^ψ_q (the parts with 𝒟_g and 𝒥_g of the bound of the second derivatives, hence 𝔨_A, λ_t^μ, λ_t^(μ,2) and the 𝔩 in all
their forms, numerators and denominators, by lem:tl5-hftheta-rec; and the factors in front of the maxima of the bounds
at a point with option (b) and at N = 4), through 𝔨_♯(𝔰₁) and (1 − 𝔰₁)⁻¹ (every recovery constant) and through the term
𝔰₁ (1 − 𝔵^z)⁻¹ 𝔤_ϱ k₂^z ϱ of ε with route (𝔰); so it enters 𝔰_*, S_F, S_M, 𝔯 and ε, and with them the closing condition.
The cap 𝔰_(θ,Θ) enters only the range of 𝔰₁; ϑ₁ and ϑ₂ enter η and the rates as before.

1. Scoped first as mathematics (sites at HEAD 56924576).
   - The threshold 1/(2 sup k₃), line by line. It enters through 𝔰₀ := min(𝔰_♭, 1/(2 sup k₃)) and 𝔰₁ := min(𝔰₀/2, c_*
     κ_m/2, 𝔰_θ) (def:tl5-hf-constants, 87:4624–4626), in its graded and weighted forms 𝔰₀^⋆ (87:5319, 5448), 𝔰₀^♮
     (87:5719–5720, 5825), 𝔰₀^μ (lem:tl5-hft-small (b), 87:6031–6032; option (b), 87:6085) and 𝔰₀^q (lem:tl5-hfq-theta,
     87:6191–6192; 87:6260), and 𝔰₁^v := 𝔰₁ with 𝔰_(θ,v) (def:tl5-hfv-constants, 87:6388–6389). It serves the
     absorptions of the bounds at a point and of the second derivatives, each closed with k₃𝔰 ≤ 1/2: lem:tl5-hf-linfty
     (87:4512–4514 for M₂, 87:4532 at low levels), lem:tl5-hfg-linfty (87:5331–5343, 5363–5366), the induction of
     eq:tl5-hfs-m2 in lem:tl5-hfs-linfty (87:5736–5746, 5762), lem:tl5-hft-small (a) and (b) (87:6052–6053, 6059–6062),
     the induction of eq:tl5-hfq-m2 and the argument with t in lem:tl5-hfq-theta (87:6207–6215, 6228–6230), and
     lem:tl5-hfv-rec (87:6384). Until thm:tl5-hfx these lemmas are applied in Step 1 under 𝔰 ≤ 𝔰₀ on D^κ_σ
     (prop:tl5-hf-bootstrap, 87:4641–4647), and 𝔰₁ ≤ 𝔰₀/2 keeps 𝔰 ≤ 𝔰_* < 𝔰₁ below that threshold.
   - Since thm:tl5-hfy (87:6550–6561) the set Σ_* of Step 1 is formed with 𝔰₁^v itself (87:6554–6558), and
     lem:tl5-hfy-abs (87:6528–6548) runs the same lemmas under 𝔰 ≤ 𝔰₁^v. Its proof lists the uses of the smallness: 𝔰 ≤
     𝔰_♭, |H| ≤ 1/8, 𝔰 ≤ 1, and k₃𝔰 ≤ 𝔵 in the absorptions (87:6541–6543); and each absorption, M ≤ k₁𝒥 + k₂ϱ + 𝔵 (2𝒥 +
     M), 𝔰_g ≤ m + 𝔵 𝔰_g and t ≤ 1 + 𝔵 t (87:6544–6548), closes with 1/(1 − 𝔵) for every 𝔵 < 1. lem:tl5-hfz-abs
     (87:6643–6661) repeats it with 𝔵^z := (5/8)(1 − 𝔰₁^v)⁻¹ 𝔵 and the recovery of lem:tl5-hfz-rec with 𝔥 := 𝔰₁^v, which
     holds for every 𝔥 ∈ [0, 1) (87:6582); lem:tl5-hfp-abs (b) closes its induction by the identity R = L + 𝔵^z (2X + R)
     (87:6881–6884); lem:tl5-hfpsi-nl and lem:tl5-hfpsi-point (87:9416–9510) put 𝔵^ψ ≤ 𝔵^z and 𝔵^ψ_q ≤ 𝔵^z in some of
     these factors. Every later use of 𝔰 ≤ 𝔰₁^v (sec:tl5-hfp to sec:tl5-hfpsi; the lemmas lem:tl5-hfp-words,
     lem:tl5-hfp-rec, lem:tl5-hfu-fam, lem:tl5-hfu-mixed, lem:tl5-hff-rho, lem:tl5-hfk-fam, lem:tl5-hfn-fam,
     lem:tl5-hfn-low, lem:tl5-hfr-face, lem:tl5-hfr-fam, lem:tl5-hfr-low and those that cite their settings) is through
     these lemmas, through |H| ≤ 𝔥 = 𝔰₁^v in lem:tl5-hfk-rec and lem:tl5-hfr-rec (𝔥 ∈ [0, 1)) or through 𝔰 ≤ 𝔰_♭
     (lem:tl5-hfc-h, 87:7729–7731). The other consequences of the threshold, 𝔵 ≤ 1/4 (87:6530), 𝔵^z ≤ 2𝔵/3 ≤ 1/6
     (87:6647–6648), 𝔨_♯ ≤ 𝔨_♯(1/16) < 2.45 and (1 − 𝔰₁^v)⁻¹ ≤ 16/15 (87:6660–6661), and 𝔨 ≤ 2(k₁^μ + 1)
     (lem:tl5-hfz-c1, 87:6723–6729), serve only the comparisons "each constant is at most the one it replaces"; the uses
     of 𝔰₁ ≤ 1/16 at 87:5545, 5567, 5903, 6123 and 6302 use only |H| ≤ 1/8, and those at 87:6468 and 87:6585–6588 are in
     remarks. The persistence of regularity at level four uses, in P(4) (87:5064–5067), a pointwise bound
     of |D̂²Ψ_B|, |B| ≤ 3, by a constant times 𝒥₁ + ϱ, as the proof of thm:tl5-hfc records (87:7781–7784);
     lem:tl5-hfz-abs gives one under 𝔰 ≤ 𝔰₁ and 𝔵^z < 1. At N ≥ 6 the persistence absorbs nothing with k₃: the recovery
     proceeds in increasing |B|, the nonlinear part of the equation of a word containing second derivatives of shorter
     words only (87:4706–4710).
   - So the threshold 1/(2 sup k₃) serves only 𝔵 ≤ 1/4, and no absorption needs it: each needs 𝔵^z < 1, which replaces 𝔵
     ≤ 1/4 (lem:tl5-hftheta-small). The constant of the absorption need not be lowered for this; with k₃^ψ in place of
     k₃ in the threshold the condition would still be one on 𝔵^z, as the parts with ϱ of the absorptions keep 𝔵^z
     (lem:tl5-hfpsi-nl, eq:tl5-hfpsi-nl).
   - The absorption of the second derivatives at the orders of its factors (P-GRD22's report §1 (e), first item; its
     Comparison §4). Every second derivative in the nonlinear terms of the equation of a word C belongs to a shorter
     word (87:5338–5341, 87:5743), so the induction on |C| that bounds them can take lem:tl5-hfpsi-nl as its step: with
     X^Θ (eq:tl5-hftheta-rec) and P := k₂^z ϱ(p)/(1 − 𝔵^z), the hypothesis for the shorter words and the recovery of Ψ_C
     give the bound for C, as X^Θ (1 − 𝔵^ψ) and P (1 − 𝔵^z) are the linear parts. This is lem:tl5-hftheta-rec: 1 − 𝔵^ψ
     in place of 1 − 𝔵^z in the parts with 𝒟_g and 𝒥_g, so in 𝔨_A, λ_t^μ, λ_t^(μ,2) and the denominators of the 𝔩 in all
     their forms (the sites that lem:tl5-hfy-abs lists, 87:6534–6539, and their later forms), the parts with ϱ keeping
     𝔵^z. With the threshold in place it pays nothing (P-GRD22's price, +0.000 at 𝔵^z = 0.156); without it 𝔵^z reaches
     0.85–0.95 and it pays (§3).
   - The factor 1/2 of 𝔰₀/2, and so the cap 𝔰_♭/2 of 𝔰₁^v (87:5220–5221: 𝔰_♭ ∈ (0, 1/8]). The counts use 𝔰^(q−2) ≤ 𝔰_♭
     (87:5289, 87:7372) and 1 + |H| ≤ 𝔤₁ = 1 + 2𝔰_♭ (87:5620, 5691, 7725–7728), that is 𝔰 ≤ 𝔰_♭ at the points where they
     are used; nothing in the chain after thm:tl5-hfy uses 𝔰₁^v ≤ 𝔰_♭/2, so the cap becomes 𝔰_♭. 𝔰_♭ itself stays a
     parameter of the counts (𝔠^♮_n = 𝔠^(2♮)_n + 𝔰_♭ 𝔠^(3♮)_n, 𝔤₁, b^♮_g), and 𝔰₁ ≤ 𝔰_♭ is kept.
   - Where ϑ and the factor (√2 + 1/2) sup max(…) come from. lem:tl5-hf-quasilinear (b) (87:4546–4548, proof
     87:4559–4566) bounds dτ₁(𝔟) by |H| (|dτ₁| |T| + (c + κ′)/2) |D̂Ψ|² with |dτ₁| |T| ≤ √2 (c + κ′), which gives √2 +
     1/2, and the density e_o + κ′ e_i by 2 min(c, κ′) Ω̂² |D̂Ψ|²; likewise for τ₂ with (1 + κc) and κc. In Step 2 of
     prop:tl5-hf-bootstrap (87:4649–4663) θ_H ≤ ϑ gives the face densities at least (1 − ϑ) ε₁, (1 − ϑ) ε₂ and
     2Ω̂² |dφ(𝔟)| ≤ ϑ ((a_o + κ a_i) e_o + (a_i + κ′ a_o) e_i), which the admissibility for (1 − ϑ)⁻¹ 𝔅_N absorbs; and
     θ_H ≤ ϑ comes from |H| ≤ 𝔰 < 𝔰_θ in Step 1 (87:4647). lem:tl5-hfv-close (87:6328–6349) splits ϑ into ϑ₁, ϑ₂ ∈ (0,
     1), with η = 1 − max(ϑ₁, ϑ₂) − 𝔯 in place of ϑ ≤ 1/4, so ϑ is already as large as the energy inequality allows; the
     two bounds are separate there, and the cap is the infimum over D^κ of the two numbers min(c, κ′)/(c + κ′) and
     κc/(1 + κc).
   - The factor is not sharp. The flux and the density are both quadratic forms in D̂Ψ at the point, and the flux is
     linear in H; so the least factor at a point is the largest ratio over H and D̂Ψ, which lem:tl5-hftheta-quasi
     computes: (ℓ₊² + ℓ₋²)/(2ℓ₊ℓ₋), with (ℓ₊, ℓ₋) = (c, κ′) and (κc, 1). It is attained (the equality case of its
     proof), so no smaller factor holds with the same density. The pointwise form: the cap is formed with the supremum
     over D^κ of the factor because |H| ≤ 𝔰 is bounded by one number 𝔰₁; a pointwise ϑ_i(x) := 𝔰₁ θ̂_i(x) would move the
     cost into the rates (admissibility of (1 − ϑ₁(x)) a_o, (1 − ϑ₂(x)) a_i) and leave η with sup ϑ_i; not drafted (§4).

2. What is drafted.
   - lem:tl5-hftheta-quasi: (a) the flux of the quasilinear term through each family of faces, bounded by the density
     with the least factors θ̂₁, θ̂₂, attained; (b) θ̂_i ≤ (old factor)/(2√2 + 1); (c) the cap 𝔰_(θ,Θ) ≥ (2√2 + 1)
     𝔰_(θ,v), and lem:tl5-hfv-close with it.
   - lem:tl5-hftheta-small: the lemmas of sec:tl5-hfz to sec:tl5-hfpsi under 𝔰 ≤ 𝔰₁, for any 𝔰₁ ≤ 𝔰_♭ with 𝔵^z < 1.
   - lem:tl5-hftheta-rec: the bound of the second derivatives by induction on the length with lem:tl5-hfpsi-nl as the
     step, 𝔵^ψ in its parts with 𝒟_g and 𝒥_g.
   - def:tl5-hftheta-constants, thm:tl5-hftheta4 (N = 4, route (𝔰)) and thm:tl5-hftheta (N ≥ 6, either route and
     option), with 𝔰₁ free in 0 < 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_(θ,Θ)), 𝔵^z < 1 (eq:tl5-hftheta-s1).

3. What it gives (computed). Assumptions:
   - every supremum at one point: each constant is the program's supremum over its grid points, at one of them, and each
     gain is that of a run at the parameters named; with other choices the supremum, the leading entry or the optimum
     may move, so the gains are figures of these runs and not bounds of the theorems at other choices; the deduced
     figures below are upper figures for the change of 𝔰₁ alone, at a fixed optimum, with every constant held;
   - the runs are mine: a copy of G0w's program (scratchpad/g0w/levelG.py) built into scratchpad/p23n/levelH.py by
     mkH.py with four switches, each off by default; with all of them off it gives G0w's headline record at level six
     seed 1 D_A in every numeric leaf (6,648 leaves, largest difference 0; computed), and the runs use G0w's headline
     settings (notes/reports/G0w.md §G0w.0: both changes of P-GRD22, one family of forms per face for each order of
     step, L and L₀ per face, the face density, 𝔫 by the rule w = ½, G0u's rules for 𝔲₀ and 𝔲₁) and its three-value μ
     grids (four at level four seed 2 D*), one job at a time (once, for about 12 seconds, two: a run started by a
     waiting script was stopped by its exact PID and its record discarded);
   - the first switch (P23TH) forms the caps of the pairs (ϑ₁, ϑ₂) with lem:tl5-hftheta-quasi (c): per unit ϑ₁ the
     infimum over the grid of 2cκ′/(c² + κ′²), per unit ϑ₂ that of 2κc/(1 + κ²c²), in place of those of eq:tl5-hfv-cap
     (the program's κ = κ′ = 0.01), the pairs and the program's upper bound for 𝔰₁ in 𝔨_♯ and (1 − 𝔰₁)⁻¹ being formed
     from them;
   - the second (P23FREE) drops the term 1/(2 sup k₃): for each grid level x of 𝔵^z below 1 it takes 𝔰₁ := min(cap,
     x/((5/8) sup k₃ + x)), for which 𝔵^z(𝔰₁) = x when the cap does not bind, uses the grid level at or above the true
     𝔵^z(𝔰₁) in every constant, and skips 𝔵^z ≥ 1; the x grid is G0w's extended by 0.2, 0.25, …, 0.95; the cap is
     min(𝔰_♭/2, c_* κ_m/2, the cap of the pair), and with the third switch (P23SB) 𝔰_♭ in place of 𝔰_♭/2; so the runs
     choose 𝔰₁ within eq:tl5-hftheta-s1, as the theorems allow;
   - the fourth (P23REC) is a price, not a theorem (§4): 𝔵^ψ in place of 𝔵^z in the parts with 𝒥_g and 𝒟_g of the bound
     of the second derivatives (𝔨_A, λ_t^μ, λ_t^(μ,2) and the denominators of the 𝔩), the parts with ϱ keeping 𝔵^z;
   - the 𝔰_♭ grid: G0w's (10⁻⁴, 10⁻⁶, 10⁻⁸ at level six; 0.01, 10⁻⁴, 10⁻⁶ at level four), and, in the runs marked "𝔰_♭
     widened", with 10⁻³ and 3 × 10⁻⁴ added;
   - order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*; gains on G0w's headline (§G0w.0): level six −27.544 /
     −25.312 / −36.473 / −31.904, level four −20.749 / −19.566 / −27.812 / −24.632.
   - Each lever at level six seed 1 D_A, at G0w's 𝔰_♭ grid (computed): the term 1/(2 sup k₃) dropped alone (𝔰₁ ≤ 𝔰_♭/2,
     the old cap 𝔰_(θ,v)) −27.445, +0.099, 𝔰₁ = 𝔰_♭/2 = 5.0 × 10⁻⁵, 𝔵^z = 0.196; with the cap 𝔰_♭ in place of 𝔰_♭/2 as
     well −27.373, +0.171, 𝔰₁ = 𝔰_(θ,v) = 5.9 × 10⁻⁵, 𝔵^z = 0.232; with the cap 𝔰_(θ,Θ) as well −27.144, +0.400, 𝔰₁ =
     𝔰_♭ = 10⁻⁴, 𝔵^z = 0.393, and the same with lem:tl5-hftheta-rec (−27.144). These are G0w §G0w.3's "1/(2 sup k₃) × 2"
     (+0.099) and "× 2 and 𝔰_♭ freed" (+0.171), which it flagged as needing 𝔵 ≤ 1/4 dropped; here they are theorem
     figures, and each is the deduced log₁₀(𝔰₁/𝔰₁^v) at G0w's optimum (𝔰₁^v = 3.98 × 10⁻⁵): log₁₀(5.0/3.98) = 0.099,
     log₁₀(5.9/3.98) = 0.171, log₁₀(10/3.98) = 0.400. So at level six the larger 𝔰₁ costs nothing measurable there: the
     entries of 𝔰_* carry 𝔵^ψ, not 𝔵^z.
   - Through the theorems, 𝔰_♭ widened (computed). Level six, thm:tl5-hftheta (route (𝔯), option (b), as G0w's level-six
     optima): −26.790 / −24.598 / −35.891 / −31.132, gains +0.754 / +0.714 / +0.582 / +0.772. The optimum takes 𝔰_♭ = 3
     × 10⁻⁴ / 3 × 10⁻⁴ / 3 × 10⁻⁴ / 10⁻⁴, μ = 10⁻⁵ / 3 × 10⁻⁵ / 10⁻⁶ / 3 × 10⁻⁶ (G0w's), the pair (ϑ₁, ϑ₂) = (0.0056,
     0.03) / (0.0056, 0.03) / (0.0043, 0.1) / (0.0013, 0.03) and 𝔰₁ = 2.27 × 10⁻⁴ / 1.03 × 10⁻⁴ / 1.31 × 10⁻⁴ / 3.23 ×
     10⁻⁵, which is the cap 𝔰_(θ,Θ) of its pair at seed 1 D_A and elsewhere the end x = 0.95 of the program's grid of
     𝔵^z (the cap there 2.27 × 10⁻⁴ / 1.74 × 10⁻⁴ / 5.21 × 10⁻⁵); against G0w the pair grows in three cases, the larger
     cap now paying for the larger η and rates. 𝔰_* binds in all four, the closing 2.86 / 2.17 / 4.86 / 4.52 decades
     away; the lead of 𝔰_*'s θ-weighted supremum is C_P⁰ by 0.012 / 0.002 over the entry 𝔐^(2) in D_A and 𝔐^(2) by 0.048
     / 0.049 over C_P⁰ in D*.
   - lem:tl5-hftheta-rec priced (computed, the theorems without it, 𝔰_♭ widened): −26.884 / −24.711 / −35.894 / not run,
     so lem:tl5-hftheta-rec gives +0.094 / +0.113 / +0.003 / –. Without it the optimum takes 𝔰₁ = 2.08 × 10⁻⁴ (𝔵^z =
     0.85, below the cap: the free 𝔰₁ trades 𝔰_* < 𝔰₁ against the denominators 1 − 𝔵^z) / 7.56 × 10⁻⁵ (the cap of the
     pair (0.0019, 0.01), 𝔵^z = 0.68) / 5.21 × 10⁻⁵ (the cap of (0.0013, 0.03), 𝔵^z = 0.38); with it the denominators of
     the parts with 𝒟_g and 𝒥_g are 1 − 𝔵^ψ ≥ 0.99 (𝔵^ψ/𝔵^z = 0.001–0.006 at these μ, as in G0w §G0w.0), and the optimum
     goes to 𝔵^z = 0.92–0.95. With the threshold kept (𝔵^z ≤ 0.156) it pays +0.000, as P-GRD22's price found.
   - Level four, thm:tl5-hftheta4 (route (𝔰)): −20.588 / −19.544 / −27.251 / −24.096, gains +0.161 / +0.022 / +0.561 /
     +0.536. The optimum takes 𝔰₁ = 7.0 × 10⁻⁵ (𝔵^z = 0.12) / 1.42 × 10⁻⁵ (𝔵^z = 0.12) / 1.74 × 10⁻⁴ (the cap 𝔰_(θ,Θ) of
     its pair, 𝔵^z = 0.61) / 4.92 × 10⁻⁵ (𝔵^z = 0.80), the pair (0.0019, 0.01) / (0.00056, 0.003) / (0.0043, 0.1) /
     (0.0013, 0.03), 𝔰_♭ = 10⁻⁴ / 10⁻⁴ / 3 × 10⁻⁴ / 10⁻⁴, θ = 11/16 / 11/16 / 3/4 / 13/16, the split 0.99 / 0.999 / 0.95
     / 0.95 and μ = 10⁻⁵ / 3 × 10⁻⁵ / 10⁻⁶ / 3 × 10⁻⁶, inside each grid. In D_A the closing binds (𝔰_* 0.04 and 0.01
     away; log₁₀ S_F = 14.57 and 13.55 against G0w's 14.62 and 13.57), and in D* 𝔰_* binds, the closing 0.01 and 0.16
     away, 𝔨_rec leading its supremum by 0.025 / 0.047 over C_P⁰ (C_P⁰ leads in D_A, by 0.061 / 0.056 over 𝔨_rec). f is
     the stricter in all four (ϱ −20.18 / −19.30 / −27.08 / −24.06). The level-four runs without lem:tl5-hftheta-rec
     were not run, by time.
   - Deduced upper figures for the change of 𝔰₁ alone, at G0w's optimum (§G0w.1's table of thresholds, every constant
     held): level six +0.756 / +0.640 / +0.583 / +0.583, being log₁₀ of min(𝔰_♭, 𝔰_(θ,Θ)) over 𝔰₁^v at G0w's pair with
     𝔰_♭ ≥ 𝔰_(θ,Θ): 2.27 × 10⁻⁴ / 7.56 × 10⁻⁵ / 5.21 × 10⁻⁵ / 1.74 × 10⁻⁵ against 3.98 × 10⁻⁵ / 1.73 × 10⁻⁵ / 1.36 ×
     10⁻⁵ / 4.53 × 10⁻⁶; the first change alone (the cap times at least 2√2 + 1 with the term 1/(2 sup k₃) kept) at most
     +0.215 and +0.069 in D* (to 1/(4 sup k₃) = 2.23 × 10⁻⁵ and 5.31 × 10⁻⁶; G0w's "𝔰_θ × 2" figures, +0.215 and +0.068,
     reach them) and 0 in D_A, where 1/(4 sup k₃) binds; the second and third changes alone at most +0.171 / +0.056 / 0
     / 0 (to the old cap 𝔰_(θ,v)). At level four the closing is 0.10 / binding / 0.60 / 0.49 away at G0w's optimum,
     which bounds what any 𝔰₁ can give there (deduced): at most +0.10 / 0 / +0.59 / +0.49 from 𝔰₁ alone with every
     constant held (the closing's distance, or log₁₀(1.74/0.446) = 0.59 at seed 1 D*, the new cap of G0w's pair over
     𝔰₁^v); the computed +0.161 and +0.536 at seed 1 D_A and seed 2 D* exceed it, the optimum moving (the pair, θ and
     the split) and S_F with it (log₁₀ S_F = 14.57 / 17.52 against G0w's 14.62 / 17.83).
   - What binds afterwards: at level six 𝔰_* in all four, the closing 2.2–4.9 decades away; the next caps are the end
     0.95 of the program's grid of 𝔵^z at three cases (deduced: at most log₁₀(1/0.95) = +0.022 more as 𝔵^z → 1, 𝔰₁ being
     nearly proportional to 𝔵^z there), the cap 𝔰_(θ,Θ) through the pair, whose ϑ₁, ϑ₂ cost η and the rates, and the
     grid of 𝔰_♭; the two leading entries of 𝔰_*, C_P⁰ and 𝔐^(2), are within 0.05 of each other, so the entries pay only
     together, as G0w §G0w.3 found. At level four the closing binds in D_A and is within 0.01 / 0.16 in D*.

4. Found on the way, not drafted (what would be needed).
   - The pointwise form of the cap (§1): ϑ₁(x) := 𝔰₁ θ̂₁(x), ϑ₂(x) := 𝔰₁ θ̂₂(x) in the admissibility of the rates, η :=
     1 − sup max(ϑ₁, ϑ₂) − 𝔯, with lem:tl5-hfv-close in a form with functions ϑ_i. Not priced: it needs the rates of the
     program formed with functions ϑ_i, a new program part.
   - The condition 𝔵^z < 1 itself: an induction over the lengths with R_ℓ := L Σ_(i≤ℓ) (𝔵^z)^i for the words of length ℓ
     would remove it, at the cost of these sums; not drafted, as it pays at most log₁₀(1/0.95) = +0.022 at the three
     level-six cases where the end 0.95 of the program's grid of 𝔵^z binds (deduced; 𝔰₁ is nearly proportional to 𝔵^z
     there).
   - The parts with ϱ of the absorptions with option (b) and at level four: for them the non-exceptional second
     derivatives also gain ω^(1/2) (the proof of lem:tl5-hfpsi-nl bounds their sum by 𝔠^♮_n(ω), the jets contributing
     nothing to P), which would put a number formed like 𝔵^ψ, with ω, in place of 𝔵^z there. Not priced.

### Crosswalk rows

@ROWS@
