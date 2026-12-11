# WPF: the first-order constants, the recovery and W at index ℵ, built on stub letters

*Fixed copy by R-WPF, 2026-12-11, of `notes/reports/WPF.md` (md5 8117a7a4). The corrections are those of the review
`S/reader/reviews/R-WPF.md` (M1, m1, n1–n7); every changed passage is marked [R-WPF]. No figure of WPF's runs is
altered; the (1, D*) rerun with the text's 𝔤₁ is added in §4.3a.*

Builder WPF, 2026-12-06, completed 2026-12-11, for the reader's edition of "Five-Dimensional Vaidya Black Holes as
High-Frequency Limits of Vacuum Spacetimes". Scope: work package F of SCOPE-R (`S/reader/reports/SCOPE-R.md`, md5
3b66c0ee). That covers ϖ₁ and ϖ′, α^(j,ν′,ℵ), the k₁ family with G6's 𝔞_o and 𝔞_i, the 𝔩's and 𝔞_𝔄 families, the C₁
family and C_(1,ϱ) at index Λ/ℵ, 𝔨_rec, the entry and W, in outward-rounded interval arithmetic, with every letter and
coupling entering through one provider interface. S is the session scratchpad; everything lives in `S/wpf/` (§7). No
repository file was edited, and nothing was committed.

Inputs read:
- `chapters/87-ten-l5.md` (md5 134adfed, 12,077 lines, level four, index ℵ);
- the evaluator `S/comb27/levelM_dz.py` (md5 38c26247, read only), run here as the dump copy `S/wpf/ev/levelM_wpf.py`;
- COMB27's records `S/comb27/levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json` (md5 957e33e6, 78a135c4, cd280b4c, 69c73bb4 for
  (1, D_A), (2, D_A), (1, D*), (2, D*));
- PORT-B's code, copied into `S/wpf/pb/` (`portrun.py` fd285353, `entry_pi2.py` c598e160; identical to `S/portb` and to
  `S/rportb/code`);
- SLAB-G's code after R-SLAB-G's fixes (`slabg.py`, `provider.py`, `phi.py`, `ball.py`, copied);
- the reports SLAB-G (584cda13), PORT-B (29dc0210), RIG-S3-A2 (a02d0709) and COMB27 (7c8a8ec4).

**Changes since the interim report (bf5932cc, 2026-12-06).** The work was stopped twice (the hand-back of 2026-12-06 and
the usage pause) and resumed on 2026-12-11; every case is now in.
- **(1, D_A):** the run with the proved letter-free parts finished, and its node stage was rerun (§4.1a).
- **(2, D_A), (1, D*), (2, D*)** were run end to end: the evaluator dump, the leaf validation, 𝔨_rec and W against the
  record, the branch and bound, the selftests and the proved-parts run with its node stage (§4.2–4.4). §4.5 sets the four
  cases side by side, and §3.2 the selftests.
- **A correction:** the interim report read the evaluator's qm_ as the ν⁻² terms, outside W. It is the leaf factor
  C_(E,0)(𝔶)/C_(E,0)(1,1) and part of W (§4.1a). The sentences that said otherwise are corrected.
- A working note's −0.81 decades for the proved-parts shift compared two normalisations and is withdrawn: the proved
  parts raise W in every case.
- A counting slip in §2.5 is corrected: WP-D's couplings are 7 numbers per cell (10 with the optional a_C^ℵ), 9 or 12
  with Λ₁ and Λ₂; the interim report said 10 or 13 (12 or 15), counting a_C^ℵ in both figures.
- `wpfrun.py` gained a node stage and a setting for the least number of query levels, and `prov4.py` was added (§2.4).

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
   - **WP-D must hand over 7 numbers per cell** (10 with the optional a_C^ℵ), plus the letters Λ₁ and Λ₂. These are all
     upper bounds; the list is in §2.5.
3. **Selftests (§3), all passing in all four cases.** T1–T5 check enclosure, monotonicity, K_rec^r against bisection,
   α^ℵ ≤ α and closed values, each with a negative control.
   - T6: ten planted transcription errors, every one caught in every case. The smallest moves the node ratio by 9.3·10⁻⁷
     decades (at (1, D*)), against a tolerance of about 10⁻¹⁵.
   - T7: the branch and bound's U stays at or above the best lower bound under stops by levels, cells, a CPU budget of
     0 s and a loose tolerance. Its control (φ at a cell's lowest corner) is rejected in every case, most narrowly at
     (2, D_A) (U/L* = 0.996).
4. **Validation (§4), all four cases.** §4.5 sets them side by side.
   - **Every F3–F9 and G6 leaf reproduces the evaluator** at every node (13,320 in D_A, 26,640 in D*) to 5·10⁻¹⁵ relative
     or better, except where the difference is attributed below.
   - The two differences are both the evaluator's, and both are valid:
     - (a) its 𝔵^Π is 𝔵^ψ + HMAX, so 𝔩_D^Π is 1.4·10⁻⁴ to 5.0·10⁻⁴ above the text's (in each case the measured value is
       HMAX·𝔵^ψ/(𝔵^ψ + HMAX)), and 𝔩_J^(∂′) by up to 3.6·10⁻⁴;
     - (b) its α^ℵ array is derived by subtraction and carries a cancellation of 8·10⁻¹⁰ to 1.8·10⁻⁷. Formula against
       formula, the ratio is exactly 1.
   - **𝔨_rec and the node maximum of W reproduce the record to float precision in every case** (difference in ln W 0, or
     3.6·10⁻¹⁵ at (2, D_A)). Each dump run's record equals COMB27's in all 18 lsupW leaves.
   - Each record's lsupW is that node maximum plus log10 qm_, where qm_ = C_(E,0)(𝔶)/C_(E,0)(1,1) (0.023 to 0.054) is the
     leaf factor the evaluator applies after forming its face constants at 𝔶 = (1, 1). It is part of W. Recomputed with
     the evaluator's own `ceq.py`, it matches the dump to every digit in all four cases.
   - **The text's W against the record** (stub, branch and bound, slack below 10⁻⁴ decades): +0.0499, +0.0670, −0.0602
     and +0.0036 decades at (1, D_A), (2, D_A), (1, D*), (2, D*). Each is split, to the slack, into three measured
     terms:
     - the text's φ(τ₁, τ₂) against the evaluator's φ(u, v): +0.063, +0.065, +0.779, +0.359 (the text's);
     - the continuous supremum over D^κ against the record's nodes inside it: +0.097, +0.002, +0.027, +0.086 (the
       text's);
     - the record's nodes outside D^κ: −0.109, 0, −0.866, −0.441 (the evaluator's; valid for the record, not the text's
       set).
     In D* the small total is the difference of two large terms.
   - **With PORT-B's proved letter-free parts** (letters still FLOAT), W rises in every case: by +0.58, +0.80, +0.70 and
     +0.85 [R-WPF] decades over the stub's text W (the third at six query levels; +0.77 at three). At 1,000 nodes per
     case every letter-free quantity rises and none falls (the entry by +0.12 to +0.91 decades). Neither side is in
     error: PORT-B encloses over cells at its own choices, the evaluator evaluates at points at its own. The rise was
     not decomposed. In D* PORT-B's query does not converge in six levels (last fall 0.018 and 0.025 decades), so those
     two values are upper bounds whose distance to the supremum is unknown.
5. **Costs (§5).** The work is cheap once the dump exists:
   - the evaluator dumps: 123–234 s CPU, 11–23 min wall at load 9, peak RSS 1.0–1.9 GB ((1, D_A): not recorded, about
     33 min wall);
   - validate 0.9–1.9 s; selftest with T7 17–37 s; branch and bound 1.4–3.6 s per run for a slack of 10⁻⁴ to 10⁻³ decades
     on 960–1,800 cells;
   - the run with the proved letter-free parts 116–256 s CPU, 11–24 min wall, 0.4–0.6 GB, almost all of it PORT-B's
     cover.
   - Every job stayed below 2.5 GB; the largest was the D* dump at 1,934 MB.
