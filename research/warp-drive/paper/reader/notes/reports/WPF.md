# WPF: the first-order constants, the recovery and W at index ℵ, built on stub letters

Builder WPF, 2026-12-06, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". Scope: work package F of SCOPE-R (`S/reader/reports/SCOPE-R.md`, md5 3b66c0ee). That covers ϖ₁ and
ϖ′, α^(j,ν′,ℵ), the k₁ family with G6's 𝔞_o and 𝔞_i, the 𝔩's and 𝔞_𝔄 families, the C₁ family and C_(1,ϱ) at index Λ/ℵ,
𝔨_rec, the entry and W, in outward-rounded interval arithmetic, with every letter and coupling entering through one
provider interface. S is the session scratchpad; everything lives in `S/wpf/` (§7). No repository file was edited, and
nothing was committed.

Inputs read:
- `chapters/87-ten-l5.md` (md5 134adfed, 12,077 lines, level four, index ℵ);
- the evaluator `S/comb27/levelM_dz.py` (md5 38c26247, read only), run here as the dump copy `S/wpf/ev/levelM_wpf.py`;
- COMB27's records `S/comb27/levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json` (md5 957e33e6, 78a135c4, cd280b4c, 69c73bb4 for
  (1, D_A), (2, D_A), (1, D*), (2, D*));
- PORT-B's code, copied into `S/wpf/pb/` (`portrun.py` fd285353, `entry_pi2.py` c598e160; identical to `S/portb` and to
  `S/rportb/code`);
- SLAB-G's code after R-SLAB-G's fixes (`slabg.py`, `provider.py`, `phi.py`, `ball.py`, copied);
- the reports SLAB-G (584cda13), PORT-B (29dc0210), RIG-S3-A2 (a02d0709) and COMB27 (7c8a8ec4).

**This report is incomplete, and says where.** It was stopped twice (the hand-back of 2026-12-06 and the usage pause),
resumed on 2026-12-11, and handed back again on request before the remaining cases ran.
- **(1, D_A)** is complete: the transcription leaf by leaf, the entry, W by branch and bound, the selftests T1–T7, the
  run with the proved letter-free parts (`wpfrun.py`, finished before the stop) and its node stage (`wpfnodes.py`, rerun
  2026-12-11). See §4.1a.
- **(2, D_A)**: the evaluator dump was running at the hand-back (PID 8013 under `timeout 5950`, started 06:01 UTC,
  writing `S/wpf/ev/jw_s2_-2.0.log`; a memory watch, `out/memwatch.sh`, kills it above 2,400 MB). Nothing of it is
  reported.
- **(1, D*) and (2, D*) were not run.**
- **A correction to the interim report (bf5932cc):** the evaluator's qm_ is not the ν⁻² terms. It is the leaf factor
  C_(E,0)(𝔶)/C_(E,0)(1,1), and it is part of W (§4.1a). The sentences that said otherwise are corrected below.

## Summary

1. **Transcription (§1).** Every formula of F3–F9 and G6 is copied symbol by symbol from the current chapter. Each cite
   was re-read in the file.
   - **The closing uses index ℵ** (thm:tl5-hfaleph4, 11984–11992): α^ℵ in every k₁ (11961–11965), and 𝔎^ℵ for 𝔎^D
     (11966–11972).
   - **The entry's factor in front is (1 − 𝔵^ψ_q)⁻¹** (9566–9568, with 𝔰₁ for 𝔰₁^v at Θ). No later definition changes it.
     RIG-S3-A2 and PORT-B put (1 − 𝔵^Π_q)⁻¹ there, which is valid and larger but is not the text's factor.
   - At the closing, G6 is 𝔞_o = 𝔣₀C_P^v + 𝔣₂^(o,j)𝔎^ℵ and 𝔞_i = 𝔣₁C_P^v + 𝔣₂^(i,j)𝔎^ℵ.
