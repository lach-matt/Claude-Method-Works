# R-WPF: review of WPF (work package F at index ℵ, the recovery and W on stub letters)

Reader R-WPF, 2026-12-11, branch ccr-af9edcf6-9a60sz at HEAD 54ce786a. Report under review: `notes/reports/WPF.md`
(md5 8117a7a4, 1,478 lines), with the interim reports, WPF's code and outputs in `S/wpf/`, PORT-B's report and review,
COMB27's evaluator `S/comb27/levelM_dz.py` (md5 38c26247) and records, and `chapters/87-ten-l5.md` (md5 134adfed). No
repository file was edited and nothing was committed. All my work is in `S/rwpf/`; WPF's directory was only read.

## Verdict

@@VERDICT@@

## Findings

@@FINDINGS@@

## 1. Transcription (check 1)

`wpf.py` was read in full against the chapter, symbol by symbol, at every line WPF cites in §1 of the report: ϖ₁ (5794),
ϖ′ (6523–6524), α^(j,ν′) (5644), α^(j,ν′,ℵ) with a_∅^ℵ = 0 (11884–11891), the bound by ℳ^ℵ (11897–11901), the family
bound (11909–11916, both forms, the smaller taken), 𝔨_♯ and 𝔨_tr² (6627, 8473), K_rec^r (8486–8487), the k₁ family
(5645, 6661, 6865, 8544), 𝔩^Θ (10890–10892), 𝔵^Π and 𝔩^Π (10830–10835), C₁^Π with min(𝔟_o, 𝔟_Π) (10874–10884), the Ω
family (11227–11232), 𝔨_rec^r (8683, with 𝔥 = 𝔰₁^v, 8676–8677), 𝔞_o and 𝔞_i at ℵ (5832, 11966), and the index-ℵ
constants and closing (11959–11992). Every formula matches. The hand-over citations 11884, 11886, 11888, 11891, 11897,
11901, 11909–11910, 11912, 11914–11916 are the right lines.

The entry factor. The chain in the chapter is 2 max(2C_S, C₁, 𝔨_rec) (6415) → 1/(1 − 𝔵) in front of the maxima defining
C_P^v (lem:tl5-hfy-abs, 6581) → 𝔵^z for 𝔵 (6702) → for N = 4, (1 − 𝔵^ψ_q)⁻¹ in place of (1 − 𝔵^z)⁻¹ (9404–9405,
9522–9523, def:tl5-hfpsi-constants 9566–9568), with 𝔰₁ for 𝔰₁^v at Θ (9824–9827). 𝔵^Π = 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) (10830)
enters only the numerators of 𝔩_D^Π, 𝔩_J^Π and 𝔩^(Ω,∂). So the text's factor at index ℵ is (1 − 𝔵^ψ_q)⁻¹, as WPF says,
and PORT-B's (1 − 𝔵^Π_q)⁻¹ is larger and valid. `wpf.entry` computes one_minus_inv(xq)·max(C_P⁰, C₁, 𝔨_rec) with
1/[1 − xq.hi, 1 − xq.lo] rounded outward; `wpfrun.EntryAleph.terms2` forms the same with i1q = 1/rdn(1 − 𝔵^ψ_q) and
rounds the product up. The trace table in report §1.1 skips the 6581 and 6702 steps (finding n1).

W. 𝔰_*^c[𝔜] is 𝔰_*^l with 𝔜/2 for A_l (7790–7794), so W = sup over D^κ of μ⁻²e^(φ/2)·entry, and `bnbw.py` and
`wpfrun.py` both take that sup with φ = Φ_o(τ₁) + Φ_i(τ₂).

The interval class (`slabg.IV`) steps one ulp outward after every +, ×, /, √ and square; √ and square of intervals that
straddle 0 are handled; division asserts a positive denominator. That is what §2.1 says.

