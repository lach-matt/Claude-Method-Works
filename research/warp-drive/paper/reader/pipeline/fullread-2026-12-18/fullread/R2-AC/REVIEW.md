# R2-AC — second reading of batch AC

**Unit.** RR51, printed Chapter 53: the chapter on localised data, lines 6114–7926 of the chapter file (md5
68354adc351ffbe441295f0a5c702c6d, 7926 lines, unchanged since the referee read it).

**Times.** Start Fri Dec 18 07:56:13 UTC 2026; review written Fri Dec 18 08:12 UTC 2026 (`date -u`).

## RR51 — verdict: CONFIRMED WITH CHANGES

The referee's one finding stands at its grade. Its repair is right in substance but not as worded, so the final patch
set rewords it. I add one finding of my own, also graded m, with a patch.

| id | grade | verdict |
|---|---|---|
| RR51-m1 | m | CONFIRMED (finding and grade); repair MODIFIED |
| RR51-r2-1 (mine) | m | new, patched |

Final patch file: `S/fullread/RR51/patches.final.json` (md5 d16e83fedd14b46454aafa15da0216c6, 2 entries).

### RR51-m1 — CONFIRMED, repair MODIFIED

**The finding.** It is correct. A gauge seed (83:5902–5905) needs one smooth generator Z, defined on a neighbourhood of
Ū″. Z must vanish near the outer sphere of ∂U″ and equal cξ near the inner one.

The proof of thm:loc-outside (83:6793–6801) shows less, mode by mode:
- every tensor mode vanishes (83:6799–6800);
- every scalar mode is removed by its own (α̃, β̃, ψ) of lem:loc-scalar-reduction (a) (83:6596–6599);
- the l = 0 part is the variation along ψ_g n + R𝔤∂_R ((d), 83:6629–6632 and 6775–6777).

It then concludes "that is when δ is gauge" (83:6801) without summing the generators. The splitting paragraph
(83:6648–6649) proves convergence for the data and the energies only. The generator coefficients β̃ = −e/2,
α̃ = −Rf(b − Re′/2) and ψ = −R²z are not pointwise in the data in the angles. So summing them is a real step.

**The grade.** m is right. The step is true, and a sentence closes it. The direction "gauge ⇒ Q = 0" is
already in def:loc-charge (83:5905–5909).

**Downstream uses.** The open direction, Q = 0 ⇒ gauge, is what thm:charge-sign (c) needs ("Q(δ) < 0 for every
non-gauge seed", 83:6816–6817, proof 83:6821–6822). I searched every chapter for thm:loc-outside, thm:charge-sign,
def:loc-charge and "gauge seed / non-gauge / not a gauge perturbation":
- thm:loc-outside is used only at 83:6821.
- thm:charge-sign is used at 83:28, 03-theorems:396 and 90-scope:222.
- "Gauge seed" appears only in this chapter: def:loc-charge, thm:loc-inside (83:6467–6490), lem:loc-transfer (3)
  (83:6525–6570) and lem:loc-scalar-reduction (d).

Every use asks for no more than thm:loc-outside states. The repair changes no statement, so it weakens nothing.

**The repair, tested.** The referee says the generator for the l ≥ 2 part can be written through the potentials of
lem:gd-1-2:
- X^R = −Rf(β/R − (R/2)∂_R(𝓉/R²));
- X^ϑ = −½∂_ϑ(𝓉/R²);
- ψ_g = −(the potential of the (D̂D̂ − (1/3)γ̂Δ̂) part of k|_(S³)).

Here β is the potential of h_(R·) and 𝓉 that of the (D̂D̂ − (1/3)γ̂Δ̂) part of h|_(S³). I verified this exactly for
arbitrary class potentials B(R, ϑ), T(R, ϑ) and P(R, ϑ), with no mode expansion, on γ = dR²/f + R²γ̂:
- h_Rϑ + (L_Xγ)_Rϑ = 0;
- the trace-free angular part of L_Xγ is −(D̂D̂ − (1/3)γ̂Δ̂)T;
- (L_Xγ)_(Rφ_i) = 0;
- the trace-free angular part of k_ψ with ψ_g = −P is −(D̂D̂ − (1/3)γ̂Δ̂)P;
- per mode, X reduces to α̃S∂_R + β̃∂_ϑS∂_ϑ with the α̃, β̃ of (a).

Negative controls fail as they should: dropping the Re′/2 term, flipping the sign of B or of X^ϑ, or taking ψ_g = +P.
The potentials of a mode are R b S, R² e S and R² z S, as the patch says. At R < R1′ the total is c N_s n = cξ, since
Y_s = 0 on the static slice (83:6571). Beyond R2′ it is 0. So the mathematics of the repair is right.

**What is wrong with the referee's wording.** There are three problems.
1. *Smoothness is cited to the wrong place.* lem:loc-harmonics (a) (83:6277–6279) gives the decomposition on each
   sphere. It says nothing about smoothness jointly in R and the angles, which "one smooth generator" needs. That comes
   from lem:gd-1-2 (d) (64-rw-gauge:160–171, 200–208): its bounds hold "with any product of ℒ_(∂_r) and the rotations
   applied to both sides", and the sphere operators commute with ∂_R. The referee's FINDINGS name lem:gd-1-2 (d), but
   the patch text does not.
2. *"Zero where δ is zero" is false pointwise.* The potentials are nonlocal on each sphere. For example, if h_Rϑ is
   supported in ϑ < 0.3 on some sphere, the mean-zero β is a nonzero constant for ϑ > 0.3. What holds, and is all the
   definition needs, is "zero on every sphere on which δ is zero".
3. *"The generators of (a)."* (a) gives the fields that remove a mode. The generator of the mode is minus that field
   (the mode equals −(L_Xγ, k_ψ)). By contrast, (d)'s field is the generator itself. The rewording says "minus their
   sum".

**Final text** (entry RR51-m1 of patches.final.json; six lines, at most 116 characters):

    every mode is gauge, that is when δ is gauge: on each sphere R = const the h_(R·) part and the (D̂D̂ − (1/3)γ̂Δ̂)
    parts of h|_(S³) and k|_(S³) have potentials ([[lem:loc-harmonics]] (a)), smooth by the bounds of [[lem:gd-1-2]] (d)
    with ∂_R and the rotations applied, zero on every sphere on which δ is zero, and with harmonic components, up to
    powers of R, the b, e and z of the modes. So the fields X and ψ_g n of [[lem:loc-scalar-reduction]] (a), summed over
    the modes, are smooth; minus their sum, added to the generator of (d), generates δ, vanishes beyond supp δ and is a
    constant multiple of N_s n = ξ on its inner side. ∎

The generator is given along the slice, as (d) and the proof of thm:loc-inside already do. The induced first variation
of vacuum data depends only on Z along the slice, so any extension serves.

### RR51-r2-1 (m, mine) — the last statement of thm:charge-sign is proved only on the seed region

**The text.**
- The statement (83:6819): "On Σ_τ0, {f < 0} is the part {0.70 ≤ R < √μ3} of the seed region, √μ3 ∈ (0.9066,
  0.9068)."
