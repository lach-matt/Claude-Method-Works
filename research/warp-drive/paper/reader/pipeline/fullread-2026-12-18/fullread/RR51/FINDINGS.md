# RR51 — findings

**Unit.** RR51, printed Chapter 53: `83-localised-data.md` lines 6114–7926, the whole of the file from line 6114 to its
end. The file has 7926 lines; UNITS.tsv gives 7927. Sections: Momentum seeds; Matter; Seeds that perturb the metric;
Outside the apparent horizon; The sign of the charge; The background below R_*; The margins of the angle-localised
families.

**Files read** (paths relative to `research/warp-drive/paper/reader/`):

| file | md5 | lines read |
|---|---|---|
| chapters/83-localised-data.md | 68354adc351ffbe441295f0a5c702c6d | 6114–7926, read through twice; 1–170 and 5775–6113 for definitions |
| chapters/48-s29-linear-stability.md | 30847a4051dcab40bbab19854b30d8bb | lem:ix-1-1, lem:ix-2-1 |
| chapters/64-rw-gauge.md | b113d33a2184cdc02c12231bb1ed0ec8 | lem:gd-1-2, lem:rw-potentials |
| chapters/34-s15-linearised.md | 86555dcd5b63c36b3c3266b8c7e14a3d | eq:s15-ki-q |
| chapters/95-standard-results.md | 8060f7c5ec3f4d858cfd4281fd01d3e2 | thm:std-racz-hyperbolic, thm:std-cd-constraints, labels |
| chapters/96-tables.md | 9aeb0804a5326c45e0c79189df629544 | sec:table-bump, sec:table-seed-profile, sec:table-seed-cells |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | all |

**Times.** Start Fri Dec 18 07:06:52 UTC 2026; end Fri Dec 18 07:55:44 UTC 2026 (`date -u`).

**Computations.** These were redone independently. Every script is in `checks/` and runs as it stands; outputs are in
`checks/*.out`.

- **sympy, exact.** Used for every algebraic identity.
  - c01: the momentum-seed formulas, the charge flux identity, and Γ.
  - c02: the closed form of Γ/E².
  - c03: T_0 and the tensor second variation. The S³ integrals were done in x = sin²ϑ.
  - c04: the static slice and its scalar modes, for degrees 2, 4 and 6 against direct S³ integration. Also the Z map
    and the l = 0 part.
  - c06: the five identities, P_2, P_1, P_0, P̃_0, 𝔷, Qp, the Kodama–Ishibashi match, and positivity.
  - c08: the region-three-end formulas.
- **mpmath at 40 digits.** c05 covers every printed decimal checked: F(6.5) − F(5), the bracket on R_*, the values of
  v̂, the bump and its table, q3, q4 and their roots, K, l1 and l2, the values of φ, x*, the bounds on φ′, φ‴ and φ⁗,
  the source sums, and the bound on the μ3 interval.
- **python-flint arb, 120 bits.** These give rigorous enclosures.
  - c07: the lower bound on Γ/E² over the seed region and its tube (4000 cells), and the bound W < 1.
  - c08: the Γ/E² box at the end of region three.
- **By hand, with exact rationals.**
  - The chain-rule coefficients of lem:margins-curvature (a).
  - The shell bounds before and after the shell.
  - Cells 35, 36 and 54.
  - The error budgets and the shell error recursion (E^P, E^R, E^μ, E^v).
  - The −6.86 × 10⁻³ remark.
- c09 writes `patches.json` and checks the uniqueness of `old` and the lengths of the lines.

## Counts

| grade | count |
|---|---|
| M | 0 |
| m | 1 |
| n | 0 |

## Findings

### RR51-m1 (m) — the mode generators are not assembled into one generator

**Location.** 83-localised-data.md:6800–6801, the end of the proof of thm:loc-outside.

**Quote.** "So Q ≤ 0, and Q = 0 exactly when every mode is gauge, that is when δ is gauge. ∎"

**What is wrong.** A gauge seed is defined at 5902–5905 by one smooth generator. It must vanish near the outer
sphere and equal a constant multiple of ξ near the inner one. The proof shows something weaker for Q = 0:

- every tensor mode vanishes;
- every scalar mode of degree l ≥ 2 is the shift by its own (α̃, β̃, ψ) from lem:loc-scalar-reduction (a);
- the l = 0 part is the shift along ψ_g n + R𝔤∂_R from (d).

A class seed generally has infinitely many modes. The step "every mode is gauge ⇒ δ is gauge" therefore needs those
generators to sum to a smooth vector field with the boundary behaviour the definition asks for. That step is not
stated. The splitting paragraph (6648–6649) proves convergence of the mode expansions of the data, and so of 𝔈_V and
𝔈_K. It does not prove convergence of the generators.

The generator coefficients come from the data through inverse operators: β̃ = −e/2, α̃ = −Rf(b − Re′/2) and
ψ = −R²z. So convergence is not a restatement of convergence of the data.

No result fails. The missing step follows from lem:loc-harmonics (a), which is lem:gd-1-2.

**Evidence.**
- The proof of thm:loc-outside (6793–6801) and lem:loc-scalar-reduction (a) and (d) (6596–6599, 6629–6632) give
  generators only mode by mode.
- No line of the unit sums them (`grep -n "summed over\|over the modes\|every mode"` finds only line 6801).
- The splitting paragraph covers the data and the energies, not the generators.

**Why the missing step holds.** On each sphere R = const, lem:loc-harmonics (a) writes three pieces of the data
through potentials:

- h_(R·)|_(S³) = dβ, with β = R Σ b_j S_j;
- the (D̂D̂ − (1/3)γ̂Δ̂) part of h|_(S³) as (D̂D̂ − (1/3)γ̂Δ̂)𝓉, with 𝓉 = R² Σ e_j S_j;
- the same part of k|_(S³), with potential R² Σ z_j S_j.

Each potential depends linearly on the data on that sphere and is smooth (lem:gd-1-2 (d), with the derivatives
included), and each vanishes where δ vanishes. So the summed generators are smooth vector fields, compactly supported
in the band:

- Σ α̃_j S_j = −Rf(β/R − R∂_R(𝓉/R²)/2);
- Σ β̃_j ∂_ϑS_j ∂_ϑ = −½ grad̂(𝓉/R²);
- Σ ψ_j S_j = −R² Σ z_j S_j.

Adding the l = 0 generator gives one generator, equal to c N_s n = c ξ near the inner sphere.

**Repair (local).** The exact old → new pair is in patches.json.

- old: `every mode is gauge, that is when δ is gauge. ∎`
- new (five lines, each at most 113 characters):

      every mode is gauge, that is when δ is gauge: by [[lem:loc-harmonics]] (a) on each sphere R = const, the
      h_(R·) part and the (D̂D̂ − (1/3)γ̂Δ̂) parts of h|_(S³) and k|_(S³) have smooth potentials, zero where δ is zero,
      whose harmonic components are, up to powers of R, the b, e and z of the modes; so the generators of
      [[lem:loc-scalar-reduction]] (a), summed over the modes, and that of (d) add to one smooth generator, zero beyond
      supp δ and a constant multiple of N_s n = ξ on its inner side. ∎

## Hardest steps checked and found right

1. **The charge flux identity of the momentum seeds.** 𝔮 − 𝔡 − ∂_ϑ𝔄 − ∂_R𝔅 = 0 holds identically for arbitrary ν, G
   and β with E = exp F, F′ = 𝔞 (c01). With ψ = 0, Γ = 4μ/R.
2. **Γ/E² in closed form.** The closed form (A0–A3, n0) checks (c02). The rigorous arb bound over the seed region and
   its tube (c07) gives:
   - a minimum of at least 0.6195 against the claimed 0.4475;
   - at least 0.6088 on the tube against the claimed 0.048;
   - W ≤ 0.6536 < 1 on the tube.
   The discriminant and ψ_s′, ψ_s″ at 1.181 are as printed.
3. **The tensor second variation.** The tensor flux and the sign statement (a) check. Further checks:
   - T_0 is transverse and trace-free with Δ̂T_0 = −6T_0;
   - ∫|T_0|² = 3/2 and ∫D²Scal = −3;
   - the first-order ℋ and ℳ vanish;
   - the pointwise [(tr K)² − |K|²]_2 and [ℳ_R]_2;
   - the determinant and −2T_m√G.
   All are exact (c03).
4. **The scalar modes on the static slice** (c04 and c06), all exact:
   - eq:loc-mom-modes and eq:loc-z-identity;
   - eq:loc-ek, both the 𝔢_K identity and the Z map;
   - eq:loc-c and eq:loc-moncrief;
   - E_V(A, F) against −R³∫[Scal]_2/‖S‖², by direct S³ integration at degrees 2, 4 and 6;
   - the five identities through P_2, P_1, P_0, P̃_0, 𝔷′/𝔷, P_2𝔷², P_2𝔷𝔷′ and the coefficient 27m Qp/(32k²R²H_KI²);
   - Qp equals eq:s15-ki-q, and fQp/(16R²H_KI²) = V_S of lem:rw-potentials;
   - lem:loc-positivity: the discriminant −40076400, and every coefficient is nonnegative at m = 12 + t.
5. **The l = 0 part.** (ln(ς/f²))′ = −2(1 + ς)/(Rf), C(ς/f², 0) = 0, and w_ψ = (fN_s/R)(ψ/N_s)′ (c04).
6. **Hyperbolicity margins and the background tools.**
   - The bracket on R_*: τ changes sign between 3.43718006 and 3.43718007.
   - The v̂ values; the bump and its table, with ∫|β″| = 4 sup|β′| and K within 5 × 10⁻⁵ of the table.
   - The roots of q3 and q4 inside their stated intervals, with second and third derivatives of the stated signs.
   - The bend φ: its values, its minimum x* and its derivative bounds.
   - eq:bg-nk-packet, N_κ in region three and the product formula for κK^l_l, all exact.
   - The Γ/E² box at the end of region three: ≥ 10.40254 against the printed 10.4024 (arb).
   - The source sum Σ(|Ã0| + 2|Ã1|/h) = 6.5173 ≤ 6.52.
   - The shell error recursion and the chain-rule coefficients of lem:margins-curvature, by exact arithmetic.
   - The μ3 interval of thm:bg-margins (a), within 1.41 × 10⁻⁵ of μ_s.
7. **The Kruskal transfer to a static slice (lem:loc-transfer).** The causal bookkeeping of S_in and S_out, the
   deformed slice Σ″, and the converse via lem:loc-gauge-unique and averaging check.
   One remark, below grade: the clause "Σ̂ meets S_in × S³ in those with √μ < R < R1′" presumes the natural continuation
   of Σ_τ0 in M_μ. That continuation is the one meant, and nothing depends on the remark.

Lines not reached: none.
