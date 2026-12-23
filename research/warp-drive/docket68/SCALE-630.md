# The scale at which "no classical offset" holds (item 630)

M, 630: "So "no classical offset" fixes ℓ only once a scale is named - this sounds like a law of observation"; "Do you
want to name the scale at which "no classical offset" holds - yes, we need to fully explore this".

This is the board's exploration. Instrument: `lemmas/ell_scale.py` (S0-S7, selftest 8/8, mutants 4/4), on
`lemmas/ell_graviton.py` (item 629). Nothing here moves a row. Under 441, M's reading is carried as a named reading,
M-OBS-LAW, until it is proved.

## 1. What is observable, and what is relative (exact)

The plane's offset as observed, ρ_obs, is the sum of two parts:
- the classical tension's offset, σ_cl(μ);
- the quantum measure term, ρ_q(μ).

The graviton's part runs with the scale μ at which the split is made, 16π²ℓ⁴ dρ_q/d ln μ = −135/128. That
coefficient is its ζ(0), the same in every regularisation. σ_cl runs by exactly the opposite amount, so ρ_obs does
not run.

So the total is observable and the split is not. Two witnesses who split at different scales attribute different
amounts to the classical tension, and agree on the total. That much is exact, and it is the renormalization group's
invariance of observables. The literature says the same of the tension terms: they "can only be fixed by imposing
suitable renormalization conditions which relate them to observables" (Garriga, Pujolàs and Tanaka 2000, READ).

M's reading goes one step further. **There is a preferred split: the classical offset vanishes at the witness's own
scale.** That is a renormalization condition, σ_cl(μ_w) = 0. Together with the observed dark energy, it fixes ℓ once
μ_w is known. M's 610 asked that the bulk be pictured as a witness would see it, with "relativity rules apply". The
first part above is that relativity, applied to the offset.

## 2. What naming the scale does