- Its proof (83:6822–6823): "on the seed region, in region III, f = 1 − μ3/R², and √μ3 lies in the stated interval by
  [[thm:bg-margins]] (a)."

**What is wrong.** This shows only where f < 0 inside the seed region. It does not show f > 0 on the rest of Σ_τ0
(83:60, {0.70 ≤ R ≤ b(τ0)}).

**Why the claim still holds.** The rest is true, by results already in the chapter:
- On the rest of region III, f = 1 − μ3/R² with R > 1.861 > √μ3.
- The points with R_u2 < R < R_* lie in the packet (proof of prop:bg-slice, 83:7243–7244). There "f > 0 along every
  ray of the box" (prop:bg-rays, 83:7156–7157).
- For R ≥ R_* the points lie in region I, where μ ≤ 3.6059 < R_*² ≈ 11.81 (lem:margins-region-one (a), (c); 83:70,
  7561–7562).

**The grade.** A routine true step left unproved: m by the referee brief. No result changes, since every theorem is
stated in terms of the sign of f on U.

**Patch** (RR51-r2-1). The old text is the unique "in the stated interval by [[thm:bg-margins]] (a). ∎" (83:6823).
The new text appends:

    Elsewhere on Σ_τ0, f > 0: on the rest of region III, as R > 1.861 > √μ3; at the points with R_u2 < R < R_*,
    which lie in the packet (proof of [[prop:bg-slice]]), by [[prop:bg-rays]]; and for R ≥ R_*, in region I, as
    μ ≤ 3.6059 < R_*² ([[lem:margins-region-one]] (a), (c)). ∎

It is three lines of at most 118 characters.

### Local look (twenty lines round 83:6801, and the statements RR51-m1 cites)

I re-derived, beyond the checks below:
- the shifts of lem:loc-scalar-reduction (a), both the RR component and the RA component (Γ^R_RA = 0);
- the gauge-reaching (α̃, β̃) and the invariant F;
- in (d): (ψ_g/N_s)′ = Rw/(fN_s), w_ψ = w, and 𝔈_K(k_(l=0)) = −6π²∫(R⁴w²)′;
- the static tensor charge −Q = (2π)²|T|²∫(R³Π² + R³fH′² + (k_T² + 2)RH²), from eq:loc-tensor-charge with Y_s = 0;
- the m = 5 discriminant of lem:loc-positivity, and the bracket √μ3 ∈ (0.90669, 0.90672).

I also checked that lem:loc-gauge-invariance is applied only to compactly supported X, and that prop:loc-projection
(a) supplies (c) of thm:charge-sign. I found nothing else wrong.

### Patch mechanics