6. **Left (§6).**
   - The proved letters and couplings (WP-D), the per-case 𝔰₁, 𝔵^ψ and 𝔵^ψ_q (WP-H), the rates (WP-E), and 𝔎^ℵ with
     𝔣₂^(o,j) (WP-G).
   - A tolerance-stopped branch and bound on PORT-B's chart cells with the proved entry; in D* PORT-B's query does not
     converge.
   - A decomposition of the proved-parts rise by choice (face forms, 𝔶₀^h, the 𝔲₀ rule, cell size).
   - The stub route's υ, which is not the continuous υ of 8675.
   - The D_A band the evaluator's grid does not reach; at (2, D_A) the stub's supremum lies in it.
   - k₁^(j,μ) and k₁^z have no evaluator counterpart; ϰ₀ is not dumped.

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
| lem:tl5-hfy-abs | 6581 | the factor 2 in front of the maxima defining C_P^v by 1/(1 − 𝔵) [R-WPF] |
| lem:tl5-hfz-abs | 6702 | 𝔵^z in place of 𝔵 (𝔰 ≤ 𝔰₁^v), so (1 − 𝔵^z)⁻¹ in front [R-WPF] |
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
face (the face tables, the supremum and C_(E,0) are PORT-B's, unchanged). The bracket is evaluated with ℓ_γ = 0
(validate.py; PORT-B's `entry_pi2`, line 129), the text's value when the forms are constant along the curves (9165,
9231). [R-WPF]

### 1.7 F8 and F9

| symbol | line | formula |
|---|---|---|
| 𝔨_rec^r | 8683 | C₁^υ + 𝔷₁^υμ^(1/2)C₁^r + 𝔷₂^υμC_S^h + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^h, υ = υ(p), 𝔥 = 𝔰₁^v (8676–8677) |
| at index ℵ | 9824–9826, 10971–10974, 11355–11357, 11651–11654, 11961–11964 | 𝔰₁ for 𝔰₁^v; C₁^(υ,Π) and C₁^Π for C₁^υ and C₁^r; C_S^(h,Ω); 𝔨_dir^Λ; α^ℵ |
| C_P⁰ | 7968, 11356–11357 | max(𝔤₁C_S^(h,Ω), C_S^(f,Ω)), 𝔤₁ := 1 + 2𝔰_♭ (5623), 𝔰_♭ the case's s_b [R-WPF] |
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
   [R-WPF] Before locating a cell's block, `_rng` shrinks the cell by 10⁻⁹(1 + max|grid|) at each end, so that a node
   box maps to its own node; a cell whose edge lies within that distance inside a node gets the block starting (or
   ending) at that node, and the node beyond is not read. For a FLOAT stub this is negligible. The map check tests the
   chart mapping and the block lookup of one of the four cell providers (`alphaA`) at zero-width cells; it does not
   test cells of positive width or the other three providers (they share the reader and the mapping).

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

  Each is evaluated with the exact φ (rounded down) and the lower end of the entry; the last two products are rounded to
  nearest, not down, so L can exceed the attained value by about two ulps, far inside every slack reported. [R-WPF]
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
- [R-WPF] 𝔤₁: PORT-B's `EntryP0` forms (1 + 2·sflat)(1 + 2u) (`entry_p0.py` line 26), and `wpfrun.py` (line 274) and
  `wpfnodes.py` (line 27) pass sflat = 3·10⁻⁴ in every case. That is the text's 𝔰_♭ at (1, D_A) only: at the seed-2
  cases (𝔰_♭ = 10⁻⁴) the run's 𝔤₁ = 1.0006 is above the text's 1.0002 (valid, larger); at (1, D*) (𝔰_♭ = 10⁻³) it is
  below the text's 1.002, so there the 𝔤₁C_S^h branch is 6.07·10⁻⁴ decades short of the text's. No W moves (§4.3a,
  §4.5); `S/rwpf/code_fix/` passes the case's 𝔰_♭.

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

Two settings and one reader were added on 2026-12-11:
- `WPF_NODES=n` adds the node stage: n evaluator nodes that PORT-B's `Domain.flags` proves inside D^κ, each a degenerate
  chart box, through `terms2`. The stub letters at a degenerate box read the node's own values, so the ratio to the
  evaluator's arrays isolates the letter-free parts, the leaf 𝔰₁ and υ. `wpfnodes.py` runs the same stage alone (cover,
  port, nodes); it was used at (1, D_A), where `wpfrun.py` had already finished without it.
- `WPF_QMIN=n` sets the least number of query levels (default 3, PORT-B's). It was used at 6 in D*, where three levels
  left the bound visibly unconverged (§4.3a).
- `prov4.py SEED DOM` writes the tables of §4.1a–4.4a: W in the record normalisation (the stub's text W plus log10 qm_),
  the query levels, the lead, the cell ratios over qm_ and the node shifts.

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

So WP-D's couplings are **7 numbers per cell, or 10 with the optional a_C^ℵ**: ℳ^ℵ and 𝒜^Ξ_(ij′) (×6), and optionally
a_C^ℵ (×3). With the letters Λ₁ and Λ₂ that makes 9 or 12 (three more, 𝒜^Ξ_(ii), only if the plain α is wanted beside
α^ℵ). The interim report said 10 or 13, and 12 or 15: it counted a_C^ℵ in both figures (corrected 2026-12-11).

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
3. k₁^p without (1 − 𝔰₁)⁻¹ (measured on the row whose α is validate's inversion of K1M, so an error shared by
   `wpf.k1_p` and that inversion would pass; the row with the text's α^ℵ is the independent one [R-WPF]);
4. 𝔩_J^Θ with (42n)^(1/2) for (43n)^(1/2);
5. 𝔨_rec with μ for μ^(1/2) on 𝔷₁;
6. the entry with 𝔵_q² for 𝔵_q;
7. a_C^ℵ with al/√6 for al/√7;
8. the family with r^(1/2) for (r/2)^(1/2);
9. the C₁ bracket with max(𝔟_o, 𝔟_Π) for min;
10. 𝔞_o with 𝔣₁ for 𝔣₀.

[R-WPF] Not covered by any test: by T6, 𝔩^Π, 𝔩^(∂′), 𝔩^Ω, k₁^r against an independent evaluator array, k₁^s, k₁^z,
k₁^(j,μ), ϖ₁, the plain α, the second family form (11916), 𝔞_i, 𝔣₂^o and 𝔣₂^i; the lower end of `bnbw.py` (T7 checks
U, never that L is a value); and in `wpfrun.py` everything beyond the stub map check: the per-case inputs passed to
PORT-B (𝔰_♭, 𝔥, the υ rule), the ℵ-family patch of `ells` and the node stage. The 𝔰_♭ slip passed every test for that
reason.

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

### 3.2 All four cases (`out/selftest_s{1,2}_{A,S}.json`)

The same suite was run on each case's own dump. Every check passed and every control was caught in all four.

| case | T1–T5 | T6 mutants caught | smallest T6 deviation (decades; the k₁^p mutant) | T7: U ≥ L* and U ≥ U_ref under every stop | T7 control U/L* | CPU s | peak RSS MB |
|---|---|---|---|---|---|---|---|
| (1, D_A) | all true | 10 of 10 | 3.4·10⁻⁶ | yes (5 stops) | 0.854, caught | 27.0 | 199 |
| (2, D_A) | all true | 10 of 10 | 4.9·10⁻⁶ | yes (5 stops) | 0.996, caught | 16.7 | 196 |
| (1, D*) | all true | 10 of 10 | 9.3·10⁻⁷ | yes (5 stops) | 0.924, caught | 36.7 | 423 |
| (2, D*) | all true | 10 of 10 | 1.4·10⁻⁶ | yes (5 stops) | 0.824, caught | 33.0 | 387 |

The smallest deviation is still nine orders of magnitude above the tolerance (about 10⁻¹⁵). The (2, D_A) control is the
closest call: φ at a cell's lowest corner gives U/L* = 0.996, below 1 by 0.4 %, so it is caught, but by less than
elsewhere; the T7 tables in §4.2–4.4 give every stop.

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
| k₁^(N−1,μ,p) (6865), α from K1M by validate's inversion: consistency, not independent [R-WPF] | 13320 | to 2e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,p) with the text's α^ℵ (independent of K1M's inversion) | 13320 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,ν,p) | 13320 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,r) (8544), against K1M − KSK(1 + μ^(1/2)DZP) + KRR(1 + μ^(1/2)DZP), built here from K1M: consistency [R-WPF] | 13320 | to 9e-16 | 0 | none (rounding) |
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

**What changes with the proved letter-free parts** is in §4.1a. One fix was needed on the way: PORT-B's `_bo_lo` reads
ϖ′ as a scalar, and `wpfrun.EntryAleph._bo_lo` overrides it to read ϖ′ per cover cell (the first try failed there after
221.6 s CPU). PORT-B's own (1, D_A) run, with (1 − 𝔵^Π_q)⁻¹ and its stand-ins, is in PORT-B.md and is not repeated here.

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
C_(E,0) at 𝔶 = (1, 1) (levelM_dz 806 [R-WPF]), and applies qm_ = max(q₂, q₃), q_r = (C2(0, μ⁻², μ⁻¹)/CSH)^(1/2), once to
its supremum (lsupW = LSUP + ln qm_, 2557); for h it multiplies by ρ = (C2(0, tμ⁻², μ⁻¹)/C2(0, μ⁻², μ⁻¹))^(1/2) with t
chosen from a list per μ (1446–1449). With the evaluator's own `ceq.py`, (C2(0, 10¹⁰, 10⁵)/C2(0, 1, 1))^(1/2) =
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
  text's 𝔤₁ = 1 + 2𝔰_♭ = 1.0006, which is the run's.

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

### 4.2 (2, D_A): μ = 3·10⁻⁵, θ = 0.75, s_b = 10⁻⁴, x = 0.25, t₂ = 0.01, 𝔰₁ (leaf) = 4.87235·10⁻⁵

The record: the dump run (`ev/levelV_s2_4_-2.0_vq_dDK_WPF.json`, md5 6d301ab3) equals COMB27's record (78a135c4) in all
18 lsupW leaves, with a difference of exactly 0.

**Leaf by leaf** (`out/val_s2_A.json`):

Dump: `wpfdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1.npz`, 13320 nodes, μ = 3e-05, x = 0.25.

| quantity | nodes | text/evaluator − 1 (min … max) | outside the interval | attribution |
|---|---|---|---|---|
| ϖ₁ (5794) | 13320 | to 3e-15 | 0 | none (rounding) |
| ϖ′ (6523–6524) | 13320 | to 4e-15 | 0 | none (rounding) |
| α^(N−1,μ) (5644) | 13320 | to 2e-15 | 0 | none (rounding) |
| α^ℵ (11891), a_∅ = 0, against the evaluator's row-0 formula | 13320 | to 1e-16 | — | none (rounding) |
| α^ℵ against alk_ev (derived by subtraction) | 13320 | -1.132e-08 … +9.534e-09 | 13270 | evaluator: alk_ev is K1M minus the rest; the column is the cancellation |
| 𝔞_𝔄(B), |B| = 1 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔚), n = 7 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔙), j = 2 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔨_♯ (6627) | 1 | to 9e-16 | 0 | none (rounding) |
| 𝔨_tr² (8473) | 1 | to 1e-15 | 0 | none (rounding) |
| K_rec^r (8486–8487) | 13320 | to 5e-15 | 0 | none (rounding) |
| 𝔯_♯ (6627) | 13320 | to 4e-16 | 0 | none (rounding) |
| k₁^(N−1,μ,p) (6865), α from K1M by validate's inversion: consistency, not independent [R-WPF] | 13320 | to 2e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,p) with the text's α^ℵ (independent of K1M's inversion) | 13320 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,ν,p) | 13320 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,r) (8544), against K1M − KSK(1 + μ^(1/2)DZP) + KRR(1 + μ^(1/2)DZP), built here from K1M: consistency [R-WPF] | 13320 | to 9e-16 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 1 (10890) | 13320 | to 4e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 1 (10891–10892) | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 7 | 13320 | to 4e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 7 | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Π, n = 1 (10834) | 13320 | -5.044e-04 … -5.044e-04 | — | evaluator: its 𝔵^Π is 𝔵^ψ + HMAX, the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ); valid, larger |
| 𝔩_D^Π, n = 7 | 13320 | -5.044e-04 … -5.044e-04 | — | as n = 1 |
| 𝔩_J^(∂′), n = 1 (10835, 10875) | 13320 | -2.108e-04 … -1.009e-04 | — | evaluator: the same 𝔵^Π, through the 𝔵^Π(k₁^r − k₁^(D,r)) term |
| 𝔩_J^(∂′), n = 7 | 13320 | -3.592e-04 … -2.011e-04 | — | as n = 1 |
| 𝔩^Ω(𝔙) (11227–11229) | 13320 | to 1e-15 | 0 | none (rounding) |
| C₁^Π bracket, n = 1 (10882–10884) | 13320 | to 4e-15 | — | none (rounding) |
| C₁^Π bracket, n = 7 | 13320 | to 4e-15 | — | none (rounding) |
| 𝔨_rec^r (8683) against r18_obj | 13320 | to 1e-15 | 0 | none (rounding) |
| 𝔨_rec^r against x_krec | 13320 | to 1e-15 | 0 | none (rounding) |
| entry (6415, 9566–9568) | 13320 | to 1e-15 | 0 | none (rounding) |
| 𝔞_o (5832 → 11966) | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔞_i | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔣₀·C_P^v term of 𝔞_o | 13320 | to 1e-15 | 0 | none (rounding) |
| 𝔎 read back from 𝔞_i equals 𝔞_o's | 13320 | to 7e-16 | — | none (rounding) |

- υ at the nodes (least over UGR): median 0.04591, range 0.02603 … 0.112.
- 𝔟_Π ≤ 𝔟_o at the fraction 1 (n = 1) and 1 (n = 7) of the nodes.
- 𝔵^ψ = 0.00154019, 𝔵^ψ_q = 0.0191948, 𝔰₁ in the comparison = HMAX = 0.000749989.
- max over the nodes of ln(μ⁻²e^(φ/2)E): text 25.5962611106309, evaluator 25.5962611106309, difference 3.55e-15; log10 W
  at the nodes 11.1163149577018.
- lead fractions at the nodes: C_P⁰ 0.601, C₁ 0.000, 𝔨_rec 0.399; at the node of W the lead is krec (C_P⁰ 0.03757, C₁
  0.04425, 𝔨_rec 0.07679).
- G6_f2o_text_over_ev: 2.223 … 15.86 (median 8.725); text ≤ 𝔣₂ everywhere: True.
- G6_f2i_text_over_ev: 4.405 … 7.113 (median 5.591); text ≤ 𝔣₂ everywhere: True.
- validate CPU 0.85 s.

**What the leaf table shows.** The same two differences as at (1, D_A), both the evaluator's and both valid:
1. **𝔩_D^Π and 𝔩_J^(∂′): the text is below the evaluator by 5.0·10⁻⁴ and 1.0–3.6·10⁻⁴ (relative).** The evaluator's
   𝔵^Π = 𝔵^ψ + HMAX (HMAX = 7.5·10⁻⁴) against the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) (10830), fed the same HMAX. The ratio is
   larger than at (1, D_A) because 𝔵^ψ is larger (1.54·10⁻³ against 6.6·10⁻⁴).
2. **α^ℵ against alk_ev: up to 1.1·10⁻⁸, with 13,270 nodes outside the interval.** alk_ev is recovered from K1M by
   subtraction and the subtraction cancels; formula against the evaluator's own formula the ratio is exactly 1, and
   through k₁^p, where nothing is subtracted, the text's α^ℵ reproduces K1M to 3·10⁻¹⁵ with no node outside.

**𝔨_rec and W reproduce the record to float precision with the stub.**
- 𝔨_rec^r equals r18_obj and x_krec to 10⁻¹⁵; the entry equals x_CP to 10⁻¹⁵.
- The largest node value of ln(μ⁻²e^(φ/2)E) differs from the evaluator's w_LSUP by 3.6·10⁻¹⁵ (one or two units in the
  last place of a number near 25.6); log10 W at the nodes is 11.116314957701794 in the evaluator's normalisation.
- The record's lsupW = 9.846328691925 is that value plus log10 qm_ = −1.2699862658 (qm_ = 0.0537048779848882 =
  (C2(0, μ⁻², μ⁻¹)/C2(0, 1, 1))^(1/2) at μ = 3·10⁻⁵, recomputed with `ceq.py`), to the last printed digit.

**The text's W against the record** (`bnbw.py`, same stub; the evaluator's normalisation, add log10 qm_ for the
record's):
- **log10 W ∈ [11.183277, 11.183309]**, **+0.0670 decades above** the record's node maximum (11.116315).
- The record's maximising node lies inside D^κ here (its maximum over all nodes equals its maximum over the nodes inside,
  11.116315), so the split has no third term:

  | source | decades | how it was measured |
  |---|---|---|
  | the text's φ(τ₁, τ₂) against the evaluator's φ(u, v) | +0.0649 | `bnbw` tau U − `bnbw` uv U |
  | the continuous uv supremum over D^κ against the record's nodes | +0.0021 | `bnbw` uv U − the record's node max |

