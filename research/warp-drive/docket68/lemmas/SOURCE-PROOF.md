# SOURCE: the complete proof of its computations (SOURCEs and SOURCE; items 485-540)
*[Item 1033, which light is meant here. Its sums use: gravity's waves in the bulk (made by pushed masses and by the
hole's edge; not seen; no light); X-rays and gamma rays to look with (quick electrons that are stopped, cores that step
down). Elsewhere the word means light's pace. The shell that makes the hole is of the bulk's gravity waves here, no
light. (`LIGHTKINDS-1033.md`)]*

*First written* 2026-10-20, on M's item 538: "anything COMPUTED-THEORIZED should have a complete proof for the
computations". SOURCEs and SOURCE are COMPUTED-THEORIZED since 534. This file proves every computation they name, from
the instruments that compute it: reader A1-D5, emitter_process A1-D4, hf_limit5 H1-H6, hf_core5 C1-C5, hf_theorem5
F1-F7, seed_escape E1-E5, seed_types T1-T7, seed_derive D1-D7, seed_second Q1-Q6.

Labels:
- proved: a complete argument here;
- computed (exact): an instrument's symbolic identity;
- computed (numerical): an instrument's numerical result, with its method, its error control and the margin by which
  it clears what it must clear;
- READ: a source read at the passage quoted, in the instrument named;
- criterion: an order-one physical criterion, not a theorem;
- M's: a ruling.

## 1. The theorem

**THM-SOURCE.** For a README of N bits in the theorem's domain (N >= 7.12e9), with r_h and E5(N) the corridor's
(G1, G3), there is a source that:
1. reads the object into the README exactly (the device);
2. emits E5(N) as a round null shell of the bulk's own gravitational waves, carrying none of the README, arriving at
   once across the face's 3-sphere, at rest;
3. delivers that energy into the README's hole to within half a bit, (1/2) k T_H ln2, the seed included.

The README's bits then cross by the plane's own channel during the write (WRITE, passage_est), and position 2
recovers them exactly (R1, r1_exact). Those are other rows' computations and are cited, not re-proved.

**Hypotheses.** General relativity in five dimensions (the bulk's Lambda is negligible at the hole's scale,
r_h/ell = 8e-16 at the small end). Quantum mechanics. M's rulings 130, 136, 146, 147, 162, 386, 432 (2), 438, 491, 508
and 509.

## 2. Part A -- the read (reader)

**A1 (the definition; proved, computed exact).** R = encode o measure.
- *measure* is one projective measurement of the labels of the object's last state (438): each site's Z, occupancy,
  bonds, defects; no isotope (438), no motion (147).
- *encode* is ENCODE's canonical Elias-gamma code. Elias-gamma is a prefix code on the positive integers, so a
  concatenation of codewords decodes uniquely. The labels are written in a canonical order fixed by the graph alone
  (encode_labels C1-C6), so R is injective on label graphs and independent of the order in which the atoms are met.
  Decoding returns the same graph (checked).
- N = len R(object). The computed N: water 22, ethanol 79 against dimethyl ether's different 79, a perfect copper
  cm^3 174, a 99.99 % piece 1.3e21 (estimate).

**A2 (the start; proved).** E5 is proportional to r_h^2 and N to r_h^3, so E5 is proportional to N^(2/3) and
dE5/dN = (2/3) E5/N > 0. E5 is therefore fixed only once N is, and the read completes before the opening (162: the face
takes the size that holds the README). The order is: choice (130), read, opening, write, release (432 (2)).

**A3 (one instant; deduced, with an estimate).** The README holds one instant's labels (438), so T_read < 1/Gamma, with
Gamma the object's rate of label changes. Copper's Gamma (464 per s per cm^3 at 300 K, 2.2e-94 per s at 77 K) uses
standard vacancy values, not READ: an estimate. The requirement itself is deduced.

*[Item 707 (`SCAN-707.md`, section 2): there are two ways to read. This is one, atom after atom while nothing changes.
It holds for copper and not for a warm body, whose first label changes within 10⁻³⁹ s (`STATE-706.md`). The other is
to read all of the object on one surface that no signal runs along. Then 1/Gamma doesn't enter. It is proved for a
sharp surface and is a limit for a real record. For a warm body A7 then asks a part of the device for every atom,
6.7e27 of them, A8 an energy of 1.7e11 J that has to be there and is not spent, and A9 runs: read, gather, encode,
hand N on. THM-SOURCE for copper stands on A3 as before.]*