**𝔤₁.** The text's 𝔤₁ is 1 + 2𝔰_♭ (5623), and 𝔰_♭ is the case's (the evaluator's s_b, in the dump names): 3·10⁻⁴,
10⁻⁴, 10⁻³ and 10⁻⁴ at (1, D_A), (2, D_A), (1, D*), (2, D*) (`wprov.CASES`). `wpfrun.py` line 274 (and `wpfnodes.py`
line 27) pass `sflat = 3e-4` to PORT-B's `EntryP0` in every case, and `entry_p0.py` line 26 sets g1 = (1 + 2 sflat)(1 +
2u) from it. So the proved run's 𝔤₁ is 1.0006 everywhere: larger than the text's at the two seed-2 cases (valid), and
**smaller than the text's 1.002 at (1, D*)**, where the 𝔤₁C_S^(h,Ω) branch of C_P⁰ is then not an upper bound of the
text's. The report says "the text's 𝔤₁ = 1.0006" in all four cases (lines 683, 862, 1034, 1228), true at (1, D_A) only.
Measured effect: finding M1 and §5.

The bnbw route uses the evaluator's x_CP0v, which is T_CP0S·max(G1X·C_S^h, C_S^f) with T_CP0S = 1 and G1X = 1.02 at
every node (checked: relative difference 0). 1.02 ≥ 1 + 2𝔰_♭ in all four cases, so there it is valid and larger. I ran
`bnbw.py` with the text's 𝔤₁ in its place (`chk/bnbw_txt.py`, the module imported unaltered and only its C_P⁰ input
replaced): U is unchanged to the last digit at (1, D_A) and (1, D*), because 𝔨_rec leads at the supremum. With the leaf's
𝔰₁ in place of HMAX as 𝔥 in 𝔨_rec^r as well, U moves by −1.6·10⁻¹² decades at (1, D_A) (at (1, D*) the two are equal).
The stub's "text W" also carries the evaluator's C₁ arrays (𝔵^Π = 𝔵^ψ + HMAX), which I did not replace; the leaf table
bounds that difference by 3.6·10⁻⁴ relative in the 𝔩's.

**qm_.** levelM_dz 806 forms CSH = C2(RK(r), 1, 1) at J2MAX 80,000; with the default DON, RK(r) = 0 (730–732), so q₂ =
q₃ = (C2(0, μ⁻², μ⁻¹)/C2(0, 1, 1))^(1/2) (808–812), YQ returns qm = max(q₂, q₃) (830–835), and lsupW = LSUP + ln qm_
(2557). That is WPF's reading in §4.1a. The line WPF cites for CSH, 807, is FR (finding n2). PORT-B's log for (1, D*)
prints C_(E,0)(𝔶)² at 𝔶 = (10¹², 10⁶) = (μ⁻², μ⁻¹); its ratio to C2(0, 1, 1) = 0.0872507 is 0.022947², the dump's qm_,
so the two normalisations differ by exactly qm_ as WPF says. @@QM@@

## 2. Providers (check 2)

The three stubs read the evaluator's arrays and are labelled FLOAT:
- `wprov.NodeStub`: degenerate intervals two steps wide; readings Λ_k = Lk[k], 𝒜^Ξ_(ij′) = al[i][j′], a_C^ℵ =
  al[|C|][|C|]/√7, a_∅^ℵ = 0, ℳ^ℵ = max_i al[i][i]/(i√7), 𝔵^ψ = x·R22, 𝔵^ψ_q = 1 − 1/fx, as §2.2 lists.
- `wprov.grid_provider`: SLAB-G's GridFloatProvider; per (u, v) cell the multilinear interpolant's range, exact at the
  corners, clamped beyond the last node.
- `wpfrun.ChartStub`: per PORT-B chart cell the max and min over the evaluator's grid block that contains the cell.

The stub and a proved provider enter the same formulas. `aleph_providers` wraps every stub quantity as
`entry_pi2.Provider(name, 'FLOAT', source, cells=…)` or `scalar=(s, s)`, which is the class PORT-B's own providers use;
`EntryPi` sets its status to PROVED only if every provider is PROVED (entry_pi2.py 171–172), so with any FLOAT input the
whole run is FLOAT. Every wpfrun output carries `status: "FLOAT (aleph letters through the stub; letter-free parts
PROVED as PORT-B)"`, and the report never calls a W a bound on the text's W (§4.5, §6). **No FLOAT quantity is labelled
PROVED.**

