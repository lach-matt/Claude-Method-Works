## 1. Transcription (chapters/87-ten-l5.md, md5 134adfed, 12,077 lines, level four, index ℵ)

Every formula below was copied symbol by symbol from the current chapter and the line was re-read in the file after the
copy (sed -n on each cited line, 20:30–20:45). The functions are in `wpf.py`; each docstring carries the line. Four
docstring cites written earlier against an older reading were wrong by 2–4 lines and were corrected on that pass (K_rec^r's
closed form is 8486–8487, K_♯^υ is 8479, 𝔩^Θ is 10890–10892, the C₁^Π display is 10882–10884). The copies `phi.py` and
`slabg.py` keep SLAB-G's cites (chapter md5 6a21e38a) because they are byte copies of R-SLAB-G's fixed code.

Kinds: **L** a letter (WP-D), **C** a coupling norm (WP-D), **LF** letter-free (PORT-B, WP-B), **S** a per-case number
(the closing's choice), **G** a product or face quantity of WP-G.

### 1.1 Which index form the closing uses, and the entry

thm:tl5-hfaleph4 (11984–11992) closes with the constants with index ℵ of def:tl5-hfaleph-constants (11959–11982): the
closing condition eq:tl5-hfaleph-closing4 (11989) is 4A_ℵB_ℵ = 4η_ℵ^(−3/2)(δ_w + η_ℵ^(−1/2)(ε^ℵ + ε_M^ℵ))(S_F^ℵ + S_M^ℵ) < 1
with η_ℵ, A_ℵ, B_ℵ of 11978, and 𝔰_*^ℵ := 𝔰_*^ℵ[Y_ℵ] < 𝔰₁ (11982, 11991). Index ℵ is index Λ with two changes:

1. α_𝔄^(j,ν′,ℵ) in place of α_𝔄^(j,ν′) in k₁^(j,ν′), k₁^(j,ν′,z), k₁^(j,ν′,p) and k₁^(j,ν′,r), for every j and ν′, and so in
   𝔨_A, the first-order constants, 𝔨_rec, C_P^v, 𝔎, 𝔎^D, S_F, S_M, 𝔯 and 𝔰_* (11961–11965);
2. 𝔎^ℵ in place of 𝔎^D (11966–11972), formed from C_P⁰ and C₁ "the entries of C_P^v … without the factor in front of
   its maximum" and C_P′ := max(C_P⁰, C₁) (11966–11967). 𝔎^ℵ is WP-G's (P4); WP-F supplies C_P⁰, C₁ and C_P′.

The entry, traced from its first form to index ℵ:

| step | line | what changes |
|---|---|---|
| lem:tl5-hfv-rec | 6415 | C_P^v := 2 max(2C_S, C₁, 𝔨_rec) |
| def:tl5-hff-constants | 7968–7970 | C_P⁰ := max(𝔤₁C_S^h, C_S^f) in place of 𝔤₁C_S^l (the 2C_S site) |
| def:tl5-hfr-constants | 8683, 8688–8689 | 𝔨_rec^r := C₁^υ + 𝔷₁^υμ^(1/2)C₁^r + 𝔷₂^υμC_S^h + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^h in place of 𝔨_rec^k in C_P^v |
| def:tl5-hfpsi-constants | 9566–9568 | (1 − 𝔵^ψ_q)⁻¹ in place of (1 − 𝔵^z)⁻¹ in front of the maxima defining C_P^v; 𝔵^ψ_q := 𝔵^ψ(ν), ν = μ^θ (9510) |
| def:tl5-hftheta-constants | 9824–9827 | 𝔰₁ in place of 𝔰₁^v in 𝔨_♯, 𝔥, the factors (1 − 𝔰₁^v)⁻¹, 𝔵^z, 𝔵^ψ, 𝔵^ψ_q |
| def:tl5-hfpi-constants | 10969–10975 | C₁^Π(𝔚), C₁^Π, C₁^(Γ,Π), C_(1,ϱ)^Π, C₁^(υ,Π) in place of the ψ first-order constants; 𝔨_γ for 𝔨₁ in C_S^(f,j), C_S^(h,j), so in 𝔨_rec, C_P⁰, C_P^v |
| def:tl5-hfomega-constants | 11355–11358 | C_S^(f,Ω), C_S^(h,Ω) in C_P⁰ = max(𝔤₁C_S^(h,·), C_S^(f,·)) and 𝔨_rec |
| def:tl5-hflambda-constants | 11651–11654 | 𝔨_dir^Λ in 𝔟_Π, Σ^Π, s_Π, so in C₁^Π(𝔚), C₁^Π, C₁^(Γ,Π), C₁^(υ,Π) and C_(1,ϱ)^Π |
| def:tl5-hfaleph-constants | 11961–11965 | α^ℵ in every k₁, so in 𝔩, C₁, 𝔨_rec |

**No definition after ψ changes the factor in front.** 𝔵^Π := 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) (10830) enters only the numerators of
𝔩_D^Π, 𝔩_J^Π (10834–10835) and 𝔩^(Ω,∂) (11230–11232). So the text's entry at index ℵ is

    E := (1 − 𝔵^ψ_q)⁻¹ max(C_P⁰, C₁, 𝔨_rec),  C_P⁰ = max(𝔤₁C_S^(h,Ω), C_S^(f,Ω)),  C₁ = C₁^Π,  𝔨_rec = 𝔨_rec^r (Π, Ω, Λ, ℵ forms).

