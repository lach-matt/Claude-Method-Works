# S-RIG: scope of a rigorous evaluation of the constants behind Appendix C's targets

Report only. I edited no repository file and committed nothing. Every computation ran from `scratchpad/srig/` under
`nice -n 19`, one job at a time; the reference solver (`solver_qd_fix`, nice 5) was not touched. I read nothing under
method/, drive/, extracted/ or recovered/.

**Labels.** **computed**: floating point or ball arithmetic, mine, scripts in `scratchpad/srig/`; **deduced**: an
argument given here; **record**: G0w, G0v, G0, G0b, P-GRD22, chapter 87 (HEAD 28489450), P-APPC2, cited.

**Base.** The targets of sec:appc-outcomes (proofs/P-APPC2.md:1219–1235) are the level-four rule targets of
thm:tl5-hfpsi4 (87:9372) divided by ten, as G0w §G0w.2 evaluates them with `scratchpad/g0w/levelG.py` (record):

| case | μ | ϑ₁; ϑ₂ | 𝔰_♭; θ | split | f (target f/10) | ϱ (target ϱ/10) | what sets f | 𝔰₁^v set by |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; ¾ | 0.99 | −20.75 (−21.75) | −20.67 (−21.67) | 𝔰_\* (W led by C_P⁰), closing 0.10 away | 𝔰_♭/2 |
| (2, D_A) | 3 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; 11/16 | 0.999 | −19.57 (−20.57) | −19.46 (−20.46) | the closing (𝔰_\* 0.12 away) | 1/(4 sup k₃) |
| (1, D\*) | 10⁻⁶ | 0.0044; 0.1 | 10⁻⁴; ¾ | 0.99 | −27.81 (−28.81) | −27.39 (−28.39) | 𝔰_\* (W led by 𝔨_rec, C_P⁰ 0.021 behind) | 1/(4 sup k₃), 1.5 % under 𝔰_θ |
| (2, D\*) | 3 × 10⁻⁶ | 0.0013; 0.03 | 0.01; ⅞ | 0.95 | −24.63 (−25.63) | −24.34 (−25.34) | 𝔰_\* (W led by 𝔨_rec, C_P⁰ 0.037 behind) | 𝔰_θ |

My copy of the program reproduces G0w's headline at (1, D_A) and (2, D_A) to the last printed digit (−20.7489 / −20.6662
and −19.5655 / −19.4569, computed, E0 and E2 of §S-RIG.6).

## In short

- **The targets reduce to about ten aggregates per case** (§1.1): K₃ = sup k₃^♮(ν) and 𝔰_(θ,v) (the thresholds), W (the
  θ-weighted supremum of 𝔰_\*'s entries, e^(φ/2)-weighted), S_F^ψ + S_M^ψ (the closing), 𝒞_f (the conversion of the
  residual target into ε), and the coefficients of ϱ and η₀. Each is a supremum, infimum or integral over D^κ, its faces
  or its leaves of pointwise functions built from the background's jets of order ≤ 2 and, through Λ_k and the couplings,
  ≤ N + 3 = 7, and from fixed choices. f and ϱ are monotone in all of them except 𝔰₁^v, so upper bounds give proved
  lower bounds of the targets once the text allows thresholds formed from bounds (§1.3 (1)). The tree down to the
  background, with lines, kinds, domains and parameters, is §1.2.
- **The present evaluation is non-rigorous in four ways, not one** (§2): (A) sampling: grid suprema and trapezoid
  integrals, the axes x = ±1 never sampled (Gauss nodes), D_A's strip −2.0228 < u ≤ −2 not sampled, the rectangle and
  untilted φ in place of D^κ and φ(τ₁, τ₂); (B) modelled inputs: Λ_k and the cross-level couplings from a growth model
  (exact T-derivatives to order 3, a proxy for the mixing rotations to order 5, a factorial continuation beyond), the
  coupling recursion an argument of the evaluator, not a lemma, 𝔷₂ by a Killing estimate, 𝔷₁ and sup \|∇T\| hard-coded,
  series tails estimated; (C) the background is G0's provisional approximant, not Appendix C's ĝ, which does not exist
  yet; (D) υ and 𝔫 are chosen by a discrete argmin per node, where the theorem wants continuous functions.
- **The background is in closed form** (Chebyshev tensors in an arsinh chart; Appendix C's ĝ will be piecewise
  Chebyshev on elements), so enclosures over boxes are straightforward, and the repository's certification tools
  (`solver/cert3.py`, `overlapK.py`, `regform.py`) already do it for the residual of ĝ.