2. **Machinery (§2).** All arithmetic is interval arithmetic with one outward step per operation.
   - Every formula except K_rec^r's closed form is nondecreasing in its inputs. A provider therefore delivers upper
     bounds, plus lower bounds of |T| and λ_M.
   - Three FLOAT stubs (at nodes, on (u, v) cells, and on PORT-B's chart cells) read the evaluator's own arrays. They sit
     behind PORT-B's `Provider` interface, so a proved provider replaces them without any change to the code.
   - W is found by branch and bound (`bnbw.py`). It returns an upper bound under every stopping rule.
   - **WP-D must hand over 10 numbers per cell** (13 with the optional a_C^ℵ), plus the letters Λ₁ and Λ₂. These are all
     upper bounds; the list is in §2.5.
3. **Selftests (§3), all passing at (1, D_A).** T1–T5 check enclosure, monotonicity, K_rec^r against bisection, α^ℵ ≤ α
   and closed values, each with a negative control.
   - T6: ten planted transcription errors, every one caught. The smallest moves the node ratio by 3.4·10⁻⁶ decades,
     against a tolerance of about 10⁻¹⁵.
   - T7: the branch and bound's U stays at or above the best lower bound under stops by levels, cells, a CPU budget of
     0 s and a loose tolerance. Its control (φ at a cell's lowest corner) is rejected.
4. **Validation (§4), (1, D_A) only.**
   - **Every F3–F9 and G6 leaf reproduces the evaluator** at all 13,320 nodes to 5·10⁻¹⁵ relative or better. None lies
     outside its interval, except where the difference is attributed below.
   - The two differences are both the evaluator's, and both are valid:
     - (a) its 𝔵^Π is 𝔵^ψ + HMAX, so 𝔩_D^Π and 𝔩_J^(∂′) are 2·10⁻⁴ to 3.5·10⁻⁴ above the text's;
     - (b) its α^ℵ array is derived by subtraction and carries a cancellation of 8·10⁻¹⁰. Formula against formula, the
       ratio is exactly 1.
   - **𝔨_rec and the node maximum of W reproduce the record to float precision**: difference 0.0 in ln W, with log10 W at
     the nodes 12.686358250103.
   - The record's lsupW (11.297089) is that value plus log10 qm_, where qm_ = C_(E,0)(𝔶)/C_(E,0)(1,1) = 0.0408 is the
     leaf factor the evaluator applies after forming its face constants at 𝔶 = (1, 1). It is part of W (§4.1a).
   - The dump run's record equals COMB27's: all 18 lsupW leaves are identical.
   - **The text's W is larger than the record**: by branch and bound on the stub, log10 W ∈ [12.736248, 12.736291], that
     is +0.0499 decades. This difference is the text's own, split as:
     - +0.0626 from the text's φ(τ₁, τ₂) against the evaluator's φ(u, v);
     - −0.0127 from the record's nodes outside D^κ against the continuous supremum over D^κ.
5. **Costs (§5), (1, D_A).** The work is cheap once the dump exists:
   - validate: 1.5 s CPU;
   - selftest with T7: 27 s;
   - branch and bound: 2.6–2.9 s for a slack of 10⁻⁴ to 10⁻³ decades on about 1,100 cells.
   - The cost is the evaluator dump. Its CPU was not recorded at (1, D_A); it took about 33 minutes wall at load 9.
   - The run with the proved letter-free parts costs about 220 s CPU for PORT-B's cover alone.
6. **Left (§6).**
   - The three other cases.
   - The proved letters and couplings (WP-D), the per-case 𝔰₁, 𝔵^ψ and 𝔵^ψ_q (WP-H), the rates (WP-E), and 𝔎^ℵ with
     𝔣₂^(o,j) (WP-G).
   - The stub route's υ, which is not the continuous υ of 8675.
   - A tolerance-stopped branch and bound on PORT-B's chart cells.
   - The D_A band the evaluator's grid does not reach.
   - k₁^(j,μ) and k₁^z have no evaluator counterpart.
   - ϰ₀ is not dumped.

## 1. Transcription (chapters/87-ten-l5.md, md5 134adfed, 12,077 lines, level four, index ℵ)

Every formula below was copied symbol by symbol from the current chapter and the line was re-read in the file after the
copy (sed -n on each cited line, 20:30–20:45). The functions are in `wpf.py`; each docstring carries the line. Four
docstring cites written earlier against an older reading were wrong by 2–4 lines and were corrected on that pass
(K_rec^r's closed form is 8486–8487, K_♯^υ is 8479, 𝔩^Θ is 10890–10892, the C₁^Π display is 10882–10884). The copies
`phi.py` and `slabg.py` keep SLAB-G's cites (chapter md5 6a21e38a) because they are byte copies of R-SLAB-G's fixed
code.

Kinds: **L** a letter (WP-D), **C** a coupling norm (WP-D), **LF** letter-free (PORT-B, WP-B), **S** a per-case number
(the closing's choice), **G** a product or face quantity of WP-G.

### 1.1 Which index form the closing uses, and the entry

thm:tl5-hfaleph4 (11984–11992) closes with the constants with index ℵ of def:tl5-hfaleph-constants (11959–11982): the
closing condition eq:tl5-hfaleph-closing4 (11989) is 4A_ℵB_ℵ = 4η_ℵ^(−3/2)(δ_w + η_ℵ^(−1/2)(ε^ℵ + ε_M^ℵ))(S_F^ℵ + S_M^ℵ)
< 1 with η_ℵ, A_ℵ, B_ℵ of 11978, and 𝔰_*^ℵ := 𝔰_*^ℵ[Y_ℵ] < 𝔰₁ (11982, 11991). Index ℵ is index Λ with two changes:

1. α_𝔄^(j,ν′,ℵ) in place of α_𝔄^(j,ν′) in k₁^(j,ν′), k₁^(j,ν′,z), k₁^(j,ν′,p) and k₁^(j,ν′,r), for every j and ν′, and
   so in 𝔨_A, the first-order constants, 𝔨_rec, C_P^v, 𝔎, 𝔎^D, S_F, S_M, 𝔯 and 𝔰_* (11961–11965);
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

    E := (1 − 𝔵^ψ_q)⁻¹ max(C_P⁰, C₁, 𝔨_rec),  C_P⁰ = max(𝔤₁C_S^(h,Ω), C_S^(f,Ω)),  C₁ = C₁^Π,  𝔨_rec = 𝔨_rec^r (Π, Ω, Λ,
    ℵ forms).

RIG-S3-A2 and PORT-B put (1 − 𝔵^Π_q)⁻¹, 𝔵^Π_q := 𝔵^ψ_q + 𝔰₁(1 − 𝔵^ψ_q), in front. That is a valid upper bound (𝔵^Π_q ≥
𝔵^ψ_q) but it is not the text's factor; `wpfrun.py` carries both (§4).

W is the first term of 𝔰_*: 𝔰_(*,q) := sup_(p∈D^κ)(2C_(∞,μ)^(0)(p) μ^(−2) e^(φ(p)/2) A_q + ν^(−2)(…)) (6314–6315) with
C_P^♮ = C_(∞,μ)^(0) (5824, m_P = 0 at N = 4) replaced by C_P^v (6419, 6433–6434). So

    W := sup_(p∈D^κ) μ^(−2) e^(φ(p)/2) E(p),

with φ the weight of prop:tl5-hf-linear in (τ₁, τ₂). The factor 2, A_q and the ν^(−2) terms with ϱ and η₀ are not part of
W. The face constants inside E carry C_(E,0)(𝔶) ("formed with the chosen Sobolev constants", 6301); the evaluator forms
them at 𝔶 = (1, 1) and multiplies its supremum by qm_ = C_(E,0)(𝔶)/C_(E,0)(1,1) at the end, so qm_ is part of W (§4.1a).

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

`wpf.alpha_aleph` takes a_C^ℵ per length (aC[i] ≥ max_(\|C\|=i) a_C^ℵ) and the sums 𝒜^Ξ_(ij′) ≥ max_(\|C\|=i)
Σ_(\|J\|=j′)‖𝔄_CJ‖ (A[i][j′], i ≤ N − 1). Bounding a max over C of a sum by the sum of per-term maxima over C is valid
and is what the text's own bound (11901) does. `alpha_aleph_M` is the (a) bound with aC[i] = iℳ^ℵ. `family_aleph`
returns the smaller of 11912 and 11916.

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

`wpf.c1_bracket` is the bracket under the supremum without C_(E,0)²𝔴₀⁶𝔳₀⁶; PORT-B's `entry_pi2` integrates it over the
face (the face tables, the supremum and C_(E,0) are PORT-B's, unchanged).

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

## 2. Machinery and interfaces

### 2.1 Arithmetic (`wpf.py` over `slabg.IV`)

Every quantity is an interval [lo, hi] of binary64 numbers. Each +, ×, /, √ and square is followed by one step outward
(nextafter), so an interval contains the real value whenever its arguments contain theirs. Constants that are not exact
binary64 numbers (√2, √3, √7, 6/5, 8/3, 4/3, √(43n), √(r/2), √(Lm′)) are formed as correctly rounded floats widened by
one step each way. (1 − x)⁻¹ is formed as 1/[1 − x.hi, 1 − x.lo] with outward rounding. Powers ν′^(p/2) use products and
one √, never `**`.

**Monotonicity.** Every formula of §1 except K_rec^r's closed form is a composition of +, ×, /, √, max and min of
nonnegative quantities, nondecreasing in each letter, coupling and per-case number; the denominators (1 − 𝔰₁), (1 − 𝔵^ψ),
(1 − 𝔵^ψ_q) are nondecreasing in the subtracted quantity. So a provider needs to deliver **upper bounds only** for every
input except \|T\| and λ_M, which enter K_rec and K_rec^r through their inverses (lower bounds suffice there, 8479), and
the upper end of each output is an upper bound of the text's quantity. `selftest.py` T2 checks the monotonicity
numerically. K_rec^r's closed form is evaluated as an interval expression, which is an enclosure for any argument
intervals; T3 checks it against an independent bisection of inf_υ K_♯^υ.

### 2.2 Providers: the one interface every letter and coupling passes through

`wpf.py` never sees where an argument comes from; three providers feed it.

1. **`wprov.NodeStub` (FLOAT stub at the nodes).** It reads every letter, coupling and letter-free field of the formulas
   from the evaluator's own arrays at its nodes, as written by `ev/levelM_wpf.py` at the record optimum. Each is a
   degenerate interval widened one step each way. It is used by `validate.py` for the leaf-by-leaf comparison.
   The stub's readings of the text's letters:
   - Λ_k := Lk[k];
   - 𝒜^Ξ_(ij′) := al[i][j′];
   - a_C^ℵ := al[\|C\|][\|C\|]/√7, a_∅^ℵ := 0;
   - ℳ^ℵ := max_(i≥1) al[i][i]/(i√7);
   - 𝔵^ψ := x·R22 and 𝔵^ψ_q := 1 − 1/fx (= x·R22T3);
   - 𝔰₁ := HMAX in the validation, or the leaf's 𝔰₁ (k_s1) in the proved run.

   These are FLOAT readings: the record's evaluator is the source, never a bound.
2. **`wprov.grid_provider` (FLOAT stub on cells).** This is SLAB-G's `GridFloatProvider` over the evaluator's (u, v)
   grid, with the x nodes as the leaf. Per cell it returns the multilinear interpolant's range of each node array, so it
   interpolates the evaluator's own arrays. It is used by `bnbw.py`. Outside the evaluator's grid the interpolant is
   clamped to the last node. That happens in D_A, where the grid stops at u = −2.0228 short of u* = −2; it covers 25
   cells at (1, D_A).
3. **`wpfrun.ChartStub` (FLOAT stub on PORT-B's chart cells).** Per chart cell (t, σ, x box) it returns the max (upper)
   and min (lower) of a node array over the evaluator's grid block that contains the cell. It maps through PORT-B's chart
   `sources.Chart(−10, −1.1, 0.5, 3.5)`, u = −1 + a·sinh(x_a + (t+1)h) and v linear in σ, and through `progx.egrid`'s
   Gauss x nodes. It is wrapped as PORT-B's `entry_pi2.Provider(name, 'FLOAT', source, cells=f)` with f(boxes) →
   (up, lo), so the proved letters replace it without any change to the machinery. A check at 200 node boxes, one node
   each, returns the node values exactly (logged in every run).

**The interface a proved provider must meet** is PORT-B's `Provider`:
- `up(boxes)` / `lo(boxes)` per chart cell, or `scalar=(lo, up)` for a per-case number;
- a label (PROVED, FLOAT, RECONSTRUCTED) that travels to the output.

SLAB-G's `provider.py` interface (`cell(name, C, ids)`, `scalar(name)`) serves the (u, v) cells of `bnbw.py`; a Ball
provider (RIG-FAST) plugs into either.

### 2.3 W by branch and bound (`bnbw.py`)

This is the method of RIG-S3's bnbW.py, rebuilt on SLAB-G's exact geometry:
- **Cells.** `slabg.grid_cells` cells on the evaluator's (u, v) grid, extended to u* and v* and clipped exactly to D^κ
  (Fractions).
- **Upper bound per cell.**
  - The entry's interval upper end, from the provider's cell enclosures, maximised over the x leaf.
  - Times e^(φ⁺/2) and the outward-rounded μ⁻². φ⁺ is the exact supremum of φ over the cell: `phi.Weight.sup` on the
    cell's (τ₁, τ₂) range in mode τ (the text's φ = Φ_o(τ₁) + Φ_i(τ₂)), or the evaluator's Φ_o(u) + Φ_i(v) in mode uv.
  - The rates are the evaluator's piecewise-linear node rates (FLOAT; WP-E's later).
- **Lower bound L.** The largest value at exact points:
  - the grid nodes inside D^κ;
  - every vertex of the clipped polygons of all cells, initial and new.

  Each is evaluated with the exact φ (rounded down) and the lower end of the entry.
- **Split.** A cell whose upper bound exceeds L(1 + tol) is split in four at its (u, v) midpoints.
- **Stopping.** The loop stops on tolerance, levels, cell count, a CPU budget, or when no cell can be split. **U, the
  largest upper bound over the current leaves, is returned under every one of these rules.** The leaves always cover
  D^κ, so U bounds the supremum of the stub's function whatever stopped the loop (§3, T7).
- **υ.** 𝔨_rec is the least over the υ of the evaluator's grid that are its argmin at some node (21 of 145 at (1, D_A)).
  Any υ gives a valid 𝔨_rec^r, so the least over a subset bounds the least over the grid from above, and it equals it at
  every node. `usub=all` takes all 145.

### 2.4 The run with the proved letter-free parts (`wpfrun.py`)

`EntryAleph` subclasses PORT-B's `portrun.EntryPi3` (copied unaltered into `pb/`, fd285353, over `entry_pi2.py`
c598e160).

Everything letter-free is PORT-B's and unchanged (PROVED for the stated choices):
- the cover, the face tables, C_S^(f,Ω) and C_S^(h,Ω) (cs3's third way);
- ∂_γ, ∂_γ^1, 𝔨_dir and 𝔨_dir^Λ, 𝔨_𝒳, K_rec^r, \|D̂∂_γ\|, 𝔨₂′, 𝔨₂^j, R⁻³;
- 𝔷′, 𝔯_♯, 𝔷₁^υ, 𝔷₂^υ at the equaliser υ₀(p);
- the 𝔲₁ rule, 𝔥 = 2·10⁻⁴ (≥ every leaf's 𝔰₁, asserted), 𝔶₀^h, rule C, Z₀ = 6.7.

WPF's changes:
- The four letter or coupling quantities PORT-B carried as stand-ins become cell providers in their ℵ forms:
  - α_𝔄^(N−1,μ,ℵ) (11891);
  - 𝔞_𝔄(B) at \|B\| = 1 with r = 43 (11912, 11914);
  - 𝔞_𝔄(Γ) as a family 𝔚 of n = 7 words of length 1 (r = 301, m′ = 19);
  - ϖ′ (6523).

  PORT-B's `ells` formed 𝔞_𝔄 as (43n/2)^(1/2)α_𝔄 inline (the bound of 6952). The subclass passes the ℵ family instead,
  both on the cover and on the query cells.
- 𝔰₁ is the leaf's (COMB27's 𝔰₁ column), not PORT-B's stand-in.
- The entry is formed both ways: `entry_txt*` with the text's (1 − 𝔵^ψ_q)⁻¹, and PORT-B's `entry_*` with (1 − 𝔵^Π_q)⁻¹.
- W is taken by PORT-B's query: an 8³ start grid on the chart, the infinite cells and the top 16 finite cells bisected,
  at least 3 levels; every leaf is an upper bound over its cell.

The weight is the evaluator's rates in mode τ, as in `bnbw.py`.

### 2.5 What WP-D must hand over

Per **cell of D^κ**, PORT-B's chart cells (t, σ, x), or any cover a provider can map onto them; **upper bounds** only,
since every formula is nondecreasing in them (§2.1):

| name | shape per cell | text | used in |
|---|---|---|---|
| ℳ^ℵ | 1 number | 11884–11886 (any number at least the largest norm; ≤ ℳ′₀) | a_C^ℵ ≤ \|C\|ℳ^ℵ; the families (11912) |
| a_C^ℵ by length | 3 numbers: max_(\|C\|=i) a_C^ℵ, i = 1, 2, 3 (N − 1 = 3) | 11886–11888 | α^ℵ (11891). Optional: if absent, iℳ^ℵ is used (11897, 11901) |
| 𝒜^Ξ_(ij′) | 6 numbers: i = 1, 2, 3, j′ < i | lem:tl5-hfxi-couplings (b), 11899–11901 | α^ℵ, α^(<) |
| 𝒜^Ξ_(ii) | 3 numbers (i = 1, 2, 3), only if the plain α^(j,ν′) (5644) is wanted beside α^ℵ | 5644 | the comparison α^ℵ ≤ α (11897–11898) |
| Λ₁, Λ₂ | 2 numbers | 5794, 6523 | ϖ₁, ϖ′ |
| K_rec, or lower bounds of \|T\| and λ_M | 1 or 2 numbers | 4219, 8479 | k₁^D, K_rec^r. PORT-B already proves K_rec^r letter-free |
| max_Z\|D̂Z\|, max_Z\|D̂²Z\| | 2 numbers | 5645, 6661 | k₁^(j,μ), k₁^z only. k₁^p and k₁^r use PORT-B's 𝔷′ |
| 𝔯₀ | 1 number | 5645 | k₁^(j,μ) only |

WPF forms α^ℵ itself:
- at ν′ ∈ {μ, ν = μ^θ}, for j = 0…3 (k₁ at every level);
- at j = 2 for the 𝔙 families;
- the three families 𝔞_𝔄(B) (\|B\| = 1), 𝔞_𝔄(𝔚) (n = 7, b = 1) and 𝔞_𝔄(𝔙) (j = 2, n = 49) from ℳ^ℵ and 𝒜^Ξ.

So WP-D's couplings are **10 numbers per cell, or 13 with the optional a_C^ℵ**: ℳ^ℵ, a_C^ℵ (×3), 𝒜^Ξ_(ij′) (×6). With
the letters Λ₁ and Λ₂ that makes 12 or 15.

**Per case, not per cell:**
- 𝔰₁ (the leaf's), 𝔵^ψ and 𝔵^ψ_q (9510, formed with 𝔰₁, 9826), ν = μ^θ.
- These come from the closing's choice (COMB27, WP-H), not from WP-D. 𝔵^ψ needs k₃, which is WP-D's through K₃ (SCOPE-R
  row D).

**Not WPF's inputs, for the record:**
- 𝔎^ℵ, 𝔣₂^(o,j) and 𝔣₂^(i,j) enter 𝔞_o and 𝔞_i (G6) as arguments from WP-G.
- C_(E,0), the face tables and every letter-free quantity are PORT-B's.

## 3. Selftests (`selftest.py`; `python3 selftest.py --dump SEED DOM --bnb SEED DOM`)

Each test has a reason and a negative control: a planted error that the test must reject, and does.

| test | what it checks | reason | negative control |
|---|---|---|---|
| T1 enclosure | at 3,000 random points inside random argument boxes, each formula's float value lies in its interval (ϖ₁, ϖ′, the four k₁, 𝔨_rec^r, the entry, 𝔞_o, 𝔞_i) | the upper ends are used as bounds; a missing outward step or a sign slip shows as a value outside | the upper end shrunk by 10⁻⁹ relative must be exceeded |
| T2 monotonicity | each formula is nondecreasing in each argument, one argument raised at a time | upper bounds compose only through nondecreasing formulas (§2.1) | k₁^p with −α must fail |
| T3 K_rec^r | the closed form (8486–8487) against an independent bisection of inf_υ K_♯^υ (8479) at 400 random (𝔥, \|T\|, λ_M); K_rec^r ≤ 𝔨_♯K_rec (8484) | the one non-monotone transcription | 3𝔨_tr⁴ → 2𝔨_tr⁴ must move it by more than 10⁻⁶ |
| T4 ℵ | α^ℵ ≤ α when a_C^ℵ ≤ Σ_(\|J\|=\|C\|)‖𝔄_CJ‖ (11897–11898); α^ℵ with a_C^ℵ = \|C\|ℳ^ℵ equals `alpha_aleph_M` (11901) | the ℵ form must never exceed the plain one it replaces | the exponent (\|C\|+1−\|J\|)/2 planted as (\|C\|−\|J\|)/2 must break α^ℵ ≤ α |
| T5 special values | 𝔨_♯(0) = √5; 𝔨_tr(0) = 1; 𝔩_D^Π = 0 at 𝔵^ψ = 𝔰₁ = 0; 𝔩_D^Θ = K at 𝔵^ψ = 0; 𝔨_rec with C_S^h = 0 is C₁^u + 𝔷₁^uμ^(1/2)C₁^r; ϖ′ at one point; 𝔣₂^o, 𝔣₂^i ≤ 𝔣₂ (6399) | closed values catch coefficient slips that ratios near 1 hide | ϖ′ with 35 for 36; 𝔣₂^o with 2 for √2 |
| T6 transcription against the evaluator | each mutant of a transcribed formula must move the node ratio against the evaluator's own array off 1 by more than ten times the tolerance the true transcription meets | the planted-transcription-error control the brief asks for | ten mutants, below |
| T7 stopping rules | `bnbw.py`'s U at a stop by levels (0 and 2), by a cell cap, by a CPU budget of 0 s and by a loose tolerance is at least L*, the best lower bound of a run to 10⁻⁴, and at least that run's U | the brief asks for an upper bound under every stopping rule | φ at the cell's lowest corner in place of its supremum must give U < L* |

T6's ten mutants:
1. ϖ′ with 35 for 36;
2. K_rec^r with 2𝔨_tr⁴ for 3𝔨_tr⁴;
3. k₁^p without (1 − 𝔰₁)⁻¹;
4. 𝔩_J^Θ with (42n)^(1/2) for (43n)^(1/2);
5. 𝔨_rec with μ for μ^(1/2) on 𝔷₁;
6. the entry with 𝔵_q² for 𝔵_q;
7. a_C^ℵ with al/√6 for al/√7;
8. the family with r^(1/2) for (r/2)^(1/2);
9. the C₁ bracket with max(𝔟_o, 𝔟_Π) for min;
10. 𝔞_o with 𝔣₁ for 𝔣₀.

### 3.1 Results at (1, D_A) (`out/selftest_s1_A.json`)

**T1–T5.** Every check is true, and every control is caught:
- T1 enclosure, the shrink control caught for each formula;
- T2 monotonicity, the −α control failing as it must;
- T3 K_rec^r: the closed form contains the bisection, and the 2𝔨_tr⁴ control is caught;
- T4 α^ℵ ≤ α and α^ℵ = `alpha_aleph_M`, with the exponent control caught;
- T5 the closed values, 𝔣₂^o and 𝔣₂^i ≤ 𝔣₂, and the 35-for-36 and 2-for-√2 controls caught.

**T6** (log10 deviation of the node ratio; the true transcription meets about 10⁻¹⁵):

| mutant | quantity | deviation | tolerance | caught |
|---|---|---|---|---|
| ϖ′ 36 → 35 | F3_varpip | 0.0121 | 1.5e-15 | yes |
| K_rec^r 3𝔨_tr⁴ → 2𝔨_tr⁴ | F5_Krec_r | 0.0084 | 2.1e-15 | yes |
| k₁^p without (1 − 𝔰₁)⁻¹ | F5_k1p | 3.4e-6 | 1.1e-15 | yes |
| 𝔩_J^Θ (43n) → (42n) | F6_lJ_Theta_n7 | 0.0017 | 7.7e-16 | yes |
| 𝔨_rec μ^(1/2) → μ on 𝔷₁ | F8_krec | 0.0199 | 3.9e-16 | yes |
| entry 𝔵_q → 𝔵_q² | F9_entry | 0.0050 | 4.8e-16 | yes |
| a_C^ℵ al/√7 → al/√6 | F5_k1p (text α) | 3.8e-5 | 1.2e-15 | yes |
| family (r/2)^(1/2) → r^(1/2) | F4_aA_B1 | 0.1505 | 8.7e-16 | yes |
| C₁ bracket min → max | F7_bracket_n1 | 1.181 | 1.7e-15 | yes |
| 𝔞_o with 𝔣₁ for 𝔣₀ | G6_ao | 6.8e-4 | 6.8e-16 | yes |

**T7** is in §4.1.

CPU: 27.0 s (wall 149 s, 199 MB) for T1–T7 together.

## 4. Validation, case by case

The comparison is against the evaluator's own arrays at its nodes, with the record's optimum
(μ, θ, s_b, options) of COMB27 and every letter read by the FLOAT stub. Nothing in this section is a bound on the text's
W: it shows that the transcription computes what the evaluator computes where the two forms agree, and it names every
place where they differ and why. The ratios are text over evaluator.

### 4.1 (1, D_A): μ = 10⁻⁵, θ = 0.6875, s_b = 3·10⁻⁴, x = 0.2, t₂ = 0.03, 𝔰₁ (leaf) = 1.16365·10⁻⁴

The record: the dump run (`ev/levelV_s1_4_-2.0_vq_dDK_WPF.json`, md5 b077fec6) equals COMB27's record (957e33e6) in all
18 lsupW leaves, with a difference of exactly 0.

**Leaf by leaf** (`out/val_s1_A.json`):

Dump: `wpfdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz`, 13320 nodes, μ = 1e-05, x = 0.2.

| quantity | nodes | text/evaluator − 1 (min … max) | outside the interval | attribution |
|---|---|---|---|---|
| ϖ₁ (5794) | 13320 | to 4e-15 | 0 | none (rounding) |
| ϖ′ (6523–6524) | 13320 | to 4e-15 | 0 | none (rounding) |
| α^(N−1,μ) (5644) | 13320 | to 2e-15 | 0 | none (rounding) |
| α^ℵ (11891), a_∅ = 0, against the evaluator's row-0 formula | 13320 | to 1e-16 | — | none (rounding) |
| α^ℵ against alk_ev (derived by subtraction) | 13320 | -7.600e-10 … +8.426e-10 | 13263 | evaluator: alk_ev is K1M minus the rest; cancellation at 1e-9 |
| 𝔞_𝔄(B), |B| = 1 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔚), n = 7 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔙), j = 2 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔨_♯ (6627) | 1 | to 9e-16 | 0 | none (rounding) |
| 𝔨_tr² (8473) | 1 | to 1e-15 | 0 | none (rounding) |
| K_rec^r (8486–8487) | 13320 | to 5e-15 | 0 | none (rounding) |
| 𝔯_♯ (6627) | 13320 | to 4e-16 | 0 | none (rounding) |
| k₁^(N−1,μ,p) (6865) | 13320 | to 2e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,p) with the text's α^ℵ | 13320 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,ν,p) | 13320 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,r) (8544) | 13320 | to 9e-16 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 1 (10890) | 13320 | to 4e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 1 (10891–10892) | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 7 | 13320 | to 4e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 7 | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Π, n = 1 (10834) | 13320 | -3.512e-04 … -3.512e-04 | — | evaluator: its 𝔵^Π is 𝔵^ψ + HMAX, the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ); valid, larger |
| 𝔩_D^Π, n = 7 | 13320 | -3.512e-04 … -3.512e-04 | — | as n = 1 |
| 𝔩_J^(∂′), n = 1 (10835, 10875) | 13320 | -2.019e-04 … -8.088e-05 | — | evaluator: the same 𝔵^Π, through the 𝔵^Π(k₁^r − k₁^(D,r)) term |
| 𝔩_J^(∂′), n = 7 | 13320 | -3.248e-04 … -1.673e-04 | — | as n = 1 |
| 𝔩^Ω(𝔙) (11227–11229) | 13320 | to 9e-16 | 0 | none (rounding) |
| C₁^Π bracket, n = 1 (10882–10884) | 13320 | to 4e-15 | — | none (rounding) |
| C₁^Π bracket, n = 7 | 13320 | to 4e-15 | — | none (rounding) |
| 𝔨_rec^r (8683) against r18_obj | 13320 | to 9e-16 | 0 | none (rounding) |
| 𝔨_rec^r against x_krec | 13320 | to 9e-16 | 0 | none (rounding) |
| entry (6415, 9566–9568) | 13320 | to 1e-15 | 0 | none (rounding) |
| 𝔞_o (5832 → 11966) | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔞_i | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔣₀·C_P^v term of 𝔞_o | 13320 | to 1e-15 | 0 | none (rounding) |
| 𝔎 read back from 𝔞_i equals 𝔞_o's | 13320 | to 7e-16 | — | none (rounding) |

- υ at the nodes (least over UGR): median 0.0332, range 0.02041 … 0.1033.
- 𝔟_Π ≤ 𝔟_o at the fraction 1 (n = 1) and 1 (n = 7) of the nodes.
- 𝔵^ψ = 0.000660442, 𝔵^ψ_q = 0.0115641, 𝔰₁ in the comparison = HMAX = 0.000749989.
- max over the nodes of ln(μ⁻²e^(φ/2)E): text 29.2114193910694, evaluator 29.2114193910694, difference 0; log10 W at the
  nodes 12.6863582501031.
- lead fractions at the nodes: C_P⁰ 0.695, C₁ 0.000, 𝔨_rec 0.305; at the node of W the lead is krec (C_P⁰ 0.0268, C₁
  0.02049, 𝔨_rec 0.03412).
- G6_f2o_text_over_ev: 2.223 … 15.86 (median 8.725); text ≤ 𝔣₂ everywhere: True.
- G6_f2i_text_over_ev: 4.405 … 7.113 (median 5.591); text ≤ 𝔣₂ everywhere: True.
- validate CPU 1.45 s.

| bnbw | mode | tol, max levels | log10 [L, U] | slack (decades) | cells (level 0) | stop | lower bound at | CPU loop / total (s) | RSS MB |
|---|---|---|---|---|---|---|---|---|---|
| bnbw_s1_A_tau_tol0.0001_L18_argmin.json | tau | 0.0001, 18 | [12.736248, 12.736291] | 9.85e-05 | 1097 (846) | tol | vertex (-2.02799, 3.29916) | 1.10 / 2.61 | 192 |
| bnbw_s1_A_tau_tol0.001_L14_argmin.json | tau | 0.001, 14 | [12.736146, 12.736538] | 0.000903 | 1030 (846) | tol | vertex (-2.02798, 3.29772) | 1.22 / 2.73 | 192 |
| bnbw_s1_A_uv_tol0.001_L14_argmin.json | uv | 0.001, 14 | [12.673278, 12.673704] | 0.000981 | 1269 (846) | tol | vertex (-2.02800, 3.29998) | 1.44 / 2.90 | 192 |

- evaluator nodes: log10 max over all nodes 12.686358, over the nodes inside D^κ 12.577182; cells in the clamped band:
  25; υ in use: 21.

T7 at this case (U in units of the reference run's L*):

| stop | cells | U / L* | U ≥ L* | U ≥ U_ref |
|---|---|---|---|---|
| ref (tol 1e-4) | 1097 | 1.000099 | — | — |
| levels0 (levels) | 846 | 1.042046 | True | True |
| levels2 (levels) | 907 | 1.010843 | True | True |
| cells900 (cells) | 871 | 1.017769 | True | True |
| cpu0 (cpu) | 846 | 1.042046 | True | True |
| tol1e2 (tol) | 919 | 1.007355 | True | True |
| control: φ at the lowest corner | — | 0.853860 | caught: True | — |

Selftest T1–T5: all true; T6 10 of 10 mutants caught (log10 deviations varpip 0.012, K_rec^r 0.0084, k1^p 3.4e-06,
l_J^Theta 0.0017, k_rec 0.02, entry 0.005, a_C^aleph 3.8e-05, a_A 0.15, C_1 1.2, a_o 0.00068).

**What the leaf table shows.** Every row reproduces the evaluator to rounding, with two exceptions, and each is
attributed:

1. **𝔩_D^Π and 𝔩_J^(∂′): the text is below the evaluator by 3.5·10⁻⁴ and 0.8–3.2·10⁻⁴ (relative).** This is the
   **evaluator's** doing.
   - The evaluator forms 𝔵^Π as 𝔵^ψ + HMAX, with HMAX = 7.5·10⁻⁴ its uniform h ≥ 𝔰₁^v.
   - The text forms it as 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) (10830), and validate passes it the same HMAX for 𝔰₁.
   - The evaluator's form is the larger, so its value is a valid upper bound. The ratio is constant in 𝔩_D^Π, as it
     should be: there 𝔵^Π is a factor.
2. **α^ℵ against the evaluator's alk array: 8·10⁻¹⁰, and 13,263 nodes outside the interval.** This is also the
   **evaluator's**, and it is not a formula difference.
   - The evaluator does not store α^ℵ. alk_ev is recovered from its K1M by subtracting the other terms, and the
     subtraction cancels.
   - Formula against the evaluator's own row-0 formula, the ratio is exactly 1 at every node.
   - Through k₁^p, where nothing is subtracted, the text's α^ℵ reproduces K1M to 3·10⁻¹⁵ with no node outside.

**𝔨_rec and W reproduce the records to float precision with the stub.**
- 𝔨_rec^r equals the evaluator's r18_obj and x_krec to 9·10⁻¹⁶.
- The entry equals x_CP to 10⁻¹⁵.
- The largest node value of ln(μ⁻²e^(φ/2)E) is the evaluator's w_LSUP to the last bit (difference 0.0); log10 W at the
  nodes is 12.686358250103074.
- The record's lsupW = 11.29708947026811 is (w_LSUP + ln qm_)/ln 10 with qm_ = 0.04080667. **Corrected 2026-12-11:** qm_
  is not the ν⁻² terms of 6314. It is the leaf factor C_(E,0)(𝔶)/C_(E,0)(1,1) (levelM_dz 805–812, 830–835, 2541–2557)
  and is part of W; the node arrays x_* and w_LSUP are in the evaluator's internal normalisation 𝔶 = (1, 1). See §4.1a.

**The text's W against the record** (the branch and bound of `bnbw.py`, same stub):
- **log10 W ∈ [12.736248, 12.736291]** over D^κ in the text's weight φ(τ₁, τ₂). That is **+0.0499 decades above** the
  record's node maximum.
- The sup sits at the vertex (u, v) = (−2.02799, 3.29916), on the boundary τ₁ = u*.
- **Attribution, all to the text** (the record is the evaluator's reading, and the text's quantity is the larger):

  | source | decades | how it was measured |
  |---|---|---|
  | the text's φ(τ₁, τ₂) against the evaluator's φ(u, v) | +0.0626 | `bnbw` tau U − `bnbw` uv U |
  | the record's nodes outside D^κ against the continuous uv supremum over D^κ | −0.0127 | `bnbw` uv U − the record's
  node max |

  - The record's maximum over all nodes (12.686358) exceeds its maximum over the nodes inside D^κ (12.577182) by 0.109
    decades.
  - The continuous supremum over D^κ in the evaluator's weight (12.673704) lies 0.0965 decades above the inside nodes.
  - The two together give the −0.0127.
- **Signed and sized:** text − record = +0.0499 = +0.0626 − 0.0127, to 10⁻⁴ (the slack).

**What changes with the proved letter-free parts.** Measured on 2026-12-11; see §4.1a. The paragraph below is the
interim text.
- `wpfrun.py` was running at the hand-back. It replaces the stub's face constants, K_rec^r, 𝔷′, 𝔯_♯, ∂_γ, 𝔨_dir^Λ,
  C_(E,0) and the cover by PORT-B's proved values, and it uses the leaf's 𝔰₁ = 1.164·10⁻⁴ in place of HMAX.
- Its first try failed after the cover was built (221.6 s CPU): PORT-B's `_bo_lo` reads ϖ′ as a scalar. That is fixed by
  an override that reads ϖ′ per cover cell (`wpfrun.EntryAleph._bo_lo`).
- PORT-B's own (1, D_A) run, with (1 − 𝔵^Π_q)⁻¹ and its stand-ins, is in PORT-B.md and is not repeated here.

**υ.** At the nodes, the least 𝔨_rec^r over UGR is reached at υ with median 0.0332 (range 0.0204–0.103). 21 of the 145
grid values of υ are the argmin somewhere, and `bnbw.py` uses those 21 (§2.3, §1.7).

**Lead.** C_P⁰ leads at 69.5 % of the nodes and 𝔨_rec at 30.5 %; C₁ never leads. At W, 𝔨_rec leads (0.0341 against C_P⁰
0.0268 and C₁ 0.0205).

**G6.**
- 𝔞_o and 𝔞_i reproduce the evaluator's e_ao and e_ai to 2·10⁻¹⁵, with no node outside.
- 𝔣₂^o and 𝔣₂^i of 6394–6399 lie below 𝔣₂ everywhere.
- They are 2.2–15.9 (𝔣₂^o) and 4.4–7.1 (𝔣₂^i) times the evaluator's arrays. Those arrays are after the n rule
  (lem:tl5-hfj-conv, G0V_NW = 0.5), which is WP-G's 𝔣₂^(o,j), 𝔣₂^(i,j), so the ratio is not a discrepancy.

### 4.1a (1, D_A) with the proved letter-free parts (`wpfrun.py`, `wpfnodes.py`, `prov4.py`)

**Normalisation (computed).** The evaluator forms every face constant with CSH = C2(0, 1, 1) = 0.0872507, that is
C_(E,0) at 𝔶 = (1, 1) (levelM_dz 807), and applies qm_ = max(q₂, q₃), q_r = (C2(0, μ⁻², μ⁻¹)/CSH)^(1/2), once to its
supremum (lsupW = LSUP + ln qm_, 2557); for h it multiplies by ρ = (C2(0, tμ⁻², μ⁻¹)/C2(0, μ⁻², μ⁻¹))^(1/2) with t chosen
from a list per μ (1446–1449). With the evaluator's own `ceq.py`, (C2(0, 10¹⁰, 10⁵)/C2(0, 1, 1))^(1/2) =
0.04080667603658461, which is the dump's qm_ to every digit. PORT-B's face constants carry C_(E,0)(𝔶) (and C_(E,0)(𝔶^h),
𝔶₀^h = 0.01μ⁻², an admissible choice since 𝔶₀^h ∈ (0, μ⁻²], 7914) themselves. So the comparison multiplies the
evaluator's arrays and W by qm_. The stub's text W in that normalisation is [12.736248, 12.736291] + log10 qm_ =
[11.346979, 11.347022]; its difference from the record, +0.0499, is unchanged.

qm_ = 0.0408066760365846 (log10 -1.3892687798), read from the dump; record lsupW (rule 1|-) = 11.297089470268.

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| record lsupW (nodes, all) | 11.297089 | -0.0499 | 0 |
| stub, text φ, `bnbw` tau 10⁻⁴: [L, U] | [11.346979, 11.347022] | 0 | +0.0499 |
| proved letter-free parts, text factor (1 − 𝔵^ψ_q)⁻¹ | 11.928498 | +0.5815 | +0.6314 |
| proved letter-free parts, PORT-B's factor (1 − 𝔵^Π_q)⁻¹ | 11.928549 | +0.5815 | +0.6315 |

- proved-parts query: 4 levels, 512 → 848 cells; decrease of the upper bound per level (decades): 0.1413, 0.0429, 0.0240.
- at the proved W: CSf3 0.003045, CSh3_g1 0.003831, C1L2 0.003268, C1G_Pi1L2 0.005283, krec_Pi1L2 0.0055, entry_txtPi1L2
  0.005565; lead fractions over the query cells: g1CSh 0.355, CSf 0.000, C1 0.000, krec 0.645.

| cell (proved upper end) / (evaluator node max in the cell × qm_) | cells | min | median | max | below 1 |
|---|---|---|---|---|---|
| krec_Pi1L2/x_krec | 645 | 2.211 | 3.48 | 5.085 | 0 |
| C1L2/x_C1 | 645 | 2.224 | 3.433 | 5.002 | 0 |
| CP0_txt/x_CP0v | 645 | 2.659 | 3.971 | 5.806 | 0 |
| entry_txtPi1L2/x_CP | 645 | 2.211 | 3.802 | 5.806 | 0 |

Node stage (`wpfnodes`): 1000 evaluator nodes of 12150 provably inside D^κ, each a degenerate chart box; the stub
letters read the node's own values, so the ratio is the letter-free parts, the leaf 𝔰₁ and the choice of υ alone.

| quantity / evaluator array | nodes | log10 shift min | median | max | nodes above the evaluator |
|---|---|---|---|---|---|
| CSf3/x_CSfm | 1000 | +0.2044 | +0.3183 | +0.5856 | all |
| CSh3/x_CShm | 1000 | +0.2795 | +0.4505 | +0.5619 | all |
| CP0_txt/x_CP0v | 1000 | +0.2711 | +0.4422 | +0.5536 | all |
| C1L2/x_C1 | 1000 | +0.0833 | +0.2118 | +0.5659 | all |
| krec_Pi1L2/x_krec | 1000 | +0.0937 | +0.2161 | +0.5692 | all |
| entry_txtPi1L2/x_CP | 1000 | +0.1230 | +0.4351 | +0.5692 | all |
| entry_Pi1L2/x_CP | 1000 | +0.1230 | +0.4351 | +0.5692 | all |

- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the
  text's 𝔤₁ = 1.0006.

- 𝔰₁: leaf 0.000116365 in the proved run, evaluator HMAX 0.000749989; 𝔵^ψ 0.000660442, 𝔵^ψ_q 0.0115641; cover 24921
  cells; stub map check True.

**What changes (signed and sized).** With the proved letter-free parts the text's W rises by **+0.5815 decades** over the
stub's (+0.6314 over the record). At the nodes every quantity rises: C_S^f by +0.20 to +0.59 decades, C_S^h +0.28 to
+0.56, C_P⁰ +0.27 to +0.55, C₁ +0.08 to +0.57, 𝔨_rec +0.09 to +0.57, the entry +0.12 to +0.57; none falls. Every cell's
proved upper end is 2.2 to 5.8 times the evaluator's largest node value in it, as a cell bound must be at least that.
- **Attribution.** Neither the text nor the evaluator is in error here. The evaluator's are point floats at its own
  per-node choices (𝔲₀ optimised at each node, the best of its candidate face forms, its t for 𝔶₀^h); PORT-B's are
  enclosures over cover cells and face-table pieces at PORT-B's choices (its 𝔲₀ rule, 11 forms, 𝔶₀^h = 0.01μ⁻², 𝔥 =
  2·10⁻⁴). The rise is the price of those choices and of the cell enclosure. It was **not decomposed** further; PORT-B's
  own cell/point ratios for the face integrals (1.003–1.109, PORT-B item 4) account for at most +0.045 decades of it.
- 𝔤₁: the text's 1.0006 against the evaluator's G1X = 1.02 lowers the 𝔤₁C_S^h branch by 0.0084 decades.
- The text's entry factor (1 − 𝔵^ψ_q)⁻¹ against PORT-B's (1 − 𝔵^Π_q)⁻¹: −5·10⁻⁵ decades on W.
- **Slack.** The proved-parts W is an upper bound over PORT-B's query leaves (4 levels, 512 → 848 cells). No lower bound
  was computed; the upper bound was still falling by 0.024 decades per level at the stop (estimated: about 0.03 decades
  more if the fall continued geometrically).
- **Costs.** wpfrun: 228.6 s CPU, 1,257 s wall, peak RSS 429 MB (ru_maxrss). wpfnodes (cover, port and 1,000 nodes):
  145.9 s CPU, 806 s wall, VmHWM 427 MB; the node stage itself 0.7 s.
- An earlier working note (NOTES 21:14) read the shift as −0.81 decades by comparing the two normalisations; it is
  withdrawn.

### 4.2 (2, D_A), (1, D*), (2, D*): not run

The evaluator dumps for these cases were not made before the hand-back. Without a dump there is nothing to validate, and
no number is reported. The commands are in §6, item 10. On this machine at load 9 they are expected to take one to
one and a half hours wall each (estimated from (1, D_A)). D* is the slower.

## 5. Costs (CPU seconds; 4 cores shared with two long runs, load 8.6–9)

| step | (1, D_A) | notes |
|---|---|---|
| evaluator dump (`ev/chainW1.sh`) | not recorded | wall 19:46–20:20 (about 33 min). The evaluator's own stage walls are 129 + 199 + 121 + 48 s. `ev/chainW2.sh` adds a RUSAGE line for the other cases |
| validate.py | 1.5 (1.6 with start-up) | 13,320 nodes, all leaves, 171 MB |
| selftest.py T1–T7 | 27.0 | wall 149 s, 199 MB |
| bnbw tau, tol 10⁻⁴ | 1.10 loop, 2.61 total | 1,097 cells (846 at level 0, 1,208 before clipping), 9 levels, slack **9.9·10⁻⁵** decades, 192 MB |
| bnbw tau, tol 10⁻³ | 1.22 loop, 2.73 total | 1,030 cells, slack 9.0·10⁻⁴ |
| bnbw uv, tol 10⁻³ | 1.44 loop, 2.90 total | 1,269 cells, slack 9.8·10⁻⁴ |
| wpfrun (proved letter-free parts) | ≥ 221.6 for the cover | 24,921 cover cells, 412 MB at the failed first try. The full run was not finished |

**Slack.** The branch-and-bound slack log10(U/L) falls by level as follows:

| level | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| slack (decades) | 0.060 | 0.033 | 0.022 | 0.0096 | 0.0065 | 0.0042 | 0.0021 | 8.8·10⁻⁴ | 3.3·10⁻⁴ | 9.9·10⁻⁵ |

A tolerance of 10⁻⁴ costs 251 extra cells over the initial 846.

## 6. What is left

Nothing in §4 is a bound on the text's W. Every letter and coupling there is a FLOAT reading of the evaluator, and the
rates are the evaluator's. What remains before WPF's output is a rigorous enclosure:

1. **The proved letters and couplings (WP-D).** The ten or thirteen numbers per cell and the two letters of §2.5, as
   upper bounds per PORT-B chart cell (or on a cover that maps onto it), through `entry_pi2.Provider(name, 'PROVED',
   source, cells=f)`. `wpfrun.py` then runs unchanged: `aleph_providers` is the one function to replace. Until then α^ℵ,
   the three 𝔞_𝔄 families and ϖ′ in `wpfrun.py` are ChartStub readings, and their labels say FLOAT.
2. **The per-case numbers (WP-H).** 𝔰₁, 𝔵^ψ and 𝔵^ψ_q. The proved run takes the leaf's 𝔰₁ (COMB27's 𝔰₁ column, which is
   what the closing chose) and the evaluator's 𝔵^ψ = x·R22 and 𝔵^ψ_q = 1 − 1/fx; these are (read) from the record, not
   proved. 𝔵^ψ needs k₃ and so WP-D's K₃.