**A4 (exact; proved).** Helstrom's least error for discriminating two pure records of overlap s is
(1 - sqrt(1 - s^2))/2 (a theorem of quantum detection). It is zero if and only if s = 0. R1 and 146 allow no error, so
every label's records must be orthogonal: a projective measurement. Quantum mechanics admits one for each label used:
- Z is a superselected charge;
- occupancy and site are a partition of space into cells, whose projectors commute;
- a bond is a pair of sites.

read_index's finite-window spectroscopic read has s > 0 and fails R1 (C1).

**A5 (fast enough; proved, READ).** The Mandelstam-Tamm and Margolus-Levitin bounds (READ in encode_read E5) give
orthogonal evolution no faster than tau = pi hbar/(2 Delta E). With Delta E the K-shell gap, the per-atom times are
2.5e-17 s (H), 5.1e-18 s (O), 1.5e-18 s (Fe) and 1.3e-18 s (Cu) (arithmetic).

**A6 (fine enough; proved).** By the Heisenberg microscope, dx >= lambda/(2 sin theta), so fixing a site to half a
spacing needs lambda <= spacing. For copper (2.556 A) that is 4.85 keV for photons and 23 eV for electrons. The K edge
(11.4 keV) exceeds it, so one probe at or above E_K resolves both site and Z (arithmetic).

**A7 (complete and parallel; arithmetic).** 8.49e22 records at 1.3e-18 s each is 1.1e5 s in sequence. Within A3's
2.2 ms that needs at least 5.3e7 channels.

**A8 (energy; proved, computed exact).**
- Each bit carries (3/2) k T_H ln2 at the face, Smarr's share of Landauer's in five dimensions (encode_read E2, exact).
- The read's least energy is pi hbar N/(2 T_read) (A5 summed over N records).
- Resetting the device costs N k T ln2 (Landauer).
- E5(N) is paid by the object's rest energy when N <= N*(m) (encode_read E4, 136 (4)). For the real piece,
  N* = 1.37e24 > 1.3e21, so E5 is 0.96 % of its m c^2.

**A9 (the execution; proved by composition).** The read follows A4-A7 within A3, then the encode (A1). N is handed to
the emitter (Part B), the write is passage_est's (D4) and the release face2_release's (D5).

## 3. Part B -- the emitter (emitter_process)

**B1 (one bit; proved).** For the 5D Tangherlini hole, E5 = 3 pi hbar c r_h^2/(8 l5^3) and N = 2 pi^2 r_h^3/(4 l5^3 ln2).
Then dE5/dN = (3 pi hbar c r_h/(4 l5^3)) / (6 pi^2 r_h^2/(4 l5^3 ln2)) = hbar c ln2/(2 pi r_h) = k T_H ln2, with
T_H = hbar c/(2 pi k r_h): the first law with S = N k ln2.

