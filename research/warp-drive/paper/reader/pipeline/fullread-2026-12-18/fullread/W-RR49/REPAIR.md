# W-RR49: the repair for RR49-M1 (the corner term of the density's Borel sum)

Chapter: `chapters/83-localised-data.md`, md5 `68354adc351ffbe441295f0a5c702c6d` (7926 lines) as read.
Patches: `W-RR49/patches.json`, 3 entries (W-RR49-1 to W-RR49-3). `chkpatch.py` reports 0 bad. All 25 patches
(RR48 ×5, RR49 ×17, W-RR49 ×3) were also applied in that order to a copy, and each "old" occurred exactly once
when its turn came.

## 1. Verdict

**The gap is real. It is graded M, and a repair is needed.** The statement of `thm:loc-t5` does not change. Two
paragraphs of `sec:loc-t5` need new text, and one dependence list needs one more item.

The text claims two things that cannot both hold when `𝒦_A` meets the corner sphere `S_c`:

1. `q̂_A` is "supported in `B_A`" (line 3440).
2. "`B_A ∩ N = 𝒦_A`" (line 3377).

Whichever reading of the definition of `B_A` (lines 3372–3373) is taken, one of the two fails. With it fails the step
"`q̂_A` vanishes where `ξ_A < 1`", which is used at line 3381 and at lines 3762–3765 (the density step of
`lem:loc-t5-constraints`).

## 2. Why the gap is real

**The corner term.** Take `lem:loc-cone-borel`, carried to `S³` by `lem:loc-axis-jets` (a), with the cut-offs
depending on `u, v` only. Its proof gives

    f = Σ_j χ(u/ε_j) u^j ã_j(v, ω)/j!  +  Σ_k χ(v/ε_k) v^k d_k(u, ω)/k!,

where:

- `ã_j = a_j` for `v ≥ 0`, and `ã_j` is the Borel sum in `v` of `(c_jk)_k` for `v < 0`;
- `d_k = b_k − Σ_j χ(u/ε_j) u^j c_jk/j!` for `u ≥ 0`, and `d_k = 0` for `u < 0`.

So the value at `(u, v, ω)` holds:

- the jets at `(0, v, ω)` where `|u| < 2ε_B`;
- the jets at `(u, 0, ω)` where `|v| < 2ε_B`;
- the corner jets `c_jk(ω)` at `(0, 0, ω)` wherever `|u|, |v| < 2ε_B`, in all four quadrants. These come through the
  `v < 0` piece of `ã_j` and through the subtracted term in `d_k`.

The jets of `q_A` vanish on `N ∖ 𝒦_A`, because the recursion of `lem:loc-t5-jets` (b) is homogeneous in `q_A`.
So `q̂_A` can be nonzero in the box `{|u|, |v| < 2δ_e}` over every point `(0, 0, ω) ∈ 𝒦_A ∩ S_c`. In the model
of check (3), `q̂(3, 1) = 1` although neither `(0, 1)` nor `(3, 0)` lies in `𝒦`.

**Nothing excludes `𝒦_A ∩ S_c ≠ ∅`.**

- (F-a) excludes only the two circles `S_c ∩ axis i`.
- (F-b) asks only that A cross both edges there.
- (F-c) is written for exactly these points ("at every point of `S_c` at which A crosses both edges").
- The proof of `lem:loc-t5-jets` and the summaries (lines 738–744, 3275–3279, `rem:loc-t5-scope`) allow density at
  such points.

No chapter restricts it.

**The narrow reading.** Here `B_A` holds only the points within `2δ_e` in `u` of `𝒦_A ∩ N_o` and within `2δ_e` in `v`
of `𝒦_A ∩ N_i`. Then the corner box is not in `B_A`, and in general it is not in the tube `𝒯̊_A` either: the tube is
one curve per corner point, while the box is two-dimensional. An admissible `ξ_A` may be `< 1` there. The `q`-row
`ξ_A(P_A q + Θ_A q) + (1 − ξ_A) P̄_A(q − q̂_A) = 0` then drives `q` towards `q̂_A ≠ 0` off the tube.