RIG-S3-A2 and PORT-B put (1 − 𝔵^Π_q)⁻¹, 𝔵^Π_q := 𝔵^ψ_q + 𝔰₁(1 − 𝔵^ψ_q), in front. That is a valid upper bound (𝔵^Π_q ≥
𝔵^ψ_q) but it is not the text's factor; `wpfrun.py` carries both (§4).

W is the first term of 𝔰_*: 𝔰_(*,q) := sup_(p∈D^κ)(2C_(∞,μ)^(0)(p) μ^(−2) e^(φ(p)/2) A_q + ν^(−2)(…)) (6314–6315) with
C_P^♮ = C_(∞,μ)^(0) (5824, m_P = 0 at N = 4) replaced by C_P^v (6419, 6433–6434). So

    W := sup_(p∈D^κ) μ^(−2) e^(φ(p)/2) E(p),

with φ the weight of prop:tl5-hf-linear in (τ₁, τ₂). The ν^(−2) terms with ϱ and η₀ are not part of W (the evaluator
carries them as qm_, §4).

### 1.2 F3: ϖ₁ and ϖ′

| symbol | line | formula | kinds |
|---|---|---|---|
| ϖ₁ | 5794 | 6(2μ^(1/2)Λ₁)² + 36(4μ^(1/2)Λ₁ + 2μΛ₂)² | L: Λ₁, Λ₂ |
| ϖ′ | 6523–6524 | 6ρ′₁² + 36ρ′₂², ρ′₁ := 2μΛ₁, ρ′₂ := 4μΛ₁ + 2μ^(3/2)Λ₂ | L: Λ₁, Λ₂ |

ϖ′ enters 𝔩_J′ := 𝔩_J + (2ϖ′)^(1/2), 𝔩_J^(∂′) := 𝔩_J^∂ + |∂_γ|(2ϖ′)^(1/2) and the lead term of C₁^Π (10874–10875, 10883).

### 1.3 F4: α and its ℵ form