- **Caution: both suprema sit in the band the evaluator's grid does not reach.** The sup is at the vertex (u, v) =
  (−2.02135, 2.63393); the grid stops at u = −2.0228, and on (−2.0228, −2] the stub holds the last node's values while φ
  keeps rising (185 clamped cells in the tau run, 106 in the uv run). The +0.0021 and the location are readings of the
  clamped stub; what the letters do in the band is WP-D's to say (§6, item 7).
- Attribution, all to the text: text − record = +0.0670 = +0.0649 + 0.0021, to 10⁻⁴ (the slack).

**Lead.** C_P⁰ leads at 60.1 % of the nodes and 𝔨_rec at 39.9 %; C₁ never leads. At the node of W 𝔨_rec leads (0.0768
against C_P⁰ 0.0376 and C₁ 0.0442). υ at the nodes: median 0.0459, range 0.0260–0.112; 19 of the 145 grid values are in
use.

**G6.** 𝔞_o and 𝔞_i reproduce e_ao and e_ai to 2·10⁻¹⁵ with no node outside; 𝔣₂^o, 𝔣₂^i ≤ 𝔣₂ everywhere (the ratios to
the evaluator's post-n-rule arrays, 2.223–15.86 and 4.405–7.113, equal (1, D_A)'s to four digits; the evaluator's c
array is identical in the two seeds (checked) while λ_M, R and Ω̂² differ, which is consistent with Ω̂ entering the
ratio only as a common factor; that was not checked further).

| bnbw | mode | tol, max levels | log10 [L, U] | slack (decades) | cells (level 0) | stop | lower bound at | CPU loop / total (s) | RSS MB |
|---|---|---|---|---|---|---|---|---|---|
| bnbw_s2_A_tau_tol0.0001_L18_argmin.json | tau | 0.0001, 18 | [11.183277, 11.183309] | 7.34e-05 | 1057 (846) | tol | vertex (-2.02135, 2.63393) | 0.61 / 1.52 | 189 |
| bnbw_s2_A_tau_tol0.001_L14_argmin.json | tau | 0.001, 14 | [11.183238, 11.183647] | 0.000944 | 961 (846) | tol | vertex (-2.02138, 2.63393) | 0.53 / 1.43 | 189 |
| bnbw_s2_A_uv_tol0.001_L14_argmin.json | uv | 0.001, 14 | [11.117985, 11.118368] | 0.000882 | 981 (846) | tol | vertex (-2.02138, 2.63393) | 0.52 / 1.41 | 189 |

T7 at this case (U in units of the reference run's L*):

| stop | cells | U / L* | U ≥ L* | U ≥ U_ref |
|---|---|---|---|---|
| ref (tol 1e-4) | 1057 | 1.000073 | — | — |
| levels0 (levels) | 846 | 1.108771 | True | True |
| levels2 (levels) | 875 | 1.028313 | True | True |
| cells900 (cells) | 875 | 1.028313 | True | True |
| cpu0 (cpu) | 846 | 1.108771 | True | True |
| tol1e2 (tol) | 894 | 1.007310 | True | True |
| control: φ at the lowest corner | — | 0.996203 | caught: True | — |

Selftest T1–T5: all true; T6 10 of 10 mutants caught (log10 deviations varpip 0.012, K_rec^r 0.0084, k1^p 4.9e-06,
l_J^Theta 0.0021, k_rec 0.028, entry 0.0083, a_C^aleph 3.6e-05, a_A 0.15, C_1 1, a_o 0.00095).

### 4.2a (2, D_A) with the proved letter-free parts

qm_ = 0.0537048779848882 (log10 -1.2699862658), read from the dump; record lsupW (rule 1|-) = 9.846328691925.

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| record lsupW (nodes, all) | 9.846329 | -0.0670 | 0 |
| stub, text φ, `bnbw` tau 10⁻⁴: [L, U] | [9.913291, 9.913322] | 0 | +0.0670 |
| proved letter-free parts, text factor (1 − 𝔵^ψ_q)⁻¹ | 10.711045 | +0.7977 | +0.8647 |
| proved letter-free parts, PORT-B's factor (1 − 𝔵^Π_q)⁻¹ | 10.711066 | +0.7977 | +0.8647 |

- proved-parts query: 4 levels, 512 → 848 cells; decrease of the upper bound per level (decades): 0.0395, 0.0974, 0.0094.
- at the proved W: CSf3 0.005165, CSh3_g1 0.006403, C1L2 0.009721, C1G_Pi1L2 0.01576, krec_Pi1L2 0.01691, entry_txtPi1L2
  0.01724; lead fractions over the query cells: g1CSh 0.170, CSf 0.000, C1 0.000, krec 0.830.

| cell (proved upper end) / (evaluator node max in the cell × qm_) | cells | min | median | max | below 1 |
|---|---|---|---|---|---|
| krec_Pi1L2/x_krec | 663 | 3.174 | 5.275 | 9.708 | 0 |
| C1L2/x_C1 | 663 | 3.047 | 4.841 | 9.461 | 0 |
| CP0_txt/x_CP0v | 663 | 3.133 | 4.279 | 5.984 | 0 |
| entry_txtPi1L2/x_CP | 663 | 3.174 | 5.348 | 9.708 | 0 |

Node stage (`wpfrun`): 1000 evaluator nodes of 12150 provably inside D^κ, each a degenerate chart box; the stub letters
read the node's own values, so the ratio is the letter-free parts, the leaf 𝔰₁ and the choice of υ alone.

| quantity / evaluator array | nodes | log10 shift min | median | max | nodes above the evaluator |
|---|---|---|---|---|---|
| CSf3/x_CSfm | 1000 | +0.2059 | +0.3128 | +0.6088 | all |
| CSh3/x_CShm | 1000 | +0.3593 | +0.4697 | +0.5681 | all |
| CP0_txt/x_CP0v | 1000 | +0.3509 | +0.4613 | +0.5597 | all |
| C1L2/x_C1 | 1000 | +0.1184 | +0.2930 | +0.8017 | all |
| krec_Pi1L2/x_krec | 1000 | +0.1358 | +0.3219 | +0.8105 | all |
| entry_txtPi1L2/x_CP | 1000 | +0.1452 | +0.4584 | +0.8105 | all |
| entry_Pi1L2/x_CP | 1000 | +0.1452 | +0.4584 | +0.8105 | all |

- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the
  text's 𝔤₁ = 1 + 2𝔰_♭ = 1.0002; the run used 1.0006 (sflat 3·10⁻⁴), 1.7·10⁻⁴ decades above the text's on the 𝔤₁C_S^h
  branch (valid, larger) [R-WPF].

- 𝔰₁: leaf 4.87235e-05 in the proved run, evaluator HMAX 0.000749989; 𝔵^ψ 0.00154019, 𝔵^ψ_q 0.0191948; cover 47313
  cells; stub map check True.

**What changes (signed and sized).** W rises by **+0.7977 decades** over the stub's text W (+0.8647 over the record). At
the nodes every quantity rises and none falls: C_S^f +0.21 to +0.61, C_S^h +0.36 to +0.57, C_P⁰ +0.35 to +0.56, C₁ +0.12
to +0.80, 𝔨_rec +0.14 to +0.81, the entry +0.15 to +0.81 decades. Every query cell's proved upper end is 3.0 to 9.7
times the evaluator's largest node value in it. The attribution is that of §4.1a: PORT-B's enclosures at PORT-B's
choices against the evaluator's point floats at its own; neither is in error; not decomposed further. The proved W's
cell touches u* = −2 (u ∈ [−2.147, −2], v ∈ [3.125, 3.3125]), so the clamped band enters it through the stub letters.
The query's upper bound fell by 0.0395, 0.0974 and 0.0094 decades over its three refinements; no lower bound was
computed.

Costs: wpfrun with the node stage 256.3 s CPU, 1,452 s wall, VmHWM 428 MB (47,313 cover cells; the node stage 0.6 s).

### 4.3 (1, D*): μ = 10⁻⁶, θ = 0.75, s_b = 10⁻³, x = 0.65, t₂ = 0.1, 𝔰₁ (leaf) = 1.73554·10⁻⁴

The record: the dump run (`ev/levelV_s1_4_-1.1_vq_dDK_WPF.json`, md5 2741e623) equals COMB27's record (cd280b4c) in all
18 lsupW leaves, with a difference of exactly 0. Here the evaluator's HMAX equals the leaf's 𝔰₁ (1.73554·10⁻⁴).

**Leaf by leaf** (`out/val_s1_S.json`):

Dump: `wpfdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz`, 26640 nodes, μ = 1e-06, x = 0.65.

| quantity | nodes | text/evaluator − 1 (min … max) | outside the interval | attribution |
|---|---|---|---|---|
| ϖ₁ (5794) | 26640 | to 4e-15 | 0 | none (rounding) |
| ϖ′ (6523–6524) | 26640 | to 4e-15 | 0 | none (rounding) |
| α^(N−1,μ) (5644) | 26640 | to 2e-15 | 0 | none (rounding) |
| α^ℵ (11891), a_∅ = 0, against the evaluator's row-0 formula | 26640 | to 1e-16 | — | none (rounding) |
| α^ℵ against alk_ev (derived by subtraction) | 26640 | -1.376e-08 … +1.470e-08 | 26476 | evaluator: alk_ev is K1M minus the rest; the column is the cancellation |
| 𝔞_𝔄(B), |B| = 1 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔚), n = 7 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔙), j = 2 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔨_♯ (6627) | 1 | to 9e-16 | 0 | none (rounding) |
| 𝔨_tr² (8473) | 1 | to 1e-15 | 0 | none (rounding) |
| K_rec^r (8486–8487) | 26640 | to 5e-15 | 0 | none (rounding) |
| 𝔯_♯ (6627) | 26640 | to 4e-16 | 0 | none (rounding) |
| k₁^(N−1,μ,p) (6865), α from K1M by validate's inversion: consistency, not independent [R-WPF] | 26640 | to 2e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,p) with the text's α^ℵ (independent of K1M's inversion) | 26640 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,ν,p) | 26640 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,r) (8544), against K1M − KSK(1 + μ^(1/2)DZP) + KRR(1 + μ^(1/2)DZP), built here from K1M: consistency [R-WPF] | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 1 (10890) | 26640 | to 7e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 1 (10891–10892) | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 7 | 26640 | to 7e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 7 | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Π, n = 1 (10834) | 26640 | -1.401e-04 … -1.401e-04 | — | evaluator: its 𝔵^Π is 𝔵^ψ + HMAX, the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ); valid, larger |
| 𝔩_D^Π, n = 7 | 26640 | -1.401e-04 … -1.401e-04 | — | as n = 1 |
| 𝔩_J^(∂′), n = 1 (10835, 10875) | 26640 | -7.557e-05 … -3.584e-05 | — | evaluator: the same 𝔵^Π, through the 𝔵^Π(k₁^r − k₁^(D,r)) term |
| 𝔩_J^(∂′), n = 7 | 26640 | -1.037e-04 … -4.984e-05 | — | as n = 1 |
| 𝔩^Ω(𝔙) (11227–11229) | 26640 | to 1e-15 | 0 | none (rounding) |
| C₁^Π bracket, n = 1 (10882–10884) | 26640 | to 4e-15 | — | none (rounding) |
| C₁^Π bracket, n = 7 | 26640 | to 4e-15 | — | none (rounding) |
| 𝔨_rec^r (8683) against r18_obj | 26640 | to 9e-16 | 0 | none (rounding) |
| 𝔨_rec^r against x_krec | 26640 | to 9e-16 | 0 | none (rounding) |
| entry (6415, 9566–9568) | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔞_o (5832 → 11966) | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔞_i | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔣₀·C_P^v term of 𝔞_o | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔎 read back from 𝔞_i equals 𝔞_o's | 26640 | to 7e-16 | — | none (rounding) |

- υ at the nodes (least over UGR): median 0.07468, range 0.016 … 0.6667.
- 𝔟_Π ≤ 𝔟_o at the fraction 1 (n = 1) and 1 (n = 7) of the nodes.
- 𝔵^ψ = 0.000727572, 𝔵^ψ_q = 0.0221195, 𝔰₁ in the comparison = HMAX = 0.000173554.
- max over the nodes of ln(μ⁻²e^(φ/2)E): text 45.1963171821596, evaluator 45.1963171821596, difference 0; log10 W at the
  nodes 19.6285111545611.
- lead fractions at the nodes: C_P⁰ 0.397, C₁ 0.000, 𝔨_rec 0.603; at the node of W the lead is krec (C_P⁰ 0.03266, C₁
  0.04093, 𝔨_rec 0.07847).
- G6_f2o_text_over_ev: 1.121 … 17.99 (median 2.918); text ≤ 𝔣₂ everywhere: True.
- G6_f2i_text_over_ev: 5.144 … 14.91 (median 8.609); text ≤ 𝔣₂ everywhere: True.
- validate CPU 1.78 s.

**What the leaf table shows.** The same two differences as in D_A, both the evaluator's:
1. **𝔩_D^Π and 𝔩_J^(∂′): the text is below by 1.4·10⁻⁴ and 0.4–1.0·10⁻⁴.** The evaluator's 𝔵^Π = 𝔵^ψ + HMAX against the
   text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) (10830), fed the same HMAX. 𝔩_D^Π is proportional to 𝔵^Π, so the relative difference is
   𝔰₁𝔵^ψ/(𝔵^ψ + 𝔰₁) = 1.736·10⁻⁴ × 7.276·10⁻⁴ / 9.011·10⁻⁴ = 1.401·10⁻⁴, which is the measured value. Valid, larger.
