# WP-AX: WPF's couplings at index ℵ, enclosed per cell for the jets pass's store

Builder report. Text: `chapters/87-ten-l5.md` (md5 134adfed), branch ccr-af9edcf6-9a60sz at 5de80777. Everything written
here lives under S/wpax/ (S = the scratchpad); this report is S/reader/reports/WP-AX.md. No repository file was edited,
no other agent's directory was written, and nothing ran against S/wpdp/runs/p1A. Labels: PROVED (with the inputs it is
proved about), computed (exact or interval arithmetic run here), FLOAT (floating point, not a bound), estimated.

## 0. Summary

**What is enclosed, and how.** WPF reads seven numbers per cell at index ℵ: ℳ^ℵ and the six 𝒜^Ξ_(ij′), i ≤ 3, j′ < i
(WPF §2.5). They need ℳ′_(0,1,2), ℱ′_(0,1,2) and ℋ′_(0,1). The primes are maxima over single words, and they depend
on the torus phase (FLOAT: the per-word maxima move by up to 1.45 times with the phase at one node), so they cannot be
enclosed at phase 0 alone. The module `axmod.py` (function `A`) uses instead phase-invariant family norms that are
already enclosed and stored by two earlier modules, and proves:
- ℳ′_m ≤ 7^(1/2) ℳ_m, from the scalar form of ℛ^V (P-AX1, P-AX2), with ℳ_m from cplmod's `M_m`;
- ℋ′_m ≤ ℋ_m (P-AX3), from cplmod's `H_m`;
- ℱ′_m ≤ (ℱ^D_m² + ℱ^Y_m²)^(1/2) (P-AX4), from cpfmod's `FD_m`, `FY_m`;
- ℳ^ℵ ≤ ℳ_0 (P-AX5), 7^(1/2) tighter than the text's ℳ^ℵ ≤ ℳ′₀;
- 𝒜^Ξ_(jj′) by eq:tl5-hfxi-recursion from those upper ends, rounded upward (P-AX6);
- each child ∩ its parent (P-AX7).
All PROVED, at every point of the cell including the axis and every phase, given the two input enclosures (WP-CPL as
fixed by WP-Z, cplmod 2d86d7dd; WP-CPF, cpfmod 58dc59e4, under review).

**Validation (FLOAT).** An independent float (`axfloat.py`) computes the per-word maxima from the text at points, with
the supremum over the phase torus by a rotation model that agrees with a direct lie5 computation at another phase to
1.4·10⁻¹³. At 16 of the evaluator's own nodes (two at each case's W cell, one at v = ½, one at random), every Route A
bound is at least the true value: the ratio is 1.0000 to 3.31 (median 1.1–1.7 by quantity). On 28 store cells (the W
cells of all four cases and of W-L2, a v = ½ chain, an x sweep and the axis, levels 0 to 5) every one of 31 cell
enclosures contains the float at all 40 points (closest 1.0012). At the (1, D_A) W cell the largest off-diagonal 𝒜^Ξ is
387, 12.6, 2.3, 1.9, 1.9, 1.9 times the true value at levels 0 to 5, and ℳ^ℵ 1.40, 1.14, 1.02, 1.02, 1.02, 1.01: from
level 2–3 on, the width is Route A's own, not the cell's (§3.3).

**The stub is not an upper bound, and that matters more than the enclosure width.** Against WPF's FLOAT stub (the
evaluator's `al` arrays):
- at the W cells of (1, D_A) and (1, D*) the true off-diagonal 𝒜^Ξ are 0.05–0.18 of the stub, so a proved value there
  can be up to 4–6 times wider than the point value before it reaches the stub;
- at the W cell of (2, D_A) the true ℳ^ℵ is **1.31 times the stub**, and Route A's off-diagonal 𝒜^Ξ 1.23–1.35 times;
- at (1, D*) the true ℳ^ℵ is 1.21–1.28 times the stub;
- at the v = ½ nodes the true 𝒜^Ξ_20, 𝒜^Ξ_31 are 2.6 (1, D_A), 3.7 (1, D*), 18.6 (2, D*) and **63–128 times** (2, D_A)
  the stub, and at a node at v = 3.5 the true 𝒜^Ξ_30 is 7.5 times it. WPF's stub ℱ′_1, ℱ′_2 fall below the true values
  there.
What that does to W, and what width W needs: §4.

**The precision W needs, and whether it is met (§4, FLOAT).** W was run on WP-Z's fixed tree with the stub's couplings
multiplied, uniformly and by each W cell's own enclosure-to-stub factors. W hardly depends on them: a factor 10 on every
off-diagonal 𝒜^Ξ moves (1, D_A)'s W by 0.046 decades, a factor 2 on ℳ^ℵ by 0.0006, and a_C^ℵ = 0 everywhere buys 0.0006.
Against W-L2's (1, D_A) margins (smallest 0.2138 decades; nearest pin 0.0016 above its rounding step):
- **(1, D_A) at level 0**, where K₃ probably leaves the W region, moves W by 0.0075 (WPF's W cell) to 0.027 (W-L2's rc7
  cell's factors) decades: inside the margin, not below the pin step. **One more level** (half-width 2⁻⁵) at the cells
  that decide W gives 0.0001: met.
- (2, D_A): 0.014 at level 0, 0.0001 at level 3. The D* cases need level 3 at their W cells: (2, D*) moves by 0.254
  decades at level 0 and 0.0001 at level 3, (1, D*) by 0.0013 at level 3.
- No upper bound leaves W-L2's sixth decimal unchanged, because the stub's ℳ^ℵ is itself 1.05–1.31 times too small.
Refining one level-0 cell one level costs about 416–472 CPU-s (letters, coupling, ℱ and `ax` addqs; estimated): a few
dozen W-deciding cells are affordable, all 2,880 (330–380 CPU-hours) are not.

**Module, costs, placement.** `axmod.py` md5 995444fe66510aab0f526104f014d42d (function `A`, with `axmem.py` 5c565352),
checker `axcheck.py` 68140042, selftest `axself.py` 5aef7eda (6 of 6, every control caught). On the pilot copies (tB2
with production ĝ, s1f, s2f, s1xf with a refined level) the checker finds 0 problems on all four and the store's verify
on the three it can read (s1xf's hand-made level-1 plan stops verify), and eleven refusals leave the store
byte-identical. `ax` costs about 0.0015 CPU-s per cell in a 52 MB process, and about 21.5 KB per 32-cell chunk (p1A
level 0: a few CPU-s, 1.9–2.5 MB); its inputs cost 12.7–14.8 (`cpl`) and 21.7–23.3 (`cpf`) CPU-s per cell. On the long
run it goes **after the coupling addq and WP-CPF's ℱ addq (with `WPCPF_MMAX=2`), before WP-L4's install**, in the same
window after DONE.json (§8). What is left: §9.
## 1. Inventory

A cell is a (t, σ, x) box of WP-D's grid times the whole torus T² of phases (WP-CPL §1). None of the quantities below
reads the weights z, z̲: they are built from ĝ, its Christoffel symbols and curvature, the frame, the seven fields Γ and
their first and second covariant derivatives. So WP-Z's seedr does not enter.

| quantity | text (87) | operator, family, norm | jets, order | WPF reads it? | proved elsewhere? |
|---|---|---|---|---|---|
| ℳ′_m, m = 0, 1, 2 | def:tl5-hfxi-terms 10069–10072 | largest over the 5·7^m real words K of length m+1 of Σ_(Z∈Γ) ‖v_Z ↦ 𝔭²_K·ℛ^V v‖, v_Z normed by \|v_Z\| (Euclidean frame norm) | π^Z and its Lie derivatives along K (order m+1 in the fields, 2-jet of ĝ), \|T\|, c^ab_j | through 𝒜^Ξ only | no; bounded here by √7 ℳ_m, ℳ_m enclosed by WP-CPL |
| ℋ′_m, m = 0, 1 (2 not needed) | same | largest over K of ‖L ↦ 𝔭²_K·ℛ^L L‖ = \|π_K^(11)\| | as ℳ′ | through 𝒜^Ξ only | no; ≤ ℋ_m (WP-CPL) |
| ℱ′_m, m = 0, 1, 2 | same | largest over K of ‖(D, Y) ↦ 𝔭²_K·(ℛ^D D + ℛ^Y Y) + 𝔭¹_K·D + 𝔭⁰_K·Y‖, normed by (\|D\|² + \|Y\|²)^(1/2) | 𝔭¹_K, 𝔭⁰_K (Γ′[π], D̂Γ′, D𝓡̂[π]), ℛ^D, ℛ^Y (D̂Z, D̂²Z, 𝒞_(A1), 𝓡̂); order m+3 | through 𝒜^Ξ only | no; ≤ (ℱ^D_m² + ℱ_(m,0)²)^(1/2) (WP-CPF) |
| 𝒜^Ξ_(ij′), i ≤ 3, j′ < i (six) | eq:tl5-hfxi-recursion 10080; lem:tl5-hfxi-couplings (b) | Σ_(\|J\|=j′) ‖𝔄_IJ‖ ≤ 𝒜^Ξ_(ij′); the recursion in ℳ′_(0,1,2), ℱ′_(0,1,2), ℋ′_(0,1); "or any numbers at least as large" (10075) | from the primes | **yes**: α^(N−1,μ,ℵ), 𝔞_𝔄(B), 𝔞_𝔄(𝔚) (WPF §2.2) | no |
| 𝒜^Ξ_(ii), i ≤ 3 | same | = iℳ′_0 | from ℳ′_0 | only for plain α_𝔄 (WPF §2.5) | no |
| ℳ^ℵ | lem:tl5-hfaleph-level 11883–11888 | largest over Z′ ∈ Γ of ‖v ↦ 𝔭²_((Z′))·ℛ^V v‖ on the Euclidean family v = (v_Z) | single-letter words | **yes**: α^ℵ (through a_C^ℵ ≤ \|C\|ℳ^ℵ) and the first term of eq:tl5-hfaleph-family | no; ≤ ℳ_0 (WP-CPL) |
| a_C^ℵ, \|C\| = 1, 2, 3 | 11886–11890 | the norm of ξ ↦ Σ_(\|J\|=\|C\|) 𝔄_CJ ξ_J | 𝔭²_((Z_k)) and D_(Z(C∖k)) | optional: WPF uses \|C\|ℳ^ℵ if absent | no; ≤ \|C\|ℳ^ℵ, ≤ Σ_J‖𝔄_CJ‖ |
| 𝔯₀ | lem:tl5-hf-linfty 4488 | (8/3)‖𝓡̂‖ + √2‖𝒞_(·1)‖, operator norms on 𝒮_p (4221) | 2-jet of ĝ | **no**: only in k₁^(j,μ), not in the entry at index ℵ | no; 𝔯₀ ≤ √2 𝔯_♯ (87:6627, 8/3 ≤ 2√2), and PORT-B's sup tables carry 𝔯_♯ over a domain |
| max\|D̂Z\|, max\|D̂²Z\| | 4489 (k₁) | — | 2-jet of the fields | **no** (k₁ and k₁^z only) | DZ-FIX, DZ-FIX2 |

WPF reads 7 numbers per cell, ℳ^ℵ and the six 𝒜^Ξ_(ij′) with j′ < i (WPF §2.5). The primes are inputs of 𝒜^Ξ only; they
are written beside it so that a reader can recompute it.

**Build order and what the optional inputs buy.** Built first, because WPF reads them: ℳ^ℵ and the six 𝒜^Ξ_(ij′), with
the primes they need (ℳ′_(0,1,2), ℱ′_(0,1,2), ℋ′_(0,1)) and 𝒜^Ξ_(ii) beside them (free, from the same primes). The
optional ones, measured on W (§4, FLOAT): a_C^ℵ buys at most 0.00057 decades at (1, D_A) (W with a_C^ℵ = 0 everywhere);
𝒜^Ξ_(ii) buys nothing in W (it enters only the plain α); 𝔯₀ and max|D̂Z|, max|D̂²Z| buy nothing in W (k₁ only). None
of the optional ones is built as an enclosure; §9 says what would build them.

## 2. The enclosures and their proofs

A cell is a (t, σ, x) box of the store times the whole torus of phases. Every quantity below is an upper end valid at
every point of the cell, the axis x = ±1 and every phase included. The module reads two sidecars of the same chunk that
are already proved upper ends over the cell: cplmod's `M_m` and `H_m` (WP-CPL, as fixed by WP-Z, md5 2d86d7dd, confirmed
by R-WP-Z) and cpfmod's `FD_m` and `FY_m` (WP-CPF, md5 58dc59e4, under R-WP-CPF's review). It computes nothing from
jets itself. That is the route chosen (Route A below), and why it is chosen is in §2.1.