| symbol | line | formula | kinds |
|---|---|---|---|
| α_𝔄^(j,μ) | 5644 | √2 max_(\|C\|≤j) Σ_J μ^((\|C\|+1−\|J\|)/2) ‖𝔄_CJ‖ | C |
| ℳ^ℵ | 11884–11886 | the largest over Z′ ∈ Γ of the operator norms of v ↦ 𝔭²_((Z′))·ℛ^V v on (Σ_Z\|v_Z\|²)^(1/2), "or any number at least as large" | C |
| a_C^ℵ | 11886–11888 | operator norm of (ξ_J)_(\|J\|=\|C\|) ↦ Σ_(\|J\|=\|C\|) 𝔄_CJ ξ_J, Euclidean on the family, (\|D̂Ψ\|² + \|Ψ\|²)^(1/2) on a jet; a_∅^ℵ := 0 | C |
| α_𝔄^(j,ν′,ℵ) | 11891 | √2 max_(\|C\|≤j)(ν′^(1/2) a_C^ℵ + Σ_(\|J\|<\|C\|) ν′^((\|C\|+1−\|J\|)/2) ‖𝔄_CJ‖), ν′ ∈ (0, 1], 0 ≤ j ≤ N − 1 | C |
| bounds | 11897, 11901 | a_C^ℵ ≤ lℳ^ℵ, a_C^ℵ ≤ Σ_(\|J\|=l)‖𝔄_CJ‖, ℳ^ℵ ≤ ℳ′₀; α^ℵ ≤ α; α^ℵ ≤ √2 max_(i≤j)(ν′^(1/2) iℳ^ℵ + Σ_(j′<i) ν′^((i+1−j′)/2) 𝒜^Ξ_(ij′)) | C |
| ‖𝔉‖ | 11912 | ≤ μ^(1/2)ℳ^ℵ(Lm′)^(1/2) + (r/2)^(1/2)α_𝔄^(<), α_𝔄^(<) := √2 max_C Σ_(\|K\|<\|C\|) μ^((\|C\|+1−\|K\|)/2)‖𝔄_CK‖ (11909–11910) | C |
| (L, r, m′) | 11914–11915 | (\|B\|+2, 43, 12+\|B\|) for 𝔞_𝔄(B); (b+2, 43n, 12+b min(n,7)) for 𝔚; (j, n, j min(n,7)) for 𝔙 | — |
| alternative | 11916 | ‖𝔉‖ ≤ (r/2)^(1/2) α_𝔄^(j,μ,ℵ) for rows of length ≤ j | C |

`wpf.alpha_aleph` takes a_C^ℵ per length (aC[i] ≥ max_(\|C\|=i) a_C^ℵ) and the sums 𝒜^Ξ_(ij′) ≥ max_(\|C\|=i) Σ_(\|J\|=j′)‖𝔄_CJ‖
(A[i][j′], i ≤ N − 1). Bounding a max over C of a sum by the sum of per-term maxima over C is valid and is what the text's
own bound (11901) does. `alpha_aleph_M` is the (a) bound with aC[i] = iℳ^ℵ. `family_aleph` returns the smaller of 11912
and 11916.

### 1.4 F5: the k₁ family and G6

| symbol | line | formula | kinds |
|---|---|---|---|
| K_rec | 4219 | max(\|T\|⁻¹, λ_M^(−1/2)) | L |
| 𝔨_♯(𝔥), 𝔯_♯ | 6627 | (1 + (2 + √2𝔥)²/(1 − 𝔥)²)^(1/2); 2‖𝓡̂‖ + ‖𝒞_(·1)‖ | S (𝔥 = 𝔰₁); L |
| 𝔷′ | 6864 | (𝔷₁′² + 𝔷₂′²)^(1/2), 𝔷₁′ := 3(Σ_Z\|D̂Z\|²)^(1/2), 𝔷₂′ := 2(Σ_Z\|D̂²Z\|²)^(1/2) | LF |
| k₁^(j,μ) | 5645–5646 | (6/5)((√3 + 8/3)K_rec(1 + μ^(1/2)√7(3max\|D̂Z\| + 2max\|D̂²Z\|)) + μ^(1/2)𝔯₀ + (4/3)α_𝔄^(j,μ)) | L, LF, C |
| k₁^(j,ν′,z) | 6661–6662 | 𝔨_♯K_rec(1 + ν′^(1/2)√7(3max\|D̂Z\| + 2max\|D̂²Z\|)) + (1 − 𝔰₁^v)⁻¹(ν′^(1/2)𝔯_♯ + α_𝔄^(j,ν′)) | L, LF, C |
| k₁^(j,ν′,p), k₁^D | 6865–6866 | 𝔨_♯K_rec(1 + ν′^(1/2)𝔷′) + (1 − 𝔰₁^v)⁻¹(ν′^(1/2)𝔯_♯ + α_𝔄^(j,ν′)); 𝔨_♯K_rec | L, LF, C |
| 𝔨_tr² | 8473 | (1 + 𝔥/√2)/(1 − 𝔥)² | S |
| K_♯^υ, K_rec^r | 8479 | max(𝔨_T(υ)\|T\|⁻¹, 𝔨_R(υ)λ_M^(−1/2)); inf_(υ>0) K_♯^υ | L |
| K_rec^r (closed) | 8486–8487 | K_rec^r² = ((𝔨_♯² − 3𝔨_tr²)\|T\|⁻² + (𝔨_♯² − 𝔨_tr²)λ_M⁻¹)/2 + (((𝔨_♯² − 3𝔨_tr²)\|T\|⁻² − (𝔨_♯² − 𝔨_tr²)λ_M⁻¹)²/4 + 3𝔨_tr⁴\|T\|⁻²λ_M⁻¹)^(1/2) | L |
| k₁^(j,ν′,r), k₁^(D,r) | 8544–8545 | K_rec^r(1 + ν′^(1/2)𝔷′) + (1 − 𝔰₁^v)⁻¹(ν′^(1/2)𝔯_♯ + α_𝔄^(j,ν′)); K_rec^r | L, LF, C |