3. **The rates (WP-E).** φ in `bnbw.py` and `wpfrun.py` is the text's Φ_o(τ₁) + Φ_i(τ₂) with the evaluator's
   piecewise-linear node rates. The supremum over a cell is exact for those rates; the rates themselves are FLOAT.
4. **G6 needs WP-G.** `a_oi_aleph` forms 𝔞_o = 𝔣₀C_P^v + 𝔣₂^(o,j)𝔎^ℵ and 𝔞_i = 𝔣₁C_P^v + 𝔣₂^(i,j)𝔎^ℵ; 𝔎^ℵ and the n
   rule's 𝔣₂^(o,j), 𝔣₂^(i,j) (9243–9244) are WP-G's and enter as arguments. 𝔣₀ and 𝔣₁ themselves were not checked
   against the evaluator: they need ϰ₀ (4616), which the evaluator does not dump (its g_KAP is the tilt κ = 0.01, not
   ϰ₀). G6 was checked as a composition with the evaluator's own 𝔣₀, 𝔣₁, 𝔣₂^o, 𝔣₂^i and 𝔎.
5. **υ on the stub route.** `validate.py` and `bnbw.py` take, at each node or cell, the least 𝔨_rec^r over a fixed grid
   of υ. Each value is a valid bound at its point and the function is continuous, but the selection is not the
   continuous υ of 8675 (§1.7). The proved route (`wpfrun.py`) uses PORT-B's equaliser υ₀(p), which is continuous. If
   the reader's edition wants the stub route's numbers to stand for the text's, lem:tl5-hfxi-choices would need a
   sentence admitting the least of finitely many fixed υ; WPF does not propose an edit, it records the gap.