The stub map check means what it says, and no more. It picks 200 random nodes, makes each a degenerate chart box, and
asks the `alphaA` provider for it; the answer equals the node's α^ℵ in both ends. That tests the chart mapping (t, σ, x)
↔ (u, v, x) and the block lookup for one of the four cell providers at zero-width cells; it does not test the other
three (they share the reader and the mapping) or cells of positive width. `ChartStub._rng` widens each cell by a
tolerance 10⁻⁹(1 + max|grid|) before locating its block; a cell edge within that distance on the far side of a node
loses the node beyond it (finding n4; FLOAT, negligible).

## 3. Branch and bound (check 3)

`bnbw.py` was read in full.
- **Cells.** `slabg.grid_cells` on the evaluator's (u, v) grid, extended to u* and v*, each clipped exactly (Fractions)
  to D^κ = {τ₁ ≤ u*, τ₂ ≤ v*}; children are the four quarters, clipped again, so the leaves cover D^κ at every level.
- **Upper end.** Per cell: the provider's enclosures (corner-exact for the interpolant on a sub-rectangle of one grid
  cell), the entry formula (nondecreasing in them), 𝔨_rec^r as the least over the υ subset taken with IV(min lo, min
  hi), whose upper end is a valid upper bound of the least, then the maximum over the x nodes, times φ⁺ = the exact
  supremum of φ over the cell's (τ₁, τ₂) range clipped to (u*, v*), exp(φ⁺/2)(1 + 4u), μ⁻² rounded up twice and a
  factor 1 + 2⁻⁵⁰. That is an upper bound of the stub's function over the cell. In mode uv φ is taken at the cell's upper
  corner, which is valid and looser.
- **Lower end.** L is the largest of the function's values at grid nodes inside D^κ and at the vertices of the clipped
  polygons (membership tested exactly at the binary64 point). φ is rounded down there, the entry's lower end is used,
  but the last two products pdn·e^(φ/2)·E are rounded to nearest, so L can exceed the attained value by about two ulps
  (finding n3). With slacks of 7·10⁻⁵ to 10⁻⁴ decades this changes nothing.
- **Slack.** U ≥ sup ≥ L, so U/L − 1 bounds the distance of both ends from the supremum. True.
- **The D_A band.** The evaluator's u grid ends at −2.0228 (24 nodes, `chk/argmax_out.py`), and D^κ reaches u = −2 − κ′(v
  − ½) ≤ −2, so cells with u ∈ (−2.0228, −2] are read from the clamp; the same clamped function gives both U and L, so
  [L, U] brackets the supremum of the clamped stub. At (1, D_A) the supremum vertex (−2.02799, 3.29916) is inside the grid;
  at (2, D_A) it is in the band, as §4.2 and §6 item 7 say. In D* the grid is u ∈ [−10, −1.1], v ∈ [0.5, 3.5] and D^κ
  lies inside it.

The stub's W is a supremum over D^κ in (u, v) and a maximum over the evaluator's x nodes, as §2.2–2.3 say.

## 4. Reruns: validate and bnbw at (1, D_A) and (1, D*) (check 4)

From a copy of WPF's code (`S/rwpf/code`, md5s equal to report §7; `ev/` linked read-only to WPF's dumps, `out/` new;
`run.sh` is WPF's `run_case2.sh` with only the directory changed). Every job ran alone, nice 19, one thread, after a
free-memory check above 4,000 MB.

| run | result against WPF's output | CPU s | peak RSS |
|---|---|---|---|
| validate (1, D_A) | every key equal except cpu_s | 0.8 | 171 MB |
| selftest T1–T7 (1, D_A) | every key equal | @@STCPU@@ | @@STRSS@@ |
| bnbw tau 10⁻⁴, tau 10⁻³, uv 10⁻³ (1, D_A) | every key equal except CPU and RSS | 1.5 each | 192 MB |
| validate (1, D*) | every key equal except cpu_s | 1.9 | 309 MB |
| bnbw tau 10⁻⁴, tau 10⁻³, uv 10⁻³ (1, D*) | every key equal except CPU and RSS | 3.0–3.4 | 413 MB |

What the reruns confirm:
- **Leaves.** Over every row the report marks "none (rounding)", the largest |log10 ratio| is 2.1·10⁻¹⁵ (K_rec^r), that
  is 4.9·10⁻¹⁵ relative, in both cases: the "5·10⁻¹⁵" holds.