- **Text before code** (§1.3): thresholds from bounds and 𝔰₁^v replaceable by any smaller s₁; a lemma for the
  coupling norms (the program's recursion); [[pending:lem-tl5-f3-residual]] for 𝒞_f; [[pending:lem-tl5-l7-rates]] for
  the rates; δ_w's own budget (the program assumes δ_w ≤ ε); υ and 𝔫 as continuous functions.
- **Expected loss** (§4): about 0.1–0.15 decades in D_A (half of it the unsampled strip −2.0228 < u ≤ −2, which costs ≈
  0.06 by E4) and 0.03–0.1 in D\*, provided the rates are certified on cells; a global rate margin costs 0.031–0.059
  decades per per cent (E5), so 0.1–0.3 for a few per cent. The grid misses ≈ 0.01 decades on smooth pointwise
  quantities (P2b). The growth model's continued orders do not matter at level four (E3: × 10 changes nothing); whether
  the exact Lie derivatives along the mixing rotations exceed the program's proxy is the open question S1 settles first.
- **Cost and plan** (§5): the computing is modest if the cell layer is vectorised (≈ 30–60 core-hours for the four cases
  through S4, a few days at nice 19 behind the solver) and prohibitive in Python-level arb (≈ 18 ms per box for three
  fields, P2b, so several hundred core-hours); the work is mostly writing. Plan: S0 text; S1 floating point with the
  model removed (checkpoint: the float targets); S2 rigorous thresholds; S3 rigorous W (the rates on cells); S4 the
  closing and ϱ; S5 the final pass on Appendix C's ĝ when the production runs end.

## S-RIG.1 The dependency tree of the level-four targets

### 1.1 The targets as functions of a few aggregates (record: levelG.py 1951–2045; deduced from eq:tl5-hfpsi-closing4)

Fix a case and the choice of §1.4. The program forms, and a rigorous version must bound, these aggregates (each a
number per case):

| aggregate | what it is | kind | enters |
|---|---|---|---|
| K₃ := sup_(D^κ) k₃^♮(ν) | the absorption constant (87:4315, 5446 ff., lem:tl5-hfq-theta 87:6017) | supremum over D^κ of a pointwise function | 𝔰₀ = min(𝔰_♭, 1/(2K₃)); x ≥ 𝔵 = 𝔰₁^v K₃ (5/8)/(1 − 𝔰₁^v) |
| 𝔰_(θ,v) | eq:tl5-hfv-cap (87:6159): min(ϑ₁ inf min(c, κ′)/(c + κ′), ϑ₂ inf κc/(1 + κc))/(√2 + ½) | infimum of a closed form in u | 𝔰₁^v |
| c_\* κ_m/2 | c_\* = c(u\*) (87:4395), c(u) = (1 − u⁻²)/2 (87:3626) | closed form | 𝔰₁^v (never binds: 1.9 × 10⁻³, 4.3 × 10⁻⁴) |
| W | sup over p ∈ D^κ of μ^(−2) e^(φ(p)/2) C_P^v-entry(p): the θ-weighted supremum of 𝔰_\*'s term in 𝔜 (eq:tl5-hfq-constants 87:6099 via hfv-rec 87:6193, hfc 87:7566, hfpsi 87:9339) | supremum over D^κ of a pointwise function that contains face suprema | ε_\* |
| S_F^ψ, S_M^ψ | eq:tl5-hfs-constants (87:5646) and eq:tl5-hfq-constants (87:6085), formed with index ψ (87:9339) | integrals over t of suprema over the faces Σ₁(t, v\*), Σ₂(u\*, t) | the closing |
| 𝒞_f | 𝒮[s₄[2R̂ic]] per unit residual target f (eq:tl5-hf-source 87:3876, eq:tl5-hf-sn 87:4104) | integral over t of face L² norms | f |
| 𝒞_ϱε, R_ϱ + r_Mϱ, L_ϱ | the coefficients of ϱ in ε^ψ (87:6085, hfw 87:6266, hfy 87:6377, hfe 87:7336), in 𝔯^ψ and in 𝔰_\* | integrals; a supremum | ϱ |
| R₀ + r_M0, L_η, ε_M's coefficient | the coefficients of η₀ in 𝔯^ψ, 𝔰_\*, ε_M | integrals; a supremum | η₀, ϱ |

and then, with η := 1 − max(ϑ₁, ϑ₂) − r (r the 𝔯 budget, 10⁻³), K_c := 4η^(−3/2)(1 + η^(−1/2)), K_a := η^(−1/2) + η⁻¹:

    𝔰₁^v = min(𝔰₀/2, c_* κ_m/2, 𝔰_(θ,v)),       ε_cl = 0.1/(K_c (S_F^ψ + S_M^ψ)),
    ε_* = 𝔰₁^v (1 + √0.9)/(4 K_a W),            ε̄ = min(ε_cl, ε_*),        f = sp ε̄/𝒞_f,
    η₀ = min(𝔰₁^v/2, (r/2)/(R₀ + r_M0), 𝔰₁^v/L_η),
    ϱ = min((1 − sp) ε̄/(c_r 𝒞_ϱε + c_εM η₀), (r/2)/(R_ϱ + r_Mϱ), 𝔰₁^v/L_ϱ),

the targets being f/10 and ϱ/10. Two modelling steps sit inside this (record): the closing is taken with δ_w ≤ ε and
a factor ten of margin (4A_ψB_ψ ≤ 0.1; G0.md:583: "Take δ ≈ ε_r"), and Y_ψ ≤ 2A_ψ/(1 + √0.9) follows from it
(lem:tl5-hfc-cont, 87:7521). **f and ϱ are nonincreasing in every aggregate except 𝔰₁^v**, so upper bounds of the
aggregates give lower bounds of the targets, provided the theorem may be applied with them (§1.3).

### 1.2 The tree, from the aggregates down to the background

Line numbers are 87:line of the label or of the display (HEAD 28489450). "Face" is Σ₁(a, b) or Σ₁(t, v\*) (the
outgoing family; Σ₂ likewise), "leaf" S_a, "p" a point of D^κ. Parameters are those of §1.4.

| # | quantity | defined | kind | domain | free parameters it carries |
|---|---|---|---|---|---|
| A1 | C_P^v at level four: (1 − 𝔵^ψ_q)⁻¹ max(C_P^(0,ψ), C₁^ψ, 𝔨_rec^ψ) (and its ϱ, η₀ parts C_(P,ϱ)^v, C_(P,0)^v) | hfv-rec 6193–6205; hfy 6355; hfc-h 7545; hfpsi-point 9292; def:tl5-hfpsi-constants 9339–9370 | pointwise maximum of face constants | p | all of A2–A9 |
| A2 | C_P^(0,ψ) = max(𝔤₁ C_S^(h,ψ), C_S^(f,ψ)); 𝔤₁ = 1 + 2𝔰_♭ | 9049–9067; 5446 | pointwise | p | 𝔰_♭, the zeroth-order forms, 𝔲₀, 𝔶^h |
| A3 | C_S^(f), C_S^(h), C_S: C_(E,0)(𝔶)² 𝔴₀(p)⁴ sup 𝔳₀⁴ R⁻³ min(max(𝔲₀^a 𝔨₀^j, 𝔲₀⁻¹ 𝔨₁), …) with 𝔲₀^a = 𝔲₀ + 4\|D̂∂_γ\| + 4ℓ_γ | eq:tl5-hfa-cs 8744; hfj-face (b) 8973; hfj-forms 8935 | supremum over the past face Σ₁(a, b) of p, and terms on S_a | face, leaf | 𝔲₀, zeroth-order forms (α, β, ρ, L₀), 𝔶, μ |
| A4 | C₁^ψ[𝔩_D, 𝔩_J], C₁^ψ(𝔚), C₁^(Γ,ψ), C₁^(υ,ψ)(ΓB), C_(1,ϱ)^j | eq:tl5-hfa-c1 8667; hfj-face 8973; hfpsi 9339 | supremum over the past face of 𝔳₀⁶ R⁻³ (𝔲₁^a(μ^½ 𝔨₂′^½ + ϖ′^½ (𝔨₂^j)^½)² + 𝔲₁⁻¹\|∂_γ\|²(𝔩_D 𝔨₂′^½ + 𝔩_J′ (𝔨₂^j)^½)²); C_(1,ϱ) also ∫ over the face | face | 𝔲₁, first-order forms (L), υ, 𝔫, x, μ, the families 𝔚 (n = 1, 7), ω |
| A5 | 𝔩_D^ψ, 𝔩_J^ψ, 𝔩^ψ(𝔙) | 9339–9349; def:tl5-hfp-constants 6644; hfr-face 8324 | pointwise | p | x (𝔵^ψ, 𝔵^z), n |
| A6 | 𝔨_rec^ψ, 𝔨_rec^(ϱ), 𝔨_rec^(0) = C₁^υ + 𝔷₁^υ μ^½ C₁^r + 𝔷₂^υ μ C_S^h + (1 − 𝔰₁^v)⁻¹ μ 𝔯_♯ C_S^h | eq:tl5-hfr-krec 8470; hfr-rec 8253; hfr-fam 8373 | pointwise | p | υ(p), μ, 𝔰₁^v |
| A7 | 𝔎, 𝔎_ϱ, 𝔎₀ (𝔨_A, 𝔨_B = max(𝔷, 𝔤₁)), 𝔎^D (𝔠^D) | 5646; hfv 6213; def:tl5-hfd-constants 7188; hfd-words 7140 | pointwise | p | 𝔰_♭, μ |
| A8 | 𝔞_(o,s), 𝔞_(i,s), 𝔟 with 𝔣₀, 𝔣₁, 𝔣₂^(o,j), 𝔣₂^(i,j); 𝔤_(𝒥,s), 𝔤_(ϱ,q) | 5646; hfv-conv 6178; hfj-conv 9022; 6085 | pointwise | p | 𝔫(p), μ, ν |
| A9 | S_M parts: w_t, [𝔨₂]_t, 𝔛^q_(i,t), 𝔜^q_(i,t), 𝔛′, 𝔜′, 𝔜″, 𝔠^Mq₁, 𝔠^Mq₂, 𝔪(t), 𝔵_r(t), [𝔩(𝔙)]_t | 5614–5646; 5998; 6066–6099; 4697; def:tl5-hfu-constants 6963; def:tl5-hfe-constants 7393 | suprema over the face Σ₁(t, v\*), then ∫ dt | faces | 𝔲_M, forms, μ, ν, 𝔰_♭ |
| B1 | 𝔠^♮_n(ν′), 𝔠^(H)_n(ν′), 𝔠^ψ_n, λ^♮_k, b^♮_g, b̄^♮_g, β₁^♮, β₂^♮ | eq:tl5-hfs-cn 5461; eq:tl5-hfpsi-count 9201 | pointwise polynomials in Λ_k(p), Λ^R_k(p) | p | ν′ ∈ {μ, ν}, 𝔰_♭ |
| B2 | k₃^♮(ν), k₃^ψ, k₁^(j,ν′,z), k₂^z = (1 − 𝔰₁^v)⁻¹ q₁, α_𝔄^(j,ν′), 𝔞_𝔄(B) | 4313–4315; 5446; 6440–6463; 9249 | pointwise; 𝔞_𝔄(B) an operator norm | p | ν′, 𝔰₁^v |
| B3 | 𝔵^z, 𝔵^ψ, 𝔵^ψ_q | 6440; 9249; 9292 | 𝔰₁^v times a supremum over D^κ | D^κ | 𝔰₁^v, μ, ν |
| C1 | Λ_k, Λ^R_k, λ_k (k ≤ 4): norms of ℒ^B π^Z, ℒ^B Γ′[π^Z], ℒ^B D̂Γ′[π^Z], D̂ℒ^B Γ′[π^Z] (\|B\| ≤ k − 1), ℒ^B R̂ (\|B\| = k), ℒ^K ĝ⁻¹ | def:tl5-hfg-graded 5028 | pointwise norms over the words in Γ | p (and the S³ fibre) | — |
| C2 | the couplings: ℭ_(jj′ϰ), 𝔮_(jj′), ‖𝔔_CJ‖, ‖𝔄_CJ‖ (maps built from the jets of ĝ and of Γ of order ≤ N + 3) | def:tl5-hf-coupling 4077–4092; 4313 | pointwise operator norms over families of words | p | μ (weights) |
| C3 | K_rec = max(\|T\|⁻¹, λ_M^(−½)), λ_M, 𝔨_Γ = (\|T\|⁻² + 6λ_M⁻¹)^½, 𝔨_♯(𝔰₁^v), K_rec^r, K_♯^υ, 𝔨_Γ^υ, 𝔷₁, 𝔷₂ (max_Z \|D̂Z\|, \|D̂²Z\|), 𝔷, 𝔯_♯, 𝔯₀ | 4043; 3935; 7869; 6408; 8253–8324; 5053; 4312 | pointwise | p | υ, 𝔰₁^v |
| C4 | 𝔨₁, 𝔨₂′, 𝔨₀^j, 𝔨₂^j, \|∂_γ\|, \|D̂∂_γ\|, ϖ′ (ρ′₁ = 2μΛ₁, ρ′₂ = 4μΛ₁ + 2μ^(3/2)Λ₂), ϰ₀, 𝔡, ‖𝒞_(·0)‖, \|D̂T\|, div T | 4176; 6650; 8973; 6307; 4431 | pointwise | p | κ′, μ |
| C5 | the bulk matrix 𝔅 (𝔟_ϰλ: largest eigenvalues and bilinear-form norms from π^T, 𝔇, 𝓡̂, 𝒞, div 𝒵) and 𝔅_N | def:tl5-hf-blocks 3780; rem 3800 ff.; eq:tl5-hf-bn 4092 | pointwise eigenvalue / norm | p | z, z̲ (weights), μ |
| D1 | the forms of the leaves (α, β, ρ along the curves) and their 𝔳₀, 𝔴₀, ℓ_γ; C_(E,0)(𝔶), C_(E,r), C^♯, 𝔗(𝔶) | lem:tl5-hft-face 5818; hfj-forms 8935; hfd-leaf 7098; eq:tl5-hft-ce 5777; hfp-leaf 6616 | pointwise eigenvalues of a 5 × 5 form; series over the harmonics of S³ | leaf, face | the forms (per face), 𝔶 (s) |
| D2 | the rates a_o, a_i and φ = Φ_o(τ₁) + Φ_i(τ₂) | def:tl5-hf-rates 3821; allocation 3837; prop:tl5-hf-linear 3863; thm (b) 9372 | functions of τ₁, τ₂ satisfying a positivity condition at every p | D^κ | free (any admissible) |
| D3 | s₄[2R̂ic] per unit f; 𝒮 | 4104; 3876; P-APPC2 1199–1215 ([[pending:lem-tl5-f3-residual]]) | face L² norms integrated over t | faces | μ, the element charts |
| E1 | the background: Ω̂² = e^(2W), R, P, Q, b̂ = (1 − x²)s, the frame, and their jets of order ≤ 2 (most of C3–C5, D1) and ≤ N + 3 = 7 (C1, C2) | sec:tl5-hf-setting 3624; P-APPC2 sec:appc-definition | closed form of ĝ's coefficients | D^κ × S³ | — |
| E2 | c(u) = (1 − u⁻²)/2, T = ê₄ + c ê₃, \|T\| = 2√c Ω̂ | def:tl5-hf-frame 3626 | closed form | u | — |

The ψ-constants replace those with index j only through 𝔵^ψ, 𝔵^ψ_q (B3), which are again sup_(D^κ) of B1–B2 times
𝔰₁^v. Everything below A1–A9 is pointwise in p; every supremum, infimum and integral of the tree is one of the
aggregates of §1.1 or one of the face suprema of A3, A4, A9.

### 1.3 What the text must allow before a proved target exists (deduced; to be confirmed by a writer)

A rigorous evaluation produces enclosures, never the exact suprema, and it fixes the free functions in advance. Six
points of the text decide whether its numbers can be used as they stand:

1. **Thresholds from bounds.** 𝔰₀ = min(𝔰_♭, 1/(2 sup_(D^κ) k₃)) and 𝔵^z = 𝔰₁^v sup (5/8)(1 − 𝔰₁^v)⁻¹ k₃ are defined
   with the exact supremum, and 𝔰₁^v enters both ways (ε_\* grows with it, 𝔵 and the constants too), so neither an
   upper bound of sup k₃ nor a lower bound of 𝔰₁^v is conservative in the program's formula. The proofs use only
   inequalities (lem:tl5-hfy-abs, 87:6368–6371: "𝔰 ≤ 𝔰₁^v ≤ 𝔰₀/2 keeps … k₃ 𝔰 ≤ 1/2"), so a sentence stating that every
   supremum in a threshold may be replaced by an upper bound, and 𝔰₁^v by any s₁ ∈ (0, 𝔰₁^v] used consistently, is
   what the evaluation needs. Without it the evaluation must enclose sup k₃ to the precision at which the result is
   quoted, which is possible but makes the argument depend on the width of the enclosure.
2. **The couplings.** C2 (ℭ_(jj′ϰ), 𝔮_(jj′), ‖𝔔_CJ‖, ‖𝔄_CJ‖, 𝔞_𝔄) are operator norms of maps on families of up to
   7⁴ = 2,401 words (each map from jets of 90 components per word). They cannot be enclosed directly at scale. The
   program bounds them by a recursion over the levels from per-letter quantities (`couplings()`, levelG.py 82–130,
   labelled "deduced from eq:tl5-hf-system and lem:tl5-hf-recovery"): that recursion is the evaluator's argument, not a
   lemma of the paper. A rigorous evaluation needs it stated and proved (a lemma: the norms at level j bounded by
   explicit sums of products of per-letter norms), with the per-letter quantities as its inputs.
3. **The conversion of f.** 𝒞_f rests on [[pending:lem-tl5-f3-residual]] (P-APPC2 1199–1215: the Lie derivatives of
   R̂ic along Γ, weighted by μ^(|I|/2), as combinations of the certified derivatives in the element charts). The program
   takes |2R̂ic| ≤ 2√15 √72 R⁻⁴ f per derivative order (levelG.py 251) with the couplings' 𝔮 and the count 7^(j′/2)
   (levelG.py 1432, `sigN`). Its rigorous value needs that lemma's exact statement.
4. **The rates.** [[pending:lem-tl5-l7-rates]]: the rates must be fixed continuous functions of τ₁, τ₂ verified
   admissible on every box (G0 §4: "The LP's inner polygon is exact only at the sampled rays. L7 must certify the rates
   on boxes with margin", record).
5. **δ_w.** The closing is evaluated with δ_w ≤ ε (record, G0.md:583: "Take δ ≈ ε_r"). The proved target needs δ_w's
   own bound from the data on N (or the closing rewritten with δ_w as a separate budget).
6. **Continuity.** thm:tl5-hfpsi4 takes υ, 𝔲₀, 𝔲₁ and 𝔫 continuous on D̄ (87:9373–9376). The program chooses υ and 𝔫
   per grid point by a discrete argmin (υ from 145 values 7^(k/24); 𝔫 among 20 candidates) and 𝔲₁, 𝔲₀ by rules on the
   grid; between the nodes these choices are not defined, and an argmin over a discrete set is not continuous. The
   families of forms are chosen per face, which the theorem allows ("two families of forms … for each face").

### 1.4 The choice made in advance (from G0w's optimum, record)

Per case, as in the table at the head: μ, ϑ₁, ϑ₂, 𝔰_♭, θ (ν = μ^θ), the split; r = 10⁻³ (𝔯 budget), c_r = 1, 𝔶 at
s = 1, route (𝔰), η₀ at its largest admissible value, κ = κ′ = 0.01, N = 4, the level x̄ of 𝔵 (0.07 / 0.17 / 0.17 /
0.14, the grid level at or above 𝔵^z), the Sobolev choice C^♯; the weights z, z̲ (six numbers per u\*,
`../g0/final3_s*.json`, `drive0.weights`); the rates (the LP's output for the optimum's pair); the first-order forms
(one (form, L) per face and μ, L ∈ {0, 0.3, 1, 2, 3, 5, 10, 30}) and the zeroth-order forms (one (form, L₀) per face and
(μ, t), L₀ ∈ {0, 0.1, 0.3, 1}); 𝔲₀ (G0u's rule at L₀ = 0.3), 𝔲₁ (G0u's rule on the new 𝔩), υ (`min`), 𝔫 (the rule w =
½), ω (the grid of 18 values). The theorem holds for any admissible choice, so one choice, made before the evaluation
and printed, suffices; the rigorous version changes only how the choice is extended off the grid (§3.6).

## S-RIG.2 What the programs do now (record: `scratchpad/g0w/levelG.py` and the modules it imports; computed where marked)

**The background is G0's provisional approximant, in closed form.** `../g0/appC_R528_264_40_48.npz` (seed 1) and
`appC2_…` (seed 2) hold Chebyshev tensors of degree (40, 48, 15) for the five fields R, m, n, W, s in the chart
t = (arsinh((u + 1)/a) − ξ_a)/h − 1 (a = 1/500), σ linear in v, x on [−1, 1], over [−10, −1.1] × [½, 7/2]
(`../g0/sources.py`, `Chart`, `approx_from_cheb`). The metric is −2e^(2W) du dv + G_x (dx − b du)² + R²(1 + x)e^(2P)
dφ₁²/2 + R²(1 − x)e^(2Q) dφ₂²/2 with G_x = R² e^(−2(P+Q))/(4(1 − x²)), b = (1 − x²)s, P, Q linear in x in m, n
(`../g0/geom.py` 25–37). Its jets are exact derivatives of the series (`numpy.polynomial.chebyshev.chebder`) composed
with the chart in jet arithmetic, in binary64, at the nodes. It is not Appendix C's ĝ: G0 §4 (record) calls it "not a
certified object, and its coefficients are not pinned", with a Ricci residual ≤ 4 × 10⁻³ and "the curvature-driven
constants … reliable to a few per cent". Appendix C's ĝ is the rule's output on 2 × 2 or 3 × 2 elements (layout B),
which the production runs have not yet produced.

**The grid.** 48 × 37 × 15: t and σ at Chebyshev–Lobatto nodes (end points included), x at 15 Gauss nodes
(`evalapp.nodes`, `gauss`; computed: |x| ≤ 0.9945, so **the axes x = ±1 are never sampled**). A case keeps the nodes
with u ≤ u\*: D\* ends at the node u = −1.1; D_A ends at u = −2.0228 (computed), so the strip −2.0228 < u ≤ −2 of D_A is
not sampled. The domain is the rectangle [−10, u\*] × [½, 7/2], not D^κ, and the faces are u = const and v = const, not
τ₁ = const and τ₂ = const; φ is Φ_o(u) + Φ_i(v) (levelG.py 1804–1807), not Φ_o(τ₁) + Φ_i(τ₂) (§4.2).

| group | how the program computes it | from what | on what grid |
|---|---|---|---|
| E1–E2, C3–C5 pointwise geometry (Ω̂², c, \|T\|, λ_M, K_rec, 𝔷, 𝔯₀, 𝔯_♯, ‖𝒞_(·0)‖, ‖𝒞_(·1)‖, ‖𝓡̂‖, \|Riem\|, \|D̂∂_u\|, \|D̂∂_v\|, \|D̂T\|, div T, 𝔡, the blocks of 𝔅) | closed formulas of the 2-jets; operator norms and largest eigenvalues by `numpy.linalg` (eigvalsh, norm(ord=2)) | the approximant's jets (`lemmaF.pointwise`, `../g0c/pointx.py`) | the 48 × 37 × 15 nodes |
| per-letter commutator data (cs, csn, P1, P0, π_T, π_E, dπ, π_tot, λ_M, n_X) | pointwise norms | `../g0/cdb_s*.npz` (`lvl3b.commutator_data_b`, G0b) | the same nodes |
| same-level couplings (m₊, m₋, m_∥, m_full, π₁₁) | exact per-letter norms | `../g0c/exactm_s*.npz` (G0c) | the same nodes |
| C1 Λ_k, Λ^R_k and the cross-level couplings C2 (𝔮, ‖𝔔‖, ℭ) | **a growth model**: \|ℒ_T^a π^Z\| exact for a ≤ 3, a proxy \|∂_θ^b π^Z_frame\| for the mixing rotations to b ≤ 5, a factorial continuation beyond, combined over the words by a count; then the recursion over levels of `couplings()` | `../g0c/growth_s*.npz`, `growthmodel.py` ("deduced model on computed sequences") | a coarser 24 × 19 × 9 grid, log-interpolated to the nodes, x clipped to its range |
| 𝔷₂ = 2 max_Z \|D̂²Z\| | \|Riem\| · max(n_X, K_max), "estimate: D²Z = Riem(Z, ·) for a Killing field" (levelG.py 90, 634) — T is Killing only for the seed | pointwise | the nodes |
| 𝔷₁ = 3 max_Z \|D̂Z\|, sup \|∇T\| | constants DZ1 = 2.19 / 1.78 and ZT = 1.41 / 0.93 (levelG.py 18, 616; "G0b gradZ.py, record") | earlier grid maxima | (G0b's grid) |
| D1 forms, 𝔳₀, 𝔴₀ | eigenvalues of the 2 × 2 block and the diagonal in closed form (`mvals`); per face the form minimising the face's objective over a 49 × 49 grid of (t₁, t₂) offsets refined by 11 × 11 (`faceopt`, levelG.py 340–375) | pointwise | nodes; past faces by a cumulative maximum over the v-nodes |
| C_(E,r), C^♯, C_(E,0)(𝔶) | series over the harmonics of S³ summed to 2j₁ < 40,000 or 80,000 with **the tail estimated** (~C/n from the last half; `ceq.py`, CE = {0.8942, 3.6375, 15.710}) | — | — |
| A3, A4 face constants | sup over the past face of the node values (cumulative max over v-nodes, max over x-nodes) times the point's 𝔴₀; terms on S_a at the first v-node | the above | nodes |
| υ, 𝔫, 𝔲₁, 𝔲₀ | per node: υ minimising 𝔨_rec^r (`usplit`, 145 values 7^(k/24)); 𝔫 by the rule w = ½ among 20 candidates (levelG.py 466–484); 𝔲₁ = max(½, (Y′/X′)^½), 𝔲₀ by G0u's rule | node values | nodes |
| rates a_o, a_i, φ | `lemmaF.ray_rates` on 21 rays (the t_ϰλ of lem:tl5-hf-allocation) and `lemmaF.lp_rates`: an LP for the smallest admissible rates at the nodes; φ by the trapezoid rule of the rates | 𝔅_N at the nodes (with the modelled couplings) | u-nodes, v-nodes |
| S_F, S_M, the ϱ and η₀ integrals, 𝒞_f | trapezoid rule over the u- or v-nodes of the face maxima (`logtrap`, `integ`); the face L² norms (`Snorm`) by the trapezoid rule with the maximum over x times the R³ area | node values | nodes |
| W, L_ϱ, L_η, K₃ | maxima over the nodes | node values | nodes |
| the target | floating point, max-min over the parameter grids | the aggregates | — |

Everything is binary64. The program's discrete derivatives (`numpy.gradient` in x, u, v) occur only in P-GRD21's
diagnostics, which are off in every run and change no constant (record, G0w Checks).

## S-RIG.3 What a rigorous version needs, per quantity (deduced)

### 3.1 The arithmetic

Ball arithmetic with exact dyadic data: python-flint 0.9.0 (`arb`, `arb_mat`, `fmpq`), as `solver/overlapK.py` and
`solver/cert3.py` already use it. The approximant's coefficients are dyadic rationals (binary64 now, the integers 2^B x
of sec:appc-spot later), so they enter exactly. Everything outside the innermost loops can be written once in `arb`;
the inner loops (§5) need vectorised floating point with explicit, outward-rounded error terms, the "outward-rounded
floating majorants" of `overlapK.py`, or Python-level arb will dominate the cost (§5.1).

### 3.2 The background on boxes (E1, E2)

- **Closed forms.** c(u), T, |T| = 2√c Ω̂, c_\*: exact (E2). 𝔰_(θ,v) and c_\*κ_m/2 are closed forms in u\* and ϑ
  (§3.5); no covering at all.
- **Jets.** On a box 𝔟 = [t₀, t₁] × [σ₀, σ₁] × [x₀, x₁] each field and its derivatives of order ≤ 2 (most of C3–C5, D1)
  are enclosed by a centred form, value at the centre plus the derivative tensor enclosed over the box times the
  half-widths, the derivative tensors computed exactly from the coefficients; second-order Taylor models where the
  first-order form is too wide. The jets of order ≤ N + 3 = 7 that C1 and C2 need are taken as Taylor models of order
  7 in (t, σ, x) (120 coefficients per field) on boxes of the program's cell size. The chart enters through arsinh,
  whose derivatives are enclosed in closed form. The repository's `solver/approx.py` (`read_coef`), `cert3.py` (exact
  integer re-expansion with FLINT `fmpz_mat`, slab-wise ball arithmetic) and `overlapK.py` (derivative-majorant
  arithmetic) do this for the residual of Appendix C's ĝ and can be reused when ĝ exists.
- **The axes.** Quantities in the orthonormal frame are smooth through x = ±1, but their formulas in the coordinates
  divide by (1 − x²) (G_x, b̂). Enclosures over boxes that touch the axes need the regular form, with the factors
  cancelled analytically, as `solver/regform.py` (P-APPC lem:appc-regular) does for the residual; the same
  preprocessing applies to every C3–C5 and D1 formula.
- **Which ĝ.** The constants must be evaluated on Appendix C's ĝ. Two routes (§5.2): evaluate the provisional
  approximant now and ĝ when the production runs end, or enclose the constants uniformly over a C^7 neighbourhood of
  the provisional approximant that the certified ĝ is then shown to lie in (its coefficients against the provisional
  ones, one comparison per element).

### 3.3 The pointwise constants on a box (A5–A8, B1, B2, C3–C5, D1)

- Algebraic formulas (A5–A8, B1, B2 with Λ given, the factors 𝔣, 𝔨, 𝔷, K_rec, 𝔨_♯): interval evaluation of the
  formula on the box's enclosures, each monotone factor evaluated at the end point that bounds it (e.g. R⁻³ at the
  box's smallest R) to avoid the dependency loss.
- Largest eigenvalues and operator norms (the blocks 𝔟_ϰλ of 𝔅, ‖𝒞_(·0)‖, ‖𝒞_(·1)‖, ‖𝓡̂‖, λ_M through its min, the
  forms' 𝔳₀, 𝔴₀): for a symmetric interval matrix A = A_c ± Δ, λ_max(A) ≤ λ̃ + ‖Δ‖_F with λ̃ ≥ λ_max(A_c) certified by
  an interval LDLᵀ factorisation of λ̃I − A_c (or by `arb_mat` on the midpoint); rectangular norms through AᵀA. The
  Frobenius bound alone loses up to √15 (0.59 decades) on the 15-dimensional blocks and is not acceptable.
- 𝔞_𝔄(B) (an operator norm over the 43 words J): the same, or the bound through the per-letter norms if the lemma of
  §1.3 (2) covers it.
- C1, Λ_k: the norms of ℒ^B π^Z, ℒ^B Γ′[π^Z], ℒ^B D̂Γ′[π^Z], D̂ℒ^B Γ′[π^Z] (|B| ≤ 3) and ℒ^B R̂ (|B| ≤ 4) computed from
  the Taylor models, not modelled. Words: K₁₂ and K₃₄ are Killing and ĝ is T²-invariant, so the Lie derivatives along
  words of the other five fields are trigonometric polynomials in (φ₁, φ₂) of degree ≤ |B| with coefficients
  functions of (u, v, x); a norm's supremum over the torus is bounded by the sum of the coefficient norms or by a
  small covering of the torus. The program's rotation proxy (`gK`, "\|∂_θ^b π^Z_frame\| … proxy for a mixing rotation")
  has no rigorous counterpart and must go. The number of words is 7 + 49 + 343 + 2,401 (lengths 1–4); per point this
  is the largest single block of work (§5.1).
- C2, the couplings: per-letter inputs (the commutator maps of each field, the recovery map 𝓡_p, π^Z and its jets)
  enclosed as above, then the lemma's recursion (§1.3 (2)) in interval arithmetic.
- 𝔷₁, 𝔷₂, sup |∇T|: computed from the fields' jets (|D̂Z| and |D̂²Z| of each Z ∈ Γ) and maximised (§3.5), replacing
  DZ1, ZT and the Killing estimate of 𝔷₂.
- The series constants C_(E,r), C^♯, C_(E,0)(𝔶): the terms are explicit rational functions of (j₁, j₂) with
  multiplicities; sum exactly to a cut-off and bound the tail by an integral comparison. Negligible cost.

### 3.4 The face constants (A3, A4, A9)

C_S(p)² = C_(E,0)(𝔶)² 𝔴₀(p)⁴ · sup_(Σ₁(a,b)) 𝔳₀⁴ R⁻³ g is a pointwise factor times a supremum over p's past face.
Cover D^κ by cells (u-cells × v-cells × x-cells); enclose the integrand g on each cell; take the cumulative maximum
over the v-cells of a column (the face's past) and the maximum over the x-cells. For p in a cell, the face supremum is
at most the cumulative maximum up to the cell's top v-cell (which contains p's face), times the cell's enclosure of
the pointwise factor. The forms are chosen per face (allowed by the theorem), so one form per u-cell and top v-cell,
piecewise constant, the form itself fixed in advance (§3.6). Terms on the leaf S_a: the first v-cell. C_(1,ϱ)'s face
integral ∫_(Σ₁(a,b)) dμ dτ₂/(1 − κκ′) by an upper Riemann sum. The cost is one enclosure per cell, shared by all the
face constants (they differ only in g).

### 3.5 Suprema, infima and integrals (the aggregates of §1.1)

- **𝔰_(θ,v), c_\*.** c increases with −u, so inf_(D^κ) min(c, κ′)/(c + κ′) = κ′/(c(−10) + κ′) and inf_(D^κ) κc/(1 + κc)
  = κc(u\*)/(1 + κc(u\*)), u\* the largest u on D^κ (attained at v = ½, where τ₁ = u). Exact; the grid's value is
  exact in D\* (node u = −1.1) and 0.75 % high in D_A (node −2.0228: c = 0.37780 against c(−2) = 0.375; computed).
- **K₃, W, L_ϱ, L_η (suprema over D^κ).** Branch and bound over cells of the tilted D^κ (cells across τ₁ = u\* or
  τ₂ = v\* clipped, or kept whole, which only enlarges the domain): enclose on each cell, keep the best lower bound
  (the largest centre value), discard cells whose upper bound is below it, bisect the rest until the gap is below a
  tolerance (10⁻³ relative, 0.0004 decades). Maximisers on the boundary or at a corner are found the same way, the
  cells being closed; where a factor is monotone in a direction (e^(φ/2) in τ₁ and τ₂; R⁻³), evaluate it at the end
  point and keep the other factors' enclosures. W's factor e^(φ/2) grows to the future corner (u\*, v\*), so W's
  maximiser is likely on the boundary τ₁ = u\* or τ₂ = v\*; the covering must include that corner.
- **Integrals (S_F, S_M, the ϱ and η₀ coefficients, 𝒞_f).** ∫ sup_(Σ₁(t,v\*)) F dt ≤ Σ_k Δ_k sup_(τ₁ ∈ cell k) F, an
  upper Riemann sum on a t-mesh, each term a supremum over a slab (a covering as above). With F ∝ e^(φ/2) growing at
  a rate a_o/2 in t, the upper sum exceeds the integral by about (e^(a_oΔ/2) − 1)/(a_oΔ/2): a mesh Δ with a_oΔ ≤ 0.02
  keeps that under 1 %. The face L² norms (𝒮, `Snorm`) likewise, with the R³ area factor enclosed per cell.

### 3.6 The functions chosen pointwise, and the rates

- **υ, 𝔫.** The theorem wants continuous functions. Fix them before the evaluation as continuous piecewise-multilinear
  interpolants of the program's node choices (υ clamped to (0, ∞), 𝔫 to [0, 1]); the constants are then evaluated with
  these functions on every cell (their values on a cell enclosed by the interpolant's range there). An alternative that
  keeps the optimum is to bound the optimum's value directly: for υ, 𝔨_rec^r(p) ≤ min over the υ-grid of its upper
  bound on the cell — but that function of p is not continuous, so it does not meet the theorem's hypothesis; the
  interpolant does. Cost: the loss of an interpolated choice against the per-point optimum (§4.3).
- **𝔲₁, 𝔲₀.** G0u's rules (𝔲₁ = max(½, (Y′/X′)^½), and 𝔲₀'s rule at L₀ = 0.3) are continuous functions of continuous
  background quantities, so they are admissible as they stand: enclose them on each cell from the same enclosures.
- **The forms.** Per face, fixed in advance as the program's choice ((t₁, t₂) offsets and L or L₀), extended piecewise
  constant in the face parameter; ℓ_γ = L/4 (or L₀/4) exactly.
- **The rates (D2).** Fix a_o(τ₁), a_i(τ₂) as continuous piecewise-linear functions through the program's node values
  for the optimum's pair, multiplied by (1 + δ), and verify on every cell that (1 − ϑ₁)a_o, (1 − ϑ₂)a_i are admissible
  for (𝔅_N, E_o^N, E_i^N) (thm:tl5-hfpsi4 (b)): enclose 𝔅_N (C5 with C2) on the cell, choose the t_ϰλ of
  lem:tl5-hf-allocation (the program's rays), and check d_ϰ ≤ θ_ϰ-allocated diagonal entries in interval arithmetic,
  a set of linear inequalities per cell. Failing cells are bisected; persistent failures raise the rate on that cell
  (a monotone repair). φ is then the exact integral of the piecewise-linear rates. δ is the admissibility margin; its
  price is measured in §4.3 (E5).

## S-RIG.4 The loss: how far the targets would move

Three effects, of different signs and sizes, and a fourth that is a change of model rather than a loss.

### 4.1 Overestimation of the interval method (deduced; P2 computed)

With centred forms the overestimation on a cell is of second order in its width once the derivative enclosures are of
first order; branch and bound shrinks the cells near each maximiser until the gap is below the tolerance, so the
residual overestimation of an aggregate is a cost in cells, not in the target: at a tolerance of 10⁻³ relative it is
0.0004 decades per aggregate. What remains is the dependency loss where a quantity is a product or maximum of
separately enclosed factors (C₁ has about ten), which falls with the cell width, and the Weyl term ‖Δ‖_F of the
eigenvalue bounds, of first order in the width. Expected: ≤ 0.01 decades per aggregate after refinement, ≤ 0.02–0.03
on f, which multiplies W (or S_F) by 𝒞_f. **Prototype P2** (computed, `proto_lamM2.py`): inf R and inf λ_M = R²
min(e^(−2(P+Q)), e^(2P), e^(2Q)) (eq:tl5-hf-lambda) over the whole closed D_A × [−1, 1] (axes and the strip included),
seed 1, by branch and bound with arb balls, centred forms on each box, a 24 × 12 × 8 start, tolerance 10⁻³: **inf R ∈
[2.192655, 2.194850]** (15,168 boxes, 276 s, converged) against the grid's 2.217012, and **inf λ_M ≥ 4.806118** (upper
end 4.825715; stopped at 15,342 boxes with 2,110 open) against the grid's 4.915143. A floating-point check on a 97 × 145
× 61 Lobatto grid with the axes and u = −2 gives 2.192951 and 4.809035, inside both enclosures. So the enclosure
converges to the tolerance at about 15,000 boxes for a quantity of three fields, and the interval method's
overestimation is gone at that refinement; a first attempt from a 6 × 6 × 6 start with box bounds as incumbents
(`proto_lamM.py`) did not converge in 2,000 boxes ([2.178, 2.326] and [1.34, 7.59]): the initial cells must be of the
grid's size, and the incumbent a point value.

### 4.2 The grid's own under-sampling

The grid sup is a lower bound of the true sup, so the rigorous targets can only be lower. What the record and my runs
show:
- **The continued orders of the growth model do not matter at level four** (computed, E3): multiplying every order the
  model continues (beyond a = 3 for T, b = 5 for the rotations) by 2 and by 10 leaves the target of (1, D_A) at −20.7489
  (ϱ −0.0001 at × 10) and that of (2, D\*) at −24.6323, to the last digit. Crude rigorous bounds suffice for the norms
  of the longest words; the trusted orders and the rotation proxy are what matter (§4.4).
- **The strip of D_A** (computed, E4): D_A's last node is u = −2.0228, so the program's D_A is [−10, −2.0228]. The next
  node is −1.880; with it (u\* = −1.88; the weights z, z̲ then fall back to the D\* set, a confound) the target of (1,
  D_A) falls from −20.7489 to **−21.1419** (f; ϱ −20.6662 → −21.0221), the closing gap from 0.098 to 0.121 and log S_F
  by 0.325 (computed). That is 2.75 decades per unit of u\*, the growth of e^(Φ_o(u\*)/2) at a rate a_o ≈ 12.7 per unit
  u (G0 record: "≈ 15 per unit u"). **Interpolated linearly, the missed strip −2.0228 < u ≤ −2 (0.023) costs about 0.06
  decades at (1, D_A)** (deduced; an upper estimate if the dependence on u\* is convex), and the same order at (2, D_A).
  D\* ends at a node and loses nothing here.
- **The axes and the nodes.** The x-nodes stop at |x| = 0.9945. G0 §4 (record): "the formulas are smooth there, and
  S-H123 E2 found no growth toward them". P2b (computed) bounds two background quantities over the closed domain, axes
  and strip included: the grid's inf R is 0.0048 decades and its inf λ_M 0.0097 decades above the rigorous lower bounds,
  mostly the strip (R's minimum is at u = −2). For smooth pointwise quantities the grid misses about 0.01 decades.
- **Between the nodes.** The fields vary on the scale of the chart (degree 40 in t, 48 in σ, 15 in x); the cells of
  the grid are 1/40–1/48 of the chart in t and σ and 1/7 of [−1, 1] in x at the Gauss nodes' spacing. The only
  grid-refinement comparison in the record is G0b's: level 0 on 48 × 37 × 15 against G0's 64 × 49 × 21 "agrees … to
  0.2 decades at every u\*" (record) — a warning that e^(φ)-weighted quantities whose rates come from an LP at the nodes
  can move by a tenth of a decade with the grid. The rates are the most grid-dependent object: the LP's rates are
  admissible at the nodes only, and between them the bulk matrix may need more; the margin δ of §3.6 pays for that
  (§4.3).
- **The tilt.** The program takes the rectangle, faces u = const and φ = Φ_o(u) + Φ_i(v); the theorem takes D^κ, faces
  τ₁ = const and φ = Φ_o(τ₁) + Φ_i(τ₂) ≥ Φ_o(u) + Φ_i(v). On D^κ the largest φ is Φ_o(u\*) + Φ_i(v\*) in both, attained
  at the corner τ₁ = u\*, τ₂ = v\*, which lies at about (u\* − 0.03, v\* − 0.08) in D_A and (u\* − 0.03, v\* − 0.09) in
  D\* instead of (u\*, v\*) (κ = κ′ = 0.01, deduced): the weighted suprema are taken at points that far apart. The
  effect is of the size of the fields' variation over that distance, small, but of unknown sign; it is measured in S1
  (§5.3) by evaluating the program's formulas on the tilted faces.
- **How to detect a sharper maximum the grid misses.** (i) The rigorous branch and bound reports, for every aggregate,
  the cell where its upper bound exceeds the grid value and by how much; (ii) before that, in floating point (S1): the
  same pipeline evaluated as a function of the point, on a two- to three-fold denser grid with Lobatto nodes in x (the
  axes in), the end node u = −2 of D_A and the tilted faces, followed by a local ascent from the twenty best nodes of
  each aggregate (a few minutes per case); any gain over the grid sup above 0.01 decades marks a place the covering must
  refine. A denser rerun of `levelG.py` itself is not possible as it stands: `cdb`, `exactm` and `growth` are fixed on
  the 48 × 37 × 15 (24 × 19 × 9) nodes.

### 4.3 Choices fixed in advance (computed where marked)

- **The admissibility margin of the rates** (computed, E5): every rate multiplied by 1 + δ after the LP (admissibility
  is kept, as the condition is monotone in the rates) lowers the target **linearly, by 0.045 decades per 1 % at (1,
  D_A)** (δ = 2 %: −20.8390, −0.090; δ = 5 %: −20.9742, −0.225), **0.059 per 1 % at (2, D\*)** (δ = 5 %: −24.9263,
  −0.294) and **0.031 per 1 % at (2, D_A)**, where the closing binds (−19.7200, −0.155); computed. That is e^(φ/2) at
  the supremum: φ_max/2 ≈ 10.4 at (1, D_A) and ≈ 13.5 at (2, D\*) (deduced from the slopes). **This is the largest
  controllable loss.** A global inflation that covers the bulk matrix's variation between the nodes (a few per cent)
  would cost 0.1–0.3 decades. The cheaper route is to solve the rates' LP on the cells' enclosures of 𝔅_N (the program's
  LP with each node's matrix replaced by the cell's upper bound), so that the rates rise only where the bound needs it,
  by the enclosure's relative width there: with cells refined to 0.1–0.3 % at the binding entries, 0.005–0.02 decades
  (deduced).
- **υ and 𝔫 as interpolants** of the node choices (deduced): the per-point argmin is an upper figure; the interpolated
  functions lose where the objective varies between nodes faster than the choice. The record's nearest prices are small:
  𝔲₀'s rule at L₀ = 0.1 in place of 0.3 costs 0.003–0.005 (G0w §G0w.0), and 𝔲₁ scaled by 2 or ½ "only costs" (G0p,
  via P-GRD15-handoff). Expected ≤ 0.01–0.03 decades; measured in S1.
- **Thresholds from bounds** (deduced): at (1, D\*) 𝔰₁^v = 1/(4K₃) is 1.5 % under 𝔰_θ, so an upper bound K̄₃ costs
  log₁₀(K̄₃/K₃) up to 0.007 decades and then 𝔰_θ (exact) takes over; at (2, D_A) 1/(4K₃) sets 𝔰₁^v but ε_\* is 0.12
  decades from binding, so K̄₃ enters only through 𝔵 (−log₁₀(1 − 𝔵): 0.003 decades per 10 % of K₃ at 𝔵 ≈ 0.16); at (1,
  D_A) and (2, D\*) 𝔰_♭/2 and 𝔰_θ are exact and K₃ enters only through 𝔵. The level x̄ of 𝔵: the rigorous version may
  use the bound of 𝔵 itself instead of the grid level above it, a gain of up to 0.007 (G0w §G0w.5, record).
- **The forms** per face: the program's choice is kept exactly (per face, piecewise constant); no loss.

### 4.4 The model removed (a change of unknown sign)

- **The rotation proxy and the trusted orders** of the growth model enter Λ_k (k ≤ 4) and the couplings; E3 shows the
  continued orders are irrelevant, so what remains is whether the exact Lie derivatives along the mixing rotations
  (b ≤ 4) exceed the proxy \|∂_θ^b π^Z_frame\| with its (∂_θ + 2)^b frame factor. Unknown; S1 measures it in floating
  point before any rigorous work.
- **The coupling recursion**, once stated as a lemma, gives the program's numbers if the lemma is the code's recursion;
  any repair the proof needs (a missing term) raises them.
- **𝔷₂'s Killing estimate, DZ1, ZT**: these enter 𝔨_rec and k₁ with μ^½ or μ (𝔷₁ μ^½ C₁, 𝔷₂ μ C_S), about 3 × 10⁻³
  and 10⁻⁵ at μ = 10⁻⁵, so a 50 % error in them moves the targets by ≤ 0.003 decades (deduced).
- **The background.** The provisional approximant against Appendix C's ĝ: "a few per cent" in the curvature-driven
  constants (G0 §4, record), 0.01–0.03 decades, either sign.

### 4.5 Expected total

| source | (1, D_A) | (2, D_A) | (1, D\*) | (2, D\*) | status |
|---|---|---|---|---|---|
| D_A's strip −2.0228 < u ≤ −2 | ≈ 0.06 | ≈ 0.06 | 0 | 0 | deduced from E4 |
| under-sampling elsewhere (pointwise quantities) | ≈ 0.01 | ≈ 0.01 | ≈ 0.01 | ≈ 0.01 | P2b; e^φ-weighted face quantities to be measured in S1 |
| rates certified on cells (global margin instead) | 0.005–0.02 (0.1–0.2) | 0.003–0.015 (0.06–0.15) | 0.005–0.02 (0.1–0.3) | 0.005–0.025 (0.1–0.3) | E5 slopes, deduced |
| interval overestimation after refinement | ≤ 0.02 | ≤ 0.02 | ≤ 0.02 | ≤ 0.02 | deduced, P2b |
| υ, 𝔫 interpolated | ≤ 0.01–0.03 | ≤ 0.01–0.03 | ≤ 0.01–0.03 | ≤ 0.01–0.03 | deduced |
| thresholds from bounds | ≈ 0 | ≤ 0.003 | ≤ 0.007 | ≈ 0 | deduced |
| **total loss** | **≈ 0.1–0.15** | **≈ 0.1–0.14** | **≈ 0.03–0.09** | **≈ 0.03–0.1** | |
| model removed: rotation proxy, coupling lemma, 𝔷 terms; the background | ? (either sign); ± 0.01–0.03 | ? | ? | ? | S1 measures |

So the proved targets should land about a tenth of a decade below G0w's in D_A and a few hundredths below in D\*, if
the rates are certified on cells, and two to three tenths below if they are certified by a global margin; what the
exact Lie derivatives do to Λ_k and the couplings is the one unknown that could be larger, and S1 measures it first.

## S-RIG.5 Cost and plan

### 5.1 Cost (computed for the primitive; deduced counts)

**The primitive** (P2b, computed): enclosing three fields' values and first derivatives on a box from the
41 × 49 × 16 Chebyshev tensors takes **≈ 18 ms per box** in Python-level arb (python-flint 0.9.0), and a quantity of
that kind needs ≈ 15,000 boxes to reach a tolerance of 10⁻³ over D_A × [−1, 1] (≈ 4.5 minutes).

**The counts** (deduced): the program's resolution is ≈ 13,000 cells in D_A (23 × 36 × 16) and ≈ 27,000 in D\* (47 × 36
× 16); branch and bound adds 30–100 % near the maximisers. Per cell:
- the 2-jets of the five fields with centred forms: about 17 times P2b's work (five fields, ten jet components each),
  ≈ 0.3 s per cell in Python-level arb;
- the jets of order ≤ 7 and the word algebra for Λ_k and the couplings' per-letter inputs (7 + 49 + 343 words with
  π^Z and its derivatives, the S³-torus dependence of the mixing rotations): at least ten times that;
