# The witness's scale, derived from the pixel (item 631)

M, 631: "Yes, derive the witness's scale from the pixel reading".

This is the board's derivation. Instrument: `lemmas/ell_pixel.py` (X0-X7, selftest 12/12, mutants 5/5), on
`lemmas/ell_graviton.py` (item 629) and `lemmas/ell_scale.py` (item 630). Nothing here moves a row. M-OBS-LAW stays
a named reading under 441.

## 1. The pixel, in M's words

- 606: wavelengths below the resolution unit are "unphysical for any 4D object or smaller"; the pixel is "essentially
  a quibit", and it "defines the wavelength" of the primordial quantum gravity field.
- 607: "ℓ is the pixel for any 4D object/spacetime".
- 612: each pixel represents a spacetime, and "every witness cell carries it own time".

So the 4D witness's modes are the plane's 4-momenta, cut at the pixel. There are two exact ways to cut them: by
wavelength (nothing shorter than ℓ, 606) or by count (one mode per pixel, the qubit).

## 2. The witness's sum (exact)

In GPT0's flat frame, the plane's one-loop energy per polarization is a sum over the plane's 4-momenta p. Each
momentum carries the whole Kaluza-Klein tower:

16π²ℓ⁴ V0 = ∫ x³ G(x) dx,  with x = pℓ and G = ln K₁(x) + x + ½ ln x − ½ ln(π/2).

G is the Neumann function, normalised to the free half-line; it decays as 3/(8x). The conformal factor is 1 on the
plane, so p is the witness's own momentum.

- **The witness's part.** A witness that resolves its modes with a weight w(p) ≥ 0 has V0_w = ∫ w G.
- **The power-law part.** P_w = Σ_{k≤3} a_k ∫ w x^(−k), with a_k = 3/8, −3/16, 21/128, G's Debye coefficients. It is
  a polynomial in the cutoff: local, the part that zeta-function regularisation discards and that the classical
  offset absorbs. This is the split item 630 used.
- **The offset.** c4_w = 5 [(V0_w − P_w) + coc], with coc = −53/5120, 629's measure term. The witness's scale μ_w is
  the zeta scale that gives the same offset: c4(μ_w) = c4_w.
- **Controls.** With a sharp cutoff Λ, V0 − P − a4 ln Λ, plus the exact tail, is 629's finite part H at Λ = 8 and
  15, to 1e-8. And μ_w tends to e^(−1/2) Λ as Λ grows, with the remainder running as −a5/(a4 Λ).

## 3. The sign: no witness on the plane gives de Sitter (computed)

What is left after the power-law terms are taken out, g(x) = G(x) − Σ_{k≤3} a_k x^(−k), is negative at every x. It
is negative on a 20-digit grid of 4001 points over [10⁻⁴, 10³]. Outside the grid the leading term fixes the sign:
a4/x⁴ = −(27/128)/x⁴ above it, −a3/x³ below.

So V0_w − P_w = ∫ w g is negative for every positive weight: at every resolution and for every shape of pixel. With
the measure term at its zeta value:
- c4_w < 5 coc = −53/1024 = −0.0518, reached only in the limit of a witness that resolves nothing;
- μ_w ℓ > 0.92105, above the window's band [0.84978, 0.87694);
- in item 630's terms, κ_w < 1.0857, while the window needs κ in (1.140, 1.177].

The witness's own modes always pull the offset down. A resolution keeps, drops or damps modes; it never counts a
mode negatively, and that positivity is all the argument uses. (606 asked that the positive-geometry work be
considered here; this is where positivity enters.)

## 4. The pixel, made exact (computed)

| reading of the pixel (606, 607) | cut on the plane | μ_w ℓ | c4 |
|---|---|---|---|
| 606's wavelength: nothing shorter than ℓ | sphere, Λ = 2π/ℓ | 4.845 | −1.803 |
| Nyquist: a grid of spacing ℓ resolves wavelengths from 2ℓ | sphere, Λ = π/ℓ | 2.921 | −1.269 |
| one mode per pixel ("essentially a quibit"), isotropic (Debye) | sphere, Λ = (32π²)^(1/4)/ℓ | 3.581 | −1.484 |
| one mode per pixel, the sampling cell | cube [−π/ℓ, π/ℓ]⁴ | 3.496 | −1.459 |
| the pixel grid itself | the same cube, with the lattice's p̂ = (2/ℓ) sin(pℓ/2) | 6.036 | −2.035 |

All five are anti-de Sitter. Taking the logarithm alone, μ_w ≈ e^(−1/2) Λ, understates each scale. The finite-cutoff
remainder is −0.05 to −0.09 per polarization at the spheres.