### 2.1 Why the per-word maxima are not enclosed directly (Route B), and what Route A costs

ℳ′_m, ℋ′_m, ℱ′_m and ℳ^ℵ are maxima over single words (and, for ℳ′, a sum over single fields). The torus T² acts on
span(K₁₃, K₁₄, K₂₃, K₂₄) by O(α, β) = R(α) ⊗ R(β) (lie5's field tables), and a word at the rotated point has the maps of
the rotated word at the first point. The Euclidean family norms are invariant under that (WP-CPL P1); a single word's
norm is not. FLOAT, at the 16 nodes of §3.2: the supremum over the phase exceeds the phase-0 value by up to 1.45 times
(ℳ′_1), and ℋ′_m changes with the phase as well (0.0817 at phase 0 against 0.0613 at α = β = π/6 at one node). An
enclosure of a per-word maximum must therefore hold over the whole torus. The direct route (B) would enclose every word
on the cell with TMK, rotate over the torus (a trigonometric polynomial of degree m+1 in each angle, period π) and bound
its supremum by a grid with a Bernstein or derivative remainder. It is possible but costs at least WP-CPF's per-word
work (12–23 CPU-s per cell at m ≤ 2) again, plus the phase remainder.

Route A instead bounds each per-word maximum by phase-invariant family norms that are already enclosed and stored. What
it gives away at points, FLOAT, over the 16 nodes (the ratio Route A / true phase supremum):

| quantity | min | median | max |
|---|---|---|---|
| ℳ′_0, ℳ′_1, ℳ′_2 (7^(1/2) ℳ_m) | 1.086, 1.164, 1.131 | 1.23, 1.53, 1.73 | 2.14, 3.22, 3.31 |
| ℋ′_0, ℋ′_1 | 1.000, 1.000 | 1.06, 1.16 | 1.21, 1.86 |
| ℱ′_0, ℱ′_1, ℱ′_2 | 1.000, 1.000, 1.000 | 1.10, 1.15, 1.11 | 1.36, 1.74, 2.33 |
| ℳ^ℵ (ℳ_0) | 1.000 | 1.000 | 1.18 |
| 𝒜^Ξ_10, _20, _21 | 1.000, 1.000, 1.000 | 1.10, 1.16, 1.17 | 1.36, 1.73, 2.05 |
| 𝒜^Ξ_30, _31, _32 | 1.000, 1.000, 1.000 | 1.12, 1.18, 1.21 | 2.21, 1.74, 2.41 |

A factor of at most 2.4 on the off-diagonal 𝒜^Ξ, and 1.18 on ℳ^ℵ, is small beside the cell widths of §3.3 and beside the
gap between the stub and the true value (§3.2). It costs nothing per cell (§6). Route B is therefore not built; §9 says
when it would be worth building.

### 2.2 The proofs

Notation. For one word K of length m + 1 write T_K for the map v ↦ 𝔭²_K·ℛ^V v, with v = (v_Z)_(Z∈Γ) normed by
(Σ_Z |v_Z|²)^(1/2), and T_(K,Z) for its restriction v_Z ↦ 𝔭²_K·ℛ^V v. WP-CPL's ℳ_m is the operator norm of
v ↦ (T_K v)_K into the family over the 5·7^m real words, Euclidean family norm; ℋ_m = (Σ_K (π_K^11)²)^(1/2); WP-CPF's
ℱ^D_m and ℱ^Y_m = ℱ_(m,0) are the norms of D ↦ (𝔭²_K ℛ^D D + 𝔭¹_K D)_K and Y ↦ (𝔭²_K ℛ^Y Y + 𝔭⁰_K Y)_K into the same
family.

**P-AX1. The scalar form of ℛ^V.** PROVED. Inputs: lem:tl5-hf-recovery (87:4216), WP-CPL P4.
By the recovery lemma ℛ^V enters D̂²Ψ only through D̂²Ψ(A, 0) = |T|⁻¹ v_T(F_A) (with the A = 0, 1 entries combined as
(π^00 + π^11) and 2π^01) and D̂²Ψ(A, 2+j) = Σ_ab c^ab_j v_ab(F_A). Contracting with π_K gives
𝔭²_K·ℛ^V v = Σ_(Z,A) w_(K,Z,A) v_Z(F_A), where every w is a real number and each v_Z(F_A) is an element of 𝒮_p. So
T_(K,Z) = w_(K,Z,·) ⊗ I, and with the Euclidean norm on (v_Z(F_A))_A,
‖T_(K,Z)‖ = |w_(K,Z)|,   ‖T_K‖² = Σ_Z |w_(K,Z)|²   (T_K T_K* = Σ_Z |w_(K,Z)|² I).
The second identity is where the scalar form is needed: for general blocks, Σ_Z ‖T_(K,Z)‖² only bounds ‖T_K‖² from
above, the wrong direction. The selftest (`scalar`) builds the recovery matrix slot by slot and checks the weights
against axfloat's, with a negative control that drops the exchange term.

**P-AX2. ℳ′_m ≤ 7^(1/2) ℳ_m ≤ `Mp_m`.** PROVED. Inputs: P-AX1, def:tl5-hfxi-terms (87:10069), lem:tl5-hfxi-couplings
(c), WP-CPL P1 (phase), P2 (axis), P5, P7 (the cell enclosure of ℳ_m, as fixed by WP-Z).
At a point, for each word K, by Cauchy–Schwarz over the seven fields and P-AX1,
Σ_Z ‖T_(K,Z)‖ ≤ 7^(1/2) (Σ_Z |w_(K,Z)|²)^(1/2) = 7^(1/2) ‖T_K‖ ≤ 7^(1/2) ℳ_m,
since one word's map is a block of the family's. The maximum over K is ℳ′_m. `M_m` is an upper end of ℳ_m at every
point of the (t, σ, x) box (WP-CPL), and ℳ_m is the same at every phase (WP-CPL P1), so the bound holds at every point
of the cell. The module writes `Mp_m` = up(SQ7 · `M_m`) with SQ7 = nextafter(√7 rounded, +∞) ≥ 7^(1/2) and up the next
double above the rounded product (≥ the exact product of two nonnegative doubles). NaN and +∞ are written as +∞.

**P-AX3. ℋ′_m ≤ ℋ_m ≤ `Hp_m`.** PROVED. Inputs: def:tl5-hfxi-terms, WP-CPL P1, P2, P7.
‖L ↦ 𝔭²_K·ℛ^L L‖ = |π_K^11| (ℛ^L is L times the identity), and max_K |π_K^11| ≤ (Σ_K (π_K^11)²)^(1/2) = ℋ_m.
`Hp_m` = `H_m` with no operation.

**P-AX4. ℱ′_m ≤ (ℱ^D_m² + ℱ^Y_m²)^(1/2) ≤ `Fp_m`.** PROVED. Inputs: def:tl5-hfxi-terms (the norm (|D|² + |Y|²)^(1/2)),
WP-CPF P-F1 (phase, axis), P-F5–P-F8 (the cell enclosure).
For one word write F^D_K D = 𝔭²_K ℛ^D D + 𝔭¹_K D and F^Y_K Y = 𝔭²_K ℛ^Y Y + 𝔭⁰_K Y. Then
|F^D_K D + F^Y_K Y| ≤ ‖F^D_K‖ |D| + ‖F^Y_K‖ |Y| ≤ (‖F^D_K‖² + ‖F^Y_K‖²)^(1/2) (|D|² + |Y|²)^(1/2),
and ‖F^D_K‖ ≤ ℱ^D_m, ‖F^Y_K‖ ≤ ℱ^Y_m (one word is a block of the family). WP-CPF's `FD_m` and `FY_m` are upper ends of
ℱ^D_m and ℱ^Y_m at every point of the cell. `Fp_m` = up(up(√(up(up(FD²) + up(FY²)))): each square and the sum rounded
upward, the square root correctly rounded by IEEE and then raised two steps (one suffices).

**P-AX5. ℳ^ℵ ≤ ℳ_0 = `Maleph`.** PROVED. Inputs: lem:tl5-hfaleph-level (87:11883), P-AX1, WP-CPL.
ℳ^ℵ = max_(Z′∈Γ) ‖T_((Z′))‖ on the Euclidean family, and the one-letter words are the m = 0 family, so
ℳ^ℵ ≤ ℳ_0 ≤ `M_0`. This is 7^(1/2) tighter than the text's ℳ^ℵ ≤ ℳ′_0 used through P-AX2. WPF then forms
a_C^ℵ ≤ |C| ℳ^ℵ (lem:tl5-hfaleph-level).

**P-AX6. 𝒜^Ξ_(jj′) ≤ `A_j_jp`.** PROVED. Inputs: eq:tl5-hfxi-recursion (87:10080) with "or any numbers at least as
large" (10075), lem:tl5-hfxi-couplings (c), P-AX2–P-AX4.
The recursion 𝒜^Ξ_(jj′) = Σ_(m=0)^(j−1) C(j, m+1)(δ_(j′,j−m) ℳ′_m + δ_(j′,j−1−m) ℱ′_m + ℋ′_m 𝒜^Ξ_(j−1−m,j′)) has
nonnegative coefficients, so it is nondecreasing in every prime, and the lemma allows any numbers at least as large in
place of the primes. The module evaluates it from (`Mp`, `Fp`, `Hp`) with every addition and product rounded upward;
by induction on j each rounded value is at least the exact value of the recursion at the rounded inputs, hence at least
𝒜^Ξ at every point of the cell. For N = 4 it reads ℳ′_(0,1,2), ℱ′_(0,1,2), ℋ′_(0,1) (ℋ′_2 is written, not used):
A11 = M0, A10 = F0; A22 = 2M0, A21 = 2F0 + 2H0M0 + M1, A20 = 2H0F0 + F1; A33 = 3M0, A32 = 3F0 + 6H0M0 + 3M1,
A31 = 3H0A21 + 3F1 + 3H1M0 + M2, A30 = 3H0A20 + 3H1F0 + F2. The selftest (`rec`) checks the module's recursion against
this expansion in exact rationals, with a control that drops the ℋ′𝒜 term.

**P-AX7. Child ∩ parent and isotony.** PROVED. Inputs: wpd.py cmd_addq (levels walked in order; a child's box lies in
its parent's), P-AX2–P-AX6.
Each Q is written as `Q_raw` (from this chunk's two sidecars) and Q = min(`Q_raw`, the parent's Q). Both are upper ends
at every point of the child (the parent's at every point of the parent's cell, which contains the child), so their
minimum is. Q ≤ the parent's Q by construction. The parent sidecar is used only if its meta names this NAME, this
module's md5, the run's background and the parent chunk's current sha256.

## 3. Validation

### 3.1 The independent float

`S/wpax/code/axfloat.py` (md5 42c53f8c4035d83e93a3c4a145162167; FLOAT) computes at a point (t, σ, x), from the text:
- the ℛ^V weights of lem:tl5-hf-recovery written out here (D̂²Ψ(A, 0) = |T|⁻¹ v_T(F_A), D̂²Ψ(A, 2+j) = Σ_ab c^ab_j
  v_ab(F_A), the exchange D̂²Ψ(A, 1) = D̂²Ψ(1, A), and D̂²Ψ(1, 1) = L + D̂²Ψ(0, 0) − Σ_j D̂²Ψ(2+j, 2+j)), with c^ab_j
  the least-norm solution of Σ_ab c^ab_j g(K_ab, f_k) = δ_jk over all six K_ab (not the phase-0 diagonal form the
  enclosure uses);
- for every real word K of length m + 1 ≤ 3: Σ_Z |w_(K,Z)| (ℳ′), |π_K^11| (ℋ′), and the largest singular value of the
  15 × 90 matrix of (D, Y) ↦ 𝔭²_K(ℛ^D D + ℛ^Y Y) + 𝔭¹_K D + 𝔭⁰_K Y (ℱ′), in orthonormal coordinates;
- the maxima over K, at phase 0 and over the torus: a word at the rotated point has the maps of the rotated word at the
  first point, multilinearly in the letters (and in the Z slot of ℛ^V), so the per-word data at phase 0 are rotated by
  O(α, β) = R(α) ⊗ R(β) on (K₁₃, K₁₄, K₂₃, K₂₄); the supremum is taken on a 12 × 12 (8 × 8 in §3.3) grid of [0, π)² with
  two local refinements;
- the family norms ℳ_m, ℋ_m, ℱ^D_m, ℱ^Y_m at the point, Route A at the point, and 𝒜^Ξ by the recursion from the true
  phase suprema;
- 𝔯₀ = (8/3)‖𝓡̂‖ + √2‖𝒞_(·1)‖ (not read by W; §1).

Arithmetic and route differ from the enclosures: plain float64 against TMK; RIG-S1's lie5 engine (exact trigonometric
polynomials on the half phase grid, jets in (u, v, x)) against che.py's jets on the cell; every word over the torus
against family norms at phase 0. It reuses WP-CPF's float `ffloat.py` (37a6b204, pinned) for 𝔭_K, ℛ^D and ℛ^Y; that is a
float, not WP-CPF's enclosure code, and none of it enters `axmod.py`.

**The rotation model, checked** (FLOAT): at (t, σ, x) = (−0.0387, 0.906, 0.84375), seed 1, the rotated per-word maxima at
α = β = π/6 against lie5 computed directly at that phase agree to 1.4·10⁻¹³, and the family norms to 4.5·10⁻¹⁴, while the
per-word maxima themselves move with the phase (ℳ′₀ 0.2206 → 0.2324, ℋ′₀ 0.0817 → 0.0613, ℋ′₂ 1.056 → 0.683). The
rotation taken the other way agrees too (1.8·10⁻¹⁴) at this point; the direction cannot matter for a supremum over the
whole torus. Cost 37 CPU-s and 245 MB for one point at m ≤ 2 with the check.

### 3.2 At the evaluator's nodes, against WPF's stub

`S/wpax/code/cmpax.py` (md5 deafc97c3167258347cc88ad75fd3d65) picks, per case, two nodes at the (t, σ) of WP-Z's W cell
(one at its x, one at a random x), one at v = ½ (σ = −1) and one at random, and compares the true values (axfloat, phase
supremum) and Route A at the point with the stub's `al` arrays there (`cmp/cmpax.jsonl`; 16 nodes, 35 CPU-s each).

FLOAT, every column a ratio to the stub at that node:

| case | node (i, j, k) | (t, σ, x) | v | true/stub, 𝒜^Ξ_10 _20 _21 _30 _31 _32 | Route A/stub, largest off-diagonal | ℳ^ℵ: true/stub, Route A/stub |
|---|---|---|---|---|---|---|
| (1, D_A) W | (23, 31, 12) | (-0.033, 0.906, 0.866) | 3.359 | 0.0832 0.143 0.0893 0.101 0.147 0.095 | 0.188 | 1.064, 1.064 |
| (1, D_A) W | (23, 31, 10) | (-0.033, 0.906, 0.588) | 3.359 | 0.0895 0.18 0.0962 0.124 0.183 0.103 | 0.273 | 1.054, 1.054 |
| (1, D_A) v12 | (23, 0, 4) | (-0.033, -1.000, -0.588) | 0.500 | 0.995 2.56 0.994 0.48 2.56 0.993 | 2.56 | 1.000, 1.000 |
| (1, D_A) rand | (5, 36, 2) | (-0.945, 1.000, -0.866) | 3.500 | 0.00784 0.517 0.0136 7.48 0.508 0.019 | 7.51 | 1.016, 1.016 |
| (2, D_A) W | (23, 29, 7) | (-0.033, 0.819, 0.000) | 3.229 | 0.327 0.685 0.331 0.85 0.688 0.335 | 1.23 | 1.311, 1.311 |
| (2, D_A) W | (23, 29, 6) | (-0.033, 0.819, -0.208) | 3.229 | 0.291 0.832 0.296 0.911 0.832 0.301 | 1.35 | 1.309, 1.309 |
| (2, D_A) v12 | (23, 0, 13) | (-0.033, -1.000, 0.951) | 0.500 | 0.975 63.4 0.974 128 60.6 0.973 | 128 | 1.000, 1.000 |
| (2, D_A) rand | (23, 10, 1) | (-0.033, -0.643, -0.951) | 1.036 | 0.504 0.181 0.51 0.676 0.185 0.515 | 0.712 | 1.008, 1.009 |
| (1, D*) W | (40, 33, 11) | (0.893, 0.966, 0.743) | 3.449 | 0.0495 0.117 0.0613 0.0934 0.124 0.0726 | 0.163 | 1.205, 1.260 |
| (1, D*) W | (40, 33, 10) | (0.893, 0.966, 0.588) | 3.449 | 0.0479 0.124 0.0604 0.112 0.13 0.0725 | 0.186 | 1.278, 1.311 |
| (1, D*) v12 | (40, 0, 4) | (0.893, -1.000, -0.588) | 0.500 | 0.997 3.73 0.997 1.47 3.73 0.996 | 3.74 | 1.000, 1.000 |
| (1, D*) rand | (11, 36, 2) | (-0.742, 1.000, -0.866) | 3.500 | 0.0131 0.262 0.0194 2.59 0.259 0.0254 | 2.6 | 1.025, 1.025 |
| (2, D*) W | (38, 32, 4) | (0.824, 0.940, -0.588) | 3.410 | 0.115 0.136 0.132 0.509 0.147 0.148 | 0.574 | 1.000, 1.182 |
| (2, D*) W | (38, 32, 6) | (0.824, 0.940, -0.208) | 3.410 | 0.0895 0.137 0.115 0.482 0.141 0.137 | 0.537 | 1.098, 1.099 |
| (2, D*) v12 | (38, 0, 13) | (0.824, -1.000, 0.951) | 0.500 | 0.996 18.6 0.996 7.33 18.4 0.995 | 18.6 | 1.000, 1.000 |
| (2, D*) rand | (46, 10, 1) | (0.998, -0.643, -0.951) | 1.036 | 0.425 0.287 0.431 0.837 0.29 0.437 | 0.909 | 1.007, 1.007 |

Every Route A bound is at least the true phase supremum at all 16 nodes (selftest `ineq`). Read against the stub:
- **At the W cells the stub's off-diagonal 𝒜^Ξ are pessimistic** for (1, D_A), (1, D*) and (2, D*): the true values are
  0.05–0.51 of the stub, Route A at the point 0.16–0.57. At (2, D_A) they are 0.29–0.91, and Route A reaches 1.23–1.35.
- **ℳ^ℵ is not**: the true ℳ^ℵ is 1.31 times the stub at (2, D_A)'s W cell, 1.21–1.28 at (1, D*)'s, 1.05–1.06 at
  (1, D_A)'s and 1.00–1.10 at (2, D*)'s. The stub reads ℳ^ℵ as max_i al[i][i]/(i√7), that is ℳ′₀/√7 of the evaluator's;
  the true per-letter maximum ℳ^ℵ is larger than that.
- **At v = ½ and at v = 3.5 the stub's ℱ′_1, ℱ′_2 are too small**: 𝒜^Ξ_20 = 2ℋ′₀ℱ′₀ + ℱ′₁ and 𝒜^Ξ_31, 𝒜^Ξ_30 (which
  carry ℱ′₁, ℱ′₂) are 2.6 to 128 times the stub while 𝒜^Ξ_10 = ℱ′₀ agrees to 0.3–2.5 %. §4 measures that at v = ½ this
  does not reach W.

### 3.3 The cell enclosures against the float, per level

`S/wpax/code/axval.py` (md5 732d9c92532be1c151ab74128b8216ca). `enc` computes the input enclosures on chosen cells with
the long run's own functions (cplmod 2d86d7dd's `cpl.cell_quantities`, `want=('M',)`, and cpfmod 58dc59e4's
`cpfp.cell_F`, TMK order 3, provisional ĝ, as on the pilots); `pts` forms Route A's upper ends from them with
`axmod.outputs` (the module's own function) and holds every one against `axfloat.py` at points inside the cell, phase
supremum on an 8 × 8 grid with two refinements. The cells (`val/wcells_s1.json` 63ed607c, `val/wcells_s2.json` 96c1e280)
are dyadic store cells, 28 in all:
- a chain at levels 0 to 5 around WPF's (1, D_A) W cell (it holds WP-Z's query cell where W is attained), and a chain at
  levels 0 to 5 at v = ½ (σ = −1, the edge where the stub fails, §3.2);
