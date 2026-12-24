# The 95 rows with gravity shared (item 671)

M, 671: "Yes, 276 is about the README's passage only, recheck the rows." Every row of the register was read against
one gravity shared by our bulk and position 2's: G₅ = 1.5 Gℓ, ℓ from 0.445 nm to 6.12 μm, three times the bulk's
corrections at the large end, one response to both universes' matter, and no mirror at our plane. Three agents in this
session read about a third of the rows each, and I reconciled the three reports and checked their main finding myself
(`lemmas/pair_hole.py`). **Nothing in the register has been changed.** The reasons are in `SHARED-671.md`.

*[Item 676 (`ROWS-676.md`): read again with the bulk filled with magnetic charge, as M ruled. Of the 11 rows in group 1,
nine hold again if the hole carries magnetic charge; Z2rs and E1x still do not. And a correction to this page: a large
hole shrinks as it ends, and at 1.1 ℓ it would slide off too. I3, CLOSE and E1u owe an argument for that, and I missed it
here.]*

| Verdict | Rows |
|---|---|
| 1. do not hold as worded | 11 |
| 2. need an argument the record does not have | 13 |
| 3. stand, with a new argument given here | 10 |
| 4. stand, with a figure or a word to change | 22 |
| 5. stand as they are | 39 |