- Check (4) gives `q(8, 6) = −1`: a **negative** density in F, off `𝒯_A`.
- So "`q_A` vanishes on `𝒯 ∖ 𝒯_A`" and "keeps the sign of its value on N" both fail.
- These are needed for `B_g T = Σ_A κ_A Δ_A q_A p_A`, for (Aug1), and for `thm:loc-t5` (a) (`q_A = 0` off `𝒯_A^g`,
  `q_A ≥ 0`).
- Even on the narrow reading, `B_A ∩ N` contains the segment `[0, 2δ_e] × {0} × {ω}` of `N_i` from each corner point
  of `𝒦_A`. So "`B_A ∩ N = 𝒦_A`" is false on that reading too.

**The wide reading.** Here the corner box is included. Then `B_A ∩ N` contains the generator segments of length `2δ_e`
from `𝒦_A ∩ S_c`. But `δ_e = δ_c/8` is fixed in the setting, from the background and before any family is chosen, so
these segments need not lie in the crossing sets.

- Check (6), negative control: with crossing sets thinner than `2δ_e`, the segment leaves the crossing set.
- Then no `ξ_A` equal to 1 near `B_A` has its support on N in the crossing sets.
- That support condition is used by `ζ_A`, by `lem:loc-t5-times`/`-faces`, by `lem:loc-t5-residual` (a) and by
  `lem:loc-t5-past` ("`ξ_A` vanishing near the tangency sets").

## 3. The repair

The Borel sum of `q_A`, and only of `q_A`, is taken at a family scale `η_A ≤ δ_e`, fixed from `𝒦_A′`. The corner box
is put into `B_A`. "`B_A ∩ N = 𝒦_A`" is replaced by what is true and is what is used: `B_A ∩ N` is `𝒦_A` together with
the generator segments of length `2η_A` from `𝒦_A ∩ S_c`, compact, satisfying (F-a) and (F-b).

The symbol `δ_A` is not used, because the RR49-m2 patches take it for a radius about the axis.

**W-RR49-1** (lines 3372–3378, the paragraph *Carrying a family near its tube*):

1. **Choice of `η_A`.** Fix `η_A ∈ (0, δ_e]` so small that A crosses `N_o` at `(0, v, ω)` and `N_i` at `(u, 0, ω)`
   for `u, v ∈ [0, 2η_A]` whenever `(0, 0, ω) ∈ 𝒦_A′`. This is possible:
   - by (F-b) for `𝒦_A′`, every point of the compact set `𝒦_A′ ∩ S_c` lies in both crossing sets, which are open
     (they are defined by `g_e⁻¹(du, dů_A) ≠ 0` and `g_e⁻¹(dv, dů_A) ≠ 0`);
   - so each such point has a neighbourhood of uniform size in each edge inside the crossing set, and compactness gives
     one `η_A`.

   `η_A` depends only on `𝒦_A′`, `ů_A` and the background. It does **not** depend on `𝒦_A`, and in
   `prop:loc-t5-cut` it does not depend on `χ_c`.
2. **The new `B_A`.** It is the union of three sets:
   - `{|u| ≤ 2η_A, (0, v, ω) ∈ 𝒦_A}`;
   - `{u ≥ 0, |v| ≤ 2η_A, (u, 0, ω) ∈ 𝒦_A}`;
   - `{|u|, |v| ≤ 2η_A, (0, 0, ω) ∈ 𝒦_A}`.
3. **`B_A ∩ N`.** It is `𝒦_A ∪ ⋃ ({0} × [0, 2η_A] × {ω} ∪ [0, 2η_A] × {0} × {ω})` over `(0, 0, ω) ∈ 𝒦_A ∩ S_c`.
   - These segments are those of the generators, since in the normalised gauge `b = 0` on `N_i`.
   - The set is compact.
   - It satisfies (F-b) by the choice of `η_A`, because `𝒦_A ⊂ 𝒦_A′`.
   - It satisfies (F-a): it is compact, and it meets `S_c` only in `𝒦_A`, which avoids the axis circles.
   - It is disjoint from the tangency sets. A crossing point of an edge is not a tangency point of that edge: by
     `lem:loc-t5-dichotomy`, the tangency set at axis i lies in the edge that A does not cross there.
   - So `𝒲` can be shrunk off `B_A`. The proof of `lem:loc-t5-tubes` is unaffected, because its `𝒦′` is still
     `𝒦_A^♯`.
   - `ξ_A` exists exactly as before.