- **As a multiple of the pixel.** Take μ_w = 1/(κℓ), with κ a pure number (607: "ℓ is the pixel for any 4D
  object/spacetime"). Then λ⁴ = c4(κ)/(16π²) is a pure number too, the same at every ℓ, and ℓ = λ L_DE follows. σ's
  freedom becomes κ's. In zeta-function regularisation:
  - a positive offset (de Sitter) needs κ > 1.14033;
  - the window (λ ≤ 0.12040, ℓ ≤ 10.607 μm) needs κ in (1.14033, 1.17678];
  - the tie sits at κ = 1.14899.

  The band is 3.20 % wide. That width is the same in every scheme, because it is set by the logarithm's coefficient.

  *[Item 631 (`PIXEL-631.md` section 3): no witness on the plane realises this band. Under this split every witness
  that weights its modes positively has κ_w < 1.0857.]*
- **As a fixed length X.** If the offset vanishes at a fixed length X, then ℓ = X/κ with κ in that band. ℓ is in the
  window exactly for 0.761 nm < X ≤ 12.482 μm.

## 3. Every scale the record names (zeta scheme, ℓ solved self-consistently)

| scale at which the offset vanishes | outcome |
|---|---|
| l_P; the plane's bit cell 2√(ln 2) l_P | anti-de Sitter at every ℓ (c4 from −62 to −73) |
| l₅; the bulk's bit cell (4 ln 2)^(1/3) l₅; λ_P = 5.949 l₅; 6 l₅ | anti-de Sitter (c4 from −40 to −48) |
| the README's hole r_h | anti-de Sitter (c4 from −30 to −37) |
| ℓ/6, ℓ/3, ℓ itself | anti-de Sitter (c4 = −2.03, −1.30, −0.14) |
| 2ℓ (position 2's radius at 139 (1)) | ℓ = 21.80 μm, above the window |
| L_DE = 88.1 μm | ℓ = 25.78 μm, above |
| 1 mm (the torsion balances' range) | ℓ = 33.83 μm, above |
| the Hubble length | ℓ = 72.79 μm, above |
| the window's top, 10.607 μm | ℓ = 9.14 μm, inside, but circular: the top is a bound, not a scale of the theory |

No scale of the theory that the record names falls in the band. Everything shorter than the pixel gives
anti-de Sitter, and everything well beyond it gives ℓ too large.

## 4. A physical reading of "the witness's resolution"

The zeta function's μ is a bookkeeping scale, not a measured one. M's own rulings suggest a physical one:
- 606: below the resolution unit is unphysical for a 4D object;
- 607: ℓ is the pixel;
- 612: each witness cell has a clock.

A witness who resolves down to L sees only modes longer than L. The proper-time cutoff t > L² does exactly that.

- **The method.** Its effective action is zeta's at μ = e^(−γ/2)/L, plus power terms from the heat-kernel
  coefficients a₀ to a₂. Per polarization, on one-sided AdS₅ per unit plane, with k = L/ℓ, the power terms are
  −[1/(40√π k⁵) + 1/(16k⁴) + 1/(12√π k³) − 3/(32k²) − 2/(45√π k)]. The coefficients are Vassilevich's (5.29)-(5.33),
  READ. They are checked here where the answer is known:
  - the S² hemisphere, exactly: the curvature terms of a₃/₂ give 1/4, and the other sign of R_anan would give 5/12;
  - the unit disk, from Bessel zeros: Dirichlet and Neumann a₁, a₃/₂ and a₂ to better than 1e-5.
- **At the pixel itself, L = ℓ.** c4 = +0.1419, so the offset is positive. λ = 0.1731, so ℓ = 15.25 μm: 1.44 times the
  window's top, which Tan et al. 2020 exclude at 68 %. No 95 % top is published.
- **The window** needs L/ℓ in (0.9451, 0.9568], a resolution 4.3 to 5.5 % finer than the pixel.
- **Read the pixel as a diffusion length** instead, 2√t = L. Then c4 = −7.58, strongly anti-de Sitter. "Resolution"
  has to be defined to a few per cent before the reading predicts anything.

*[Item 631 (`PIXEL-631.md` section 6): the proper-time cutoff at L = ℓ is a resolution of the 5D bulk; on the plane
it equals cells 2.5 to 3.4 pixels across, not one. It counts the bulk's heat-kernel terms, which renormalise ℓ and
G₅, and it stops at a₂ where the dropped terms are 27 times the window's width. The figures in this section are kept
as recorded; derived from the pixel on the plane, the offset is anti-de Sitter.]*

*[Item 632, a correction (`WITNESS-632.md` section 6): done exactly, this cutoff at L = ℓ gives c4 = −0.407, not
+0.1419. The sign was wrong: the expansion was stopped at a₂ where it does not hold. The 15.25 μm, the band
(0.9451, 0.9568] and section 5's lines that use them fall; the exact law and the κ band stand.]*

## 5. What this says, and what a law would need

- **Exact.** Only the total offset is observable, and its split is relative to the witness's scale. That is the part
  of M's reading that is a law already.
- **Computed.** For "no classical offset at the witness's scale" to give a positive dark energy inside the window,
  the witness's scale must sit within 3 % of a definite multiple of the pixel:
  - 1.14 to 1.18 ℓ in zeta-function regularisation;
  - 0.945 to 0.957 ℓ as a resolution cutoff.

  At the pixel exactly, the cutoff reading gives ℓ = 15.25 μm. That is near the experimental frontier, not far from
  it.
- **The test.** Once the scale is named, λ is a pure number and ℓ = λ L_DE. Short-range gravity near 10 μm measures
  it, which is route B of FIVE-628 section 1. The law of observation turns σ into a number an observation decides.
- **What it would need to be a law.** A derivation of the witness's scale to 3 %, in a scheme fixed by an observable.
  The record has three places it could come from, and none is computed yet:
  - the pixel's own definition (607);
  - the resolution units of T5 (H3: l_P² on the plane, l₅³ in the bulk);
  - the 8D witness of 610-612, whose cells carry their own clocks.
- **Named, not proved.**
  - The graviton as five minimal scalars at the quantum level (item 629's open condition).
  - One loop.
  - Each realization of "scale": the zeta μ, and the proper-time cutoff with its shape.

## 6. A precision note on item 629

The finite part H₁ that `ell_graviton.py` G4 reports, 0.0881207138, sits 5e-9 from the value a 30-digit evaluation
gives with the Debye series switched in at ρ = 14, 0.0881207087. A standard-library quadrature agrees with the latter
to 1e-10. The difference moves c4 by 2.5e-8 and no figure above.