- **Old strings.** Each occurs once in the chapter: at 83:6801 for RR51-m1 and 83:6823 for RR51-r2-1.
- **Lines and text.** Every new line has at most 120 characters, counting characters and including the untouched
  remainder of the line. There are no file or program names and no code.
- **Labels.** All seven [[…]] labels resolve: lem:loc-harmonics, lem:gd-1-2, lem:loc-scalar-reduction,
  thm:bg-margins, prop:bg-slice, prop:bg-rays and lem:margins-region-one.
- **Tool runs.** I applied the patches to temporary copies of P. assemble.py --check and lint.py --chapters gave the
  same result on each copy:
  - copies: P unpatched; P with the referee's patches.json; P with patches.final.json;
  - assemble.py --check: "labels 5511, computations cited 0, problems 0";
  - lint.py --chapters: "62 file(s), 5511 label(s) defined, 0 hit(s)".
- **Overlap.** I searched every .json under S/fullread for entries on this chapter: 39 entries in RR45 (final), RR47,
  RR48 (and final), R2-V/xunit, RR49 and RR50.
  - Their old strings sit at lines 48–5172. None overlaps or shares a line with 6801 or 6823.
  - RR49's M1 range (3269–4953), being worked by W-RR49 and R2-Z, is far from these sites.
  - All 41 entries (theirs plus my two) applied in sequence to one copy without a miss. assemble --check and lint stayed
    clean.

### The referee's checks

I ran c01–c08 from a copy (c09 was not run; it rewrites patches.json). The tools were sympy 1.14.0, mpmath 1.3.0 and
python-flint 0.9.0 under python3 at nice 19. Every output is byte-identical to the referee's `.out`, except c02's
random spot lines.

What can fail, and so is evidence:
- **c01, c02, c04, c06.** Every printed residual is an exact sympy simplification of (computed − printed). A wrong
  formula in the paper would print nonzero.
  - c01: eq:loc-dm, Dℋ, the |δK| identity, c = β_K − 2/3, the seed form and the charge-flux residual. The Γ(ψ = 0) =
    4μ/R line is read by eye.
  - c02: β_K and the closed form of Γ/E²; its spot lines evaluate the same two expressions, so they are redundant.
  - c04: the static Christoffels and Ricci, eq:loc-scal-exact, and at j = 1, 2, 3 the momentum, |k|², tr k, C(A, F)
    and E_V against direct S³ integration; also the z-identity, 𝔢_K, the Z map and the l = 0 items.
  - c06: the five identities and the Kodama–Ishibashi match. The typed W_S agrees with eq:rw-potentials
    (64-rw-gauge); I compared it. Also the coefficient test of lem:loc-positivity.
- **c03.** The residuals are real, but only for the one eigentensor T_0 (k_T² = 6). eq:loc-tensor-variations, the
  flux identity and lem:loc-tt-second are tested at k_T² = 6 only, not for general k_T.
- **c05.** The printed numbers are compared with the paper by eye; the script asserts nothing.
  - These lines can fail: the τ bracket, the v̂ values, the four bump-derivative residuals, b2(y1) ≈ 0, the q3 and q4
    sign changes, ∫|β″| = 4 sup|β′|, K − table = −4.5 × 10⁻⁶ (the bound is 5 × 10⁻⁵, 83:7471), the Cramer values of
    l1 and l2, ∫φ2 ≈ ∫Rφ2 ≈ φ(5.75) ≈ 0, the source sum 6.5173 and eq:bg-nk-packet.
  - These are arithmetic on typed constants, not independent computations: the μ3-interval line, and the φ⁗ bound
    built from the typed 21.093.
- **c07.** Rigorous arb lower bounds over 4000 sub-intervals, an independent subdivision with the tube of
  prop:margins-seed (b) as stated (83:7912–7913): (a) ≥ 0.6195 against 0.4475, (b) ≥ 0.6088 against 0.048, and
  W ≤ 0.6536. These can fail.
  - The "point values" lines are orientation only and cannot fail.
  - The "end values" are printed, not compared. I compared them with the seed-cells table at R = 0.70, 0.7726, 1.1354,
    1.2080 and 1.861; all agree to seven decimals. The coefficients and μ_s match the seed-profile table.
- **c08.** The Ψ_1 and Ψ_2 residuals can fail, and so can the arb box bound Γ/E² ≥ 10.40254 against the printed
  10.4024.
- **Not covered.** No referee check touches the finding itself: the shifts of (a), and the summation of the
  generators. My check below covers both.

### Checks I ran

- R2-AC/checks/r2_sum_generator.py, with its output in r2_sum_generator.out. It uses sympy 1.14.0 and is exact. It
  tests the summed generator for arbitrary class potentials, has four negative controls, and does the per-mode
  reduction to (a). It runs in 16 s.
- R2-AC/work/overlap.py, applyp.py, applyall.py and mkfinal.py. They handle the overlap search, applying the patches,
  and the uniqueness, length and label checks.
- The copies of the referee's checks and their outputs are in R2-AC/work/rr51checks/ (`*.mine.out`).