- the pointwise constants, the eigenvalue bounds, the rates' check: small against these.

So one full pass of one case costs ≈ 4 core-hours for the 2-jet layer and ≈ 40 or more for the order-7 layer in
Python-level arb: several hundred core-hours for the four cases with the development passes, which this machine
cannot give while the solver runs. **The cell layer must be vectorised over the cells**: midpoint–radius arithmetic in
binary64 with outward-rounded error terms (the "outward-rounded floating majorants" of `solver/overlapK.py`), one numpy
operation per formula over all cells, arb only for the series, the eigenvalue certificates' midpoints and the final
assembly. The same tensors evaluated in floating point at the 13,320 nodes take seconds (computed: 9.5 s with an
unoptimised einsum), against ≈ 4 minutes for the boxes in arb: a factor of tens to hundreds, so ≈ 30–60 core-hours for
the four cases through S4 (table below), and one pass per case (5–10 core-hours) for S5.

The machine: four cores and about 15 GB; the reference solver holds about two cores at nice 5 (192 % CPU at 07:38,
computed) for about 30 hours, and the rules allow one job of mine at a time at nice 19, so the evaluation has in effect
one core until the solver ends, four afterwards. Memory is not a constraint (the face tables of §3.4 hold a few numbers
per cell).

### 5.2 Which background