6. **`bnbw.py` on PORT-B's chart cells with the proved entry.** `bnbw.py` runs on the evaluator's (u, v) grid with the
   FLOAT stub; `wpfrun.py` runs PORT-B's own query on the chart with the proved letter-free parts. A branch and bound
   with `bnbw.py`'s stopping guarantee over PORT-B's chart cells, with every part proved, was not built. PORT-B's query
   returns an upper bound over its leaves, but its stopping rule is a fixed number of levels, not a tolerance.
7. **The D_A band the evaluator's grid does not reach.** In D_A the grid stops at u = −2.0228, short of u* = −2. The
   stub clamps to the last node there (25 cells at (1, D_A)). The proved letter-free parts in `wpfrun.py` cover the band;
   the stub letters do not, and a proved provider must.
8. **k₁^(j,μ) and k₁^z have no evaluator counterpart.** They are transcribed and selftested (T1, T2) but not validated
   leaf by leaf: the evaluator forms only k₁^p and k₁^r. They do not enter the entry at index ℵ (k₁^p, k₁^r, k₁^D do).
9. **ϰ₀ is not dumped**, so 𝔣₀ and 𝔣₁ (5825) were not checked against the evaluator (item 4).
10. **The three cases not run, and the (1, D_A) proved-parts run.** Every step is scripted, each one job at a time with
    the job prefix, nice 19, one thread and a free-memory wait:
    - `cd S/wpf/ev && JOBT=4800 timeout 5950 sh chainW2.sh '2|-2.0|3e-05|0.01,1e-4,0.75,0.25,1'`
      (for D*, `'1|-1.1|1e-06|0.1,1e-3,0.75,0.65,1'` and `'2|-1.1|3e-06|0.03,1e-4,0.875,0.45,1'` with JOBT 5400);
    - then `cd S/wpf && timeout 5900 sh out/run_case.sh SEED DOM a` (validate, selftest T1–T7, bnbw ×3);
    - then `sh out/run_case.sh SEED DOM w` (wpfrun);
    - then `python3 mk4.py SEED DOM` for the §4 tables, and `summarize.py` for the record comparison.
    - At the hand-back, `wpfrun.py 1 A` was running as PID 30710 (parent 30709, `timeout 5500`). It writes
      `S/wpf/out/wpfrun_s1_A.json` and `_cells.npz` and logs to `out/wpfrun_s1_A.out`. It is the only process of WPF's
      still running.