The 4D integrals converge to 4e-11 between 16 and 24 nodes per panel. The power-law integrals, done through the heat
kernel, match direct quadrature to 1e-10.

## 5. The other bookkeeping: power-law terms counted (computed)

If the pixel is a physical cutoff and nothing is subtracted, the power-law terms are part of the offset. Then the
answer depends on two things the pixel does not fix:
- which of those terms belong to the bulk, and are absorbed into ℓ and G₅;
- how the determinant is normalised.

| bookkeeping | c4 | ℓ |
|---|---|---|
| free-half-line normalisation, the Nyquist sphere | +16.06 | 49.7 μm |
| free-half-line normalisation, the pixel grid | +47.45 | 65.2 μm |
| 5D proper time at L = ℓ, the plane's heat-kernel terms only (a½, a3/2, and a1's and a2's boundary parts), to a2 | +1.70 | 28.4 μm |
| the same with the bulk's terms too (a0, and a1's and a2's bulk parts): item 630's S5 | +0.142 | 15.25 μm |

*[Item 632, a correction (`WITNESS-632.md` section 6): the two proper-time rows are wrong in sign. Done exactly they
are −0.407 (all terms) and −0.406 (the plane's), anti-de Sitter, with no ℓ. The two momentum-cut rows stand. So the
paragraph below holds for those two only, and the sign of the power-law terms depends on how the cut is made.]*

All four are de Sitter, and all are above the window's top of 10.607 μm. The window needs 0 < c4 ≤ 0.0332. The
spread, from 0.14 to 47 in c4, comes from bookkeeping, and the pixel does not choose between the entries.

## 6. Item 630's S5, qualified (recorded, not repaired)

SCALE-630.md section 4 reports ℓ = 15.25 μm "at the pixel itself". Measured against the derivation above, three
things qualify it.

- **It is not the plane's pixel.** Its cutoff is a proper-time cutoff on the 5D bulk. Its logarithmic scale,
  e^(−γ/2)/ℓ, equals a sharp cutoff on the plane at Λ = 1.2354/ℓ. That is a Nyquist cell of 2.54ℓ, or a Debye cell
  of 3.41ℓ: the witness would resolve cells 2.5 to 3.4 pixels across, not one.
- **It counts the bulk's terms.** a0 renormalises the bulk's cosmological constant, and the bulk parts of a1 and a2
  renormalise G₅ and the bulk's curvature couplings. With ℓ and G₄ fixed by observation, those terms are absorbed.
- **It stops at a2 where the next terms are not small.** At the same logarithmic scale, the plane's finite remainder
  is −0.177 per polarization. For five polarizations that is 27 times the window's width in c4.

So 15.25 μm is one bookkeeping, the last row of section 5, and not a prediction of the pixel.

*[Item 632: the third point was decisive. The exact value has the other sign, −0.407.]*

## 7. What this says

- **Derived.** From the pixel, the witness's scale is 2.9 to 6.0 times 1/ℓ, depending on the pixel's shape, and the
  offset is anti-de Sitter, with c4 between −1.27 and −2.03. "No classical offset at the pixel" gives a negative
  vacuum energy at one loop.
- **Stronger.** Under the split item 630 used, where the power-law terms are classical, no witness on the plane gives
  the offset the observed sign, at any resolution or of any shape. Item 630's κ band is a statement about the zeta
  scale that no witness on the plane realises.
- **What stands.** S1's exact law: only the total offset is observable, and its split is relative to the scale. That
  part of M's reading is untouched.
- **What fails at one loop.** The preferred split at the 4D witness's own scale, as the source of the dark energy,
  under the conditions named below.
- **Named escapes, none computed:**
  - (i) count the power-law terms. That needs a principle for which terms count, and then the pixel gives 15 to
    65 μm, all above the window;
  - (ii) a measure term of the other sign in the witness's own scheme. Its zeta value is negative, and the argument
    uses that value;
  - (iii) a witness that is not on the plane: 610-612's 8D witness, or T5's bulk resolution units. A bulk-local
    resolution is not a weight on the plane's modes, so section 3 does not reach it;
  - (iv) beyond one loop, or beyond the graviton as five minimal scalars.

  *[Item 632 (`WITNESS-632.md`): (iii) computed, and it fails in both counts; (ii) closed for a bulk witness; (i) has
  no sign of its own. (iv) is open, with one more: a bulk field that counts with the other sign, a fermion.]*
- **Named, not proved.**
  - One loop.
  - The five-scalar equivalence (item 629).
  - The measure term at its zeta value in the witness's scheme.
  - The power-law terms classical (sections 2 to 4) or counted (section 5).
