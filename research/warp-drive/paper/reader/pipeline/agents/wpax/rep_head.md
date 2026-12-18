# WP-AX: WPF's couplings at index ℵ, enclosed per cell for the jets pass's store

Builder report. Text: `chapters/87-ten-l5.md` (md5 134adfed), branch ccr-af9edcf6-9a60sz at 5de80777. Everything written
here lives under S/wpax/ (S = the scratchpad); this report is S/reader/reports/WP-AX.md. No repository file was edited, no
other agent's directory was written, and nothing ran against S/wpdp/runs/p1A. Labels: PROVED (with the inputs it is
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
Refining one level-0 cell one level costs about 416–472 CPU-s (letters, coupling, ℱ and `ax` addqs; estimated): a few dozen
W-deciding cells are affordable, all 2,880 (330–380 CPU-hours) are not.

**Module, costs, placement.** `axmod.py` md5 995444fe66510aab0f526104f014d42d (function `A`, with `axmem.py` 5c565352),
checker `axcheck.py` 68140042, selftest `axself.py` 5aef7eda (6 of 6, every control caught). On the pilot copies (tB2 with
production ĝ, s1f, s2f, s1xf with a refined level) the checker finds 0 problems on all four and the store's verify on the
three it can read (s1xf's hand-made level-1 plan stops verify), and eleven refusals leave the store byte-identical. `ax`
costs about 0.0015 CPU-s per cell in a 52 MB process, and about 21.5 KB per 32-cell chunk
(p1A level 0: a few CPU-s, 1.9–2.5 MB); its inputs cost 12.7–14.8 (`cpl`) and 21.7–23.3 (`cpf`) CPU-s per cell. On the
long run it goes **after the coupling addq and WP-CPF's ℱ addq (with `WPCPF_MMAX=2`), before WP-L4's install**, in the
same window after DONE.json (§8). What is left: §9.