2. **α^ℵ against alk_ev: up to 1.5·10⁻⁸, 26,476 nodes outside.** The cancellation of the subtraction; through k₁^p the
   text's α^ℵ reproduces K1M to 3·10⁻¹⁵ with no node outside, and formula against formula the ratio is exactly 1.

**𝔨_rec and W reproduce the record to float precision with the stub.** 𝔨_rec^r equals r18_obj and x_krec to 9·10⁻¹⁶, the
entry x_CP to 1.3·10⁻¹⁵; the largest node value of ln(μ⁻²e^(φ/2)E) equals w_LSUP to the last bit (difference 0.0); log10
W at the nodes is 19.628511154561053. The record's lsupW = 17.989240466287 is that value plus log10 qm_ (qm_ =
0.022947179441013585 at μ = 10⁻⁶).

**The text's W against the record** (`bnbw.py`, same stub, the evaluator's normalisation):
- **log10 W ∈ [19.568241, 19.568276]**, which is **0.0602 decades below** the record's node maximum (19.628511).
- The record's maximum is at a node outside D^κ: over the nodes inside D^κ it is 18.762336, 0.8662 decades lower.
- Split:

  | source | decades | how it was measured |
  |---|---|---|
  | the text's φ(τ₁, τ₂) against the evaluator's φ(u, v) | +0.7793 | `bnbw` tau U − `bnbw` uv U |
  | the continuous uv supremum over D^κ against the record's nodes inside D^κ | +0.0266 | `bnbw` uv U − inside-node max |
  | the record's nodes outside D^κ | −0.8662 | inside-node max − all-node max |

- **Attribution.** The +0.7793 and the +0.0266 are the text's: its weight is φ(τ₁, τ₂), and the sup sits on τ₁ = u* at
  the vertex (u, v) = (−1.12911, 3.41127), where τ₁ = u + κ′(v − ½) reaches u* = −1.1 while u is still 0.029 short of it
  and Φ_o is steep (SLAB-G measured the same effect on S_F, 0.29–0.73 decades in D*). The −0.8662 is the evaluator's:
  its supremum runs over grid nodes outside D^κ, which is valid (larger) for the record and is not the text's set.
- Signed and sized: text − record = −0.0602 = +0.7793 + 0.0266 − 0.8662, to 10⁻⁴ (the slack).
- In D* the evaluator's grid reaches u = −1.1 and v = 3.5, and D^κ lies inside that range (u ≤ −1.1 − κ′(v − ½) ≤ −1.1
  and v ≤ 7/2 − κ(u + 10) ≤ 7/2 on it). The one cell counted as clamped is a boundary cell whose rectangle pokes past
  the grid outside D^κ; unlike D_A, no part of D^κ is read from the clamp.

**Lead.** C_P⁰ leads at 39.7 % of the nodes and 𝔨_rec at 60.3 %; C₁ never leads. At the node of W 𝔨_rec leads (0.0785
against C_P⁰ 0.0327 and C₁ 0.0409). υ at the nodes: median 0.0747, range 0.0160–0.667; 47 of the 145 grid values are in
use.

**G6.** 𝔞_o, 𝔞_i reproduce e_ao, e_ai to 2·10⁻¹⁵ with no node outside; 𝔣₂^o, 𝔣₂^i ≤ 𝔣₂ everywhere; their ratios to the
evaluator's post-n-rule arrays are 1.12–18.0 and 5.1–14.9.

| bnbw | mode | tol, max levels | log10 [L, U] | slack (decades) | cells (level 0) | stop | lower bound at | CPU loop / total (s) | RSS MB |
|---|---|---|---|---|---|---|---|---|---|
| bnbw_s1_S_tau_tol0.0001_L18_argmin.json | tau | 0.0001, 18 | [19.568241, 19.568276] | 8.17e-05 | 1561 (1485) | tol | vertex (-1.12911, 3.41127) | 1.63 / 3.44 | 413 |
| bnbw_s1_S_tau_tol0.001_L14_argmin.json | tau | 0.001, 14 | [19.568112, 19.568400] | 0.000663 | 1539 (1485) | tol | vertex (-1.12911, 3.41077) | 1.55 / 3.35 | 413 |
| bnbw_s1_S_uv_tol0.001_L14_argmin.json | uv | 0.001, 14 | [18.788531, 18.788962] | 0.000994 | 1798 (1485) | tol | vertex (-1.12911, 3.41123) | 1.85 / 3.63 | 413 |

