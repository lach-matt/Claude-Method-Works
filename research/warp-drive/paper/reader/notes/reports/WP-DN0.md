# WP-DN0: the N₀ side of Appendix C's closing lemma

Written 2026-12-13, 07:08 UTC. Work directory S/wpdn0/ (S = the session scratchpad). Sources: notes/reports/S-DATA.md
and S-DATA-LEMMAS.md (fixed copies), notes/reviews/R-S-DATA.md (M1–M6, the builders' table); P-APPC2 line 1277 for μ.
Tasks B1, B3′, B2, B5 and B9 are done, in that order, on (1, D_A) and on the pilot. (2, D*) and (1, D*) are prepared
but have no production yet. The comparisons with η₀^♯ and ε^♯ are not made here; they wait for the thresholds.

Labels: **computed** means interval arithmetic (python-flint 0.9 arb, 256 bits): rigorous if the code is right, not
reviewed by anyone else, and not a proof. **FLOAT** means comparisons of floating data, here B-SOLV's double-double
hierarchy. **estimated** means arithmetic on FLOAT inputs or by hand. Nothing below is **PROVED**. No input is taken from
a cell certificate.

## 1. What was built

Code is in S/wpdn0/code/; code/code.md5 holds the md5 of every file listed here.

| file | md5 | task |
|---|---|---|
| seed.py | fbed6588134a5691522c3492a55a7b9b | B1: the seed on N₀ in interval arithmetic, (3.5)'s factors, the frame and k-norm, D̂T, the ξ-chart series |
| caseio.py | 51d0e798dd0e2291516ef8bb3f2ebaf3 | reads a production's printed integers (case.txt) or the pilot's tab_30_z.pkl; collapses the first row at v = ½ |
| derive.py | d3e31d468a33e295bf38ae6b12a3a4d5 | sympy: S₃, S₄ by D3″, ∆̸, Riem·Π, the CVU term, D_v⁴, NABLA2 → gen_n0.py |
| derive2.py | 07173f7f119f24dc26538935d6cb532b | sympy: \|ℒ_KΠ\|², \|∇̸Π\|² and \|∇̸∇̸Π\|² (the Z route), \|∇̸D̂T\|² → gen_k.py |
| derive3.py | f238bc80f88f4758ced925a4898f2c3a | sympy: the angular block in regular variables U1, U2, U3 → gen_u.py |
| gen_n0.py, gen_k.py, gen_u.py | 3e2cce72…, 7202b5a8…, eeeba6e0… | generated tables (regenerate with the derive scripts, never edit) |
| tm.py | 884270b4600a693b952843d370e45b56 | B3′: Taylor models in ξ on sub-boxes, with remainders |
| b3.py | 1e506629600d1c5da508f59ec4dea219 | B3′: enclosures of S₄ and ∂ₓS₄ per sub-box; l1 bounds of 𝒢^R, 𝒢^s with ∂ₓ^j, j ≤ 3 |
| b2.py | 255ecd907234170e2e05a94e632c74ce | B2: the corner E₄, 𝔐(E₄), S₃(S), Φ₄(S), the Ψ_TTTT check |
| b5.py | 10c430a52ea0153e45d682ebc8dbdada | B5: η₀ by (4.1) with (3.5); 𝒥₃ and 𝒥₄ by D5 |
| b9.py | 490259a01cc9c37b80193243716cb353 | B9 on the pilot, against B-SOLV's hierarchy (FLOAT) |
| pipeline.sh, run.sh | ab495ea9…, 03f23cbd… | one step per job (autogroup, oom_score_adj, nice 19, one thread, refuses below 4,000 MB available) |
| prepcheck.py, bind.py | 39fa5555…, 1f887683… | dry check of the D* layouts; md5 binding of outputs to their inputs |
| diag3.py, diag4.py, diag5.py | 7ad9acd6…, c85b8cb1…, fea5d14b… | diagnostics only; none of their output enters the record |

Outputs are in S/wpdn0/out/. Each pickle records the md5s of its inputs. out/BINDING.tsv checks every recorded md5
against the file on disk, including the sources: case.txt (a9c98c15…), tab_30_z.pkl (8b1fa491…) and s2A_hier.bin
(696d7c7c…). It finds 0 stale bindings. The main outputs are case_1DA.pkl, case_pilot.pkl, b2_*.pkl, b3_*.pkl, b5_*.pkl
and b9_pilot.pkl, each with its log. S/wpdn0/NOTES.md is current. B1's interface is the docstring API of seed.py; its
names have not changed since NOTES first said that B1 passed.

## 2. Selftests and checks

- **B1 selftest** (out/seed_selftest3.log): 36 PASS, 0 FAIL, 6.4 CPU-s.
  - The required values:
    - r_s = R_s(−10, ½) = 10.2475603902;
    - R_s(−2) = 2.192951479;
    - (r_s/R_s)^(3/2) = 10.101531 at u = −2 and 26.523449 at u = −1.1;
    - c(−2) = 0.375 exactly and c(−1.1) = 21/242 = 0.08677686.
  - R_s at −10, −2 and −11/10 lies inside an independent mpmath-iv bisection bracket. The digest's spot value of
    R_s(ξ₀, ½), in units of 2⁻³²⁰, lies inside seed.py's bracket.
  - A manufactured solution of the transport (3.4) is reproduced in all five classes (n_u, n_A).
  - Identities pass: ∂_uR = −2e^(2W), a = −(3/2)∂_u log R_s, G′(R) = 2/f, three difference quotients, T(R_s) = 0, the
    Killing equation, and two weight integrals against quadrature.
  - D̂T is a boost with ‖D̂T‖ = R⁻³. The k-norm and the |dv|, |T| formulas pass.
  - Two negative controls fail as they must: the exponent 1 in place of 3/2, and R_s(−10, v = 0).
  - Series-cap checks (§8): 13 coefficients come back for K = 12; R's Taylor polynomial matches to 7.7e-34; K = 16
    beats K = 12 by six orders (9.9e-44).
- **derive.py** (out/derive.log), all True:
  - S₃[vv] = −144𝒢^R/R_s and S₃[vx] = 3R_s²e^(−2W_s)𝒢^s agree with (3.6). Its constants agree with sec:appc-rule's
    normalisation (v − ½)⁴ and the factor 4! of eq:appc-seedform. This is the symbol identity and constant check of B3′.
  - The seed's Ricci tensor vanishes at v = ½.
  - T = ∂_v + c∂_u is Killing.
  - □v = 3/R_s, with a = Ω²□v = 3e^(2W)/R_s = −(3/2)∂_u log R_s.
  - Γ^u_uu = λ and Γ^x_ux = ∂_uR/R.
- **derive2.py**:
  - K₁₃ is Killing on S³ and agrees with the embedding; K₁₄, K₂₃ and K₂₄ are images of K₁₃ under isometries that fix
    Π, the frame and the k-norm.
  - \|Z\|² = \|∇̸Π\|² matches NABLA2 on 8 pairs with 0 mismatches. Z² and NZ2 are polynomial in x.
  - \|∇̸D̂T\|²_F = 6β² with β = κ√c R_u/(ΩR).
- **derive3.py**: NABLA2U matches NABLA2 on the 27 pairs where both are regular, with 0 mismatches. All 121 NABLA2U
  entries are polynomial in x. S₄, 𝔐(E₄), E₄ and ∆̸ divide exactly into U2 and U3.
- **caseio**: (1, D_A)'s S2 corner digests of blocks 1 and 2 equal digests.txt exactly for R, W, m, n and s.
- **b2**, True on both cases:
  - D1 (1.3): γ^(AB)E_AB = 144Δ_R/R_s and E_ux = −6R_s²Δ_s against the generated D_v⁴;
  - Ψ_TTTT(S) = Φ₄(S) + cD̂Π(S) = 𝔐(E₄) − 4cΩ̂²S₃(S), the R-S-DATA check of D3 (c) as fixed.
- **prepcheck.py** (out/prepcheck.log):
  - (2, D*) has 47 sub-boxes, 3 of them window boxes; (1, D*) has 48, 4 of them window boxes.
  - Every sub-box lies inside its element box. The seed and the (3.5) factors are finite on every b5 piece.

## 3. Enclosures

μ is from P-APPC2 l.1277: 1e-5 for (1, D_A) and 3e-5 for the pilot. "D5 sum" means the left side of D5,
Σ_(|I|≤4) μ^|I| ∫_(N₀) e^(−φ)e_i[Ψ_I], bounded by μ³𝒥₃ + μ⁴𝒥₄. The weight z of (F6) is fixed in no source, so each
𝒥 is written as A + zB. All values are sups over u ∈ [−10, u*] × x ∈ [−1, 1].

| quantity | (1, D_A), u* = −2 | pilot, u* = −2 | label |
|---|---|---|---|
| η₀ | ≤ 3.02403e-27 | ≤ 5.52144e-17 | computed |
| where the max is reached | e₅ at u ∈ [−2.10, −2] | e₅ at u ∈ [−2.10, −2] | |
| 𝒥₃ | ≤ 6.810e-79 + z 5.556e-86 | ≤ 2.068e-37 + z 1.433e-43 | computed |
| 𝒥₄ | ≤ 6.505e-51 + z 2.482e-51 | ≤ 1.886e-25 + z 2.693e-31 | computed |
| D5 sum ≤ μ³𝒥₃ + μ⁴𝒥₄ | ≤ 6.505e-71 + z 2.482e-71 | ≤ 1.528e-43 + z 2.182e-49 | computed |
| its square root at z = 0 | ≤ 8.07e-36 | ≤ 3.91e-22 | computed |
| largest S₄ or ∂ₓS₄ enclosure on one sub-box | 6.6e-28 | 1.5e-17 | computed |
| 𝒢^R, 𝒢^s (l1 bound, x⁰) | ≤ 1.5e-48, ≤ 1.6e-48 | ≤ 2.4e-27, ≤ 2.6e-27 | computed |
| 𝒢^R, 𝒢^s (∂ₓ³) | ≤ 6.3e-38, ≤ 9.3e-38 | ≤ 4.6e-18, ≤ 5.2e-18 | computed |
| corner Φ₄(S), largest component | 4.85e-46 (U3) | 8.36e-25 (U2) | computed |
| corner S₃(S): vv, vx | 2.14e-48, 1.14e-46 | 4.4e-27, 1.78e-25 | computed |

The η₀ entries at u* for (1, D_A) are e₁ 7.1e-45, e₂ 1.1e-44, e₃ 1.87e-27, e₄ 2.1e-40 and e₅ 3.02e-27. Φ₄ there is
1.87e-27, against 5.6e-46 from the corner term alone.

Both (1, D_A) enclosures are set by b3's truncation remainders, about 1e-28 per sub-box. They are not set by the size of
S₄: the polynomial parts are 1e-40 to 1e-44 (diag3). A larger K or a smaller w would tighten them by many decades if
that is ever wanted. On the pilot the polynomial part dominates
(2.3e-20 against a remainder of 1.2e-25 on the first sub-box), so its S₄ level is real: it is what the p = 30 integers
carry.

The B2 corner for (1, D_A), computed:
- K_m = 0.01608576544, K_n = 0.008787693712, t₀ = −0.999966834702;
- the sups of Δ at S are 1.5e-49 to 1.9e-49;
- E₄ components are 8.1e-48 (uv) to 4.85e-46 (U3), with 𝔐(E₄) equal to E₄ except uv 8.2e-48 and ux 5.7e-47;
- the ∂ₓ sups are about 10³ times larger.

The pilot corner: Δ is about 3e-28 and Φ₄(S) is at most 8.4e-25.

**For orientation only, not the comparison:** η₀^♯ = 2.12617e-18 (FLOAT, (1, D_A)) is about 7·10⁸ times the
(1, D_A) enclosure. The comparisons wait (§6).

## 4. B9 on the pilot (FLOAT)

b9.py (out/pilot_b9.log) compares against s2A_hier.bin and B-SOLV's jetcheck_p30.out.

1. **The reading of the integers.** The carried jets minus the hierarchy, at jetcheck.py's sample, reproduce
   jetcheck_p30.out at all ten (order, field) entries to its three printed digits (for example order 4 R 1.185e-28
   against 1.18e-28, order 5 m 5.587e-26 against 5.59e-26). This ties caseio's reading to B-SOLV's.
2. **𝒢^R and 𝒢^s on N₀** for u in [−10, −2], at the hierarchy's nodes: max \|𝒢^R\| = 1.605e-28 and
   max \|𝒢^s\| = 1.788e-28. They are not near 1e-31 (Finding 1). The hierarchy's own order-4 jets are R 8.0e-33,
   W 3.8e-33 and s exactly 0.
3. **The corner data.** The hierarchy's a₄(ξ₀, x) for m and n matches eq:cone-data to 4.5e-34.
4. **D1's ∂_v³h against D3 (a) with (3.6).**
   - Over the nodes, \|Π_vv\| ≤ 1.34e-26 and \|Π_vx\| ≤ 6.47e-26.
   - D1 (with E from the hierarchy) minus D3: vx 1.1e-56; vv 4.6e-31.
   - With the hierarchy's order-4 R and s set to their exact value 0, vv falls to 1.1e-57.
   - So the two derivations of Π agree exactly, up to the hierarchy's own FLOAT noise in ∂_v⁴R.
5. **Route R's sources against the jets.**
   - The generated S₃ and S₄ vanish on the hierarchy's vacuum jets: \|S₃\| 5.2e-31, which is the hierarchy's R, s
     noise; \|S₄\| 4.5e-27 against a term scale of 24.8, a relative 1.8e-28.
   - On the carried jets \|S₄\| ≤ 1.95e-23 at the nodes, at most 0.374 of b3's enclosure on the same sub-box.
6. **Route R's Π.** \|Π\|_k from D1 (FLOAT) is at most 0.0213 of b5's enclosure.

**Φ₄** is checked against the jets only through its corner input (3) and its source formula (5). Φ₄ along N₀ is not
compared; see §8.

## 5. Cost

About 2,040 CPU-s in all, against a budget of about 10,800. Of these, 1,770 s went to three symbolic runs of earlier
sessions that failed or were stopped: derive runs 2 and 3, derive2 run 1, and an early run. The production path:

| case | caseio | b2 | b3 | b5 | b9 |
|---|---|---|---|---|---|
| (1, D_A) | 3.7 s | 0.6 s | 80.1 s | 0.7 s | — |
| pilot | 0.9 s | 0.7 s | 48.6 s | 0.8 s | 24.9 s |

- The derive scripts took 27 s, 7.4 s and 2.9 s. Selftests took about 18 s, diagnostics about 15 s.
- Peak VmHWM was 360 MB (b9); b3 used 163 MB.
- Files under S/wpdn0 total 7.2 MB.
- Expected for each D* case: b3 at about twice (1, D_A), roughly 160 to 200 CPU-s, and caseio of the case.txt at about
  4 s.

## 6. What waits, and on what

- **The comparisons.** η₀ against η₀^♯ (2.12617e-18 FLOAT for (1, D_A)), and the D5 sum against ε^♯
  (1.36e-16 stub or 1.88e-17 p1A), wait for the thresholds to be fixed.
- **(2, D*) and (1, D*)** wait for their productions. S/prodprep holds only run_s1A/out. When a production exists, run
  from S/wpdn0/code/:
  - `pipeline.sh 2Ds <S>/prodprep/<run dir>/out/case.txt caseio`
  - then the steps b2, b3 and b5. Repeat b3 until it prints "b3 done"; each call is one job of at most 95 minutes.
  - Likewise for 1Ds. The layouts in caseio.py (u* = −11/10) pass prepcheck.
- **The weight z** of (F6) is fixed in no source. The 𝒥 bounds are given as A + zB.

## 7. Findings against the lemmas

1. **The "about 10⁻³¹" for 𝒢^R and 𝒢^s on the pilot is the unquantized figure.**
   - Where it appears: S-DATA l.33, l.93 and l.337; R-S-DATA l.88, l.99, l.288 and the B9 row (l.407). LEMMAS l.126
     uses it for the hierarchy, where it holds.
   - Where it comes from: B-SOLV-report l.123–124, which describes the unquantized jets. Its l.223–225 gives the printed
     p = 30 tables as 1.2e-28 (R) and 1.9e-28 (W), "the quantization, against 2e-31 unquantized".
   - What the pilot's printed integers give: 𝒢^R ≤ 1.6e-28 and 𝒢^s ≤ 1.8e-28 on N₀ (B9 (2), FLOAT), with l1 bounds of
     2.4e-27 and 2.6e-27 (computed).
   - So B9's expectation "should match B-SOLV's ~10⁻³¹" does not hold as written. The estimates resting on it, such as
     S-DATA l.337's "near the quantum (about 10⁻³¹ on the pilot)", are about three decades low for the pilot.
   - (1, D_A) is not affected: its 𝒢 bounds are at most 1.6e-48 with p = 52.
2. **∂ₓ of the components is not enough for ∇̸Φ₄.**
   - The claim: D5's remark [R-S-DATA] (LEMMAS l.325–329), with D3″, says that ∇̸Φ₄ needs, through (3.5) differentiated
     once in x, ∂ₓ𝔐(E₄), ∂ₓS₃(S), ∂ₓS₄ and ∂ₓ³S₃.
   - Why it fails in the normalised chart components: the quadratic form \|∇̸X\|²_k has coefficients with denominators
     1 ± x for the angular inputs xx, 11 and 22. gen_n0.py's NABLA2 has five such entries, marked "NOT polynomial in x".
     So bounds of \|X_c\| and \|∂ₓX_c\| do not bound \|∇̸Φ₄\| near the poles x = ±1.
   - What does work: the regular variables U2 = (X₁₁ − 2X_xx)/(1 + x) and U3 = (X₂₂ − 2X_xx)/(1 − x), with U1 = X_xx.
     In these the form is polynomial in x (derive3.py: 121 entries). S₄, 𝔐(E₄) and ∆̸Π divide into U2 and U3 exactly.
   - So the input list should include U2 and U3 (equivalently, the quotients of S₄'s and 𝔐(E₄)'s angular components)
     and their ∂ₓ, transported by (3.5) with weight (0, 2). b3, b2 and b5 use them. Π itself has only vv and vx, so
     η₀'s ∇̸Π and ∆̸Π are not affected.
3. **(3.6), D1 (1.3) and the corrected D3 (c) hold as fixed.** The constants −144/R_s and 3R_s²e^(−2W_s) agree with
   sec:appc-rule's normalisation, and Ψ_TTTT(S) = 𝔐(E₄) − 4cΩ̂²S₃(S) holds. On the pilot, D1 and D3 (a) agree to
   1e-56 once the hierarchy's FLOAT noise is removed. This confirms R-S-DATA's fixes; it is not a fault.
4. **Not a fault, recorded for whoever checks D4 and D5.** \|∇̸ℒ_KΠ\| is bounded here through Z = ∇̸Π: since K is
   Killing and preserves the splitting, ∇̸ℒ_KΠ = ℒ_K Z, so \|ℒ_K Z\| ≤ \|K\|\|∇̸Z\| + 3‖∇K‖\|Z\|, with \|K\| ≤ R_s and
   ‖∇K‖ ≤ 1 + 2√c Ω̂ (derived and checked in derive2.py). K runs over {K₁₃, K₁₄, K₂₃, K₂₄}, and D5's 4Σ_K is taken as
   16·max_K. D4 and D5 name no route for this term; this is the one used.

## 8. Corrections to my own work

- **B1, seed.py v1** (md5 f1b599f2b631dea4796a37d18e3e6560, the version NOTES announced at 03:15).
  - The fault: python-flint 0.9's global ctx.cap = 10 truncates every arb_series. seed_xi_series therefore returned at
    most 10 coefficients, with no remainder for the rest. The v1 selftest passed only because its tolerance was 1e-20.
  - The fix: v2 (fbed6588…) raises the cap to 256, asserts the lengths, and tightens the selftest.
  - What else was affected: the scalar functions were not, and neither were b2, b5 or caseio, none of which uses
    series. My first b3 trial was invalid and is kept only as evidence (out/*trialK16w20*).
  - WP-DN1 holds a copy of v1 at S/wpdn1/b1/seed.py. Their code does not call seed_xi_series (by grep), and their NOTES
    record the same cap, found independently (they set ctx.cap = 400). My NOTES (06:40) asks them to re-pin.
- **b3's Lagrange remainder.** A single order over the whole sub-box was valid but loose: 3e-7 on (1, D_A)'s first
  sub-box. tm.py v3 carries the thin series 28 orders further and bounds the coefficient over 16 pieces of the box.
  The remainder falls to the thin-tail floor of 8e-32 (diag4).
- **b5.** python-flint 0.9 returns nan for an integer power of a ball that contains 0 (arb(0, 1)**2). LK2's
  coefficients met this at x = [−1, 1]. They are now bounded by the sum of their x-coefficients, and every written
  number is asserted finite. Every other table is evaluated only where its coefficients are x-free; I checked this.
- **b9.** The column that straddles ξ* had nodes past element 2's box. Element 2 is now extrapolated a quarter unit
  past its box, for those nodes only (FLOAT).

## 9. What is left open

- **Φ₄ along N₀ against the FLOAT jets** (the second half of B9's second item). It needs ∂_v⁴h on N₀ from the
  hierarchy, that is, an order-5 analogue of D1, which no source fixes. A FLOAT transport by route R's own formulas
  would only test route R against itself, so it was not done.
- **No enclosure here is PROVED.** They are computed by code that no one else has reviewed. The generated formulas come
  from sympy and are checked by the identities in §2 and by B9 (5).
- **The (1, D_A) S₄ enclosures are 10¹² to 10¹⁶ above S₄'s polynomial parts.** This is a choice of K = 16 and
  w = 1/20, made because about nine decades of margin against η₀^♯ looked enough.
- **(2, D_A)** has a layout in caseio.py but was not asked for and was not run.