At index Θ, 𝔰₁ replaces 𝔰₁^v (9824–9826); at index ℵ, α^(j,ν′,ℵ) replaces α^(j,ν′) in all four (11961–11962). Every k₁ is
nondecreasing in each argument. K_rec^r's closed form is not (it has 𝔨_♯² − 3𝔨_tr², which can be negative), so it is
evaluated in interval arithmetic on the expression itself, which is an enclosure for any argument intervals; its true
value is nonincreasing in \|T\| and λ_M (8479), so a provider may hand lower bounds of \|T\| and λ_M.

**G6, 𝔞_o and 𝔞_i** in the form the closing uses:

| symbol | line | formula | kinds |
|---|---|---|---|
| ϰ₀ | 4616 | (√5 + 1/2)\|T\|𝔤₀² + \|D̂T\| + (1/2)\|div T\| + (√5 + 1/2)𝔡\|T\| | LF (PORT-B) |
| 𝔣₀, 𝔣₁, 𝔣₂ | 5825–5826 | ϰ₀/c + (1/2)\|T\|‖𝒞_(·0)‖(1/z̲ + 1/c); ϰ₀ + (1/2)\|T\|‖𝒞_(·0)‖; 2Ω̂(1 + 1/z̲ + 1/c)^(1/2) | LF |
| 𝔣₂^o, 𝔣₂^i | 6394–6399 | where c/z̲² + 1/z̲ ≤ 2: √2Ω̂(A(1 + cA))^(1/2), √2Ω̂(1/A + c)^(1/2), A := 1/z̲ + 1/c; 𝔣₂ elsewhere | LF |
| 𝔞_(o,s), 𝔞_(i,s) | 5832 | 𝔣₀C_P^♮ + 𝔣₂𝔤_(𝒥,s)𝔎; 𝔣₁C_P^♮ + 𝔣₂𝔤_(𝒥,s)𝔎 | — |
| replacements | 6432–6434, 7409–7410, 9271, 11966 | 𝔣₂ → 𝔣₂^o / 𝔣₂^i, C_P^♮ → C_P^v; 𝔤_(𝒥,s)𝔎 → 𝔎^D; 𝔣₂^o, 𝔣₂^i → 𝔣₂^(o,j), 𝔣₂^(i,j) (lem:tl5-hfj-conv); 𝔎^D → 𝔎^ℵ | — |

so at the closing 𝔞_o = 𝔣₀C_P^v + 𝔣₂^(o,j)𝔎^ℵ and 𝔞_i = 𝔣₁C_P^v + 𝔣₂^(i,j)𝔎^ℵ (`wpf.a_oi_aleph`; `f2_conv` takes 𝔣₂ where
the test c/z̲² + 1/z̲ ≤ 2 is not decided by the intervals). The old forms 4617–4618, which carry k₁ directly as 2k₁ + 4,
are superseded at level four: k₁ reaches 𝔞_o through C_P^v and 𝔎^ℵ. 𝔣₂^(o,j), 𝔣₂^(i,j) (the n rule of lem:tl5-hfj-conv,
9243–9244) and 𝔎^ℵ are WP-G's inputs and enter here as arguments.