T7 at this case (U in units of the reference run's L*):

| stop | cells | U / L* | U ≥ L* | U ≥ U_ref |
|---|---|---|---|---|
| ref (tol 1e-4) | 1561 | 1.000082 | — | — |
| levels0 (levels) | 1485 | 1.067873 | True | True |
| levels2 (levels) | 1515 | 1.016532 | True | True |
| cells900 (cells) | 1485 | 1.067873 | True | True |
| cpu0 (cpu) | 1485 | 1.067873 | True | True |
| tol1e2 (tol) | 1514 | 1.004477 | True | True |
| control: φ at the lowest corner | — | 0.924286 | caught: True | — |

Selftest T1–T5: all true; T6 10 of 10 mutants caught (log10 deviations varpip 0.012, K_rec^r 0.016, k1^p 9.3e-07,
l_J^Theta 0.0032, k_rec 0.0079, entry 0.0095, a_C^aleph 0.00012, a_A 0.15, C_1 1.3, a_o 0.00094).

### 4.3a (1, D*) with the proved letter-free parts (three query levels, then six)

The three-level tables (`out/q3_prov4_s1_S.md`, `out/q3_wpfrun_s1_S.json`):

qm_ = 0.0229471794410136 (log10 -1.6392706883), read from the dump; record lsupW (rule 1|-) = 17.989240466287.

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| record lsupW (nodes, all) | 17.989240 | +0.0602 | 0 |
| stub, text φ, `bnbw` tau 10⁻⁴: [L, U] | [17.928970, 17.929005] | 0 | -0.0602 |
| proved letter-free parts, text factor (1 − 𝔵^ψ_q)⁻¹ | 18.701343 | +0.7723 | +0.7121 |
| proved letter-free parts, PORT-B's factor (1 − 𝔵^Π_q)⁻¹ | 18.701418 | +0.7724 | +0.7122 |

- proved-parts query: 4 levels, 512 → 4201 cells; decrease of the upper bound per level (decades): level 0 unbounded
  (512 of 512 cells infinite), level 1 unbounded (1 of 4096 cells infinite), 0.1075.
- at the proved W: CSf3 0.003539, CSh3_g1 0.00459, C1L2 0.004747, C1G_Pi1L2 0.009241, krec_Pi1L2 0.009337,
  entry_txtPi1L2 0.009548; lead fractions over the query cells: g1CSh 0.431, CSf 0.000, C1 0.000, krec 0.569.

| cell (proved upper end) / (evaluator node max in the cell × qm_) | cells | min | median | max | below 1 |
|---|---|---|---|---|---|
| krec_Pi1L2/x_krec | 3357 | 2.119 | 3.485 | 15.36 | 0 |
| C1L2/x_C1 | 3357 | 2.059 | 3.399 | 14.48 | 0 |
| CP0_txt/x_CP0v | 3357 | 3.053 | 4.579 | 14.5 | 0 |
| entry_txtPi1L2/x_CP | 3357 | 2.166 | 4.006 | 15.36 | 0 |

Node stage (`wpfrun`): 1000 evaluator nodes of 21720 provably inside D^κ, each a degenerate chart box; the stub letters
read the node's own values, so the ratio is the letter-free parts, the leaf 𝔰₁ and the choice of υ alone.

| quantity / evaluator array | nodes | log10 shift min | median | max | nodes above the evaluator |
|---|---|---|---|---|---|
| CSf3/x_CSfm | 1000 | +0.2157 | +0.4633 | +0.7948 | all |
| CSh3/x_CShm | 1000 | +0.3095 | +0.4983 | +0.7959 | all |
| CP0_txt/x_CP0v | 1000 | +0.3012 | +0.4900 | +0.7876 | all |
| C1L2/x_C1 | 1000 | +0.0825 | +0.2408 | +0.7037 | all |
| krec_Pi1L2/x_krec | 1000 | +0.0924 | +0.2464 | +0.7063 | all |
| entry_txtPi1L2/x_CP | 1000 | +0.1164 | +0.4201 | +0.7063 | all |
| entry_Pi1L2/x_CP | 1000 | +0.1165 | +0.4202 | +0.7064 | all |

- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the
  text's 𝔤₁ = 1 + 2𝔰_♭ = 1.002. The run used 1.0006 (sflat 3·10⁻⁴), 6.07·10⁻⁴ decades below the text's on the 𝔤₁C_S^h
  branch, so every C_P⁰ figure of this section is short by that much; the rerun with 1.002 closes the section [R-WPF].

- 𝔰₁: leaf 0.000173554 in the proved run, evaluator HMAX 0.000173554; 𝔵^ψ 0.000727572, 𝔵^ψ_q 0.0221195; cover 16206
  cells; stub map check True.

**What changes (signed and sized).** W rises by **+0.7723 decades** over the stub's text W (+0.7121 over the record). At
the nodes every quantity rises and none falls: C_S^f +0.22 to +0.79, C_S^h +0.31 to +0.80, C_P⁰ +0.30 to +0.79, C₁ +0.08
to +0.70, 𝔨_rec +0.09 to +0.71, the entry +0.12 to +0.71 decades. Every query cell's proved upper end is 2.1 to 15.4
times the evaluator's largest node value in it (none below 1). The attribution is that of §4.1a: PORT-B's enclosures at
PORT-B's choices against the evaluator's point floats at its own; neither is in error; not decomposed further.

**The query has not converged here, and that is part of the rise.** Levels 0 and 1 are unbounded: every one of the 512
start cells, and one of the 4,096 at level 1, has a failed enclosure, which PORT-B's loop answers by bisecting. Only one
finite step follows, and it lowered the upper bound by 0.1075 decades (against 0.024 at (1, D_A) and 0.0094 at (2, D_A)
on their last step). The loop stops at its third level once no cell is infinite, so the value above is a valid upper
bound but a loose one. How much of the +0.77 is query slack is measured in the rerun below with six levels.

The proved W's cell is u ∈ [−1.1325, −1.1151], v ∈ [3.3125, 3.40625], so τ₁ ∈ [−1.1044, −1.0860]: it straddles τ₁ = u*,
the same face where the stub's supremum sits.

Costs: wpfrun with the node stage 124.2 s CPU, 748 s wall, VmHWM 592 MB (16,206 cover cells; the node stage 1.0 s).

**Rerun with six query levels** (`WPF_QMIN=6`; the three-level outputs are kept as `out/q3_*`). Same cover, same node
stage (the node table is identical), more refinement of the hottest cells:

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| proved letter-free parts, text factor, 6 levels | 18.624869 | +0.6959 | +0.6356 |
| proved letter-free parts, PORT-B's factor, 6 levels | 18.624944 | +0.6959 | +0.6357 |
| the same, 3 levels (above) | 18.701343 | +0.7723 | +0.7121 |

- query: 7 levels, 512 → 4,365 cells; levels 0 and 1 unbounded as before, then falls of 0.1075, 0.0403, 0.0178 and 0.0184
  decades. Three more levels took off 0.0765 decades, and the last step still moved 0.018: the bound is valid and still
  not converged.
- entry cell ratios 2.17 … 15.4 (none below 1); at the proved W 𝔨_rec leads (0.007782 against 𝔤₁C_S^h 0.004155, C₁
  0.004088).
- the cell of the six-level W is u ∈ [−1.1325, −1.1151], v ∈ [3.40625, 3.5]: τ₁ ∈ [−1.1034, −1.0851] and τ₂ ∈ [3.4949,
  3.5889], so it straddles both τ₁ = u* and τ₂ = v*, the corner of D^κ.
- Costs: 116.2 s CPU, 668 s wall, VmHWM 591 MB.

So at (1, D*) the rise over the stub is **+0.70 decades at six levels** (+0.77 at three); at least 0.08 decades of the
three-level figure was query slack.

**[R-WPF] Rerun with the text's 𝔤₁ = 1.002** (`S/rwpf/code_fix`: the case's 𝔰_♭ in place of 3·10⁻⁴ and nothing else;
six levels, 1,000 nodes; 120.8 s CPU, 672 s wall, peak RSS 591 MB). W is unchanged to every digit in all six readings,
and the query levels and the cell of W are the same, because 𝔨_rec leads at W. C_P⁰ rises by log10(1.002/1.0006) =
6.07·10⁻⁴ decades in every query cell, and the entry by 5.1·10⁻⁴ to 6.07·10⁻⁴ decades in the 1,813 of 4,365 cells
where C_P⁰ leads it:
- at W, 𝔤₁C_S^h = 0.004161 (was 0.004155) against 𝔨_rec 0.007782; lead fractions 𝔤₁C_S^h 0.4153, 𝔨_rec 0.5847 (were
  0.4151, 0.5849);
- cell ratios CP0_txt/x_CP0v 3.057 … 14.52, median 4.616 (were 3.053 … 14.50, 4.610); the entry's median 4.002 (was
  4.000), its ends unchanged;
- node stage: C_P⁰ +0.3018 / +0.4906 / +0.7882 (were +0.3012 / +0.4900 / +0.7876), the entry's median +0.4205 (was
  +0.4201), its ends unchanged; C_S^f, C_S^h, C₁ and 𝔨_rec unchanged.

The three-level figures above carry the same shortfall in their C_P⁰ rows.

### 4.4 (2, D*): μ = 3·10⁻⁶, θ = 0.875, s_b = 10⁻⁴, x = 0.45, t₂ = 0.03, 𝔰₁ (leaf) = 5.01231·10⁻⁵

The record: the dump run (`ev/levelV_s2_4_-1.1_vq_dDK_WPF.json`, md5 29d7223e) equals COMB27's record (69c73bb4) in all
18 lsupW leaves, with a difference of exactly 0. The evaluator's HMAX is 1.73554·10⁻⁴, as at (1, D*).

**Leaf by leaf** (`out/val_s2_S.json`):

Dump: `wpfdump_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1.npz`, 26640 nodes, μ = 3e-06, x = 0.45.

| quantity | nodes | text/evaluator − 1 (min … max) | outside the interval | attribution |
|---|---|---|---|---|
| ϖ₁ (5794) | 26640 | to 3e-15 | 0 | none (rounding) |
| ϖ′ (6523–6524) | 26640 | to 3e-15 | 0 | none (rounding) |
| α^(N−1,μ) (5644) | 26640 | to 2e-15 | 0 | none (rounding) |
| α^ℵ (11891), a_∅ = 0, against the evaluator's row-0 formula | 26640 | to 1e-16 | — | none (rounding) |
| α^ℵ against alk_ev (derived by subtraction) | 26640 | -1.805e-07 … +1.310e-07 | 26523 | evaluator: alk_ev is K1M minus the rest; the column is the cancellation |
| 𝔞_𝔄(B), |B| = 1 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔚), n = 7 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔙), j = 2 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔨_♯ (6627) | 1 | to 9e-16 | 0 | none (rounding) |
| 𝔨_tr² (8473) | 1 | to 1e-15 | 0 | none (rounding) |
| K_rec^r (8486–8487) | 26640 | to 5e-15 | 0 | none (rounding) |
| 𝔯_♯ (6627) | 26640 | to 4e-16 | 0 | none (rounding) |
| k₁^(N−1,μ,p) (6865), α from K1M by validate's inversion: consistency, not independent [R-WPF] | 26640 | to 2e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,p) with the text's α^ℵ (independent of K1M's inversion) | 26640 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,ν,p) | 26640 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,r) (8544), against K1M − KSK(1 + μ^(1/2)DZP) + KRR(1 + μ^(1/2)DZP), built here from K1M: consistency [R-WPF] | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 1 (10890) | 26640 | to 7e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 1 (10891–10892) | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 7 | 26640 | to 7e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 7 | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Π, n = 1 (10834) | 26640 | -1.490e-04 … -1.490e-04 | — | evaluator: its 𝔵^Π is 𝔵^ψ + HMAX, the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ); valid, larger |
| 𝔩_D^Π, n = 7 | 26640 | -1.490e-04 … -1.490e-04 | — | as n = 1 |
| 𝔩_J^(∂′), n = 1 (10835, 10875) | 26640 | -6.930e-05 … -3.413e-05 | — | evaluator: the same 𝔵^Π, through the 𝔵^Π(k₁^r − k₁^(D,r)) term |
| 𝔩_J^(∂′), n = 7 | 26640 | -9.767e-05 … -4.849e-05 | — | as n = 1 |
| 𝔩^Ω(𝔙) (11227–11229) | 26640 | to 1e-15 | 0 | none (rounding) |
| C₁^Π bracket, n = 1 (10882–10884) | 26640 | to 4e-15 | — | none (rounding) |
| C₁^Π bracket, n = 7 | 26640 | to 4e-15 | — | none (rounding) |
| 𝔨_rec^r (8683) against r18_obj | 26640 | to 9e-16 | 0 | none (rounding) |
| 𝔨_rec^r against x_krec | 26640 | to 9e-16 | 0 | none (rounding) |
| entry (6415, 9566–9568) | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔞_o (5832 → 11966) | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔞_i | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔣₀·C_P^v term of 𝔞_o | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔎 read back from 𝔞_i equals 𝔞_o's | 26640 | to 7e-16 | — | none (rounding) |

- υ at the nodes (least over UGR): median 0.06886, range 0.02041 … 0.252.
- 𝔟_Π ≤ 𝔟_o at the fraction 1 (n = 1) and 1 (n = 7) of the nodes.
- 𝔵^ψ = 0.00105461, 𝔵^ψ_q = 0.0198805, 𝔰₁ in the comparison = HMAX = 0.000173554.
- max over the nodes of ln(μ⁻²e^(φ/2)E): text 36.8519198348912, evaluator 36.8519198348912, difference 0; log10 W at the
  nodes 16.0045854318342.
- lead fractions at the nodes: C_P⁰ 0.373, C₁ 0.000, 𝔨_rec 0.627; at the node of W the lead is krec (C_P⁰ 0.03891, C₁
  0.07916, 𝔨_rec 0.1714).
- G6_f2o_text_over_ev: 1.121 … 17.99 (median 2.918); text ≤ 𝔣₂ everywhere: True.
- G6_f2i_text_over_ev: 5.144 … 14.91 (median 8.609); text ≤ 𝔣₂ everywhere: True.
- validate CPU 1.68 s.

**What the leaf table shows.** The same two differences as in the other three cases, both the evaluator's and both valid:
1. **𝔩_D^Π and 𝔩_J^(∂′): the text is below by 1.49·10⁻⁴ and 0.3–1.0·10⁻⁴.** The relative difference in 𝔩_D^Π is
   HMAX·𝔵^ψ/(𝔵^ψ + HMAX) = 1.736·10⁻⁴ × 1.0546·10⁻³ / 1.2282·10⁻³ = 1.490·10⁻⁴, which is the measured value.
2. **α^ℵ against alk_ev: up to 1.8·10⁻⁷, 26,523 nodes outside.** The cancellation of the subtraction, larger here than in
   the other cases; through k₁^p the text's α^ℵ reproduces K1M to 3·10⁻¹⁵ with no node outside.

**𝔨_rec and W reproduce the record to float precision with the stub.** 𝔨_rec^r equals r18_obj and x_krec to 9·10⁻¹⁶, the
entry x_CP to 10⁻¹⁵; the largest node value of ln(μ⁻²e^(φ/2)E) equals w_LSUP to the last bit (difference 0.0); log10 W at
the nodes is 16.004585431834. The record's lsupW is that value plus log10 qm_ (§4.4a).

**The text's W against the record** (`bnbw.py`, same stub, the evaluator's normalisation):
- **log10 W ∈ [16.008123, 16.008166]**, which is **0.0036 decades above** the record's node maximum (16.004585).
- Over the nodes inside D^κ the record's maximum is 15.563651, 0.4409 decades lower than over all nodes.
- Split:

  | source | decades | how it was measured |
  |---|---|---|
  | the text's φ(τ₁, τ₂) against the evaluator's φ(u, v) | +0.3585 | `bnbw` tau U − `bnbw` uv U |
  | the continuous uv supremum over D^κ against the record's nodes inside D^κ | +0.0860 | `bnbw` uv U − inside-node max |
  | the record's nodes outside D^κ | −0.4409 | inside-node max − all-node max |

