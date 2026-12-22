# R-CX — independent reading of RR45-M1 (Step 10 of the proof of thm:class-stability, Chapter 51)

Reader: R-CX. Object: C-X's final set (`fullread/C-X/patches.final.json`, md5 5e900a348b2f59c575357a00b541b19c,
seven entries). Merged text read: `fullread/R-CX/base/` built with `merge/run.sh` (75 lists, 366 applied, 0 conflicts;
C-X's seven entries all applied). Unpatched chapters: 81 = 71e1dd94…, 82 = c37740b8…, 83 = 68354adc….
I formed every verdict below from my own argument and my own checks before opening C-X's scripts; I did not run them.

## Verdict in one paragraph

**The gap is real, and C-X's rewrite closes it.** Every step of the new Step 10 holds. That includes the slope-field
identity, the bound near z_B(τ) (I re-ran all of the proof of lem:class-leaf-states (b)), the use of (c) with the slice
as D, the partition blend, the order of constants and the new Step 6 clause. I found **no M and no m**. I found five
**n** items. Four are wording and notation inside RR45-M1's new text (n1–n4). The fifth (n5) is a sentence in
Chapter 52 that lists the changes the axes proof makes to Step 6: C-X's new Step 6 clause made that list incomplete.
I therefore issue `patches.final.json` with **eight entries**: C-X's seven, with RR45-M1's `new` amended, plus one
entry on Chapter 52. C-X's other six entries are carried byte for byte. Not "REPAIR NEEDED".

## (a) Is the gap real? Yes (it is an M in the text before C-X)

Near a point z_B(τ) where an adapted boundary B of family A = A(B) meets an axis, B_U ∩ Σ_τ is the leaf of U, the
leaf built with Θ_A. The level sets of u_A are the leaves of U′, built with □_g u_A. The two families differ unless
Δ_A = 0, which is what Step 10 has to prove. So the level set of u_A through a point x of Ω_U near z_B(τ) can cross B_U
between the axis and x. At such a point the arc of U′ from the axis runs outside Ω_U, where U′ is not the level-set
state. σ_A[U′](x) then depends on how U′ is extended beyond Ω_U, and Δ_A on the energy set does not control it. The
old text used the slab ({ρ2 ≤ δ1} ∩ Σ_τ0 ∩ Ω_U) and lem:class-leaf-differences (b) with U′ on 𝒰_δ. That needs
U′-arcs inside the energy set, which fails exactly at such points.

My own model (`checks/gap_spheres.py`, exact where it can be) is flat M3 with the true nonlinear leaf equation:

- **Leaf equation, checked against the divergence of the unit normal.**
  - (r h′)′ = −rHN³ − h′³, with H = −h″/N³ − h′/(rN), checked on three profiles.
  - Negative control: the wrong sign in H fails.
  - Spherical caps of radius R solve it with H = −2/R. Negative control: H = +2/R fails.
- **The sliver, a set of positive width, exists if and only if R_a < R_b.**
  - B_U is a cap of radius R_a and the level sets are caps of radius R_b.
  - Exact example: R_a = 74, R_b = 145, x = (z, r) = (3, 24). Then φ_a(24) = 4 and φ_b(24) = 2, so x ∈ Ω_U.
  - The level set through x meets the axis at z = 1 > z_B = 0, outside Ω_U, and crosses B_U at
    r_c = 7√13871/48 ≈ 17.18.
  - The U-leaf through x is φ_a − 1 and stays in Ω_U.
  - Width: (1/(2R_a) − 1/(2R_b)) r² + O(r⁴).
  - Negative control: R_a ≥ R_b leaves the sliver empty.
- **σ_A[U′](x) is not controlled on Ω_U.**
  - Extend U′ outside Ω_U by H_b + e. The data on Ω_U are unchanged, yet
    σ[U′](x) − σ_u(x) = −1.12·10⁻³, −2.41·10⁻³, +9.18·10⁻⁴ for e = 0.002, 0.004, −0.002.
  - With e = 0 the result is exactly 0 (axis point 1, the level set).

**The gap is live.** In cor:class-two-dust the inner boundary {R = a} is adapted to the ingoing family, whose tube
{v_start − η ≤ v ≤ v_end + η} may reach it near the axes. The old energy set always contained the whole δ1-slab about
the axes.

## (b) Every step of the rewrite (final merged 81, Step 10 at 2486–2537, Step 6 at 2369–2401)

| Step | Verdict |
|---|---|
| σ_A[□_g u_A] := σ_u, the level-set shear ([[eq:class-shear-leaf]]); σ_u = σ_A[U′] only where the U′-arc lies in Ω_U away from the lateral boundary (Volterra uniqueness, the usual continuation argument) | correct |
| p_A = du_A on Ω_U by the off-axes first paragraph; U′ ∈ 𝔅′ (order k − 1) | correct |
| Partition blend: where Step 6 uses both right sides, P_A(Δ_A) is the weighted combination of the display and [[eq:class-defect]], the Δ_A coefficients bounded | correct |
| Enlarged L_A: whole level-set graphs over {\|y\| ≤ δ1} within δ1 of T(S_A) or of 𝒦̊_B ∩ Σ_τ0; no flux (lateral boundary ruled by P_A or in ∂Ω_U, where P_A leaves); Δ_A = 0 on the initial slice | correct |
| 𝒯′_A ⊂ {ζ_A = 1}: within C(δ1 + ε) of 𝒯̊_A ∪ ⋃𝒦̊_B. Points that flow a little past B's axis curve exit within C δ1 by transversality and lie near later curves of 𝒦̊_B | correct; wording "of 𝒯̊_A and of these sets" → "of the union of" (n3) |
| O_B ⊂ slice: the past flow stays in Ω_U (def:class-admissible (c)); \|y\| ≤ 4δ_* e^{L(τ1−τ0)} ≤ δ1; the axis point is within C(δ_* + ε) of 𝒦̊_B ∩ Σ_τ0, which needs C(δ_* + ε) ≤ δ1 | correct; the smallness is now written where it is used (n4) |
| U-arcs from O_B ∩ 𝒰_(2δ_*) stay in O_B (lemma (a), and Step 6's argument that the leaves of A(B) foliate and B_U is one of them) | correct |
| Slope identity: the level sets solve ς + r∂_rς + rς∂_zς = G_(U′)(r, z, ς). Hence (r q)′ = G_U(r,ĥ,ĥ′) − G_(U′)(r,ĥ,w) − r∂_zς q, with q(0) = 0 (ĥ′(0) = 0, ς = 0 on the axis), \|ς\| ≤ Cr (p_A(∂_r) odd in y), \|∂_zς\| ≤ C | correct (exact check, below) |
| Bound near z_B(τ), proof of (b) re-run in full. σ_u(x) is the Step 6 function at x itself, with the level set's slope: σ_u(x) = 𝔖(x, W_(U′)(x), w(r_x)/r_x) and σ_A[U](x) = 𝔖(x, W_U(x), ĥ′(r_x)/r_x). So only terms 1 and 2 arise (≤ C f(r_x) and C\|q\|/r_x). Terms 3 and 4 of the proof compare at a second point x′ and are absent. Volterra: G_U − G_(U′) ≤ Cρf; G_(U′)(ρ,ĥ,ĥ′) − G_(U′)(ρ,ĥ,w) ≤ C(ρ + \|ĥ′\| + \|w\|)\|q\| ≤ Cρ\|q\| (Step 2's ∂_qG bound); the new −ρ∂_zς q ≤ Cρ\|q\|. So D(r) ≤ C(∫tf²)^{1/2}, \|q\|/r ≤ CD + Cr⁻²∫tf, which is [[eq:class-leaf-pointwise]]. 𝔖 is needed for \|s\| ≤ C, perhaps above Step 6's C_0; harmless, since every quantity in 𝔖 is smooth in s | correct; the two identities are now stated (n2) |
| Proof of (c) on O_B with D = O_B, δ = 2δ_* ≤ r_1/2: hypothesis met (the U-arcs stay in O_B, and O_B is G-invariant); right side on O_B ∩ 𝒰_(4δ_*) = O_B | correct |
| Far regime: lemma (c) with U′ first and D = the slice, about axis points p at distance ≥ 2δ_* from z_B(τ). Its hypothesis is local to 𝒰_(δ_*)(p). U′-arcs stay within Cδ_*² in z, so more than δ_*/2 from z_B, while B_U lies within C_Lδ_*² + Cε; other boundaries are kept off by ζ_A ≠ 0 (Step 6); the arc is connected and so lies in Ω_U, and it is the level set (uniqueness). Its past flow lands on the same level-set graph over {\|y\| ≤ δ1}, which lies in L_A. The slice is measurable and G-invariant; U′ ∈ 𝔅′; δ_* ≤ r_1/4 | correct |
| Covering: points within δ_* of the axes lie either in O_B ∩ 𝒰_(2δ_*) or in some 𝒰_(δ_*)(p); finitely many by compactness, the count fixed with δ_* before ε | correct |
| Gronwall on the slices with zero data; supp q_A ⊂ 𝒯′_A (Step 3) | correct |
| Order of constants: ů, (M,c) → r_1; δ_B, C_L, 𝒦̊_B → r_B → ζ_A → δ1 (with L) → δ_* → partition, ε, N_cover | acyclic (check below) |
| RR45-M1-s6 (Step 6): 𝒦̊_B runs in the axes (the flow keeps them) and in Ω (def:class-admissible (c)). It meets no other lateral component, since a future causal vector there would point out of Ω ((b)). It is compact, hence at positive distance, so ζ_A = 1 near it is compatible with ζ_(A′) = 0 near the other components, with each r_(B′) small; for A = A(B), Step 6 never asked ζ_A to vanish near B's own axis points | correct, consistent |
| Notation: C-X names the slice E_τ. def:class-adapted (81:2340), in the same theorem, uses E_τ0 for the extension operator (E_t of the proof of thm:class-kato), so "E_τ0" would mean two things in one proof | n1: renamed 𝒯′_A(τ) := 𝒯′_A ∩ Σ_τ |

## (c) Every later use of the theorem and of the changed Steps 6 and 10

All are checked against the final merge (`final/`):

| Site | Use | Verdict |
|---|---|---|
| 81:21 (intro), 03-theorems:375, 90-scope:196, front matter | statement only | unaffected |
| 81:2337 (def:class-adapted) | Step 10 of the off-axes proof | unaffected |
| 81:2380 (Step 6) | "the arc used there" (now a U-arc near z_B, a U′-arc elsewhere) | consistent |
| 81:2542–2574 cor:class-two-dust | applies the theorem; needs no new hypothesis; ζ_in = 1 near 𝒦̊_inner is free (further tubes avoid the boundary axis points) | holds |
| 81:2582 rem:class-scope | statement | unaffected |
| 82:1063–1083 "(iii) Step 10 on the tubes" | adapts Step 10 of **thm:class-stability-off-axes**; its own 𝒯′_A is local notation | unaffected |
| 82:2197–2219 | (H2′) via the corollary; **lists the changes the axes proof makes to Step 6 but not C-X's new clause** (ζ_A = 1 near 𝒦̊_B) | n5, patched: clause added; the labels meet it trivially (no boundary is adapted to a label) |
| 82:2216–2217 | the pair's defects "on the sets of Step 10" | consistent |
| 82:2231, 2254, 2309 | component-wise application, the operator 𝔼, (H2′) for g_ε | unaffected |
| 83:302–365 | hypotheses of the theorem, development on Ω_U | unaffected (no tube near a boundary axis point) |
| 83:695, 2453 | non-locality at the axes; arcs needed in an energy region | consistent |
| 83:2924–3050 (lem:loc-axis-propagation etc.) | "U′ ∈ 𝔅′ … as in Step 10" (matches the new text); slices bounded by leaves of U | consistent |
| 83:3271 (RR45-r2-1) | "the arc of the leaf through that point … as in Step 10" | matches |
| 83:3779 | U′ ∈ 𝔅′ as in Step 10 | matches |
| 83:4484–4575 (civp-axes Step 6) | Step 10 "gives the same with σ_A[U′]". The face sections are leaves of U **and** U′ (U = Û to infinite order on N), so U′-arcs stay in the shell and σ_A[U′] = σ_u there | consistent |

## (d) Composition

- `checks/run_final.sh` runs the full merge with my set in RR45's place: 75 lists, **367 applied, 0 conflicts**, no
  new line over 120.
- `assemble.py --check`: "labels 5511, computations cited 0, problems 0", rc 0.
- `lint.py --chapters`: "62 file(s), 5511 label(s) defined, **0 hit(s)**".
- The same two checks on the base (C-X's set) also give 0. My base rebuild is identical, file for file, to the one
  `merge/run.sh` produced.
- The final merge differs from the base only in chapters 81 and 82.
- `checks/compose_check.py` checks all 367 applied entries:
  - Each one's new text survives intact, including every entry of RR48 and RR49 finals, R2-V xunit, R-W-RR49 final
    and RR51 final.
  - No other entry rewrites or repeats a line of RR45's new texts.
  - The Chapter 52 sentence that n5 edits is touched by no other list.
- `merge/check.sh` itself was **not** run: it rewrites `merge/tree`, outside this reader's directory. `run_final.sh`
  runs the same commands (copies of assemble.py, lint.py, STYLE.md and OUTLINE.md, then `assemble.py --check` and
  `lint.py --chapters`) in `R-CX/tree-*`.

## (e) Grades

| Id | Grade | Where | Change |
|---|---|---|---|
| (gap) | M, in the text before C-X | old Step 10 | closed by C-X's rewrite; nothing further |
| n1 | n | RR45-M1 new | E_τ → 𝒯′_A(τ) := 𝒯′_A ∩ Σ_τ, "the slice of the tube" (12 uses); avoids E_τ0, the extension operator of def:class-adapted |
| n2 | n | RR45-M1 new | states why only the first two terms of the proof of (b) arise: σ_u(x) = 𝔖(x, W_(U′)(x), w(r_x)/r_x) and σ_A[U](x) = 𝔖(x, W_U(x), ĥ′(r_x)/r_x) by [[eq:class-leaf-shear-s]] and its derivation (smooth in s), both read at x |
| n3 | n | RR45-M1 new | "within C (δ1 + ε) of the union of 𝒯̊_A and these sets 𝒦̊_B" |
| n4 | n | RR45-M1 new | "lies within C (δ_* + ε) ≤ δ1 of 𝒦̊_B ∩ Σ_τ0" (the smallness that O_B ⊂ slice uses) |
| n5 | n | 82-vlasov.md 2202–2205 (unpatched) | the list of Step 6 changes gains "and the cut-off of that family equal to 1 near the set 𝒦̊_B of that step", and the labels' sentence gains "no boundary being adapted to a label" |
| — | not changed | — | the 120-character refill of RR45-M1's paragraph keeps short formulas on one line; the other six C-X entries are unchanged |

## Checks (python3 3.13.18, sympy 1.14.0, mpmath 1.3.0; `sh checks/run_all.sh`, overall rc 0, log `checks/run_all.out`)

| File | What it shows | Result |
|---|---|---|
| `gap_spheres.py` | my sliver model, above; 4 negative controls | 21/21 PASS |
| `slope_identity.py` | (A) the identity exactly, for S a generic cubic in (r, z) and h a generic quartic (free coefficients); negative controls: the wrong sign of rς_z q, and G′(r,h,h′) in place of G′(r,h,w) (residual 2.6·10⁻³ against 7·10⁻¹⁸). (B) the explicit flat model u = z + 0.3z² − 0.5r² − 0.7zr² (ς_z ≠ 0), with its level sets solving the U′ leaf equation (control: H_V + 0.1 fails), and the U-leaf with H_U = H_V + d, d = 0.05(1 + r² + z). Results: q integrates to ĥ′ − ς(r,ĥ); \|σ_U − σ_u\| ≤ \|d\| + 2\|q\|/r; \|q\|/r ≤ 0.0416 against a Gronwall bound of 0.0732 (sup\|A\| = 0.70); linear in d (ratio 1.990); d = 0 gives q ≡ 0; a non-zero slope at the axis breaks the O(r) bound | 12/12 PASS |
| `constants_order.py` | topological order of the choices; four cycle controls | 5/5 PASS |
| `build_final.py` | builds `patches.final.json` from C-X's set by asserted, counted replacements, then refills | ok |
| `check_patches.py` | each `old` occurs exactly once in the unpatched chapter (and in the front-c copy of 83); new lines ≤ 120; no wrapped line starts with \| = - + * > # or N.; the edition's guard patterns; labels defined; line boundaries kept; 8 planted-violation controls | PASS, 0 failed (both sets) |
| `apply_local.py`, `run_final.sh` | merge (a copy of merge/apply_all.py, adding only --override and the R-CX-only work directory), then assemble --check and lint --chapters | 0 problems, 0 hits |
| `compose_check.py` | survival of every applied entry; RR45 lines untouched by others; control | PASS |

## Confidence

- **High** that the gap is real and live (exact model; the mechanism is structural).
- **High** that C-X's rewrite closes it: every step re-derived, with the slope identity exact.
- **Medium-high** on the absence of any further m-level issue in the geometric bookkeeping. The places where a reader
  might still push are the "within C(δ1 + ε) of the union" containment (time spent just past B's axis curve) and the
  far-regime claim that the past flow lands on the same level-set graph over {|y| ≤ δ1}. I find both right with the
  stated smallness.
- **High** that the set composes mechanically.

## Files (md5 in `MD5SUMS`)

`REVIEW.md`, `patches.final.json`, `checks/*` (the scripts above, `run_all.sh`, `run_all.out`), the merged copies
`base/` (merge/run.sh), `base2/` (its rebuild), `final/` (with my set), the scratch trees `tree-base/` and
`tree-final/`, and the logs `base.log`, `base2.log` and `final.log`.
