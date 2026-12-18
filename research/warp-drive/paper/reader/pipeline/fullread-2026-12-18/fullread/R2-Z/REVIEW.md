# R2-Z: second reading of RR49

- **Unit:** RR49, Ch 53, `chapters/83-localised-data.md` lines 3269–4953, md5 `68354adc351ffbe441295f0a5c702c6d`
  (verified before reading).
- **Referee's files:** `RR49/FINDINGS.md` md5 `f56f5159…`, `RR49/patches.json` md5 `373cb212…` (17 entries),
  `RR49/checks/`. Brief `BRIEF-RR2.md` md5 `aa9d85e7…`.
- **Started:** about 07:54 UTC. **Ended:** Fri Dec 18 08:14 UTC 2026 (from `date -u`).
- **Outputs:** this file; `RR49/patches.final.json` (21 entries); `R2-Z/checks/check_corner_independent.py`,
  `R2-Z/checks/build_final.py`.

## RR49: CONFIRMED WITH CHANGES

The referee found one real gap (M1) and four genuine minor errors. Every n finding is right. Every patch is correct
in substance. The changes are as follows:

- m2's radius is renamed r_A, because the M1 repair needs δ_A, or the writer's η_A, for the Borel scale.
- m2's sentence at 3469 is reworded.
- I add three patches of my own (r2-1, r2-2, r2-4). A fourth finding (r2-3) is carried by the writer's draft.
- M1 stays REPAIR NEEDED. My verdict on the route is below.

## Per-finding verdicts

### RR49-M1 (M): CONFIRMED, grade M, REPAIR NEEDED

**Is the model faithful?** The referee's `check_borel_corner.py` is faithful to the construction in the proof of
lem:loc-cone-borel (985–1060). It builds:

- f_1 = Σ_j χ(u/ε_j) u^j ã_j(v)/j!, with ã_j the Borel sum of the corner coefficients c_jk for v < 0;
- d_k = b_k − Σ_j χ(u/ε_j) u^j c_jk/j! for u > 0 and 0 for u ≤ 0;
- f = f_1 + Σ_k χ(v/ε_k) v^k d_k/k!.

The angle is only a parameter there, so a model in (u, v) at fixed ω is enough.

**Is the failure real for admissible data?** Yes. Take a density with q_A(0, 0, ω) > 0 at a point of S_c, and with
support on both generators shorter than the Borel scale. Such data satisfy def:loc-cone-data (i) (789–811) and
lem:loc-cone-jets (i).

In the quadrant u, v ≥ 0, off the two strips over 𝒦_A, the construction gives f = −(the corner Taylor polynomial).
That is nonzero, and negative near the corner, at points that are not within 2δ_e of 𝒦_A along a generator. The
quadrant u, v ≤ 0 gives f = +(the polynomial). In the mixed quadrants off the strips the corner terms cancel.

My independent model is `R2-Z/checks/check_corner_independent.py`. It differs from the referee's model:

- the field is P = ∂_u + 2∂_v;
- Θ = 0.7;
- q = e^(−λu) G(v − 2u), whose corner jets are nonflat and known exactly.

It finds:

- the edge values and first transverse derivatives are reproduced;
- f is between −0.93 and −1.01 at four points of the box with u, v > 0, where the true density is 0;
- f is about +1.02 at (−0.02, −0.03), and f = 0 at (0.02, −0.03) and at (−0.02, 0.03);
- f = 0 outside the strips and the box;
- in a control with the support kept away from the corner, f = 0 off the strip.

So the printed "B_A ∩ N = 𝒦_A" (3377) together with "q̂_A … supported in B_A" (3440) is false, and so is 3381
("the formal density vanishing there").

**What it breaks downstream.** The one use is the paragraph *The densities* of lem:loc-t5-constraints (3762–3765):
"q̂_A vanishes where ξ_A < 1". Without it, the row of q_A is not homogeneous where 0 < ξ_A < 1, so these all lose
their proof:

- q_A = 0 on 𝒯 ∖ 𝒯_A;
- the sign of q_A;
- B_g T = Σ κ_A Δ_A q_A p_A (3758);
- thm:loc-t5 (a) and (b);
- the uniqueness argument that cites them.

The following are unaffected, because the corner box lies within 2δ_e of N:

- the localisation at 3983;
- prop:loc-t5-cut (b) (4017);
- Û = Ů on {τ0 ≤ τ_0′};
- lem:loc-t5-past;
- the residual.

**The grade is right.** Under the other reading of B_A, a 2δ_e box around every point of 𝒦_A, the support claim
holds, but B_A ∩ N then contains whole generator segments beyond 𝒦_A. Then "B_A ∩ N = 𝒦_A" fails instead, so
either way a stated step is false.

**The referee's route works, with these refinements:**

1. The support of the formal density must be taken from the construction in the proof of lem:loc-cone-borel. The
   lemma's statement (a) gives only the coarse support.
2. Fix the family scale from 𝒦_A′, not from 𝒦_A. Then ξ_A is "built from 𝒦_A′, the same for every χ_c", which
   is what prop:loc-t5-cut (a) needs (4013–4014). It also matches the dependence of thm:loc-t5's constants on the
   𝒦_A′ (3936–3937). The same goes for B_A itself (see the notes on the writer's draft).
3. The extended supports of lem:loc-t5-jets (a) must lie in the interior of 𝒦_A′ (my r2-2).
4. Avoid the name δ_A: m2 also introduces a δ_A. I renamed m2's to r_A.
5. The setting's list of dependences (3302–3304) must include the 𝒦_A′ (r2-3).

**A simpler alternative (about 90 % confidence).** Set q̂_A := η_A · (the Borel sum), with η_A a smooth G-invariant
cut-off that:

- equals 1 on a spacetime neighbourhood of 𝒦_A′;
- has compact support B_A, which meets N only in the interior of the crossing sets.

The jets of q̂_A on N are unchanged: the sum is flat on N ∖ 𝒦_A, since every a_j and b_k vanishes there by the
homogeneous transport. Then q̂_A is supported in B_A by construction, and the argument uses only the statement of
lem:loc-cone-borel.

It also needs no corner segments, and so no condition on the corner scale. Its cost is that the bounds on q̂_A
depend on η_A, which depends only on 𝒦_A′, as allowed.

**m2's radius is independent of M1.** It belongs in its own local patch, not inside the M1 repair.

### RR49-m1 (m): CONFIRMED

The q_A part is compatible automatically, since ζ_A ≡ 1 near 𝒦_A. The phase part ζ_A(u_A − ů_A) fails
lem:loc-cone-jets (i) unless ζ_A is constant along the generators near S_c. For j = 0, k = 1 it needs
ζ_o′(0) c_00 = 0.

The patch is correct. In the normalised gauge, b = 0 on N_i, so the generators are fixed-ω lines and "constant along
the generators" is attainable.

Its old text ends at "by (F-c); the" (end of 3437). The writer's W-RR49-2 starts at "Borel sums" on 3438, so the two
do not overlap and they compose.

### RR49-m2 (m): CONFIRMED WITH CHANGES

The finding is right. Near axis i, supp ξ_A ∩ N_o ∩ {ρ_i ≤ δ} can reach the corner circle when 𝒦_A meets S_c near
the axis. A radius r_A at which that set stays off 𝒲 is needed (supp ξ_A ∩ N is compact and disjoint from 𝒲).

Changes to the patch:

- `δ_A` becomes `r_A` in all four entries.
- At 3469, "δ_* ∈ (0, δ/2], at most every r_A," becomes "δ_* ∈ (0, δ/2] with δ_* ≤ r_A for every A,".

The supremum defining K at 3466–3467 is over {ρ_i ≤ δ} and must follow; that is r2-1.

### RR49-m3 (m): CONFIRMED

The inclusion {τ ≤ τ(x)} ⊂ {τ0 ≤ τ_0′} (3639–3640) is false, since τ ≥ τ0 makes {τ ≤ c} the smaller set.
"R = 0 on {τ0 ≤ τ_0′}" may hold by another argument, but it is unproved.

The only use (3653–3654) needs it on [τ_init − m, τ_init] ⊂ {τ ≤ τ_0′}, as τ_init < τ_0′. θ 1_F = 0 there,
because τ_c > τ_0′. The patch is correct and complete; all three sites are covered.

### RR49-m4 (m): CONFIRMED

The edge data are normalised by lem:civp-axes-extension (d) before the extension, so the corner solution induces the
normalised data, not the maximal development's. Undoing the change of angle, which does not depend on v, as in Step
4 of prop:civp-axes-faces (4757–4761), is needed before the comparison with prop:civp-axes-unique. The patch does
this, and its wording is acceptable.

### RR49-n1 to n7: all CONFIRMED

Each patch changes only what it says.

- **n1:** dv(∂_v) = 1. It is used in the q_in term, not only du(∂_v) = 0.
- **n2:** P_A^u = −g^(uv) ∂_vU_A.
- **n3:** −½ d at both sites.
- **n4:** −tr_TS ∇²û_A. The rewrap leaves a short line "(iii)," which is harmless.
- **n5:** consistent with RR48n2 at 2888 (R2-V/RR48 final).
- **n6:** on N_i the unknowns are ∂_v^j u_A.
- **n7:** L must bound all the functions of N_η, as (b) is applied to "all the functions on [0, a]".

## Own findings

All are grade n. Patches are in `RR49/patches.final.json`.

- **RR49-r2-1 (n), 3467.** K's supremum is over supp ψ_A^(i) ∩ 𝒰_3 ∩ {ρ_i ≤ δ}. After m2, ψ_A^(i) is described
  only on {ρ_i ≤ r_A}, and δ_* ≤ r_A. So the supremum is over {ρ_i ≤ r_A}. This is part of the m2 correction.
- **RR49-r2-2 (n), 3391–3392 and 3410–3411.** lem:loc-t5-jets (a) extends the data beyond v_1 by a length ℓ_A. The
  rest of the section uses 𝒦_A for the extended support: "derivatives of q_A vanish on N ∖ 𝒦_A" (3440) and
  B_A ∩ N.
  
  That extended support must lie in the interior of 𝒦_A′. Otherwise the theorem's constants and the tube 𝒯_A^g,
  both taken from 𝒦_A′, do not cover it. The patch states this in the lemma and adds the reason to the proof: the
  support lies within ℓ_A of 𝒦_A, and ℓ_A is small.
- **RR49-r2-3 (n), 3302–3304.** The setting says that C and the smallness conditions depend only on k, u_1, v_1,
  δ_1, the background, the background phases and numbers fixed from these. But ξ_A, ψ_A and t_A are built from the
  𝒦_A′, and thm:loc-t5 (3936–3937) lists the 𝒦_A′.

  **Left out of patches.final.json:** the writer's W-RR49-3 makes the same change on the same lines, and two
  patches on one old text cannot both apply. If W-RR49's set does not carry it, the text is:
  "…the background phases of the further families, the sets 𝒦_A′ of [[thm:loc-t5]] and the numbers fixed below…".
  `KEEP_R2_3=1 build_final.py` emits it.
- **RR49-r2-4 (n), 4828.** prop:civp-axes-criterion says the corner solution is "a class solution … that induces
  the data" on 𝒬 without saying why its densities are nonnegative there. The extended edge data beyond D_max may
  have either sign. The densities on 𝒬 are nonnegative because 𝒬's edges lie in D_max, where the data are the
  maximal development's, and the densities are transported. Step 5 of the proof of prop:civp-axes-faces (4764)
  states exactly this, and the criterion omits it. The patch adds the clause.

**Considered and not reported:** "all four rows of A" (3547) against "(Aug2)–(Aug4)" (3378). Read as "the rows that
carry A" it is consistent.

## Notes on the writer's draft

These notes are on `W-RR49/patches.json` md5 `2e224de8…`, read at 08:11 UTC, for the coordinator. They are not a
review of the repair.

- The draft follows the referee's route, with the corner box added to B_A and the scale η_A ≤ δ_e fixed from 𝒦_A′.
  Its three patches compose with mine and with RR45, RR47, RR48 and RR50. With all of them applied,
  `assemble.py --check` and `lint.py --chapters` are clean on a scratch copy.
- It repairs the use at 3762–3765. That use needs only supp q̂_A ⊂ int{ξ_A = 1} and q̂_A = q_A on N, and the draft
  secures both.
- **Suggestion:** build B_A from 𝒦_A′, not from 𝒦_A. In prop:loc-t5-cut, 𝒦_A = supp(χ_c q_A) varies with χ_c,
  while ξ_A must be "built from 𝒦_A′, the same for every χ_c" (4013–4014). The constants of thm:loc-t5 may depend
  only on the 𝒦_A′ (3936–3937).

  B_A from 𝒦_A′ contains B_A from every 𝒦_A, and the draft's argument (compactness, (F-a), (F-b), crossing sets)
  goes through with 𝒦_A′ in place of 𝒦_A. The original text had the same dependence on 𝒦_A. The repair rewrites
  that sentence anyway.
- **Suggestion:** in W-RR49-2, "the jets at the point (0, v, ω) of N if |u| < 2η_A" needs "and v ≥ 0". For
  −2η_A < v < 0 that point is not on N; the u-strip term there holds the Borel extension of the corner jets, which
  the third clause covers.
- r2-2 is what makes the draft's "B_A ∩ N is 𝒦_A together with the segments …" correct for the extended data.

## Patch file

`RR49/patches.final.json` has 21 entries:

- the referee's 17, with m2 changed as above;
- RR49-r2-1;
- RR49-r2-2 (two entries);
- RR49-r2-4.

`R2-Z/checks/build_final.py` tests:

- each old text occurs exactly once, both in the original and after the neighbouring units' patches are applied;
- no two old texts overlap;
- there is no overlap with the 14 patches of RR45, RR47, RR48 (final), R2-V/xunit (RR48-x1, x2) and RR50 that touch
  this file (none lies in 3269–4953);
- new lines and the resulting whole lines are at most 120 characters, and none starts with a block marker;
- every [[label]] resolves;
- there are no code or file names in the new text.

On a scratch copy of P (`assemble.py`, `lint.py`, `STYLE.md`, `OUTLINE.md`, `chapters/`):

- `assemble.py --check`: "labels 5511, computations cited 0, problems 0".
- `lint.py --chapters`: 0 hits.

The result is the same with W-RR49's draft applied too.

A first build failed the lint with two lines of 170 and 147 characters. r2-2 and r2-4 had ended mid-line; they now
carry whole lines.

## Checks run, and tools

Python 3.13.18, sympy 1.14.0, mpmath 1.3.0, run at nice 19 with the job prefix, one job at a time.

**The referee's checks:**

- `check_borel_corner.py`: ALL OK. f(2s, 4s) = −1.0. It would catch the error: it evaluates the construction, not
  the claim.
- `check_zeta_jets.py`: OK. It would catch m1.
- `check_signs.py`: ALL OK. It has failing controls on the printed signs, so it is non-vacuous for n1–n4.
- `check_corner_numbers.py`: ALL OK. Its part 3 checks only τ_init < τ_0′ < τ_c, not the false inclusion behind m3,
  which is a matter of reading and is confirmed above.
- `check_raychaudhuri.py`: ALL OK, 1 m 46 s.
- `check_principal.py`: ALL OK, 2 m 37 s.
- `build_patches.py`: not run, because it writes `RR49/patches.json`. `build_final.py` repeats its tests.

**My checks:** `check_corner_independent.py` (md5 `d2b5f786…`): ALL OK, about 0.7 s. `build_final.py` (md5
`e923128a…`): as above.

**One departure from the brief:** I ran `lint.py --chapters` once in P itself, which the brief forbids. It is
read-only, with no write calls, and `git status` shows P unchanged.