- **Attribution** as at (1, D*): the first two are the text's, the third the evaluator's (valid, larger for the record,
  not the text's set). The sup sits at the vertex (u, v) = (−1.12134, 2.63393), where τ₁ = u + κ′(v − ½) = −1.1000 = u*.
- Signed and sized: text − record = +0.0036 = +0.3585 + 0.0860 − 0.4409, to 10⁻⁴ (the slack). The near-cancellation is a
  coincidence of this case; the two large terms are of opposite origin.
- In D* the evaluator's grid reaches u = −1.1 and v = 3.5, and D^κ lies inside that range (u ≤ −1.1 − κ′(v − ½) ≤ −1.1
  and v ≤ 7/2 − κ(u + 10) ≤ 7/2 on it). The one cell counted as clamped is a boundary cell whose rectangle pokes past
  the grid outside D^κ; unlike D_A, no part of D^κ is read from the clamp.

**Lead.** C_P⁰ leads at 37.3 % of the nodes and 𝔨_rec at 62.7 %; C₁ never leads. At the node of W 𝔨_rec leads (0.1714
against C_P⁰ 0.0389 and C₁ 0.0792). υ at the nodes: median 0.0689, range 0.0204–0.252; 32 grid values are in use.

**G6.** 𝔞_o, 𝔞_i reproduce e_ao, e_ai to 2·10⁻¹⁵ with no node outside; 𝔣₂^o, 𝔣₂^i ≤ 𝔣₂ everywhere. Their ratios to the
evaluator's post-n-rule arrays (1.12–18.0 and 5.1–14.9) are those of (1, D*) to four digits, as (2, D_A)'s are (1,
D_A)'s; consistent with Ω̂ entering the ratio only as a common factor; not checked further.

| bnbw | mode | tol, max levels | log10 [L, U] | slack (decades) | cells (level 0) | stop | lower bound at | CPU loop / total (s) | RSS MB |
|---|---|---|---|---|---|---|---|---|---|
| bnbw_s2_S_tau_tol0.0001_L18_argmin.json | tau | 0.0001, 18 | [16.008123, 16.008166] | 9.87e-05 | 1656 (1485) | tol | vertex (-1.12134, 2.63393) | 1.25 / 2.90 | 377 |
| bnbw_s2_S_tau_tol0.001_L14_argmin.json | tau | 0.001, 14 | [16.008123, 16.008548] | 0.000978 | 1587 (1485) | tol | vertex (-1.12134, 2.63393) | 1.12 / 2.73 | 377 |
| bnbw_s2_S_uv_tol0.001_L14_argmin.json | uv | 0.001, 14 | [15.649207, 15.649617] | 0.000945 | 1635 (1485) | tol | vertex (-1.12134, 2.63393) | 1.11 / 2.77 | 377 |

T7 at this case (U in units of the reference run's L*):

| stop | cells | U / L* | U ≥ L* | U ≥ U_ref |
|---|---|---|---|---|
| ref (tol 1e-4) | 1656 | 1.000099 | — | — |
| levels0 (levels) | 1485 | 1.189223 | True | True |
| levels2 (levels) | 1503 | 1.048717 | True | True |
| cells900 (cells) | 1485 | 1.189223 | True | True |
| cpu0 (cpu) | 1485 | 1.189223 | True | True |
| tol1e2 (tol) | 1526 | 1.007910 | True | True |
| control: φ at the lowest corner | — | 0.824437 | caught: True | — |

Selftest T1–T5: all true; T6 10 of 10 mutants caught (log10 deviations varpip 0.012, K_rec^r 0.014, k1^p 1.4e-06,
l_J^Theta 0.003, k_rec 0.012, entry 0.0085, a_C^aleph 7.1e-05, a_A 0.15, C_1 1.2, a_o 0.0014).

### 4.4a (2, D*) with the proved letter-free parts (six query levels)

qm_ = 0.0302002552534111 (log10 -1.5199893864), read from the dump; record lsupW (rule 1|-) = 14.484596045476.

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| record lsupW (nodes, all) | 14.484596 | -0.0036 | 0 |
| stub, text φ, `bnbw` tau 10⁻⁴: [L, U] | [14.488134, 14.488177] | 0 | +0.0036 |
| proved letter-free parts, text factor (1 − 𝔵^ψ_q)⁻¹ | 15.343142 | +0.8550 | +0.8585 |
| proved letter-free parts, PORT-B's factor (1 − 𝔵^Π_q)⁻¹ | 15.343164 | +0.8550 | +0.8586 |

- proved-parts query: 7 levels, 512 → 4356 cells; decrease of the upper bound per level (decades): level 0 unbounded
  (512 of 512 cells infinite), 0.0550, 0.0160, 0.0179, 0.0359, 0.0246.
- at the proved W: CSf3 0.004021, CSh3_g1 0.00516, C1L2 0.008495, C1G_Pi1L2 0.01527, krec_Pi1L2 0.0156, entry_txtPi1L2
  0.01591; lead fractions over the query cells: g1CSh 0.242, CSf 0.000, C1 0.000, krec 0.758.

| cell (proved upper end) / (evaluator node max in the cell × qm_) | cells | min | median | max | below 1 |
|---|---|---|---|---|---|
| krec_Pi1L2/x_krec | 3402 | 2.702 | 4.835 | 11.76 | 0 |
| C1L2/x_C1 | 3402 | 2.616 | 4.649 | 11.63 | 0 |
| CP0_txt/x_CP0v | 3402 | 3.459 | 5.157 | 9.694 | 0 |
| entry_txtPi1L2/x_CP | 3402 | 2.702 | 4.905 | 11.76 | 0 |

Node stage (`wpfrun`): 1000 evaluator nodes of 21720 provably inside D^κ, each a degenerate chart box; the stub letters
read the node's own values, so the ratio is the letter-free parts, the leaf 𝔰₁ and the choice of υ alone.

| quantity / evaluator array | nodes | log10 shift min | median | max | nodes above the evaluator |
|---|---|---|---|---|---|
| CSf3/x_CSfm | 1000 | +0.2431 | +0.4977 | +0.8091 | all |
| CSh3/x_CShm | 1000 | +0.3686 | +0.5304 | +0.8066 | all |
| CP0_txt/x_CP0v | 1000 | +0.3602 | +0.5220 | +0.7983 | all |
| C1L2/x_C1 | 1000 | +0.1604 | +0.3550 | +0.9113 | all |
| krec_Pi1L2/x_krec | 1000 | +0.1844 | +0.3729 | +0.9078 | all |
| entry_txtPi1L2/x_CP | 1000 | +0.1844 | +0.4595 | +0.9078 | all |
| entry_Pi1L2/x_CP | 1000 | +0.1844 | +0.4595 | +0.9078 | all |

- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the
  text's 𝔤₁ = 1 + 2𝔰_♭ = 1.0002; the run used 1.0006 (sflat 3·10⁻⁴), 1.7·10⁻⁴ decades above the text's on the 𝔤₁C_S^h
  branch (valid, larger) [R-WPF].

- 𝔰₁: leaf 5.01231e-05 in the proved run, evaluator HMAX 0.000173554; 𝔵^ψ 0.00105461, 𝔵^ψ_q 0.0198805; cover 33288
  cells; stub map check True.

The dump's qm_ equals (C2(0, μ⁻², μ⁻¹)/C2(0, 1, 1))^(1/2) from the evaluator's `ceq.py` with its J2MAX = 80,000
(0.030200255253411117) to every digit, and the record's lsupW is the node maximum plus log10 qm_ to 10⁻¹².

**What changes (signed and sized).** W rises by **+0.8550 decades** over the stub's text W (+0.8585 over the record). At
the nodes every quantity rises and none falls: C_S^f +0.24 to +0.81, C_S^h +0.37 to +0.81, C_P⁰ +0.36 to +0.80, C₁ +0.16
to +0.91, 𝔨_rec +0.18 to +0.91, the entry +0.18 to +0.91 decades. Every query cell's proved upper end is 2.6 to 11.8
times the evaluator's largest node value in it (none below 1). The attribution is that of §4.1a; not decomposed further.
The leaf's 𝔰₁ (5.012·10⁻⁵) is below the evaluator's HMAX (1.736·10⁻⁴) here, which lowers 𝔵^Π on the proved side; it does
not show as a fall anywhere.

**The query, run to six levels, still moves.** Level 0 is unbounded (all 512 start cells have a failed enclosure); after
it the upper bound fell by 0.0550, 0.0160, 0.0179, 0.0359 and 0.0246 decades. The fall does not shrink geometrically,
because the loop bisects only the 16 largest finite cells per level and the supremum sits on a face many cells wide. The
value is a valid upper bound; how far it is from the supremum over the chart is not known (no lower bound was computed;
§6, item 6).

The proved W's cell is u ∈ [−1.1755, −1.1325], v ∈ [3.3125, 3.5], so τ₁ ∈ [−1.1474, −1.1025] and τ₂ ∈ [3.4007, 3.5887]:
it straddles τ₂ = v* = 7/2, not τ₁ = u*, where the stub's supremum sits. Since the query has not converged, the cell
with the largest upper bound need not hold the supremum; this is recorded, not read as a move of the maximiser.

Costs: wpfrun with the node stage and six query levels 194.2 s CPU, 1,098 s wall, VmHWM 625 MB (33,288 cover cells; the
node stage 0.7 s).

### 4.5 The four cases side by side

All W in the record's normalisation (log10; the stub's text W shifted by log10 qm_, §4.1a). The stub columns are FLOAT
letters with the evaluator's constants; the proved columns are PORT-B's proved letter-free parts with FLOAT letters.
Neither is a bound on the text's W (§6).