- **𝔨_rec and W at the nodes.** 𝔨_rec^r equals r18_obj and x_krec to 9·10⁻¹⁶; the node maximum of ln(μ⁻²e^(φ/2)E) equals
  w_LSUP with difference 0.0 in both cases (log10 W = 12.686358250103074 and 19.628511154561053).
- **The three-term split, recomputed from the reruns:**

  | case | τ against uv | continuous against inside nodes | inside against all nodes | total | report |
  |---|---|---|---|---|---|
  | (1, D_A) | +0.062587 | +0.096521 | −0.109176 | +0.049932 | +0.0626, +0.0965, −0.1092; +0.0499 |
  | (1, D*) | +0.779314 | +0.026626 | −0.866175 | −0.060235 | +0.7793, +0.0266, −0.8662; −0.0602 |

  From WPF's own outputs the other two cases give +0.064941, +0.002053, 0, +0.066994 and +0.358549, +0.085966,
  −0.440934, +0.003581, also as reported.
- **The record's maximum is outside D^κ in D*** (`chk/argmax_out.py`, exact τ): at (1, D*) the maximising node is (u, v)
  = (−1.1, 3.5), τ₁ = −1.07 > u* and τ₂ = 3.589 > v*; at (2, D*) it is (−1.1, 2.6339), τ₁ = −1.0787 > u*. 111 and 106
  nodes outside D^κ exceed the inside maximum. (At (1, D_A) the maximising node (−2.0228, 3.5) is outside too, τ₁ =
  −1.9928.) The text's W is over D^κ only: every bnbw cell is clipped to D^κ, φ⁺ is clipped to (u*, v*), and L's points
  are tested for membership.

## 5. The run with the proved letter-free parts (check 5)

@@WPFRUN@@

**The query.** WPF's statements about convergence are right, recomputed from the query levels: in D_A the last falls are
0.024 and 0.0094 decades; at (1, D*) levels 0 and 1 are unbounded and the four finite falls are 0.1075, 0.0403, 0.0178,
0.0184; at (2, D*) they are 0.0550, 0.0160, 0.0179, 0.0359, 0.0246. §6 item 6 calls the (2, D*) steps "0.02–0.04"; they
are 0.016–0.036 after the first (finding n6). The proved W is an upper bound over PORT-B's leaves: the 8³ start grid
covers the chart's t-range for u ∈ [−10, u*], σ, x ∈ [−1, 1]; cells that cannot meet D^κ are dropped by `Domain.flags`;
a bisected cell is replaced by its eight children; φ is the supremum over each cell's τ range; and no lower bound was
computed, as the report says.

**Labels.** Every number in §4.1a–4.4a is labelled "proved letter-free parts" with FLOAT letters, and §6 opens with
"Nothing in §4 is a bound on the text's W". That is honest.

## 6. Selftests (check 6)

`selftest.py --dump 1 A --bnb 1 A` rerun: every key equal to WPF's `out/selftest_s1_A.json`. T1–T5 true with every
control caught; T6 ten of ten caught with the same deviations (3.4·10⁻⁶ to 1.18 decades against tolerances of 4·10⁻¹⁶
to 2·10⁻¹⁵); T7 all upper, the control at U/L* = 0.854. From WPF's outputs the T7 control is narrowest at (2, D_A),
U/L* = 0.9962, and the smallest T6 deviation is 9.3·10⁻⁷ at (1, D*), as the summary says.