## 7. Files (all in `S/wpf/`; md5 measured at assembly)

| file | md5 | what |
|---|---|---|
| `wpf.py` | 4fd16db7 | F3–F9 and G6, interval formulas |
| `wprov.py` | d6aced61 | NodeStub, grid_provider (FLOAT stubs) |
| `validate.py` | 1ac93ba9 | leaf-by-leaf comparison |
| `selftest.py` | b3049e73 | T1–T7 |
| `bnbw.py` | 31ebe4a5 | W by branch and bound |
| `wpfrun.py` | 0954d1e1 | EntryAleph over PORT-B, ChartStub |
| `summarize.py` | 15f889e7 | per-case summary |
| `mk4.py` | 69033070 | §4 tables |
| `slabg.py` | 1b490b28 | copies of R-SLAB-G code |
| `provider.py` | 1e8ab12f | copies of R-SLAB-G code |
| `phi.py` | 82d0cd91 | copies of R-SLAB-G code |
| `ball.py` | 379625b6 | copies of R-SLAB-G code |
| `ev/levelM_wpf.py` | 9f89f87f | evaluator dump copy (levelM_sg2 + mkpatch_wpf) |
| `ev/mkpatch_wpf.py` | 8b7acbc1 | the dump patch |
| `ev/chainW1.sh` | 35fd2f86 | job scripts |
| `ev/chainW2.sh` | 9c636d17 | job scripts |
| `out/run_case.sh` | f85c76d8 | job scripts |
| `ev/levelV_s1_4_-2.0_vq_dDK_WPF.json` | b077fec6 | (1, D_A) record of the dump run |
| `ev/wpfdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | c0c67563 | (1, D_A) dumps |
| `ev/sgdump2_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | 590dd9ae | (1, D_A) dumps |
| `out/val_s1_A.json` | 05064ce7 | (1, D_A) results |
| `out/selftest_s1_A.json` | 7a6c8c21 | (1, D_A) results |
| `out/bnbw_s1_A_tau_tol0.0001_L18_argmin.json` | 65a61f6d | (1, D_A) results |
| `out/bnbw_s1_A_tau_tol0.001_L14_argmin.json` | f2e348bb | (1, D_A) results |
| `out/bnbw_s1_A_uv_tol0.001_L14_argmin.json` | 61c2a321 | (1, D_A) results |
| `pb/portrun.py` | fd285353 | PORT-B copies (unaltered) |
| `pb/entry_pi2.py` | c598e160 | PORT-B copies (unaltered) |
| `NOTES.md` | ed02cfee | working notes |

### 7.1 Files added or changed on 2026-12-11 (md5 measured at this update)

| file | md5 |
|---|---|
| `wpf.py` | 4fd16db7 |
| `wprov.py` | d6aced61 |
| `validate.py` | 1ac93ba9 |
| `selftest.py` | b3049e73 |
| `bnbw.py` | 31ebe4a5 |
| `wpfrun.py` | 6ef434d4 |
| `wpfnodes.py` | bdc2e6be |
| `prov4.py` | ca489806 |
| `summarize.py` | 15f889e7 |
| `mk4.py` | 11fb0173 |
| `out/run_case2.sh` | b6de3cbc |
| `out/memwatch.sh` | b70b5362 |
| `out/wpfrun_s1_A.json` | a5f2dca3 |
| `out/wpfnodes_s1_A.json` | 44e16f5f |
| `out/prov4_s1_A.md` | 6f599b01 |
| `NOTES.md` | 4dd35588 |