- level-0 cells across x at the W cell's (t, σ): x = −0.9375, −0.6875, −0.4375, +0.9375 (and 0.8125 in the chain);
- the two axis cells x ∈ [−1, −63/64] and [63/64, 1] at level 3;
- W-L2's two (1, D_A) W cells (WL2wpf, WL2rc7) and WPF's W cells of (1, D*), (2, D_A), (2, D*), each at levels 0 and 3.
Points: one at the W node or chain point, shared along each chain, and one corner 2⁻¹⁶ inside on the chains; 40 rows, 25
distinct points (`val/pts_s1.jsonl` 32e559cc, `val/pts_s2.jsonl` 4aa1aba0).

**Containment: every one of 31 quantities at all 40 rows** (computed enclosure ≥ FLOAT value). The closest are the
inputs at the finest levels, as they should be: ℱ^Y_1 at 1.0012 (W1A level 4), ℋ_0 1.004, ℳ_0 and ℳ^ℵ 1.006 (W1A
level 4). Among the outputs the closest are 𝒜^Ξ_10 to _32 at 1.020 and ℳ^ℵ at 1.006; the primes ℳ′_m never come
within 1.21 of the true value (the √7 of P-AX2).

**Widths** (enclosure over the true value at the cell's first point; FLOAT denominator):

| cell | level | ℳ^ℵ | off-diagonal 𝒜^Ξ: largest (entry) | smallest | ℱ^Y_2 (the widest input) |
|---|---|---|---|---|---|
| (1, D_A) W | 0 | 1.40 | 387 (_30) | 14.9 | 233 |
| | 1 | 1.14 | 12.6 (_30) | 1.89 | 7.45 |
| | 2 | 1.02 | 2.32 (_30) | 1.13 | 1.27 |
| | 3 | 1.02 | 1.91 (_30) | 1.11 | 1.02 |
| | 4 | 1.02 | 1.90 (_30) | 1.11 | 1.01 |
| | 5 | 1.01 | 1.89 (_30) | 1.10 | 1.01 |
| v = ½ | 0 | 13,000 | 146 (_30) | 31.7 | 108 |
| | 1 | 287 | 44.3 (_30) | 4.33 | 32.7 |
| | 2 | 14.8 | 15.7 (_30) | 2.09 | 11.6 |
| | 3 | 1.28 | 9.02 (_30) | 1.13 | 6.65 |
| | 4 | 1.05 | 1.95 (_30) | 1.03 | 1.43 |
| | 5 | 1.04 | 1.41 (_30) | 1.02 | 1.03 |
| x = −0.9375, −0.6875, −0.4375, +0.9375 | 0 | 2.55, 1.65, 1.49, 2.13 | 3,880, 732, 550, 1,590 (_30) | 36–130 | 395–2,830 |
| axis x = −1, +1 | 3 | 1.09, 1.09 | 5.07, 2.53 (_30) | 1.72, 1.18 | 3.92, 1.43 |
| W-L2's wpf, rc7 | 0 | 1.36, 2.14 | 357, 448 (_30) | 15.1, 17.9 | 243, 387 |
| | 3 | 1.03, 1.03 | 1.66 (_30), 2.37 (_20) | 1.12, 1.15 | 1.03, 1.03 |
| (2, D_A) W | 0 | 5.62 | 404 (_30) | 20.5 | 291 |
| | 3 | 1.02 | 1.43 (_30) | 1.10 | 1.02 |
| (1, D*) W | 0 | 2.14 | 291,000 (_30) | 781 | 232,000 |
| | 3 | 1.11 | 2.51 (_30) | 1.25 | 1.69 |
| (2, D*) W | 0 | 2.16 | 2,240 (_30) | 282 | 2,040 |
| | 3 | 1.21 | 1.99 (_20) | 1.17 | 1.05 |

How to read it:
- **From level 3 on, at the W cells, the width is Route A's and not the cell's**: the (1, D_A) chain settles at 1.9 for
  𝒜^Ξ_30 and 1.1–1.2 for the rest, which is what Route A gives at the point itself (§2.1), and the inputs are within 5 %
  at level 3 and 2 % at levels 4–5.
- **Level 0 is wide, and ℱ^Y_2 makes it so.** 𝒜^Ξ_30 carries ℱ′_2 directly, and the m = 2 family's enclosure at
  half-width 2⁻⁴ is 233 times the value at the W cell, up to 232,000 times at (1, D*)'s. At the W cell level 1 divides it
  by about 30 and level 2 by about 6; after that the cell width stops mattering.
- **v = ½ converges two levels later** (9.0 at level 3, 1.4 at level 5; ℱ^Y_2 108, 32.7, 11.6, 6.65, 1.43, 1.03), and
  ℳ^ℵ there is a small number (about 2·10⁻⁶) whose enclosure is 13,000 times too wide at level 0. W does not read v = ½
  (§4).
- **Near the axis level 0 is worse** (3,880 at x = −0.9375 against 387 at the W cell's x) and level 3 is fine (5.1 and
  2.5).
- Every figure is on the provisional background (seed 1, 2); production ĝ was not compared against a float, as for WP-D
  and WP-CPF (no package float exists on prodbg).

Costs of this validation (computed): `enc` 70.9 (cpl) and 458.3 (cpf) CPU-s for the 24 seed-1 cells, 18.8 and 98.4 for
the 4 seed-2 cells (VmHWM 0.20, 0.85, 0.17, 0.53 GB); `pts` 711 and 58 CPU-s (VmHWM 0.50, 0.27 GB), about 30 CPU-s a
point.

## 4. The precision W needs, and the width that meets it

### 4.1 How W was moved

`S/wpax/wpfx/` is a copy of WP-Z's fixed WPF tree (`S/wpz/wpf`, every file md5-identical except `wpfrun.py`). Its
`wpfrun.py` (e7192353 → **e04060403ed4ce890e2dd30b9deb053e**) differs only in `node_letters`, where the stub's three
inputs can be multiplied before any letter is formed:
- `WPAX_KM=k` multiplies ℳ^ℵ and a_C^ℵ by k;
- `WPAX_KA=k` multiplies the six off-diagonal 𝒜^Ξ_(ij′) by k;
- `WPAX_AC=0` sets a_C^ℵ to 0 (the most an enclosure of a_C^ℵ could buy; the stub's a_C^ℵ is exactly |C|ℳ^ℵ, so
  `WPAX_AC=iM` changes nothing, which was checked at the nodes);
- `WPAX_VWIN=v0,v1` confines both factors to the nodes with v in [v0, v1].
Each run is WPF's W on WP-Z's fixed files with WPF_NODES=0 (WPF §4.1a: the node stage never moves W) and WP-Z's query
setting, and every output records its factors (`res['wpax']`). The runs are FLOAT, like WP-Z's own W: the letters are
the stub's, multiplied. The unmultiplied W reproduces WP-Z's to 12 digits (the (2, D_A) run with the factor confined to
v = ½, below). Table: `python3 S/wpax/wpfx/tab.py`.

The runs (FLOAT; ΔW is log₁₀ W less WP-Z's, computed; every run 153–361 CPU-s and 427–623 MB, one at a time):

| case | factors on the stub | ΔW (decades) | W cell |
|---|---|---|---|
| (1, D_A) | ℳ^ℵ, a_C^ℵ × 2 everywhere | +0.000572 | unchanged |
| (1, D_A) | off-diagonal 𝒜^Ξ × 2 everywhere | +0.015108 | unchanged |
| (1, D_A) | off-diagonal 𝒜^Ξ × 10 everywhere | +0.046238 | unchanged |
| (1, D_A) | a_C^ℵ = 0 everywhere (a floor) | −0.000573 | unchanged |
| (2, D_A) | off-diagonal 𝒜^Ξ × 128 on the v = ½ row only (360 of 13,320 nodes) | 0.000000 (to 12 digits) | unchanged |
| (2, D_A) | ℳ^ℵ × 1.31, off-diagonal 𝒜^Ξ × 1.35 everywhere (Route A at the W node, §3.2) | +0.006111 | unchanged |
| (1, D_A) | the W cell's level-0 enclosure: ℳ^ℵ × 1.47; 𝒜^Ξ_10, _20, _21, _30, _31, _32 × 1.41, 6.68, 1.42, 38.7, 6.65, 1.42 | +0.007485 | unchanged |
| (1, D_A) | the W cell's level-1 enclosure: ℳ^ℵ × 1.20; 𝒜^Ξ_30 × 1.26 | +0.000115 | unchanged |
| (1, D_A) | W-L2's rc7 W cell at level 0, against the W node's stub: ℳ^ℵ × 2.45; × 2.52, 16.3, 2.55, 127, 16.3, 2.59 | +0.026754 | unchanged |
| (2, D_A) | the W cell's level-0 enclosure: ℳ^ℵ × 6.97; × 7.25, 45.0, 7.36, 362, 45.8, 7.48 | +0.013934 | unchanged |
| (2, D_A) | the W cell's level-3 enclosure: ℳ^ℵ × 1.26; 𝒜^Ξ_30 × 1.41 | +0.000101 | unchanged |
| (1, D*) | the W cell's level-3 enclosure: ℳ^ℵ × 1.54 | +0.001341 | unchanged |
| (2, D*) | the W cell's level-0 enclosure: ℳ^ℵ × 2.09; × 46.1, 242, 43.9, 1,161, 231, 41.9 | **+0.253938** | moves to x ∈ [−¼, −⅛] |
| (2, D*) | the W cell's level-3 enclosure: ℳ^ℵ × 1.32 | +0.000082 | unchanged |

An enclosure's factor is its upper end on the cell (§3.3, computed on the provisional background) over the stub at the
evaluator's W node inside that cell (§3.2), entry by entry, **floored at 1**: the enclosure is credited nowhere for lying
below the stub, and is assumed no further above the stub at other nodes than at the W cell. The second assumption is the
weak point (at the W cell's (t, σ), the level-0 enclosures are up to 15 times larger near the axis, §3.3) and is why
W-L2's rc7 cell was run as well. The (1, D*) level-0 factors (ℳ^ℵ × 2.66, 𝒜^Ξ_30 × 30,470, 𝒜^Ξ_20 × 1,448) were not run:
(2, D*)'s, smaller, already move W by a quarter of a decade.

### 4.2 What W needs

Who reads W, and how much room there is (all FLOAT, as recorded by others):
- W-L2's joint run reads W at (1, D_A) through R-WPH's H. In the rows bound by s_*, ϱ, f and the margin fall one for one
  with log₁₀ W (WP-Z §5.5). The smallest margin is **0.2138** decades with R-PHI-C's allowance (WPE's depth-2 rates at
  the rule row; 0.4138 on the evaluator's rates); the nearest pin lies **0.0016** decades above its rounding step
  (WP-Z §5.5); W-L2 rounds W up at the sixth decimal (W-L2 §0).
- W-L2's W reads the same couplings through the same stub (WPF's ChartStub, W-L2 §1), so the factor hooks act on it the
  same way; its own sensitivity, at its own leaf and rates, was not run here. No margin is recorded for (2, D_A), (1, D*)
  or (2, D*); the W rises are given for them so that they can be set against a margin when one exists.

So the precision W needs has three grades:
1. **W-L2's figures unchanged:** a rise below 10⁻⁶ decades;
2. **no pin moves:** below 0.0016 decades;
3. **every margin stays positive:** below 0.2138 decades (less whatever else is spent from it).

W is nondecreasing in every coupling (WPF §2), so a run with every node's coupling multiplied by k bounds W for any
enclosure whose ratio to the stub is at most k at every node (FLOAT, because the stub is). That is how the measured rises
are used below.

What the runs say:
- **W hardly depends on these couplings.** A factor 10 on all six off-diagonal 𝒜^Ξ at every node raises W at (1, D_A) by
  0.046 decades; a factor 2 on ℳ^ℵ by 0.0006. At the W cell 𝔨_rec leads (0.005500 of the entry's 0.005565 in WP-Z's
  run), and the couplings reach W only through α^ℵ and the three 𝔞_𝔄 families formed from it (WPF §2.5). Most of the
  rise comes from the three entries 𝒜^Ξ_10, _21, _32 (the j′ = j − 1 chain): the level-0 run multiplies 𝒜^Ξ_30 by 38.7
  and still rises half as much as the uniform factor 2.
- **What a_C^ℵ could buy** is 0.00057 decades at (1, D_A) (its floor at 0), so enclosing it is not worth building (§9).
- **The stub's shortfalls cost little**: 128 times the stub on the v = ½ row moves nothing, and Route A's own point
  values at (2, D_A)'s W cell (ℳ^ℵ 1.31, 𝒜^Ξ 1.35 times the stub) move W by 0.0061 decades.
- **No upper bound can meet grade 1.** The true ℳ^ℵ at the W node is 1.05–1.31 times the stub (§3.2), so even an exact
  value raises W: at (1, D_A) by about 4·10⁻⁵ decades (log-linear in the factor from the ℳ^ℵ × 2 run, estimated), forty
  times the sixth decimal. Grade 1 is not a question of width.

### 4.3 The width that meets it, and the refinement beyond K₃

The store's cells are dyadic, half-width 2^(−4−L) at level L in each of t, σ, x (p1A: level 0 is 2^(−4), the deepest
level 5 is 2^(−9); config.json). The enclosures at the W cells against the stub, by level (§3.3; the factor that matters
is the largest, and which entry it is):

| W cell | level 0 | level 1 | level 2 | level 3 |
|---|---|---|---|---|
| (1, D_A) | ℳ^ℵ 1.47; 𝒜^Ξ_30 38.7 | 1.20; 1.26 | 1.07; 0.23 | 1.13; 0.26 (nearest node) |
| (2, D_A) | 6.97; 362 | — | — | 1.26; 1.41 (nearest node) |
| (1, D*) | 2.66; 30,470 | — | — | 1.54; 0.29 (nearest node) |
| (2, D*) | 2.09; 1,161 | — | — | 1.32; 0.61 (nearest node) |
| W-L2's cells, (1, D_A) | 1.44–2.45; 72–127 | — | — | 1.09–1.19; 0.33–0.37 |

(The (1, D_A) chain was computed at every level 0–5; levels 4 and 5 lie within 1.2 % of level 3. "Nearest node": the
level-3 cell does not contain the evaluator's W node, and the stub of the nearest W node is used.)

So, against the three grades of §4.2:

| case | at level 0 | the level that meets grade 2 (no pin moves, < 0.0016) | grade 3 (< 0.2138) |
|---|---|---|---|
| (1, D_A) | +0.0075 (W cell), +0.027 (W-L2's rc7 cell's factors) | **level 1**: +0.00012 | met at level 0, using 3.5–12.5 % of the margin |
| (2, D_A) | +0.0139 | level 3: +0.00010 (levels 1, 2 not run) | no margin recorded; level 0 moves W by 0.014 |
| (1, D*) | not run (factors to 30,470) | level 3: +0.0013 (levels 1, 2 not run) | no margin recorded |
| (2, D*) | **+0.254** | level 3: +0.00008 (levels 1, 2 not run) | no margin recorded; level 0 moves W by a quarter decade |

Read as a refinement rule beyond K₃:
- **(1, D_A), the case W-L2 decides.** WP-D measured that level 0 already meets K₃'s threshold at 1A's point cell (×1.47
  of ×5.63 allowed), so the K₃ rule is likely to leave the W region at level 0. There the enclosure costs 0.0075 to
  0.027 decades of W: inside the smallest margin, but enough to move pins. **One extra level at the cells that decide
  W** brings it to 0.0001 decades, below the pin step. Nothing more is needed: from level 2 on, the off-diagonal
  enclosures lie below the stub (0.23 of it) and only ℳ^ℵ's own excess over the stub remains (1.07–1.13).
- **(2, D_A).** Level 0 moves W by 0.014 decades, level 3 by 0.0001; levels 1 and 2 were not run (two more W runs would
  settle which suffices).
- **The D* cases need level 3 near their W cells** (measured at both; levels 1 and 2 not run): level 0 moves (2, D*) by a
  quarter of a decade and moves its W cell. For (1, D*) WP-D already found that K₃ needs level 2 or 3 near u* (F4).

**What it costs** (estimated): every refined cell adds its eight children's letters (17.5–21.3 CPU-s a cell at the long
run's own 560–680 CPU-s per 32-cell chunk), the coupling addq (12.7–14.8 CPU-s, WP-CPL and tB2 here), WP-CPF's addq
(21.7–23.3 CPU-s, WP-CPF and tB2 here) and `ax` (0.0015 CPU-s): 52–59 CPU-s a cell. One level-0 cell refined to level 1
costs 416–472 CPU-s; refined to level 3 everywhere inside it, 584 cells, 8.4–9.6 CPU-hours; along a single chain of hot
cells (8 children at each level), 24 cells, 0.35–0.39 CPU-hours. Which store cells decide W is WPF's query to answer
(the cells whose stub-based bound lies within the allowed rise of W); this package cannot count them, because WPF's
per-cell output does not carry the e^(φ/2) weight. Refining all 2,880 of p1A's level-0 cells once would cost about
330–380 CPU-hours, which this machine cannot afford beside the long run; refining a few dozen W-deciding cells costs a
few CPU-hours and is affordable.

## 5. The module

`S/wpax/code/axmod.py` (md5 **995444fe66510aab0f526104f014d42d**), function `A`, run by the store's own `wpd.py addq`
(1477e3e6). It reads only the store (the chunk, the level plans, the chunk's `cpl` and `cpf` sidecars and its own parent
sidecars) and one file of its own, `axmem.py` (md5 5c565352f0acfdf3010c01c14e66f4e5), which it pins. It computes no jets:
`bg` and `jets` are not used.

For each cell it writes, each as `Q_raw` (from this chunk's inputs) and `Q` = min(`Q_raw`, the parent's `Q`):
- `Mp_m`, `Hp_m`, `Fp_m`, m = 0, 1, 2 (upper ends of ℳ′_m, ℋ′_m, ℱ′_m);
- `A_j_jp`, 1 ≤ j ≤ 3, 0 ≤ jp ≤ j (𝒜^Ξ_(j jp); the six with jp < j are what WPF reads, the diagonal is for plain α);
- `Maleph` (ℳ^ℵ);
- `ax_cpu`, `ax_level`, and addq's own `id` and `meta`.
WPF's reading: ℳ^ℵ := `Maleph`, 𝒜^Ξ_(ij′) := `A_i_j′`, and a_C^ℵ := |C|·`Maleph` (lem:tl5-hfaleph-level).

**Environment.** `WPAX_RUN` (the store, equal to addq's RUN) and `WPAX_NAME` (equal to addq's NAME) are required;
`WPAX_CPL` (default `cpl`) and `WPAX_CPF` (default `cpf`) name the input sidecars; `WPAX_MEMCAP_MB` (default 2400).

**Refusals, all before any write** (at import, which wpd.py does before it rewrites config.json):
- either variable missing; `WPAX_NAME` not addq's NAME; `WPAX_RUN` not addq's RUN; the function not `A`;
- `WPAX_NAME` equal to an input name;
- an input name not registered in config.json, or registered with a module md5 not in `_accepted()` (cplmod 2d86d7dd
  and 2367c21d for `cpl`; cpfmod 58dc59e4 for `cpf`);
- any complete chunk whose input sidecar is missing or damaged (sha256), or whose meta does not name the input, the run's
  background and the chunk's sha256, or whose module md5 is not the one config.json registers, or whose ids differ, or
  (cpf) whose `cpf_mmax` is below 2, or that lacks any of `M_0..2`, `H_0..2`, `FD_0..2`, `FY_0..2`.
At each chunk `A` binds the inputs again, and binds the parent's own sidecar (this NAME, this module's md5, the run's
background, the parent chunk's current sha256) before it intersects; otherwise it stops (exit 1) and writes nothing for
that chunk. The memory guard stops the process with exit 86 above `WPAX_MEMCAP_MB`.

**One place to carry a fix over.** The module reuses no part of WP-CPF's code (neither its vertex bound nor its point
route); it reads cpfmod's stored results. If R-WP-CPF's review changes cpfmod, or a reader changes cplmod, the new md5 is
added in `_accepted()` and nowhere else. The independent float `axfloat.py` does reuse WP-CPF's float `ffloat.py`
(37a6b204, pinned) for 𝔭_K, ℛ^D and ℛ^Y at points; it is not the enclosure code, and §3.1 says what it adds.

**Run:**

    WPAX_RUN=<store> WPAX_NAME=ax [WPAX_CPL=cpl] [WPAX_CPF=cpf] python3 <store's wpd.py> addq <store> ax
    S/wpax/code/axmod.py A python3 S/wpax/code/axcheck.py <store> ax 995444fe66510aab0f526104f014d42d cpl cpf python3
    <store's wpd.py> verify <store>

The checker (`axcheck.py`, md5 6814004274b6fd303ea334a0c1147e90) works in exact rationals. For every complete chunk it
checks binding (config.json registers NAME with the md5; meta; ids; chunk sha256), the inputs' binding (including the md5
config.json registers for them), outwardness (`Mp_m`² ≥ 7`M_m`², `Hp_m` ≥ `H_m`, `Fp_m`² ≥ `FD_m`² + `FY_m`²,
`Maleph` ≥ `M_0`, and every `A_j_jp_raw` ≥ the recursion evaluated exactly on the written primes), Q = min(raw, parent)
exactly, isotony and finiteness. It exits 1 on any problem.