### 1.5 F6: the 𝔩's and the 𝔞_𝔄 families

| symbol | line | formula |
|---|---|---|
| 𝔩_D^Θ(𝔚) | 10890 | k₁^(D,r)(1 + (43n)^(1/2)𝔵^ψ/(1 − 𝔵^ψ)) |
| 𝔩_J^Θ(𝔚) | 10891–10892 | μ^(1/2)(k₁^(D,r)𝔷′ + (1 − 𝔰₁)⁻¹𝔯_♯) + (1 − 𝔰₁)⁻¹𝔞_𝔄(𝔚) + (43n)^(1/2)𝔵^ψ(k₁^r − k₁^(D,r) + 2)/(1 − 𝔵^ψ) |
| 𝔵^Π | 10830 | 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) |
| 𝔩_D^Π(𝔚) | 10834 | ∂_γ^1(43n)^(1/2)𝔵^Π k₁^(D,r)/(1 − 𝔵^ψ) |
| 𝔩_J^Π(𝔚) | 10835 | μ^(1/2)(𝔨_𝒳𝔷′ + \|∂_γ\|𝔯_♯) + ∂_γ^1𝔞_𝔄(𝔚) + ∂_γ^1(43n)^(1/2)(𝔵^Π(k₁^r − k₁^(D,r)) + 2𝔵^ψ)/(1 − 𝔵^ψ) |
| 𝔩_D^Ω(𝔙), 𝔩_J^Ω(𝔙) | 11227–11229 | k₁^D(1 + n^(1/2)𝔵^ψ/(1 − 𝔵^ψ)); μ^(1/2)(k₁^D𝔷′ + (1 − 𝔰₁)⁻¹𝔯_♯) + (1 − 𝔰₁)⁻¹𝔞_𝔄(𝔙) + n^(1/2)𝔵^ψ(k₁^(j,μ,p) − k₁^D + 2)/(1 − 𝔵^ψ) |
| 𝔩_D^(Ω,∂)(𝔙), 𝔩_J^(Ω,∂)(𝔙) | 11230–11232 | ∂_γ^1 n^(1/2)𝔵^Π k₁^D/(1 − 𝔵^ψ); μ^(1/2)(𝔨_𝒳𝔷′ + \|∂_γ\|𝔯_♯) + ∂_γ^1𝔞_𝔄(𝔙) + ∂_γ^1 n^(1/2)(𝔵^Π(k₁^(j,μ,p) − k₁^D) + 2𝔵^ψ)/(1 − 𝔵^ψ) |
| 𝔞_𝔄(B), 𝔞_𝔄(𝔚), 𝔞_𝔄(𝔙) | 11912–11916 | §1.3 |

In C₁^(υ,Π) the 𝔩's are formed with 43^(1/2)𝔨_Γ^υ/K_♯^υ(p) in place of (43·7)^(1/2) and 𝔞_𝔄^υ(ΓB)/K_♯^υ(p) in place of
𝔞_𝔄(ΓB) (10896–10898). ∂_γ^1, \|∂_γ\|, 𝔨_𝒳 are PORT-B's (LF); 𝔵^ψ, 𝔰₁ are S. All 𝔩's are nondecreasing in every argument
on 𝔵^ψ, 𝔵^Π < 1.

### 1.6 F7: the C₁ family and C_(1,ϱ)