*[Item 684 (`OTHERSIDE-684.md`): read again in `ROWS-684.md` with the same bulk on both sides of our plane and
position n elsewhere. 83 stand, 10 need an argument, 2 don't hold as worded.]*

## 1. Rows that do not hold as worded

| Row | What fails |
|---|---|
| H2tu | the hole's trace on our plane is r_h only at its equator, where it does not stay; 0.60 r_h at the balance. Large end stands, its correction 3 times larger (0.062 → 0.186 (ℓ/r0)², an area and not a radius) |
| O3s | the hole leaves our plane during the hold, in about 10⁷ clocks of 10¹⁵ |
| O3gs | leaves out the hole's motion off our plane, which the mirror had excluded (g0_small.py:25) |
| Z1ts | the five-dimensional zero stands; the plane's reading of zero needs the plane at the equator |
| Z2rs | as Z1ts |
| B2ts | Tangherlini stands; "the plane totally geodesic" does not (localized_hole.py:20) |
| M1s | the reading of the mouth is at the equator (m1_small.py:35, 43); its mass and its long reach stand |
| G0s | no static mode at l ≥ 2 stands; the position is not free, and is not kept |
| WRITEs | "held through the whole write": the hole is gone after about 10⁻⁷ of it |
| E1xs | "nothing of our E crosses": about 0.3% leaves through position 2's bulk |
| E1x | the same, at most 1.9 × 10⁻⁴ through the bulk's gravitons, two thirds of it on position 2's side |

## 2. Rows that need an argument the record does not have

| Row | What is missing |
|---|---|
| G1 | E(N) keeps its form at both ends; "one static corridor for each N" now holds from 1.2 ℓ up (pair_hole), and not below 1.1 ℓ |
| G3 | the sizes stand; the middle as G1 |
| GMID | solved again for two unlike bulks from 1.22 to 20 ℓ (pair_hole H5); below about 1.1 ℓ there is no held hole |
| B3s | its cells use the static small hole (b4d_small.py:39, 85) |
| B4ds | as B3s, for the hold |
| O3 | the published stability is for a plane with a mirror; pair_hole H6 finds the hole held in the one new direction, at rest only |
| WRITE | as O3, through the write |
| M1P2xs | needs a second outside for position 2; one shared surface has one (tau_share, 310). The junction on its face goes if the inside carries the pair's push |
| M1P2x | as M1P2xs; warp order 6.2 × 10⁻⁴ → 1.9 × 10⁻³, README density 2 → 3 (ℓ/r0)² |
| E1us | "no influence back" is now said of the README only; position 2's fields share our metric and may take up to half of E |
| E1u | as E1us |
| CLOSEs | as E1us: with as many kinds of particle there, the life is 4.3 × 10¹⁴ clocks and not 8.57 × 10¹⁴; close_small.py:68 cites 276 against gravity, withdrawn |
| CLOSE | as CLOSEs: at least 1.22 N clocks and not 2.417 N |

## 3. Rows that stand with a new argument

| Row | The argument |
|---|---|
| Z1q | stands for a mirrored plane. For ours, to first order: 8πG(τ₁ + τ₂)(k,k) = R4(k,k) + [ℓ₁R5₁ + ℓ₂R5₂](n,k,n,k)/(ℓ₁ + ℓ₂), with G = 2G₅/(ℓ₁ + ℓ₂). The bulk's own term is still zero |
| Z3c | dH/dt ≤ 0 and w ≥ −1 follow as before if both universes' matter keeps null energy and the bulks' dark radiation, (C₁ + 2C₂)/3, is not negative |
| Z3d | as Z3c; the fits already measure the sum |
| B1 | the one surface with both universes' matter meets Gauss and Codazzi, side by side (b1_matter.py:69) |
| B2t | each side is Figueras and Wiseman's solution at its own ℓ; the two sources add to 3ℓ². Only the mean bend is umbilic |
| B3 | through B2t |
| B5a | a ray that crosses gathers only the sum, ¾σ + ρ₁ + ρ₂ + 5.25 × 10⁻¹⁰ J/m³, all positive. 322's offset and 276 are not needed. One side's share alone need not be positive near a hole |
| B5c | the crossing gathers ¾σ with no matter; README density 2 → 3 (ℓ/r0)² |
| B5px | as B5a |
| M1 | for r0 ≫ ℓ each side is the same solution at its own ℓ, the source 3ℓ²; mass and heat are as before |

## 4. Rows that stand, with a figure or a word to change

Figures are for the old top and the new.

| Row | What changes |
|---|---|
| G2 | at the example README and the new top 1.404 × 10⁹ → 1.473 × 10⁹ J; the ½Gℓ reading goes |
| H3 | l5 at the top 1.405 → 1.339 × 10⁻²⁵ m; at the floor the same |
| H2txs | one G, so one bit area; "its own" is ours |
| H2tx | as H2txs |
| O1a | "the README's passage is one way; gravity passes both ways" |
| O3g | stands on Dafermos and others; the mirrored support goes; 3 times the correction |
| Z1t | 3 times the size, same signs |
| Z2r | −0.00643 → −0.0193 |
| B4d | 2.25 → 2.36 J; its end is B4ds's |
| B5cs | 1.7 → 1.40 × 10⁻¹⁵ m |
| B6' | σ = c⁴/(2πGℓ²) for our plane; σ and both planes' offset together define the shared plane |
| E2u | 2.7 × 10⁻³ → 4.0 × 10⁻³ clocks |
| E2x | as E2u |
| E3 | 1.404 → 1.473 × 10⁹ J, still under the ceiling |
| E4rs | −4.4 × 10¹⁴ → −4.0 × 10¹⁴ E |
| E4r | −0.031 → −0.093 (ℓ/r0)² E |
| FARs | U/ℓ 1.36 → 2.24 × 10⁻¹⁰; the hole's drift needs a wider surface, which F3 allows |
| FAR | the far field is the same strength; only its ℓ² part is 3 times larger; ℓ/m at the crossover 1.60 → 1.95 |
| SETTLE | 2.5 → 7.5 × 10⁻³ |
| FACE2s | 5.3 → 5.6 × 10⁷ J |
| SOURCEs | the wave length and the small end's seeds do not move; the 20ℓ seed 801.7 → 784.4 l5², which derived_go and mots545 have not been run at; half the emitter stands in position 2's bulk |
| SOURCE | as SOURCEs |

## 5. Rows that stand as they are

H1, H2, O1bs, O1cs, O1b, O1c, O2, Z3a, Z3bs, Z3b, Z3q, B2, B4a, B5pu, B5b, B6, B8, B7, I1, I2, I3s, I3, E2us, E2xs,
R0, R1, R2, R3, R4, R5, R6, RECON, ENCODE, ARRIVALs, ARRIVAL, SETTLEs, SETTLEa, FACE2, QB.

Eight of these rest on a row in groups 1 or 2: O1bs, O1cs, O2, Z3bs, I3s, I3, E2us and E2xs. So do six in group 4
(H2txs, H2tx, B4d, E2u, E2x, E4rs) and B3 in group 3.

## Notes on the record

- **276 was not only the board's reading.** At 324 M confirmed it as covering position 2's mere presence ("correct",
  H-ONE-WAY-INCLUDES-PRESENCE). 671 supersedes that too, for gravity.
- **Two older slips, not from 671.** `face2_open.py:106` and `passage_est.py:173` use α = 27Z/(491520π); the right
  figure is 27Z/(122880π), which `close_large.py` computes and misprints in its text (line 29). The large end's write
  is 2.72 N clocks and not 10.9 N. And row H2tu calls an area's 0.062 a radius's.
- **Not checked:** the owners' selftests were not rerun; the reader's edition and the bounce's proof (QB) were read
  only for where ℓ and G₅ enter; the large hole's stability between unlike bulks beyond a hole at rest; mots545 and
  derived_go at the new seed of 784.4 l5².