**Tests** (computed; `S/wpax/axtest.sh`, log `S/wpax/logs/axtest.log`). Every store is a copy made in S/wpax/pilot.
s1xf, s1f and s2f are copies of WP-CPF's test copies (S/wpcpf/pilot/{s1x, s1, s2}, themselves copies of
S/rwpcpl/fixrun/pilot/s1x and S/wpd/pilot/{s1, s2}), taken because they already carry cpfmod 58dc59e4's `cpf` sidecars at
m ≤ 2 (and, on s1x, R-WP-CPL's `cpl` by cplmod 2367c21d); tB2 and s2 are copies of S/wpd/pilot/{tB2, s2}. Inputs missing
on a copy were made here with cplmod 2d86d7dd (the long run's) and cpfmod 58dc59e4, through the store-like wpd.py.

| store (cells) | inputs made here | cplcheck | cpfcheck | `ax` addq | axcheck | wpd verify | resume |
|---|---|---|---|---|---|---|---|
| tB2 (2; production ĝ, prodbg) | cpl 29.6 CPU-s, 203 MB; cpf 43.3 CPU-s, 409 MB | 0 problems | 0 problems | 1 chunk, 0.1 CPU-s, 52 MB | 0 problems | 0 problems | 0 chunks |
| s2f (16) | cpl 76.9 CPU-s, 648 MB | 0 problems | 0 problems | 1 chunk, 1.0 CPU-s, 51 MB | 0 problems | 0 problems | 0 chunks |
| s1f (8, 2 chunks) | cpl 68.2 CPU-s, 405 MB | 0 problems | 0 problems | 2 chunks, 1.0 CPU-s, 51 MB | 0 problems | 0 problems | 0 chunks |
| s1xf (16, levels 0 and 1) | none (R-WP-CPL's cpl by 2367c21d, WP-CPF's cpf) | 0 problems | 0 problems | 3 chunks, 1.0 CPU-s, 52 MB | 0 problems | fails (below) | 0 chunks |

All computed, 2026-12-12 12:10–13:36 UTC. On s1xf, the only copy with a refined level, `ax` intersected every level-1
child with its level-0 parent: the checker confirms Q = min(raw, parent) and isotony there, and the parent's values are
much wider (𝒜^Ξ_30 = 44,609 on the level-0 cell against 3,516 to 803 on its level-1 children). wpd verify stops on that
copy with `KeyError: 'nchunk'` before it reaches any extra: its level-1 plan was made by hand for R-WP-CPL's test and has
no `nchunk` entry. That is the fixture, not the module; WP-CPF verified only s1, s2 and tB2 for the same reason. The
refinement path is covered by axcheck and by the selftest's store test (§7), which builds its controls on this copy.

**Refusals** (`axtest.sh refuse`, all computed): eleven cases, each rc 1 with the reason printed, and the store's files
byte-identical before and after (md5 of every file):

| case | message |
|---|---|
| no environment | set WPAX_RUN to the store and WPAX_NAME to the addq NAME |
| WPAX_NAME ≠ addq's NAME | WPAX_NAME=other but addq is adding ax |
| WPAX_RUN ≠ addq's RUN | WPAX_RUN=… but addq is adding to … |
| WPAX_NAME = an input name | WPAX_NAME must differ from the input names |
| input name not registered | the store has no cpf extra nope of an accepted md5 (None) |
| `cpl` input written by cpfmod | the store has no cpl extra cpf of an accepted md5 (58dc59e4…) |
| `cpf` input written by cplmod | the store has no cpf extra cplc of an accepted md5 (2367c21d…) |
| `cpf` input with cpf_mmax 0 | … c00234.cpf0.npz is not bound to this chunk and an accepted module (cpf_mmax < 2; no FD_2; …) |
| function B | the function is A, not B |
| a damaged input sidecar (sha256 overwritten, s1xd) | cpf sidecar … L01/c00000.cpf.npz missing or damaged (run the cpf addq first) |
| a store without inputs (s2) | the store has no cpl extra cpl of an accepted md5 (None) |

## 6. Costs

**The module itself** (computed, `axtest.sh`): once per addq process, an index of the level plans, about 0.25 ms per
planned cell (0.1 CPU-s for tB2's 720 planned cells, 1.0 CPU-s for the 4,096 of s1f, s2f and s1xf), then about 0.0015
CPU-s per cell (`ax_cpu` of s1xf's later chunks, 0.001–0.0015 s per cell). Measured per call: 0.1 CPU-s for tB2's 2
cells, 1.0 CPU-s for s2f's 16, s1f's 8 and s1xf's 16 (3 chunks). VmHWM 51–52 MB in every run; the memory guard's cap is
2,400 MB.

**What it needs before it** (from the input modules' own reports; not this module's work, but `ax` cannot run without
them):

| input | per cell, production | p1A level 0 (2,880 cells) | p1A finished cover (6,000–15,000 cells, estimated) |
|---|---|---|---|
| cpl `both` (WP-CPL §6, cplmod) | about 12.7 CPU-s; VmHWM 0.65–0.87 GB | about 10.2 CPU-h, about 4 MB | about 21–53 CPU-h |
| cpf, `WPCPF_MMAX=2` (WP-CPF §6) | 23.3 CPU-s; VmHWM 1.46 GB at batch 8 | about 18.6 CPU-h | about 39–97 CPU-h |
| ax (this module) | about 0.0015 CPU-s, after the plan index; VmHWM 52 MB | about 5 CPU-s (estimated), 1.9–2.5 MB | under a minute (estimated), 4–10 MB |

The finished cover of p1A is estimated from WP-D's letters cost for production (1, D_A), 35–74 core-hours, at the
long run's own rate of 560–680 CPU-s per 32-cell chunk (R-WP-L4): 6,000–15,000 cells, ±2× by WP-D's own caution. The ax
sidecar holds 40 float64 arrays per cell plus `id` and `meta`; measured sizes are
11,958 bytes (2 cells), 12,486 (4), 13,798 (8) and 16,422 (16), that is about 11.3 KB per chunk plus 319 bytes per cell
(computed fit), 21.5 KB for a full 32-cell chunk, plus an 80-byte `.sha256`. For p1A's level 0 (2,880 cells in at least
90 chunks, more if elements and chart sides split them) that is 1.9–2.5 MB; for the finished cover 4–10 MB at full
chunks, up to twice that if the refined chunks are partly filled (estimated). The `cpl` sidecar is 44.8 KB and the `cpf`
sidecar 16.8 KB for s2f's 16 cells, for comparison.

## 7. Selftest

`cd S/wpax && python3 run/vm.py code/axself.py` (md5 5aef7edab1401cbad799a3c553ca8492; log `logs/axself.log`). It needs
the s1xf copy after `axtest.sh s1xf` and `cmp/cmpax.jsonl`; `quick` skips the store test. Result: **6 of 6 pass, every
control caught**, 2.0 CPU-s, VmHWM 40 MB (computed; rerun 2026-12-12 15:29 UTC on the final code, as at 12:11). A test
passes only if its claim holds and its negative control fails; the selftest exits 1 otherwise.

| test | claim (kind) | result | negative control | control result |
|---|---|---|---|---|
| rec | `axmod.recursion` equals the hand expansion of eq:tl5-hfxi-recursion for N = 4 and lies above its exact value (containment), 500 random inputs | largest relative difference 3.1·10⁻¹⁵; above exact everywhere | the recursion without the ℋ′𝒜 term | disagrees |
| outward | `axmod.outputs` ≥ the exact (rational) √7ℳ, (ℱ^D² + ℱ^Y²)^(1/2) and recursion, 3,000 random inputs over 10⁻¹⁰⁰…10¹⁰⁰ (containment) | holds everywhere | the same in plain float, no upward step | falls below exact |
| scalar | ‖v_Z ↦ 𝔭²·ℛ^V v‖ = \|w_Z\| and the one-word norm = \|w\|, against the explicit 15 × 525 matrix of ℛ^V built slot by slot from the recovery lemma, 20 random (P, c, \|T\|) (P-AX1) | largest relative difference 3.3·10⁻¹⁶ | the explicit matrix without the exchange D̂²Ψ(A, 1) = D̂²Ψ(1, A) | differs from the weights |
| ineq | at the 16 nodes of §3.2 every true prime ≤ its Route A bound, ℳ^ℵ ≤ ℳ_0, 𝒜^Ξ (true) ≤ 𝒜^Ξ (Route A) (containment, FLOAT) | holds | Route A × 0.9 | fails at some node |
| memory | a child importing `axmem` and holding 300 MB exits 86 under `WPAX_MEMCAP_MB=100` (refusal) | rc 86 | the same child under 2,400 MB | rc 0 |
| store | on a copy of s1xf with `ax` written: `axcheck` passes (binding, outward, meet, isotony) | 0 problems | five tampered copies, each must fail and the checker must name the fault: a child's 𝒜^Ξ_30 raised far above its parent's (isotony), an `A_2_1_raw` lowered below the exact recursion (outward), an `Hp_0_raw` below `H_0` (inputs), a Q not min(raw, parent) (meet), a sidecar's chunk sha256 changed (binding); and `A` on a child whose parent sidecar names another module md5 (parent binding, refusal) | all five rc 1 with the fault named; the parent case refused, child not written |

The eleven refusals of §5 are the selftest's refusal claims on the real store interface; each left the store's files
byte-identical (md5 of every file before and after).

## 8. Where the addq goes on the long run

**After both input addqs, before WP-L4's install.** `ax` reads, for every complete chunk, the `cpl` and the `cpf`
sidecars of that chunk and refuses at import, before addq rewrites config.json, unless both are registered with an
accepted md5 and every complete chunk carries both, bound. So it can only run after the coupling addq (step 3 of
R-WP-L4's order) and after WP-CPF's ℱ addq. It writes only `cNNNNN.ax.npz` and config.json's `extras.ax`, which the L4
and CF job kinds do not touch, and its name is not `l4`, so the reasons R-WP-L4 gives for running the coupling addq in
the window between DONE.json and the install apply to it word for word: no worker runs, no retol is pending, and nothing
else rewrites config.json. It costs a few CPU-seconds for the whole level 0 (§6), so it does not lengthen that window in
any way that matters.

Two conditions are particular to it:
- **WP-CPF's addq must run with `WPCPF_MMAX=2`** (the default). ℱ′_1 and ℱ′_2 enter four of the six 𝒜^Ξ_(ij′) WPF reads;
  with `WPCPF_MMAX=0` `ax` refuses ("cpf_mmax < 2").
- **Run it only once the cpf module is final.** `_accepted()` names cpfmod 58dc59e4. If R-WP-CPF's review changes
  cpfmod, its new md5 must be added there (one line), which changes axmod's md5, and wpd.py's addq refuses to write `ax`
  with a module of another md5 once `ax` is registered. The same holds for a change of cplmod.

The command lines, continuing R-WP-L4's (same variables S, P, RUN, D, CPLMD5; each under the brief's job conventions):

```
# 3. the coupling addq, as R-WP-L4 step 3 (cplmod 2d86d7dd), then cplcheck and verify
# 3b. WP-CPF's addq (WP-CPF §7), m <= 2, FINE = MMAX (the defaults)
DF=<copy of the confirmed cpfmod directory>; CPFMD5=<its cpfmod.py md5>      # 58dc59e4... unless R-WP-CPF changes it
test "$(md5sum < $DF/cpfmod.py | cut -d' ' -f1)" = "$CPFMD5" || exit 1
WPCPF_RUN=$RUN WPCPF_NAME=cpf WPCPF_MMAX=2 timeout 5900 nice -n 19 python3 $P/wpd.py addq $RUN cpf $DF/cpfmod.py F
#    repeat until it prints "extra cpf: 0 chunks written"
python3 $DF/cpfcheck.py $RUN cpf $CPFMD5 2 2
# 3c. this module (WP-AX), after both
DA=<copy of S/wpax/code: axmod.py and axmem.py, with axcheck.py>; AXMD5=995444fe66510aab0f526104f014d42d   # §5
test "$(md5sum < $DA/axmod.py | cut -d' ' -f1)" = "$AXMD5" || exit 1
WPAX_RUN=$RUN WPAX_NAME=ax WPAX_CPL=cpl WPAX_CPF=cpf timeout 5900 nice -n 19 python3 $P/wpd.py addq $RUN ax $DA/axmod.py A
#    one pass suffices (a few CPU-s in all, §6); run it again until it prints "extra ax: 0 chunks written"
python3 $DA/axcheck.py $RUN ax $AXMD5 cpl cpf                 # "0 problems"
python3 $P/wpd.py verify $RUN                                  # "verify: 0 problems"
# 4. (optional finish) and 5. WP-L4's install, as R-WP-L4 has them
```

Running it after step 7 instead is also correct: the resumed workers run only L4 and CF jobs, which add no store chunk,
so the chunks `ax` binds to do not change. But it would then wait 39–61 h for nothing, and step 7's finish would pack the
store without it. Never run it at the same time as another addq, enable or retol.

If the store is later refined beyond K₃ (§4.3), the three addqs run again in the same order, `cpl`, `cpf`, `ax`, after
the new chunks are complete and the workers have stopped. Each writes only the chunks it lacks, and `ax` intersects each
new child with its parent's `ax`, bound to the parent's sidecar (P-AX7).

## 9. What is left

1. **The inputs' own status.** Every `ax` value is PROVED given cplmod's `M_m`, `H_m` (2d86d7dd, WP-Z's fix, confirmed by
   R-WP-Z) and cpfmod's `FD_m`, `FY_m` (58dc59e4, WP-CPF, under R-WP-CPF's review now). If that review changes cpfmod,
   its new md5 goes into `_accepted()` (one line; axmod's md5 changes with it) and the selftest and axtest are rerun;
   nothing else changes, because `ax` reuses none of WP-CPF's code.
2. **The stub is not an upper bound** (§3.2), and that finding belongs to WPF and WP-Z more than to this package: the
   stub's ℳ^ℵ is 1.31 times too small at (2, D_A)'s W cell, and its ℱ′_1, ℱ′_2 are 2.6–128 times too small at v = ½ and
   at some random nodes. W moves by +0.0061 decades at (2, D_A) when the W cell's true ratios are applied everywhere, and
   not at all when 128 is applied on the v = ½ row (§4). Any W quoted on the stub carries that.
3. **Route B** (every word enclosed over the torus) is not built. It would buy at most the factors of §2.1 (2.4 on the
   off-diagonal 𝒜^Ξ, 1.18 on ℳ^ℵ, at points) at roughly WP-CPF's cost again. §4 says whether W needs it.
4. **a_C^ℵ directly.** WPF forms a_C^ℵ ≤ |C|ℳ^ℵ; enclosing a_C^ℵ itself is not built. It would buy at most 0.00057
   decades of W at (1, D_A): W with a_C^ℵ set to 0 everywhere, a floor for any enclosure, is 0.000573 decades below W
   with |C|ℳ^ℵ (§4). Not worth building.
5. **𝔯₀, max|D̂Z|, max|D̂²Z|** enter k₁^(j,μ) (and max|D̂Z|, max|D̂²Z| also k₁^z) only, not W (§1, WPF §2.5), and
   are not built. The float gives 𝔯₀ at points (`axfloat.py`). Since 𝔯₀ = (8/3)‖𝓡̂‖ + 2^(1/2)‖𝒞_(·1)‖ (87:4488) and
   𝔯_♯ = 2‖𝓡̂‖ + ‖𝒞_(·1)‖ (87:6627), and 8/3 < 2·2^(1/2), 𝔯₀ ≤ 2^(1/2)𝔯_♯ term by term (PROVED, two lines), so any
   upper end of 𝔯_♯ gives one of 𝔯₀. PORT-B's sup tables carry 𝔯_♯ over a whole domain (seed 1's order-2 table,
   [21.28, 297.93], PORT-B item 6, a run that stopped before done); per cell, neither is built here. The float's ratio
   𝔯₀/𝔯_♯ is 1.361–1.365 at the 16 nodes.
6. **The enclosures over WPF's whole query domain.** The validation here samples 28 cells (§3.3); the width W needs is
   measured on uniform and per-entry multiples of the stub at the W cells (§4). The real test is W on the store's own
   `ax` values over the whole domain, which needs the long run's `cpl` and `cpf` on every cell, after the long run. A
   reader of W can then replace the stub's three inputs by `Maleph`, `A_i_j′` and |C|·`Maleph` through WPF's provider
   interface.
7. **wpd verify on s1xf** stops on the fixture's hand-made level-1 plan (`KeyError: 'nchunk'`); a fixture with a refined
   level made by the store itself would let verify cover the refinement path too.

## 10. Files and jobs

Everything is under S/wpax/ (26 MB). The notes for resuming are `NOTES.md`.

| file | md5 | what |
|---|---|---|
| `code/axmod.py` | 995444fe66510aab0f526104f014d42d | the addq module, function `A` (§5) |
| `code/axmem.py` | 5c565352f0acfdf3010c01c14e66f4e5 | its memory guard (pinned by axmod) |
| `code/axcheck.py` | 6814004274b6fd303ea334a0c1147e90 | the exact checker |
| `code/axself.py` | 5aef7edab1401cbad799a3c553ca8492 | the selftest (§7) |
| `code/axfloat.py` | 42c53f8c4035d83e93a3c4a145162167 | the independent float (§3.1) |
| `code/cmpax.py` | deafc97c3167258347cc88ad75fd3d65 | true and Route A against the stub at nodes (§3.2) → `cmp/cmpax.jsonl` (68f5ee28) |
| `code/axval.py` | 732d9c92532be1c151ab74128b8216ca | cell enclosures against the float (§3.3) |
| `val/kfac.py`, `val/encall.py`, `val/anal.py` | 5cec9de7, ab5cf1cb, b483ae47 | enclosure/stub factors, upper ends on every cell, containment and widths |
| `val/wcells_s1.json`, `val/wcells_s2.json` | 63ed607c, 96c1e280 | the 28 validation cells |
| `val/enc_s1_cpl.json`, `_cpf`, `enc_s2_cpl`, `_cpf` | e2b70252, c5f43fff, cf498c32, f5e59bfc | the input enclosures on them |
| `val/pts_s1.jsonl`, `val/pts_s2.jsonl` | 32e559cc, 4aa1aba0 | the 40 point rows |
| `wpfx/wpfrun.py` | 5b97339299926caccc74139d6a2b3d3b | WP-Z's W driver (e7192353) with the factor hooks (§4.1); the rest of `wpfx/` is WP-Z's tree, md5-identical |
| `wpfx/tab.py`, `wpfx/sens.py` | 3d1831ef, a0df67e3 | the run table; node sensitivities |
| `wpfx/out/wpfrun_s*_*.json` | — | the 14 W runs of §4 (with `_cells.npz` and logs) |
| `axtest.sh`, `runval.sh`, `runq.sh`, `runq2.sh`, `runcmp.sh`, `job.sh`, `run/vm.py` | 79d8b83c, 2f86f5b1, 57ba36bf, 58ee1778, 82206fc3, eade2c8c, b50e320c | drivers; job.sh carries the brief's job rules |
| `mods/cpl`, `mods/cpf`, `mods/wpdlike` | (cplmod 2d86d7dd, cpfmod 58dc59e4, wpd.py 1477e3e6) | md5-identical copies of S/wpz/run/code, S/wpcpf/code, S/wpcpf/addq/wpdlike |
| `pilot/s1, s2, tB2, s1x, s1xf, s1f, s2f, s1xd` | — | the pilot copies (§5) |
| `logs/*.log` | — | every job's start, end, rc, CPU and VmHWM |

Jobs run (all computed, one at a time under `job.sh`, never above 0.88 GB VmHWM): the W runs 153–361 CPU-s each (14 runs,
3,338 CPU-s), cmpax about 560 CPU-s, the validation 1,415 CPU-s, the axtests about 220 CPU-s with the inputs, the
selftest 2 CPU-s, the float's timing 37 CPU-s and the node sensitivities 6.5 CPU-s. Nothing ran against S/wpdp/ or any
other agent's directory; other agents' files were read only, and S/wpdp/runs/p1A/config.json only with `cat`.