| symbol | line | formula |
|---|---|---|
| 𝔩_J′, 𝔩_J^(∂′) | 10874–10875 | 𝔩_J + (2ϖ′)^(1/2); 𝔩_J^∂ + \|∂_γ\|(2ϖ′)^(1/2) |
| 𝔟_o, 𝔟_Π | 10877–10878 | \|∂_γ\|²(𝔩_D𝔨₂′^(1/2) + 𝔩_J′(𝔨₂^j)^(1/2))²; (𝔨_dir^(1/2) + 𝔩_D^∂𝔨₂′^(1/2) + 𝔩_J^(∂′)(𝔨₂^j)^(1/2))² |
| C₁^Π[…](p)² | 10882–10884 | C_(E,0)(𝔶)²𝔴₀(p)⁶ sup 𝔳₀⁶R⁻³((𝔲₁^a + 6ℓ_γ)(μ^(1/2)𝔨₂′^(1/2) + ϖ′^(1/2)(𝔨₂^j)^(1/2))² + 𝔲₁⁻¹min(𝔟_o, 𝔟_Π)), 𝔲₁^a := 𝔲₁ + 6\|D̂∂_γ\| (10873) |
| C₁^Π(𝔚), C₁^Π, C₁^(Γ,Π) | 10894–10895 | C₁^Π[𝔩_D^Θ(𝔚), 𝔩_J^Θ(𝔚); 𝔩_D^Π(𝔚), 𝔩_J^Π(𝔚)]; the largest over {B}, \|B\| ≤ N − 3; C₁^Π(Γ) |
| C₁^(υ,Π) | 10895–10898 | K_♯^υ(p)C₁^Π[𝔩̃_D, 𝔩̃_J; 𝔩̃_D^Π, 𝔩̃_J^Π] at B = ∅ |
| Σ^Π, s_Π, C_(1,ϱ)^Π | 10898–10901 | 𝔟_Π ≤ 𝔟_o for each family; s_Π := ∂_γ^1 on Σ^Π, \|∂_γ\| elsewhere; C_(1,ϱ)^j formed with 𝔰₁ and s_Π² for \|∂_γ\|² |
| 𝔨_dir^Λ | 11651–11653 | in place of 𝔨_dir in 𝔟_Π, Σ^Π, s_Π (eq:tl5-hflambda-kdir, PORT-B's Λ2) |

`wpf.c1_bracket` is the bracket under the supremum without C_(E,0)²𝔴₀⁶𝔳₀⁶; PORT-B's `entry_pi2` integrates it over the face
(the face tables, the supremum and C_(E,0) are PORT-B's, unchanged).

### 1.7 F8 and F9

| symbol | line | formula |
|---|---|---|
| 𝔨_rec^r | 8683 | C₁^υ + 𝔷₁^υμ^(1/2)C₁^r + 𝔷₂^υμC_S^h + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^h, υ = υ(p), 𝔥 = 𝔰₁^v (8676–8677) |
| at index ℵ | 9824–9826, 10971–10974, 11355–11357, 11651–11654, 11961–11964 | 𝔰₁ for 𝔰₁^v; C₁^(υ,Π) and C₁^Π for C₁^υ and C₁^r; C_S^(h,Ω); 𝔨_dir^Λ; α^ℵ |
| C_P⁰ | 7968, 11356–11357 | max(𝔤₁C_S^(h,Ω), C_S^(f,Ω)) |
| entry | 6415, 9566–9568 | (1 − 𝔵^ψ_q)⁻¹ max(C_P⁰, C₁, 𝔨_rec) |
| W | 6314, 6419, 6433–6434 | sup_(D^κ) μ^(−2)e^(φ/2) E |

υ is "a continuous function on D̄" (8675). lem:tl5-hfxi-choices (10296–10318) says what the proofs use of it: its values
at single points, where every number υ > 0 gives a valid bound (10307–10308), and the continuity of the functions formed
from it; and it names one admissible kind, continuous and multilinear on finitely many closed cells (10301–10303). Two
choices appear in this work:
- **PORT-B's (in `wpfrun.py`): the equaliser υ₀(p)** of K_♯^υ, at which K_♯^υ = K_rec^r (lf3.py, entry_pi2.py). It is
  continuous, so it is the text's case.
- **The evaluator's (in `validate.py` and `bnbw.py`): the least over the grid UGR = 7^(k/24), k = −72…72, at each node**
  (`levelM_wpf` 1351–1400), and in `bnbw.py` at each cell and x node. That selection of υ is not continuous. The function
  it gives, min_k 𝔨_rec^r[υ_k](p), is continuous as the least of finitely many continuous functions, and each value is a
  valid bound at its point; by 10297–10311 that is all the proofs use. But it is not the letter of 8675. It is recorded
  as a reading of the stub route (§6), and the proved route does not use it.