| case | μ | qm_ | record lsupW | stub text W, U (slack) | text − record | τ against uv | continuous against inside nodes | record nodes outside D^κ |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 10⁻⁵ | 0.040807 | 11.297089 | 11.347022 (9.9·10⁻⁵) | +0.0499 | +0.0626 | +0.0965 | −0.1092 |
| (2, D_A) | 3·10⁻⁵ | 0.053705 | 9.846329 | 9.913322 (7.3·10⁻⁵) | +0.0670 | +0.0649 | +0.0021 | 0 (its maximising node is inside) |
| (1, D*) | 10⁻⁶ | 0.022947 | 17.989240 | 17.929005 (8.2·10⁻⁵) | −0.0602 | +0.7793 | +0.0266 | −0.8662 |
| (2, D*) | 3·10⁻⁶ | 0.030200 | 14.484596 | 14.488177 (9.9·10⁻⁵) | +0.0036 | +0.3585 | +0.0860 | −0.4409 |

| case | proved W (text factor) | minus the stub U | minus the record | refinement levels after the start grid; fall on the last | entry shift at 1,000 nodes (min / median / max) | cell ratio, entry (min … max) | CPU s | VmHWM MB |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 11.928498 | +0.5815 | +0.6314 | 3; 0.024 | +0.123 / +0.435 / +0.569 | 2.21 … 5.81 | 228.6 | 429 |
| (2, D_A) | 10.711045 | +0.7977 | +0.8647 | 3; 0.0094 | +0.145 / +0.458 / +0.811 | 3.17 … 9.71 | 256.3 | 428 |
| (1, D*), 3 levels | 18.701343 | +0.7723 | +0.7121 | 3; 0.108 | +0.116 / +0.420 / +0.706 | 2.17 … 15.4 | 124.2 | 592 |
| (1, D*), 6 levels | 18.624869 | +0.6959 | +0.6356 | 6; 0.018 | (the same nodes) | 2.17 … 15.4 | 116.2 | 591 |
| (2, D*), 6 levels | 15.343142 | +0.8550 | +0.8585 | 6; 0.025 | +0.184 / +0.460 / +0.908 | 2.70 … 11.8 | 194.2 | 625 |

What the table shows:
- **The transcription reproduces the record exactly in every case** (§4.1–4.4): the node maximum of ln(μ⁻²e^(φ/2)E)
  agrees to 0 or 3.6·10⁻¹⁵, and the record is that value plus log10 qm_. qm_, recomputed as (C2(0, μ⁻², μ⁻¹)/C2(0, 1,
  1))^(1/2) with the evaluator's `ceq.py` at its J2MAX = 80,000, equals the dump's in all four cases (to every digit;
  2·10⁻¹⁶ relative at (2, D_A)). With ceq's default J2MAX = 40,000 the values differ by 10⁻⁷ to 1.5·10⁻⁵, which is why
  the setting is named.
- **The text's W against the record** is small in every case (−0.06 to +0.07 decades), but in D* it is the difference of
  two large terms of opposite origin: the text's weight φ(τ₁, τ₂) is 0.36–0.78 decades above the evaluator's φ(u, v) at
  τ₁ = u* (the text's), and the record's supremum runs over grid nodes outside D^κ, 0.44–0.87 decades above the inside
  maximum (the evaluator's, valid for the record). In D_A both terms are below 0.11 decades.
- **The proved letter-free parts raise W in every case**, by +0.58 to +0.85 [R-WPF] decades over the stub. In D_A the
  rise is close to the largest entry shift at the nodes (+0.58 against +0.57, +0.80 against +0.81). In D* it is not a
  clean comparison because the query has not converged (computed; an observation, not a decomposition).
- The entry's cell ratios never fall below 1: no query cell's proved upper end is below the evaluator's largest node
  value in it times qm_, in any case.

## 5. Costs (CPU seconds; 4 cores shared with two long runs, load 8.6–9.4)

CPU and peak RSS are the process's own (`getrusage`, RUSAGE lines in the logs; VmHWM from `out/memwatch.sh` where it
ran). Every job ran alone among WPF's, at nice 19 with one thread, after a free-memory check above 4,000 MB.

| step | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| evaluator dump (`ev/chainW1.sh`, `ev/chainW2.sh`): CPU / wall / peak RSS | not recorded / about 33 min / not recorded | 123.1 / 671 / 1,038 MB | 228.9 / 1,364 / 1,934 MB | 234.3 / 1,355 / 1,934 MB |
| validate.py | 1.6 / 171 MB | 0.9 / 171 MB | 1.9 / 309 MB | 1.8 / 309 MB |
| selftest.py T1–T7 | 27.0 / 199 MB | 16.7 / 196 MB | 36.7 / 423 MB | 33.0 / 387 MB |
| bnbw tau, tol 10⁻⁴: loop / total CPU (cells) | 1.10 / 2.61 (1,097) | 0.61 / 1.52 (1,057) | 1.63 / 3.44 (1,561) | 1.25 / 2.90 (1,656) |
| bnbw tau, tol 10⁻³ | 1.22 / 2.73 (1,030) | 0.53 / 1.43 (961) | 1.55 / 3.35 (1,539) | 1.12 / 2.73 (1,587) |
| bnbw uv, tol 10⁻³ | 1.44 / 2.90 (1,269) | 0.52 / 1.41 (981) | 1.85 / 3.63 (1,798) | 1.11 / 2.77 (1,635) |
| wpfrun (proved letter-free parts): CPU / wall / peak | 228.6 / 1,257 / 429 MB (ru_maxrss) | 256.3 / 1,452 / 428 MB | 124.2 / 748 / 592 MB (3 levels); 116.2 / 668 / 591 MB (6 levels) | 194.2 / 1,098 / 625 MB (6 levels) |
| cover cells | 24,921 | 47,313 | 16,206 | 33,288 |
| node stage (1,000 nodes) | `wpfnodes.py` 145.9 / 806 / 427 MB, the stage 0.7 s | inside wpfrun, 0.6 s | inside wpfrun, 1.0 s | inside wpfrun, 0.7 s |
| nodes; provably inside D^κ | 13,320; 12,150 | 13,320; 12,150 | 26,640; 21,720 | 26,640; 21,720 |

The dump dominates, then PORT-B's cover; everything WPF adds costs seconds. In D* the dump's peak (1,934 MB, at the
write of the 161 MB dump file) was the largest of the session; the pilot guard at 2,400 MB never tripped. CPU spent on
2026-12-11: about 1,540 (plus a few seconds each for `summarize.py`, `mk4.py` and `prov4.py`, not recorded) s.

**Slack at (1, D_A).** The branch-and-bound slack log10(U/L) falls by level as follows:

| level | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| slack (decades) | 0.060 | 0.033 | 0.022 | 0.0096 | 0.0065 | 0.0042 | 0.0021 | 8.8·10⁻⁴ | 3.3·10⁻⁴ | 9.9·10⁻⁵ |

A tolerance of 10⁻⁴ costs 251 extra cells over the initial 846 at (1, D_A); 211 over 846 at (2, D_A), 76 over 1,485 at
(1, D*) and 171 over 1,485 at (2, D*).

## 6. What is left

Nothing in §4 is a bound on the text's W. Every letter and coupling there is a FLOAT reading of the evaluator, and the
rates are the evaluator's. What remains before WPF's output is a rigorous enclosure:

1. **The proved letters and couplings (WP-D).** The seven or ten numbers per cell and the two letters of §2.5, as upper
   bounds per PORT-B chart cell (or on a cover that maps onto it), through `entry_pi2.Provider(name, 'PROVED', source,
   cells=f)`. `wpfrun.py` then runs unchanged: `aleph_providers` is the one function to replace. Until then α^ℵ, the
   three 𝔞_𝔄 families and ϖ′ in `wpfrun.py` are ChartStub readings, and their labels say FLOAT.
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
   returns an upper bound over its leaves, but its stopping rule is a fixed number of levels, not a tolerance. In D_A
   its last step moved the bound by 0.024 and 0.0094 decades; in D* it does not converge: three levels at (1, D*) still
   moved 0.11 decades, and at six levels the steps after the first stay at 0.016–0.036 decades at (2, D*) [R-WPF] (0.018
   at (1, D*)), because it bisects only the 16 largest cells per level while the supremum lies along a face of D^κ. **No
   lower bound of the proved W was computed in any case**, so its distance to the supremum is unknown.
7. **The D_A band the evaluator's grid does not reach.** In D_A the grid stops at u = −2.0228, short of u* = −2. The
   stub clamps to the last node there (25 cells at (1, D_A); 185 in the tau run at (2, D_A)). The proved letter-free
   parts in `wpfrun.py` cover the band; the stub letters do not, and a proved provider must. **At (2, D_A) the stub's
   supremum lies in the band** (vertex (−2.02135, 2.63393)), and the proved W's cell there (u ∈ [−2.147, −2]) and at (1,
   D_A) (u ∈ [−2.071, −2]) touch u* through it, so the stub's W and the letters in both proved W are readings of the
   clamp at their maximum. In D* the grid reaches u* = −1.1 and v* = 7/2 and D^κ lies inside it; the one boundary cell
   per run that pokes past the grid does so outside D^κ.
8. **k₁^(j,μ) and k₁^z have no evaluator counterpart.** They are transcribed and selftested (T1, T2) but not validated
   leaf by leaf: the evaluator forms only k₁^p and k₁^r. They do not enter the entry at index ℵ (k₁^p, k₁^r, k₁^D do).
9. **ϰ₀ is not dumped**, so 𝔣₀ and 𝔣₁ (5825) were not checked against the evaluator (item 4).
10. **The proved-parts rise is not decomposed.** In every case W rises by +0.58 to +0.85 [R-WPF] decades when PORT-B's
    proved letter-free parts replace the evaluator's floats, and at the nodes every quantity rises (§4.5). It is
    attributed as a whole to PORT-B's enclosures at PORT-B's choices (11 to 21 face forms, 𝔶₀^h = 0.001μ⁻² to 0.03μ⁻² by
    case, its 𝔲₀ rule, cell size) against the evaluator's per-node optima. Which choice costs what was not measured;
    PORT-B's own cell/point ratios for the face integrals (1.003–1.109) account for at most +0.045 decades of it. A
    decomposition would say which choice to revisit before a proved provider is paid for.
