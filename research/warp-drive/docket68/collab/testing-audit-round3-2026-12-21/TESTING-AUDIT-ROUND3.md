# Testing audit, round 3, 2026-12-21

**Ruling:** M items 600 and 601. These are five principles not used in rounds 1 or 2, tested under round 1's
instructions. No repair is made until the findings are quantified.

**Revision audited:** `lach-matt/warp-theory-collaboration` `main` at `20dbeb2`, after the round 2 repairs (#40,
tree `cb4d0dd`).

**Reproduction:** the scripts in [`scripts/`](scripts/) take the audited checkout as their first argument. Their
saved outputs are in [`outputs/`](outputs/).

## The five principles

1. **Addition of angular momenta.** The rule is |j₁ − j₂| ≤ J ≤ j₁ + j₂, with j₁ + j₂ + J an integer: a
   three-coordinate inequality law with a parity rule. It is tested over 2j from 0 to 6, a box of 343 cells
   holding 106 lawful triples.
2. **Pick's theorem, A = I + B/2 − 1.** This is a linear law with half-integer values, tested on 89 lattice
   polygons giving 26 distinct triples.
3. **The ideal gas law, PV = nRT.** This is a product law, tested on 52 exact states and again on the same states
   with T read to 0.1 with a random error.
4. **The Rydberg formula for Hα.** The predicted wavelength is 656.470 nm. It is compared with NIST's vacuum line,
   656.4614 nm, and its air line, 656.279 nm, through `quantity.compare`.
5. **Natário's zero-expansion construction.** This tests the warp-relevant Natário preflight chain.

## Findings

### R3-1 — Medium. A domain convention cannot be declared

- **The profile.** The convention profile has exactly five fields, all from general relativity: metric signature,
  curvature sign, stress sign, index order and the normalization of G. Adding any other field, for example
  `medium: vacuum` against `medium: air`, is refused as "incomplete convention declarations".
- **The result.** The program decides comparisons that cross such a convention. The vacuum and air wavelengths of
  the same Hα line, each declared under the same five-field profile, come back `CONDITIONAL ABOVE`. The 0.18 nm
  difference is the refractive index of air, not a property of the line. (`b4_rydberg`)
- **The same gap elsewhere.** Gaussian against SI electromagnetic units, and any other field's sign or
  normalization convention, fall into it too.

### R3-2 — Low. No unit for wavenumber

- **No inverse length.** The unit vocabulary has no inverse length, so a Rydberg constant or a wavenumber in
  m⁻¹ cannot be stated.
- **Prefixed units are refused by design.** Nanometres are refused because comparison applies no scale
  conversion. The value has to be written in metres, with an exponent.

## What passed

- **Angular momentum.**
  - With all 106 lawful triples as rows, 69 candidates are unanimous, all 69 violate the rule, and the lattice
    gate refuses all 69: the parity j₁ + j₂ + J ∈ ℤ.
  - From rows with j ≤ 1 only, 5 candidates are unanimous, and all 5 are refused.
  - Holding out each lawful triple gives 41 `true`, all lawful, and 65 `UNDECIDED`.
  - Exchanging j₁ and j₂ changes 0 decisions. (`b1_angular`)
- **Pick's theorem.** All 6 unanimous violators are refused by the affine gate. The relation it prints,
  `-2*A + 2*I + 1*B = 2`, is Pick's theorem doubled. (`b2_pick`)
- **The ideal gas law.** All 173 unanimous violators are refused by the polynomial gate, from the exact states and
  from the rounded ones. (`b3_gas`)
- **Units and numbers.** Exponent forms are accepted, and nanometres are refused rather than silently scaled.
  (`b4_rydberg`)
- **Cost.** The automatic degree is 2 for Λ's 976 rows over 8 coordinates, and its gate runs in 0.41 s. It is 2
  for Λ₉'s 1,654 rows over 9 coordinates, where the gate runs in 1.49 s. (`x3_cost`)

## Not a defect

**Natário.** The registered chain is `warp.natario.null_optics_open`, an open literature question about the null
optics of the construction. It is not Natário's theorem. Its six requirements are listed, among them θ_E = div X
as separate from the null expansion. The construction's own conditions, unit lapse, flat slices and a
divergence-free shift, are referenced by name rather than offered as declarable facts. That fits a chain about the
construction's null optics, not about its existence. No binary is issued. (`b5_natario`)