The constants belong to Appendix C's ĝ, which the production runs have not produced. Two routes, not exclusive:
- **(a) Pilot now, final later.** Build and validate every stage on the provisional approximant (its numbers are proved
  targets for that background, a pilot), and rerun the same program on ĝ's elements when each case's production run
  ends. The rerun costs one pass per case (§5.1); the pilot fixes every tolerance, mesh and choice in advance, so the
  final pass is mechanical.
- **(b) A tube.** Enclose the constants over all backgrounds whose fields differ from the provisional ones by at most
  δ_C in C^7 on each cell; then the targets hold for ĝ once ĝ is shown to lie in the tube (a coefficient comparison per
  element). This proves the targets before ĝ exists, at the price of a wider enclosure (each field's interval widened
  by δ_C and its derivatives'), which is affordable only if the production approximant is known to be close to the
  provisional one in C^7, which G0's fit residual (4 × 10⁻³ in Ricci) does not promise.
I recommend (a): the targets are needed with their proof by the time the certificates B_ij are compared with them,
not before the production runs, and the provisional targets (G0w's, or S1's floating-point ones) already serve to plan
the runs.

### 5.3 The staged plan, with checkpoints

The order follows what binds (G0w §2): at level four 𝔰_\* sets f at (1, D_A), (1, D\*) and (2, D\*) through W, whose
leader is C_P⁰ in D_A and the entry 𝔨_rec^ψ in D\* (the level-six entry 𝔐^(2)'s counterpart), with C_P⁰ within 0.021 and
0.037 of it; the closing sets f at (2, D_A); the thresholds set 𝔰₁^v: 1/(4K₃) at (2, D_A) and (1, D\*), 𝔰_θ at (2, D\*),
𝔰_♭/2 at (1, D_A).

| stage | what | output, checkpoint | cost (one core) |
|---|---|---|---|
| **S0** (text, no computing) | the six points of §1.3 settled by the coordinator and a writer: thresholds from bounds; the coupling lemma; [[pending:lem-tl5-f3-residual]]'s statement; [[pending:lem-tl5-l7-rates]] (rates fixed and verified on cells); δ_w's budget; υ, 𝔫 continuous | **C0**: the statements the evaluation will rely on, fixed | — |
| **S1** (floating point, the model removed) | the pointwise pipeline rewritten as functions of a point: exact Lie derivatives for Λ_k and the couplings' inputs (no growth model, no rotation proxy), the coupling recursion as the lemma states it, 𝔷₁, 𝔷₂, sup \|∇T\| from jets, D^κ and φ(τ₁, τ₂), υ and 𝔫 interpolated, the rates piecewise linear with margin δ; run on G0w's grid (a containment check against G0w where nothing changed) and on a 2–3× denser grid with the axes and u = −2, plus local ascent | **C1**: float targets without modelling, and the measured under-sampling per aggregate; if the targets fall by more than about 0.2 decades from G0w, report before building the rigorous layer | ≈ 10–15 core-hours (the program's pipeline on a 3× denser grid, with the new word layer) |
| **S2** (rigorous thresholds) | the enclosure layer (cells, jets ≤ 2 by centred forms, regular forms at the axes; jets ≤ 7 by Taylor models for C1, C2); 𝔰_(θ,v), c_\* exact; K₃ by branch and bound; 𝔵 | **C2**: 𝔰₁^v and 𝔵 proved for the four cases (G0w: 5.0, 1.85, 4.46, 1.36 × 10⁻⁵) | ≈ 4–12 core-hours (the order-7 layer on all cells, four cases) |
| **S3** (rigorous W) | the rates verified on every cell, φ exact; the face tables for C_S^(f), C_S^(h), C₁ (n = 1, 7), C_(1,ϱ); 𝔨_rec^ψ with the interpolated υ; C_P^v; W by branch and bound | **C3**: f proved under ε_\* at (1, D_A), (1, D\*), (2, D\*), the closing still in floating point | ≈ 8–20 core-hours (face tables, the rates' LP on cells, branch and bound for W) |
| **S4** (rigorous closing and ϱ) | S_F^ψ + S_M^ψ, 𝒞_f, the ϱ and η₀ coefficients by upper Riemann sums | **C4**: all four targets proved on the provisional background, with the loss decomposed (§4) | ≈ 4–8 core-hours |
| **S5** (the final pass) | S2–S4 rerun on ĝ's elements as each production run ends | the targets of sec:appc-outcomes proved; the marker [[pending:computational-appc-targets]] closed | one pass per case |

Two remarks on the order. K₃ needs Λ_k and the couplings (C1, C2), the hardest layer, so S2 is not cheap even though
𝔰_θ and c_\* are exact: at (1, D_A) and (2, D\*), where 𝔰₁^v is 𝔰_♭/2 and 𝔰_θ, a crude upper bound of K₃ suffices (it
enters only through 𝔵), and those two cases can pass S2 first. And the rates of S3 depend on 𝔅_N, which contains the
couplings: the verification of admissibility is the second consumer of C2, so C2's enclosure is built once, in S2, and
cached per cell.

## S-RIG.6 The runs of this scoping (computed)

All from `scratchpad/srig/`, `nice -n 19`, one at a time (queues `queue1.sh` … `queue5.sh`, each waiting for the
previous). `levelG.py` is a byte copy of `g0w/levelG.py` (md5 ee03a96b); `levelR.py` adds one switch, `SRIG_RATE`
(every rate times a factor, after the LP); `runS.sh`, `runS2.sh` (passes the growth model's scale) and `runR.sh` are
`g0w/runG.sh` pointed at this directory and these programs. Variant H throughout (G0w's headline settings).

| run | case, settings | result: f / ϱ (log₁₀) | what it shows |
|---|---|---|---|
| E0 | (1, D_A), μ = 10⁻⁵ | −20.7489 / −20.6662 | G0w's headline reproduced (record −20.749 / −20.67) |
| E1 | (1, D_A) at u\* = −2.0228 | the same in every printed leaf | −2.0228 is D_A's last node: the same columns (my first reading of the strip was wrong) |
| E2 | (2, D_A) at u\* = −2.0228, μ = 3 × 10⁻⁵ | −19.5655 / −19.4569 | G0w's (2, D_A) reproduced |
| E3a, b | (1, D_A), growth model's continued orders × 2, × 10 | −20.7489 / −20.6662 (× 2), −20.7489 / −20.6663 (× 10) | the continued orders do not matter at level four |
| E3c | (2, D\*), × 10, μ = 3 × 10⁻⁶ | −24.6323 / −24.3382 | equal to G0w's record of the same run |
| E4 | (1, D_A) with the next node, u\* = −1.88, μ ∈ {3, 1, 0.3} × 10⁻⁵ | −21.1419 / −21.0221 (μ = 10⁻⁵) | the strip's cost, ≈ 2.75 decades per unit u\* (§4.2) |
| E5a, b | (1, D_A), rates × 1.02, × 1.05 (`levelR.py`) | −20.8390 / −20.7563; −20.9742 / −20.8915 | 0.045 decades per 1 % of the rates |
| E5c | (2, D\*), rates × 1.05, μ = 3 × 10⁻⁶ | −24.9263 / −24.6322 | 0.059 per 1 % |
| E5d | (2, D_A), rates × 1.05, μ = 3 × 10⁻⁵ | −19.7200 / −19.6113 | 0.031 per 1 % (the closing binds) |
| P2, P2b | `proto_lamM.py 1 −2.0 1e-3 1500`, then `proto_lamM2.py 1 −2.0 1e-3 15000` | inf R ∈ [2.192655, 2.194850] (grid 2.217012, +0.0048 dec); inf λ_M ∈ [4.806118, 4.825715] (grid 4.915143, +0.0097 dec); 18 ms per box | the enclosure primitive's cost and the grid's under-sampling for two background quantities (§4.1, §5.1) |

## S-RIG.7 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/srig/`)

- `NOTES.md` (my notes as I went), `S-RIG.md` (this report; copy at `scratchpad/reader/reports/S-RIG.md`).
- `levelG.py`, `ceq.py` (copies of g0w's), `levelR.py` (the rate switch), `runS.sh`, `runS2.sh`, `runR.sh`, `queue1.sh` …
  `queue5.sh`, `runs.done`; records `levelV_s*_4_*_vH_w5{chk,strip,g2,g10,n188,r102,r105}.json` and logs `g_*.log`.
- `proto_lamM.py` (P2) and its output `proto_lamM_s1.out`.