11. **In D* the record's maximum is at a node outside D^κ.** The record's supremum runs over the evaluator's grid nodes,
    including nodes outside D^κ: at (1, D*) the maximum over all nodes is 0.87 decades above the maximum over the nodes
    inside, at (2, D*) 0.44 decades. That is valid for the record (larger), but it is not the text's set, and it nearly
    cancels the text's own φ(τ₁, τ₂) excess (+0.78 and +0.36 decades at τ₁ = u*). The near-equality of the text's W and
    the record in D* (−0.06 and +0.004 decades) is that cancellation, not agreement term by term.
12. **Reruns.** Every step is scripted, one job at a time with the job prefix, nice 19, one thread and a free-memory
    wait:
    - `cd S/wpf/ev && JOBT=5400 timeout 5950 sh chainW2.sh 'S|U|MU|t2,sb,th,x,1'` with, per case,
      `'1|-2.0|1e-05|0.03,3e-4,0.6875,0.2,1'`, `'2|-2.0|3e-05|0.01,1e-4,0.75,0.25,1'`,
      `'1|-1.1|1e-06|0.1,1e-3,0.75,0.65,1'` and `'2|-1.1|3e-06|0.03,1e-4,0.875,0.45,1'`; a guard `sh out/memwatch.sh
      '[l]evelM_wpf.py S 4' 2400 LOG` beside it;
    - then `cd S/wpf && sh out/run_case2.sh SEED DOM a` (validate, selftest T1–T7, bnbw ×3);
    - then `WPF_NODES=1000 WPF_QMIN=6 sh out/run_case2.sh SEED DOM w` (wpfrun with the node stage; `WPF_QMIN=3`
      reproduces the D_A runs and the three-level (1, D*) run);
    - then `python3 summarize.py SEED DOM`, `python3 mk4.py SEED DOM` and `python3 prov4.py SEED DOM` for §4.
    No WPF process is running at the hand-back.

## 7. Files (all in `S/wpf/`; md5 measured at assembly, 2026-12-11)

Every md5 below was measured when this report was assembled; `NOTES.md` was measured last and has not been edited since.
The interim report's table (its §7 and §7.1) is superseded by this one.

| group | file | md5 | what |
|---|---|---|---|
| code | `wpf.py` | 4fd16db7 | F3–F9 and G6, interval formulas |
| code | `wprov.py` | d6aced61 | NodeStub, grid_provider (FLOAT stubs) |
| code | `validate.py` | 1ac93ba9 | leaf-by-leaf comparison |
| code | `selftest.py` | b3049e73 | T1–T7 |
| code | `bnbw.py` | 31ebe4a5 | W by branch and bound |
| code | `wpfrun.py` | e7192353 | EntryAleph over PORT-B, ChartStub, node stage (WPF_NODES), least query levels (WPF_QMIN) |
| code | `wpfrun_v1.py` | 0954d1e1 | the version that ran (1, D_A) (no node stage, three levels) |
| code | `wpfnodes.py` | bdc2e6be | the node stage alone (used at (1, D_A)) |
| code | `prov4.py` | b0b35e61 | the tables of §4.1a–4.4a |
| code | `summarize.py` | 15f889e7 | record against COMB27's, leaf by leaf |
| code | `mk4.py` | e6fb2c14 | the tables of §4.1–4.4 |
| code | `slabg.py` | 1b490b28 | copy of R-SLAB-G code |
| code | `provider.py` | 1e8ab12f | copy of R-SLAB-G code |
| code | `phi.py` | 82d0cd91 | copy of R-SLAB-G code |
| code | `ball.py` | 379625b6 | copy of R-SLAB-G code |
| code | `ev/levelM_wpf.py` | 9f89f87f | evaluator dump copy (levelM_sg2 + mkpatch_wpf) |
| code | `ev/mkpatch_wpf.py` | 8b7acbc1 | the dump patch |
| code | `ev/ceq.py` | 4e52c6af | the evaluator's ceq.py (identical to S/comb27/ceq.py) |
| code | `ev/chainW1.sh` | 35fd2f86 | dump job script ((1, D_A)) |
| code | `ev/chainW2.sh` | 9c636d17 | dump job script (the other three; RUSAGE line) |
| code | `out/run_case.sh` | f85c76d8 | per-case job script ((1, D_A)) |
| code | `out/run_case2.sh` | b6de3cbc | per-case job script (a, w, n steps) |
| code | `out/memwatch.sh` | b70b5362 | VmHWM log and 2,400 MB guard |
| code | `rep/build_report.py` | 4af589a9 | rebuilds this report from the staged pieces in rep/ |
| code | `rep/mkfiles.py` | 42251675 | this table |
| code | `pb/portrun.py` | fd285353 | PORT-B copy (all 60 .py in pb/ identical to S/portb) |
| code | `pb/entry_pi2.py` | c598e160 | PORT-B copy |
| code | `pb/face.py` | 38dd81b6 | PORT-B copy |
| (1, D_A) | `ev/levelV_s1_4_-2.0_vq_dDK_WPF.json` | b077fec6 | record of the dump run |
| (1, D_A) | `ev/sgdump2_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | 590dd9ae | dump |
| (1, D_A) | `ev/sgdump2_s1_-2.0_mu1e-05_t0.03_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | 5c12a45c | dump |
| (1, D_A) | `ev/wpfdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | c0c67563 | dump |
| (1, D_A) | `ev/wpfdump_s1_-2.0_mu1e-05_t0.03_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | f3650a43 | dump |
| (1, D_A) | `out/val_s1_A.json` | 05064ce7 | validate |
| (1, D_A) | `out/selftest_s1_A.json` | 7a6c8c21 | selftest T1–T7 |
| (1, D_A) | `out/bnbw_s1_A_tau_tol0.0001_L18_argmin.json` | 65a61f6d | bnbw |
| (1, D_A) | `out/bnbw_s1_A_tau_tol0.001_L14_argmin.json` | f2e348bb | bnbw |
| (1, D_A) | `out/bnbw_s1_A_uv_tol0.001_L14_argmin.json` | 61c2a321 | bnbw |
| (1, D_A) | `out/wpfrun_s1_A.json` | a5f2dca3 | wpfrun |
| (1, D_A) | `out/wpfnodes_s1_A.json` | 44e16f5f | wpfnodes |
| (1, D_A) | `out/prov4_s1_A.md` | 6f599b01 | prov4 |
| (1, D_A) | `out/sec4_s1_A.md` | 64ca7798 | mk4 |
| (2, D_A) | `ev/levelV_s2_4_-2.0_vq_dDK_WPF.json` | 6d301ab3 | record of the dump run |
| (2, D_A) | `ev/sgdump2_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1.npz` | 7772afcc | dump |
| (2, D_A) | `ev/sgdump2_s2_-2.0_mu3e-05_t0.01_0.01_sb0.0001_th0.75_x0.25_s1.npz` | 37bd265a | dump |
| (2, D_A) | `ev/wpfdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1.npz` | a37626c7 | dump |
| (2, D_A) | `ev/wpfdump_s2_-2.0_mu3e-05_t0.01_0.01_sb0.0001_th0.75_x0.25_s1.npz` | 6eec1563 | dump |
| (2, D_A) | `out/val_s2_A.json` | ce812e1d | validate |
| (2, D_A) | `out/selftest_s2_A.json` | e59b3716 | selftest T1–T7 |
| (2, D_A) | `out/bnbw_s2_A_tau_tol0.0001_L18_argmin.json` | 825d0e12 | bnbw |
| (2, D_A) | `out/bnbw_s2_A_tau_tol0.001_L14_argmin.json` | d694a6a7 | bnbw |
| (2, D_A) | `out/bnbw_s2_A_uv_tol0.001_L14_argmin.json` | e5e53b91 | bnbw |
| (2, D_A) | `out/wpfrun_s2_A.json` | 5135556a | wpfrun |
| (2, D_A) | `out/prov4_s2_A.md` | a1a8a490 | prov4 |
| (2, D_A) | `out/sec4_s2_A.md` | 1ce183e6 | mk4 |
| (1, D*) | `ev/levelV_s1_4_-1.1_vq_dDK_WPF.json` | 2741e623 | record of the dump run |
| (1, D*) | `ev/sgdump2_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz` | 4361f44b | dump |
| (1, D*) | `ev/sgdump2_s1_-1.1_mu1e-06_t0.1_0.1_sb0.001_th0.75_x0.65_s1.npz` | 886e5a07 | dump |
| (1, D*) | `ev/wpfdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz` | abdb36f2 | dump |
| (1, D*) | `ev/wpfdump_s1_-1.1_mu1e-06_t0.1_0.1_sb0.001_th0.75_x0.65_s1.npz` | b336c9f3 | dump |
| (1, D*) | `out/val_s1_S.json` | 1fe31a7b | validate |
| (1, D*) | `out/selftest_s1_S.json` | bdd7d454 | selftest T1–T7 |
| (1, D*) | `out/bnbw_s1_S_tau_tol0.0001_L18_argmin.json` | 1d977b39 | bnbw |
| (1, D*) | `out/bnbw_s1_S_tau_tol0.001_L14_argmin.json` | aed1eb4f | bnbw |
| (1, D*) | `out/bnbw_s1_S_uv_tol0.001_L14_argmin.json` | 550f8836 | bnbw |
| (1, D*) | `out/q3_wpfrun_s1_S.json` | 70545ad4 | wpfrun, three query levels |
| (1, D*) | `out/wpfrun_s1_S.json` | f75f810c | wpfrun, six query levels |
| (1, D*) | `out/q3_prov4_s1_S.md` | f913d71a | prov4, three levels |
| (1, D*) | `out/prov4_s1_S.md` | 27a6f1c0 | prov4, six levels |
| (1, D*) | `out/sec4_s1_S.md` | 9cbc5cd0 | mk4 |
| (2, D*) | `ev/levelV_s2_4_-1.1_vq_dDK_WPF.json` | 29d7223e | record of the dump run |
| (2, D*) | `ev/sgdump2_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1.npz` | e23c67fd | dump |
| (2, D*) | `ev/sgdump2_s2_-1.1_mu3e-06_t0.03_0.03_sb0.0001_th0.875_x0.45_s1.npz` | 1536bc12 | dump |
| (2, D*) | `ev/wpfdump_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1.npz` | c3c783fd | dump |
| (2, D*) | `ev/wpfdump_s2_-1.1_mu3e-06_t0.03_0.03_sb0.0001_th0.875_x0.45_s1.npz` | a4cd540c | dump |
| (2, D*) | `out/val_s2_S.json` | 2fbda88e | validate |
| (2, D*) | `out/selftest_s2_S.json` | f50b3952 | selftest T1–T7 |
| (2, D*) | `out/bnbw_s2_S_tau_tol0.0001_L18_argmin.json` | c04fd30b | bnbw |
| (2, D*) | `out/bnbw_s2_S_tau_tol0.001_L14_argmin.json` | 6d345f63 | bnbw |
| (2, D*) | `out/bnbw_s2_S_uv_tol0.001_L14_argmin.json` | 5fbcc298 | bnbw |
| (2, D*) | `out/wpfrun_s2_S.json` | 38483f38 | wpfrun, six query levels |
| (2, D*) | `out/prov4_s2_S.md` | 075a42f9 | prov4 |
| (2, D*) | `out/sec4_s2_S.md` | 52c7acce | mk4 |
| notes | `NOTES.md` | 9d832f96 | working notes (md5 taken last; not edited after) |