Are the mutants caught for the right reason?
- ϖ′ 36 → 35, K_rec^r 3𝔨_tr⁴ → 2𝔨_tr⁴, 𝔩_J^Θ 43n → 42n, 𝔨_rec μ^(1/2) → μ on 𝔷₁, the entry 𝔵_q → 𝔵_q², a_C^ℵ al/√7 →
  al/√6 (through k₁^p with the text's α^ℵ), the family (r/2)^(1/2) → r^(1/2), the C₁ bracket min → max and 𝔞_o with 𝔣₁ for
  𝔣₀: each moves its own row against an array the evaluator computed itself. Right reason.
- k₁^p without (1 − 𝔰₁)⁻¹ is measured on `F5_k1p_mu_N-1`, whose α input is alk_ev = (K1M − KSK(1 + s·DZP) − s·RS)/FA,
  recovered from the evaluator's K1M by validate.py's own algebra (line 49). The row therefore compares `wpf.k1_p` with
  validate's inversion of the same formula: a mutant that differs from the inversion is caught, but an error shared by
  both would pass. The same row with the text's α^ℵ (`F5_k1p_mu_N-1_textalpha`, line 79) is independent of the
  inversion and agrees to 1.2·10⁻¹⁵; the control should run there. Likewise `F5_k1r_mu_N-1` (line 81–83) compares
  `wpf.k1_r` with kp_ev = K1M − KSK(1 + s·DZP) + KRR(1 + s·DZP), a quantity WPF built from K1M; the report's table lists
  both rows as reproducing the evaluator (finding m1).

Not covered by any test:
- by T6: 𝔩^Π and 𝔩^(∂′) (their rows carry the 𝔵^Π difference, so a mutant would have to beat 3.5·10⁻⁴), 𝔩^Ω, k₁^r beyond
  the reconstructed row, k₁^s, k₁^z and k₁^(j,μ) (no evaluator counterpart, §6 item 8), ϖ₁, the plain α, the second
  family form (11916), 𝔞_i, 𝔣₂^o and 𝔣₂^i;
- the lower end of bnbw (T7 checks U against one L*, never that L is a value);
- anything in `wpfrun.py` beyond the stub map check: the per-case inputs passed to PORT-B (𝔰_♭, 𝔥, the υ rule), the
  ℵ-family patch of `ells` and the node stage. The 𝔰_♭ slip of M1 passed every test for that reason.

## 7. Hand-over list and costs (check 7)

**§2.5 against 11884–11901.** α^(j,ν′,ℵ) needs, for j ≤ N − 1 = 3, a_C^ℵ by length (3 numbers, or iℳ^ℵ in their place,
11897–11901) and ‖𝔄_CJ‖ for |J| < |C| ≤ 3, bounded by 𝒜^Ξ_(ij′) for (i, j′) = (1, 0), (2, 0), (2, 1), (3, 0), (3, 1),
(3, 2): 6 numbers. The family bound (11912) needs ℳ^ℵ and α^(<), which uses the same ‖𝔄_CK‖; the second form (11916)
needs α^(j,μ,ℵ). So 7 numbers per cell (ℳ^ℵ and the six 𝒜^Ξ), 10 with the optional a_C^ℵ, and Λ₁, Λ₂ for ϖ₁ and ϖ′
(5794, 6523): 9 or 12. The other rows check: K_rec at 4219, 8479; max_Z|D̂Z| and max_Z|D̂²Z| at 5645 and 6661, used only
by k₁^(j,μ) and k₁^z; 𝔯₀ at 5645; 𝔵^ψ_q := 𝔵^ψ(ν) at 9510; the Θ substitutions at 9826. The corrected count of 2026-12-11
is right.

**Costs (§5).** The CPU, wall and RSS figures are the logs' RUSAGE lines; the tally for 2026-12-11 (dumps 586.3, validate
4.6, selftest 86.4, bnbw 23.2, wpfrun 690.9, wpfnodes 145.9) is 1,537 s, "about 1,540". My reruns cost: @@COSTS@@

## 8. Smaller points

- The summary (line 82) and §4.5 give the proved-parts rise at (2, D*) as +0.86 decades; it is 15.343142 − 14.488177 =
  0.854965, which is +0.85 at two places (+0.8550 in the table is right) (finding n5).
- F7's C₁ bracket is evaluated with ℓ_γ = 0 (validate.py and PORT-B's `bracket_C1`), which is the text's value when the
  forms are constant per face (9165, 9231); the report's F7 rows do not say so (finding n7).
- `wpfrun.py` reports W from the L2 reading of 𝔨_dir^Λ (the 𝔲₁ rule rescanned), which is the larger of PORT-B's two valid
  readings at every case (at (1, D_A) 11.928498 against 11.926932 for L). Both are upper bounds; taking L2 is a choice,
  not an error.

## 9. Files

@@FILES@@