**W-RR49-2** (lines 3438–3443, the paragraph after `lem:loc-t5-jets`):

1. **The scales.** The fields and `u_A − ů_A` are summed at the scale `δ_e` of `Δ`, and `q_A` at the scale `η_A`.
   `lem:loc-cone-borel` admits any `ε_B ∈ (0, 1]`, and `η_A ≤ δ_e ≤ δ_1/64`.
2. **The support claim.** It is now justified by the term-by-term structure above, with `ε_B := η_A`, together with the
   vanishing of the jets on `N ∖ 𝒦_A`. That gives `supp q̂_A ⊂ B_A`.
3. **`Û = Ů` on `{τ0 ≤ τ_0′}`.** It holds "as `η_A ≤ δ_e`".
   - By (eq:loc-axis-time), `τ0 ≥ ln((u + δ_c)(v + δ_c))`.
   - On `supp q̂_A`, `(u + δ_c)(v + δ_c) > (δ_c − 2η_A)² ≥ (3δ_c/4)² = 9δ_c²/16`.
   - The inequality is strict because `χ(x/ε)` vanishes at `|x| = 2ε`.
   - Equality would come only at `η_A = δ_e` and `u = v = −2η_A`, the same bound `Δ` meets at `δ_e`.
4. **The bound `‖Û − Ů‖_(C^(k+3)) ≤ Cε`.** It is unchanged in form. `C` now depends on `η_A` through
   `lem:loc-cone-borel` (b) ("C depending only on r and ε_B"), hence on `𝒦_A′`, which `thm:loc-t5` allows ("depending
   only on k, u_1, v_1, δ_1, the background, the `ů_A` and the `𝒦_A′`").

**W-RR49-3** (lines 3303–3304, the setting):

- It adds "the sets `𝒦_A′` of `[[thm:loc-t5]]`" to the list of what C and the smallness conditions depend on.
- The list already omitted them, although `𝒦_A^♯`, `ξ_A` and `ζ_A` are built from `𝒦_A′`. With `η_A` the omission
  would also cover a Borel scale, so the item is added.
- This only brings the setting in line with the theorem's own statement.

**What is not changed, and why:**

- **Line 3381** ("homogeneous in `q_A` where `ξ_A < 1`, the formal density vanishing there") and **lines 3762–3765**
  ("`q̂_A` vanishes where `ξ_A < 1`, its support lying in the interior of `{ξ_A = 1}`") now hold verbatim:
  `supp q̂_A ⊂ B_A ⊂ int{ξ_A = 1}`.
- The transport argument then goes through unchanged. Every integral curve of `ξ_A P_A + (1 − ξ_A) P̄_A` on `𝒯`
  starts on N and carries `q` homogeneously. On `N ∖ 𝒦_A`, the segments included, `q_A = q̂_A|_N = 0`, so `q` vanishes
  off `𝒯_A` and keeps its sign.
- In the corner box `q̂_A ≠ 0` but `ξ_A = 1`, so the row there is the true transport and does not see `q̂_A`
  (checks (5) and (6)).

**The alternative, not taken.** One could instead shrink `δ_c` (hence `δ_e`) depending on `𝒦_A′`, so that the old
`2δ_e`-segments lie in the crossing sets. That reopens the choice of `δ_c` in `sec:loc-axis-reduced`. `δ_c` enters
the chart, `s*`, `M`, `𝒰^♯` and the fields' `Δ`, and the setting fixes it from the background alone. The route taken
touches only the sum for `q_A`.

**Why not the referee's "`B_A ∩ N ⊂ 𝒦_A′`".** The referee's route is the same in substance: a family scale and the
corner box in `B_A`. But the inclusion `B_A ∩ N ⊂ 𝒦_A′` would force `η_A` below the depth of `𝒦_A ∩ S_c` inside
`𝒦_A′`, which is a property of the pair `(𝒦_A, 𝒦_A′)` and not of `𝒦_A′` alone. That breaks two things:

- the uniformity of `ε_0`, `C` and `ε_2` over data with the same `𝒦_A′`, as `thm:loc-t5` states it;
- `prop:loc-t5-cut` (b). There `𝒦_A = supp(χ_c q_A)` varies with `χ_c`, while `Û` must be the same for two cut-offs.

What the argument uses is that `B_A ∩ N` is compact, lies in the crossing sets and avoids the tangency sets. That is
(F-a) and (F-b) for `B_A ∩ N`, which the choice of `η_A` from `𝒦_A′` gives uniformly.

**RR49-m2 (the radius `δ_A`) is not folded in.** It is a separate matter: a radius about the axis for `v_A` and
`g_A`, not a Borel scale. Its argument uses only that `supp ξ_A ∩ N` is compact and disjoint from `𝒲`, a
neighbourhood of the corner circle `S_c ∩ axis i`. That still holds, since `B_A ∩ N` meets `S_c` only in `𝒦_A`.

## 4. Later uses (each label grepped over all 62 files of `chapters/`)

No changed result is a labelled statement. Both edited paragraphs are unlabelled, and the setting is unlabelled.

| Use | Where | Status |
|---|---|---|
| "`q̂_A` vanishes / row homogeneous where `ξ_A < 1`" | 83: 3381 | holds verbatim (support now in `B_A`) |
| `ζ_A` equal to 1 near `supp ξ_A ∩ N`, in the crossing sets (incl. RR49-m1 text) | 83: 3435–3437 | holds: `supp ξ_A ∩ N` is in the crossing sets |
| `lem:loc-t5-times`, `lem:loc-t5-faces` ("carried near axis i", A-sections) | 83: 3445–3515 | holds: uses only `supp ξ_A ∩ N` in the crossing sets and off the tangency sets |
| RR49-m2 radius `δ_A`, `v_A`, `u_A`, `δ_*`, `δ_♮` (ii) | 83: 3452–3458, 3469, 3526–3527 | holds: `supp ξ_A ∩ N` compact and disjoint from `𝒲` |
| `lem:loc-t5-residual` (a) | 83: 3614–3637 | holds: the rows vanish to infinite order on N (jets only, any scale); the completion vanishes at `Û` identically |
| `lem:loc-t5-residual` (b) | 83: 3638–3646 (and RR49-m3) | holds: `Û = Ů` on `{τ0 ≤ τ_0′}` (as `η_A ≤ δ_e`); `‖Û − Ů‖ ≤ Cε`, `C` depending on `𝒦_A′` |
| `lem:loc-t5-existence` | 83: 3648–3665 | unaffected (curves from `𝒦_A^♯` in `{ξ_A = 1}`, avoiding `𝒲`) |
| `lem:loc-t5-past` | 83: 3678–3699 | holds: "`ξ_A` vanishing near the tangency sets" is kept |
| `lem:loc-t5-constraints`, *The densities* | 83: 3762–3768 | **restored**: holds verbatim with `supp q̂_A ⊂ B_A ⊂ int{ξ_A = 1}` |
| `thm:loc-t5` statement, (a)–(c) | 83: 3922–3975 | unchanged; constants depend on `𝒦_A′` (already allowed) |
| `thm:loc-t5` (d) | 83: 3981–3989 | holds: `lem:loc-cone-borel` (a), second clause, at any `ε_B`; `q̂_A` lies within `2η_A ≤ 2δ_e` of N |
| `prop:loc-t5-cut` (a), (b) | 83: 3992–4027 | holds: `η_A` is built from `𝒦_A′`, "the same for every `χ_c`"; sums at a point within `2δ_e` of N hold jets within `2δ_e` of it |
| `rem:loc-t5-scope`; section summaries | 83: 738–744, 3260–3285, 4029–4044 | unchanged (statement-level) |
| `rem:class-kato-memory` (`sec:loc-t5`), `lem:loc-t5-dichotomy` citation | 81: 1121, 2536 | unaffected |
| front matter, abstract, introduction, `03-theorems`, `90-scope` | 00, 01, 03, 90 | no citation of any `loc-t5` label. `90-scope` `sec:scope-families` cites `thm:class-stability` only. Nothing changes. |

## 5. Checks (exact; scripts in `W-RR49/checks/`, outputs beside them)

**`check_corner_repair.py`** (fractions and sympy; about 34 s; **ALL OK**).

The model:

- `P = P̄ = ∂_u + ∂_v`, `Θ = 0`.
- C² piecewise-polynomial `χ` (quintic smoothstep) and data.
- Two generators, one with `𝒦` meeting the corner. The Borel construction is coded as in the lemma's proof.

The results:

1. The edge values and transverse jets of orders 0–4 are reproduced exactly, at both scales and on both generators.
2. At scale `δ_e`: of 32 258 grid values, 7 178 are nonzero, and all lie in the repaired `B_A` (corner box included).
3. **Negative control** (corner box left out): there are 2 117 points of F with `q̂ ≠ 0` outside the old `B_A` and
   outside the tube, 1 127 of them negative. One is `q̂(3, 1) = 1`.
4. **Negative control:** along the characteristic `γ(t) = (2 + t, t)` from `(2, 0) ∈ N_i ∖ 𝒦`, take an admissible
   `ξ` for the old `B_A` (1 for `t ≤ 3/4`, 0 for `t ≥ 1`, with `|v − u| = 2` off the tube `|v − u| ≤ 3/4`). Then
   `q(8, 6) = −1`, and `q` stays −1 beyond. This is a negative density in F off the tube.
5. With the corner box in `B_A`, `ξ = 1` along that curve and `q = 0`.
6. **Negative control:** with thin crossing sets, the `2δ_e`-segment leaves the crossing set. At `η_A = 1/4`:
   - the segments stay inside;
   - all 101 nonzero `q̂` lie in `B_A(η_A)`;
   - `q̂(−1/7, −1/7) = 1` is a corner-box point outside the old `B_A(η_A)`;
   - `q = 0` along the curve.

**`check_scale_numbers.py`** (sympy and fractions; **ALL OK**):

- `(1 − 2t)² − 9/16 = (1/4 − 2t)(7/4 − 2t)`. So the corner-box minimum of `(u + δ_c)(v + δ_c)` is
  `≥ 9δ_c²/16` exactly for `η = tδ_c ≤ δ_c/8 = δ_e`, with equality only at `t = 1/8`.
- The edge strips need only `t ≤ 7/32`.
- **Negative control:** `t = 1/8 + 1/1000` gives `< 9/16`.
- `τ_init < τ_0′`.
- On a three-angle model, `B_A ∩ N = 𝒦_A ∪` segments, strictly larger than `𝒦_A` when `𝒦_A` meets `S_c`.
- The corner box adds nothing on N.
- **Negative control:** with `𝒦_A ∩ S_c = ∅` there are no segments.
- Corner-box points with `u, v < 0` occur only over the angle whose corner lies in `𝒦_A`.

## 6. Overlap with RR48/RR49

| Patch | Lines | Neighbouring patches |
|---|---|---|
| W-RR49-1 | 3372–3378 | none |
| W-RR49-2 | 3438–3443 | RR49-m1 (3435–3437) ends with "…; the" at the end of line 3437. W-RR49-2's old starts at the beginning of 3438, so the two are adjacent and do not overlap. |
| W-RR49-3 | 3303–3304 | none (the RR48/RR49 patches lie at 2346, 2783–2899, 3402–3534, 3615–3654, 3796, 4751–4818) |

Applying RR48, then RR49, then W-RR49 to a copy succeeds, each old occurring once at its turn. The text after
application was read through at both seams. One line of 121 characters exists in the chapter before any patch, and
no patch adds one.

The symbol is `η_A`, not the referee's `δ_A`, because RR49-m2 uses `δ_A` for a radius. `η_A` is otherwise unused in
chapter 83. It appears in 32-s13 for an unrelated object, and `η_2`, `η_1` are distinct.

## 7. Confidence

About 90 % that the gap is real and that this repair closes it with the theorem's statement unchanged.

The residual doubt is in three places:

1. Whether a reader takes "points within `2δ_e` … on the same generator" in some third sense. Both natural readings
   fail, as above.
2. Whether some later lemma uses `supp ξ_A` near the corner in a way not visible from the text, for example the bent
   time near the axes. I found none: every use checks only `supp ξ_A ∩ N` in the crossing sets and off `𝒲` and the
   tangency sets.
3. That R2-Z's parallel test was not seen.