**B2 (the carrier is gravity, round only on average; proved, READ).**
- For a round metric, G^t_r is proportional to d_t b (bounce_close C2's computation). So round vacuum is static
  (Birkhoff), and no exactly round wave exists.
- The round shell is the high-frequency average of non-round vacuum waves (Part C).
- Bizon, Chmaj and Schmidt's 4+1 radial vacuum waves (READ) squash the 3-sphere homogeneously. Such a squashing has no
  mirror: a reflection through a great 2-sphere conjugates SU(2)_L into SU(2)_R, so a metric invariant under the
  reflection and under SU(2)_L is invariant under both and hence round (computed defects 0.07-1.7, 1e-15 for the round
  sphere). The plane is a mirror, so the opening shell is the mirror-symmetric average, not their wave.

**B3 (causal hand-off and simultaneity; proved).** The plane's fields reach the bulk emitter, since rays leave the plane
and never return (emitter E2), so N's 141 bits (Elias-gamma) travel as information only (386). The warped bulk is
conformally flat, and conformal factors leave null geodesics unchanged as curves. Inward radial rays from a coordinate
sphere of radius R therefore reach the centre at coordinate time R from every direction (spread 0 in 10^4 random
directions, computed).

**B4 (within half a bit; deduced from M's).** The face takes the size that holds the README upon opening (162) and N
is an integer, so the shell's energy must lie within +-(1/2) k T_H ln2 of E5(N): 2.6e-22 of E5 for the copper piece.

**B5 (the price in time; proved).** A massless shell's arrival amplitude is the Fourier transform of its energy
amplitude phi(E). Take phi supported in a band of width W = k T_H ln2 and in H^1_0 (a jump at the band edge would make
<t^2> infinite). Then <t^2> = hbar^2 int |phi'|^2 / int |phi|^2 >= hbar^2 (pi/W)^2, because the least Dirichlet
eigenvalue of -d^2/dE^2 on an interval of length W is (pi/W)^2. So sigma_t >= pi hbar/(k T_H ln2) = 2 pi^2 r_h/(c ln2):
28.5 face clocks at the small end and 8 pi^2/ln2 = 113.9 GM/c^3 at the large end.

**B6 (at rest; proved).** Let a packet set be invariant under the four coordinate reflections R_i, one of them the
plane's own mirror.
- Its total momentum P satisfies R_i P = P for each i, so every component vanishes.
- Its angular momentum L_ij changes sign under R_i, and is invariant because the set is, so L_ij = 0 (1e-15 over
  1,024 random sets, computed).

The hole formed is therefore the static, non-spinning one (scope C1).

**B7 (high frequency, captured; arithmetic and Part C).** At r_h/10 the copper shell is 3.4e18 quanta of 14 TeV each,
fewer than the README's bits, so it carries energy and not the README. The derived wavelength is lam_P (D5).

## 4. Part C -- the high-frequency limit (hf_limit5, hf_theorem5)

**C1 (the plane wave; computed exact).** For ds^2 = -2 du dv + Sum_a e^(2 beta_a(u)) dx_a^2, the only nonzero Ricci
component is R_uu = -Sum_a (beta_a'' + beta_a'^2).

**C2 (an exact vacuum sequence; proved).** Let w = cos(A u/sqrt2) and beta_a = ln w + lam A sin(u/lam + 2 pi a/3), for
a = 1, 2, 3. Using Sum_a sin(phi + 2 pi a/3) = Sum_a cos(phi + 2 pi a/3) = 0 and Sum_a cos^2(phi + 2 pi a/3) = 3/2:
- Sum beta_a'' = 3 (ln w)'' (the 1/lam terms cancel);
- Sum beta_a'^2 = 3 (ln w)'^2 + (3/2) A^2.

Hence R_uu = -(3 w''/w + (3/2) A^2) = 0, since w''/w = -A^2/2. Every g_lam is exact vacuum.

As lam -> 0, |e^(2 lam A sin) - 1| <= e^(2 lam A) - 1, so g_lam -> g_0 uniformly while d_u g stays bounded and does
not converge. The limit has R_uu = (3/2) A^2 > 0 and all other components zero: null dust, energy nonnegative.
x_a -> -x_a is an isometry of every g_lam, so the mirror is kept.

**C3 (any profile; computed exact, with a numerical rate).** With A(u), the vacuum condition is exactly the linear
equation w'' + (1/2)(A^2 + lam^2 A'^2) w = 0, whose limit has R_uu = (3/2) A^2. So every rho >= 0 arises
(A = sqrt(2 rho/3)), and the error in w falls as lam^2 (ratios 4.0, 4.0, computed).

**C4 (the opening shell, locally; computed exact).** 5D Vaidya has G_vv = 3 mu'/(2 r^3) and zero trace. Matching gives
A^2 = mu'/r^3. For the least-spread shell (B5), A r_h = 0.119, so the focusing length is 11.9 r_h, against waves of
r_h/10 in a region of r_h/3. The scales separate (arithmetic).

**C5 (the whole shell; THM-HF5, hf_theorem5).**
- (iv) is proved exactly. With Phi = r - r_q(v), g^-1(dPhi, dPhi) = f - 2 r_q', which is < 0 inside the horizon
  because r_q' = r_q mu'/(4 mu) >= 0. So the boundary x = 1 is spacelike. Outgoing rays have dr/dv = f/2 < 0 <= r_q',
  so every characteristic leaves D (machine-checked, Z3).
- The limit in (ii) is proved exactly. R_vv's part quadratic in the wave rates is -2 (P1_v^2 + P1_v P2_v + P2_v^2) and
  no other component carries one. The phase average is A^2 env^2 y^6/6, round. Hence mu' = (2/9) A^2 env^2: Isaacson's
  flux, derived. 4(a^2 + ab + b^2) = (2a + b)^2 + 3b^2, so the dust's energy is nonnegative (Lean 4 and Z3). The same
  is cross-checked in Wolfram 15.
- (iii) is exact in the limit: f = 1 - mu/r^2 has one positive root. It is computed for every run (hf_core5 C3: one
  zero per column, no inner apparent horizon). For lam > 0 it is proved in the N1* session (Proposition 8.1,
  horizon5.py): on every column the outgoing expansion has one zero, within C lam of sqrt(mu), and there is no inner
  apparent horizon.
- (i), existence for every lam with lam-uniform estimates (N1*, which is L-UNIF'), is proved in its own session, and
  it is in the repository (M, 539). That proof is the five-dimensional counterpart of Huneau and Luk's theorem, which
  497 left not proved: the exact mirror-symmetric vacuum sequence for the whole shell, in cohomogeneity three. It is in
  docket68/n1star/N1STAR-PROOF.md at ddfe90f4 on branch ccr-66909215-gi0qa5, with an earlier state merged to main by
  PR #58:
  - Theorems E, A and D written out; N1* PROVED at D21; seven independent verifiers; every standard theorem READ at
    source;
  - the paper is research/warp-drive/paper/RESPONSE-HL-5D.md, "A Five-Dimensional Black Hole Grown by Null Dust Is a
    High-Frequency Limit of Vacuum Gravity";
  - the mean-mass rate is proved there too (Proposition 8.2, mass5.py): after the shell, every sphere's mass is the
    limit's to O(lam^2).

  **Re-run here (539), at that head, in a separate worktree:** foliation5 4/4, lead5 5/5, horizon5 4/4, ks5 5/5,
  mass5 4/4, ansatz5 5/5, past5 7/7, data5 7/7, and the paper's independent check response5 R1-R7, all pass. The
  proof's text is the session's, read here and not re-verified.
- **Theorem P** (item 540): the same solution built from the record's free data at past null infinity, so that the
  datum on the first slice is the trace of the solution coming in. It is PROVED in the N1* session (D35):
  - a tenth verifier found one major gap (D34), in the near-region estimate;
  - it was repaired (Lemma 9.4b, past5 P8);
  - an eleventh verifier found the repair closes it.

  It is merged to main by PRs #59 and #60 and re-run here: past5 P1-P8, 8/8. The mass law at past null infinity, with
  which the flux would become a statement about the mean mass there, stayed OPEN in that session (its section 9.5)
  until 544.
- **Theorem M** (item 544; N1STAR-PROOF.md section 11, D37, D40, D44): the solution's Bondi mass at past null
  infinity. g_lam has Bondi coordinates there with an expansion in r^(-1/2), the five-dimensional Bondi mass law
  (Tanabe, Tanahashi and Shiromizu, READ there) holds for it pointwise, and its mean mass is mu(v) + O(lam) while the
  shell passes and mu + (2/9) lam^2 A^2 int env'^2 + O(lam^3) after it. The record's runs give 0.4568 and 0.4569 for the
  coefficient against the law's 0.45693 (bondi5 B4). Deduced there, with its exact inputs computed (bondi5 B1-B4). A
  twelfth verifier found no major gap and five minor ones, all repaired (D40); a thirteenth found one major gap in a
  repair (Lemma 11.0's energy region), repaired (D44). Those last repairs have not been read by a verifier, so it is
  carried here as deduced and verified with repairs, not as PROVED. Merged to main by PRs #62-#64 and re-run here
  (544). *[Item 629, carried on M's approval (M-CARRY-628): Theorem M is PROVED in the N1* session (N1STAR-PROOF.md
  section 11, D632). D44's repairs were read by the fourteenth and fifteenth verifiers (D45, D47) and hold. Two later
  findings were answered and read: Lemma 11.0's top-order term (workstream B's R6-D, D630) and the factor 1 - pi/2 in
  (9.10) and (11.3) (D618). The confirming reader of sections 9.5, 9.10 and 11 finished at D632. bondi5 re-run here
  at 629.]*
- **Late-time settling** (item 540; M: "for the math to determine"), determined in settle_late S0-S5:
  - if the hole settles, it settles to Tangherlini of the final mass. This is proved: Emparan and Reall's integrability
    with both reflections makes any end state static, and Gibbons, Ida and Shiromizu's uniqueness makes it Tangherlini
    (both READ);
  - linearly it settles, the metric included. This is proved from READ results: Kodama and Ishibashi's reconstruction
    with Hung, Keller and Wang's decay, the reconstruction's coefficients regular on the whole exterior (computed);
  - in the record's own nonlinear evolution to v = 40 it settles to the scheme's resolution (computed):
    - one Tangherlini mass at every radius, to 2e-7;
    - the horizon round to 1e-4;
    - the non-round part down 175-fold with no growth;
    - two resolutions agreeing on the final mass;
  - a proof of the nonlinear statement in this class is open in the field (theorized, named). The nearest proved case
    is Dafermos and Holzegel's, for perturbations depending on (t, r) alone.
- **The physical wavelength 10 l5**, which no high-frequency theorem reaches (response5 R7), was worked in the N1*
  session (M, 540) and is ready (M, 544; N1STAR-PROOF.md section 10.2; growth5 G0-G5, re-run here).
  - The record's own scheme (hf_mirror5's, on hf_core5's domain) at 10 l5, at mu0 = 100 and 1000 l5^2, fails its
    premise before the shell's peak at v = 2. A second zero of the round spheres' outgoing expansion persists from
    v = 1.500 and 1.583 (two and three grids agreeing). The core boundary then ceases to be outflow, and the slice
    solve fails at v = 1.69-1.75. Deeper excisions fail earlier.
  - So no approximant on D_T at 10 l5 comes from the record's scheme. In its gauge the round spheres inside the
    seed's horizon cease to be trapped from the inside outward. *[545: that is the round spheres' expansion only. Its
    extra zeros are the angular shift's term, and no marginally trapped surface forms (mots545; below). 544's "an
    inner marginally trapped surface forms and moves outward" is withdrawn.]* The exterior of the event horizon is
    unaffected.
  - Re-posed there as the characteristic problem in double-null gauge (Luk's local existence without smallness, READ
    there); not built.
  - SOURCE's delivery is Part D's computation, linear scattering outside the horizon, and is not touched.
  - Run here at the record's own derived point, lam_P = 5.949 l5 on the least seeds (derived_go D0-D4, 544), with
    growth5's code and criterion. The wave's metric amplitude at the core boundary there is 1.50 (copper), 1.60 (the
    example README) and 1.16 (r0 = 20 ell), against 2.52 and 1.89 at 10 l5. The scheme fails its premise there too:
    - copper from v = 1.398 (1.403 on a finer grid), the example README from 1.5125, both clauses, before the
      shell's peak;
    - r0 = 20 ell at v = 1.833 (1.8326 on a finer grid), at the peak, by a second zero, the boundary staying
      outflow. Its run past the break does not converge: the mass aspect at past null infinity differs between the
      grids by 0.28.
    - *(545)* The premise's one-zero clause is the record's proxy for one horizon. On these slices it fails only by
      the angular shift's term, and the outer horizon is the only marginally trapped surface (mots545). So what stops
      the scheme at the small end is the causal clause, the core boundary turning inflow. At the large end it is only
      the run's convergence past v = 1.83.
    So the measurement bears on SOURCE's own wavelength. 527's "first row at the derived point" is not so: the
    sequence's rows lie in its own regime, lam/sqrt(mu0) <= 0.1.
  - What this leaves theorized is named in Part E: the passage at the physical wavelength through the seed's interior
    to x = 1.
- **The inner marginally trapped surface investigated: it does not form** (545; mots545 M0-M12; BOUNCE-RESEARCH
  section 68). M ruled that 519 does not cover it and asked for an exhaustive investigation.
  - What was read as one -- a second zero of the round spheres' outgoing expansion in a column -- is not one. A
    marginally trapped surface is closed, with theta_k = 0 at every point.
  - Every closed cross-section of a null slice is a graph over its generators (M2), and theta_k is elliptic for every
    shape (M3). So the T^2-invariant marginally trapped surfaces are the zeros of one shooting function (M5), and
    nested leaves, trapped inward and untrapped outward, bound every surface of any shape (M6).
  - Result (M8): 226 slices of the record's scheme at the five points (10 l5 at mu0 = 100 and 1000 l5^2; lam_P at
    copper, the example README and r0 = 20 ell). On all 163 with the core boundary outflow there is one marginally
    trapped surface, the outer apparent horizon, strictly stable (lambda_1 >= 5.7). 162 are unique of any shape by
    the sweeps, the 163rd to the x-grid's resolution. The extra round zeros are the angular shift's term: W alone has
    one zero per column on all 86 slices that show them. Copper at Ny = 28 and Nx = 20 agrees (M9).
  - Control: on Tangherlini's null slices the horizon is the only one of any shape (M4, proved). On its
    Painleve-Gullstrand slices five-dimensional Schwarzschild holds a family of self-intersecting interior ones
    (READ). Interior marginally trapped surfaces belong to a slicing.
  - So no inner marginally trapped surface forms, and no inner trapping horizon. The face forms with one horizon at
    the physical wavelength too, on every slice the scheme computes with its core boundary outflow.
  - Mitigation for the small end's inflow boundary, measured (M10): at lam_P a seed of mu0 >= 801.7 l5^2 keeps the
    core boundary outflow through the shell (801.7, r0 = 20 ell's own seed at the window's top, on two grids, 626;
    808.5 at the old top; 1000). *[Restated at 627: it read "mu0 >= 808.5" and "(808.5 on two grids, 1000)", the old
    top's anchor, after 626's rerun at 801.7.]* Every seed up to 750 l5^2 turns it inflow
    before the shell ends (300 at v = 1.82, 500 at 2.50, 650 at 2.18, 750 at 2.13; not monotone). That is some 8 to
    13 times the small end's least seeds, which seed_derive D2 allows, since escape falls as the seed grows.
- **Linear settling with every metric component and the harmonic gauge's objects** (544; N1STAR-PROOF.md Propositions
  10.1 and 10.2; settle5 T1-T6, wavegauge5 W1-W5, re-run here); see SETTLE-PROOF.md section 4. The nonlinear settling
  is still being worked in the N1* session (M, 544).
- The rates are computed (hf_core5 C1-C5: the C^0 departure halves with lam, the mean-mass offset quarters, the horizon
  converges at first order). The coefficients are exact (hf_anchor5: sqrt2 A, and (2/9) A^2 int env'^2 = 0.45693, the
  runs agreeing to 0.01 %).
- The coupling (F5, proved on the full ansatz): g^vv = 0, so the fronts never move their own cone. The hypersurface
  equations hold no v-derivative, and the evolution equations carry only the waves' rates, linearly. The one product
  of rates is R_vv's, the dust. So the nonlinear coupling is O(1) only through the limit itself.

## 5. Part D -- delivery within half a bit (seed_escape, seed_types, seed_derive, seed_second)

**D1 (the barriers; computed exact, READ).** A massless field Phi = r^(-3/2) psi Y_l on Tangherlini obeys
psi'' + (w^2 - V) psi = 0 with V = f(((l+1)^2 - 1/4)/r^2 + 9 mu/(4 r^4)). Kodama and Ishibashi (5.2)-(5.3), READ, at
n = 3, K = 1, give k_T^2 + 2K = l(l+2): the tensor type meets exactly this barrier. Their scalar-type V_S, (3.6)-(3.7)
READ, is transcribed and reproduces Zerilli's potential exactly at n = 2.

**D2 (the record's waves split exactly; proved, computed exact).**
- *No vector type.* The two reflections forbid components odd in phi1 or phi2, and a divergence-free torus-invariant
  vector field with only a theta component is C/(s c), singular.
- *The tensor-type harmonics.* Divergence-free fixes B in terms of A, and the rough Laplacian gives Gegenbauer's
  equation, A_j = C_j^(3/2)(cos 2 theta) with k_T^2 = l(l+2) - 2, l = 2j + 2.
- *The split.* The record's trace-free perturbation projects in the energy norm to 0.639 scalar type and 0.361 tensor
  type, summing to 1 to 1e-15. l = 2 holds 0.988.

**D3 (the reflection coefficients; computed, numerical).**
- *Method.* R_l(x), x = w r_h, comes from DOP853 at rtol 1e-11, ingoing at the horizon and matched to Hankel waves at
  r* = 150 r_h; l = 2k, k <= 45, on a grid of step 1/4; 1681 (tensor) and 1655 (scalar) integrations.
- *Error control.*
  - Flux conservation R + T = 1 holds to 1.2e-9.
  - seed_second's independent linearised system reproduces R at x = 1.5-2.5 to 1e-4 (tensor 0.557119 at 1.5) and the
    scalar type at 2.1 to 9e-4.
  - At l = 0 the far fall is e^(-2 pi x), the law set by the potential's singularity at Im r* = pi r_h/2.
- *Beyond the window.* R is extended by that e^(-2 pi x) law from its last value above 1e-15. That fall is slower than
  the computed one, so the extension over-states the escape: conservative.

**D4 (the escape law and its monotonicity; proved).** As the hole grows from r_h0 by absorbing the shell
(E = (3 pi/8)(r_h/l5)^2 E_P5 for Tangherlini), the energy let out is
E_esc = (3/(16 pi)) (lam/l5)^2 I(2 pi r_h0/lam) E_P5, with I(x0) = int_x0^inf x S(x) dx and
S = Sum_k (p^S_k R_S(2k) + p^T_k R_T(2k)) >= 0.
- I'(x0) = -x0 S(x0) <= 0, so I is decreasing. E_esc falls with r_h0 at fixed lam and rises with lam at fixed r_h0.
- Hence the least seed mu0(lam) is increasing, and the least seed over the window lies at its floor (checked at 60
  wavelengths and four anchors).
- The scattering is adiabatic where escape is decided. The hole grows by at most 7.6e-6 (copper) per light-crossing,
  and the strain at the horizon is at most 2.6e-4, so the hole as it stands is the scatterer to that order (computed).

**D5 (the floor; criterion).** A quantum of energy 2 pi hbar c/lam has horizon radius r_q^2 = (16/3) l5^3/lam. It is
not a hole of its own while lam > lam_P = (64 pi^2/3)^(1/3) l5 = 5.949 l5 (the hoop criterion). The constant is an
order-one criterion, not a theorem; the delivery below holds at every lam >= lam_P with mu0 >= mu0*(lam).

**D6 (the delivery at first order; proved, with a computed threshold).**
- *Half a bit.* At the small end half a bit is (ln2/(4 pi))(l5/r_hf) E_P5 (B1). At the large end it is
  (ln2/(8 pi))(l5/r0) E_P5 (k T_H = hbar c^3/(8 pi G M)), equal to E/(4N) of earth_cap's figures.
- *The derived seeds.* E_esc(lam_P, mu0) = half a bit at mu0* = 102 l5^2 (copper), 61 (the example README), 808
  (r0 = 20 ell) and 917 (the Earth cap). By D4, every mu0 >= mu0* delivers within half a bit at first order.
- *Robust to R's accuracy.* E_esc depends on R through I. A relative error epsilon in R moves mu0* by a relative
  ~ epsilon/(d ln I/d ln mu0), and d ln I/d ln mu0 is large at x0* near 10. With epsilon <= 1e-4 (D3), mu0* moves by
  under 1e-4 of itself.
- *Robust to the labelling.* Moving the harmonic labelling by one moves the copper threshold by 9-11 % (seed_escape E5),
  far more than the numerical error. The verdicts stand.
- *The law.* x0* = 0.577 ln(r_hf/l5) + 1.75. Its slope is 1/ln((1 + sqrt2)^2) to 2 %, from the poles of
  h = sqrt(2/(1 + x^2)) at x = +-i.

**D7 (the delivery at second order; computed exact, with a conservative extrapolation).**
- *The equations.* The record's own 2+1 equations are expanded to second order about Tangherlini exactly (sympy). The
  order 0 is identically zero, each row is cleared of denominators, projected exactly and reduced to lowest terms. The
  l = 2 waves of both types close the tower with three modes, exactly.
- *Validation.* The first order reproduces D1's barriers to 1e-4. The supplementary rows hold at R/2 to 1e-11 (first
  order) and 1e-6 (second). The outgoing projection is gauge-clean to 1e-15, and a pure-gauge admixture of the wave's
  size moves C by the recorded amount. R = 100 against 150 moves C by 2e-5.
- *C(x) computed.* C(x) = P_out(2w)/P_in(w) at x = 1.0, 1.5, 2.1, 2.5, 3.0 for both types: tensor 8.99e-4, 7.51e-4,
  4.34e-7, 1.44e-9, 1.38e-12; scalar 2.29, 1.51e-3, 8.04e-8, 1.90e-10, 1.38e-13.
- *The extrapolation.* C is taken from x = 3.0 to x* (10.69, copper) with a slope of 6 in ln C, against the measured
  13.5-15.4 above the barrier tops. The exponential fall is set by the singularity at Im r* = pi r_h/2 (the law of D3).
  A slope of 6 over-states C at x* by about e^((13.5 - 6)(7.7)) ~ 1e25: conservative.
- *The result.* At the derived point the second order lets out 2.0e-18 half bits (copper), seventeen orders below the
  half bit allowed.
- *Every other channel* (Q6, deduced). The pattern's tail beyond l = 2 (1.2 % of the power) reflects at first order
  (D3-D6). Its square cannot exceed its reflected power times the strain, so it is bounded by the first-order escape
  times h_H^2.

**D8 (the large end; computed).** The derived seed is 28-30 l5 against ell = 9.07e19 l5, so (r_h0/ell)^2 = 1e-37. The
seed phase is five-dimensional Tangherlini, with the warp at that order. The shell (sigma_t = 113.9 GM/c^3) reaches it
at 3e-5 of its length, and the second order lets out below 1e-35 half bits.

## 6. Part E -- the theorem from its parts (proved by composition)

- 1 is Part A.
- 2 is Part B with Part C: emitted at one coordinate time from a mirrored sphere in the bulk (B3), band-limited to
  half a bit (B4-B5), reflection-symmetric (B6), high-frequency gravitational waves whose limit is 5D Vaidya null dust
  (C1-C5). The face forms holding exactly N, with one horizon and no partner.
  *(Since 545)* At the physical wavelength the record's scheme shows one marginally trapped surface of any shape, the
  outer horizon, on every slice where its core boundary is outflow (mots545).
- 3 is Part D: at lam_P (or any lam in the window) with mu0 >= mu0*(lam), the first order delivers within half a bit
  (D4-D6), and the second order adds at most 2.0e-18 half bits (D7).

No inner or Cauchy horizon enters anywhere (U2, C5 (iii), hf_theorem5 F1). Since 545 there is no inner marginally
trapped surface on the record's slices at the physical wavelength either (mots545).

## 7. What is computed rather than derived, and what is theorized -- why the status is COMPUTED-THEORIZED

**Computed numerically, each with its error control and its margin:**

| Quantity | Error control | Margin |
|---|---|---|
| R_l(x) | 1.2e-9 flux | conservative extension |
| C(x) | 1e-4 to 1e-6 | seventeen orders |
| mu0* | under 1e-4 | the labelling's 10 % is the larger effect |
| The powers 0.639/0.361 | 1e-15 | -- |
| hf_core5's rates | -- | four wavelengths |

**Theorized, named:**
- (since 544; its reason refined at 545; named exactly at 629) the passage at the physical wavelength through the
  seed's interior to x = 1. N1* covers lam <= lam0, with lam0 not controlled. *[Item 629, carried from the N1*
  session's n1star/CERTIFY-10L5-RESULT.md (2026-11-13, section 0):*
  *- the second zero is not a second marginally trapped surface: the double-null leaves inside the seed's horizon stay
  outer trapped (deduced, D1-D2), as 545 found;*
  *- the data cone's Raychaudhuri constraint holds to a certified (Arb) bound at both seeds, a first step;*
  *- no existence theorem reaches beyond the region where the solution is the seed. The obstruction is mathematical,
  not one of precision: the record's formulation has a Jordan block in its principal symbol, so it has no linear
  estimate with explicit constants in any Sobolev scale, and no residual, however small, closes a Newton-Kantorovich
  argument;*
  *- past v of about 1.9 at seed 1 (converged at second order for M >= 32), the computed fields violate the
  Raychaudhuri constraint by the size of its own terms. They approximate no vacuum solution there; the gauge stays
  moderate, so it is not a caustic, and Kretschmann blow-up stays undecided.*
  *So the step needs a different formulation, one with linear estimates, before any computation at the physical
  wavelength can close it (FIVE-628.md section 3).]* The record's scheme stops at the small end when its core boundary
  turns inflow (copper from v = 1.5625, the example README from 1.5125; at 10 l5 from 1.516 and 1.680). At the large
  end it runs on unconverged past v = 1.84. No inner marginally trapped surface forms before either (mots545). A seed
  of mu0 >= 801.7 l5^2 at lam_P keeps the boundary outflow through the shell (626; 808.5 and v = 1.83 at the old top,
  restated at 627). The delivery itself is computed outside
  the horizon (D1-D7) and does not use it;
- the floor's constant (D5, the hoop criterion);
- linear adiabatic scattering in the seed phase, validated by the second order (D4, D7);
- the second order taken monochromatic at the envelope's peak on mu = 1 Tangherlini, and extrapolated by a
  conservative slope (D7);
- A3's copper rates (standard values, not READ).

**Proved elsewhere, cited and re-run:** N1* (C5 (i)), with C5 (iii) for lam > 0, the mean-mass rate and, since 540,
Theorem P. They are proved in the N1* session (seven verifiers for N1*, eleven by Theorem P) and are in the
repository, merged to main. Their instruments, re-run here at 539 and 540, all pass. They are no longer cited claims.
Since 544, Theorem M is deduced there and verified with repairs, its last repairs not yet read (C5). *[Item 629: since
D632 Theorem M is PROVED there, its repairs read (the Theorem M entry above); bondi5 re-run here at 629.]* Its inputs and
the session's other new instruments were re-run here at 544, and all pass: bondi5 4/4, growth5, wavegauge5 5/5
(mutants 5/5), settle5 6/6 (mutants 6/6), routes5 2/2 (mutants 2/2), response5 R1-R8.

**Late-time settling** (540) has three parts:
- proved: the end state, if any, is Tangherlini of the final mass, and linear settling holds, metric included;
- computed: nonlinear settling in the record's own evolution, to the scheme's resolution;
- theorized: a proof of nonlinear settling in the T^2-mirror class, open in the field.

**Not a computation:** the gap between the read's demonstrated technology and its requirement (source_spec U7: 23
orders). The device is defined as quantum mechanics admits it (A4), not built.
