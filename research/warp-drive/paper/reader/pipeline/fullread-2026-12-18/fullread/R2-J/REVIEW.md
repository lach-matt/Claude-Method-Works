# R2-J: second reading of RR19

Batch J, unit RR19 alone: Ch 24, chapters/33-s14-constraint-damping.md, lines 1221–3044 (abbreviated "33:" below).
The chapter's md5 was 8c40a5e302ab2a442d800e2765028360 at the start and the end; it has not changed since the referee
read it. Started 06:56:36 UTC and finished about 07:20 UTC on 18 December 2026.

## RR19: CONFIRMED WITH CHANGES

The referee reports M 0, m 4 and n 3, and I confirm all seven findings at the referee's grades. The final patch file
departs from patches.json in two patches:

- RR19-m2 is completed by one missing step. It also gains a sentence that carries the reduction to every later adjoint
  pairing.
- RR19-m4c is rewrapped so that no line starts with "|". This removes the lint hit the coordinator reported at
  33:2944.

The other seven patches are kept byte for byte.

### Per-finding verdicts

**m1: CONFIRMED (m). The patch is kept.**

- The claim at 33:2079–2080 is that 1 + iCL_h*ρ_sf⁻² is "semiclassically elliptic everywhere". It is false at fibre
  infinity.
- prop:np-10-13 (i) (33:345–346) gives the characteristic polynomial of ½ℓ(ζ) as (ν − ⟨c,ζ⟩)^(D−2) times a quadratic.
  When ⟨c,ζ⟩ = 0, ℓ(ζ) therefore has a kernel of dimension at least D − 2. At fibre infinity the principal symbol in Ψ¹
  is iCρ⁻²ℓ(ζ), so it is singular there.
- The text uses ellipticity only near o: in the proof at 33:2135, and at 33:2201, where F lies at finite frequencies.
  No other place uses this ellipticity; I searched every chapter for "1 + iCL_h*ρ_sf⁻²" and for the adjoint factor.
- At finite frequencies the parenthesis "(ℓ self-adjoint)" is enough, because B is positive definite for e > 0
  (33:345). This makes the eigenvalues real and 1 ± iCtℓ invertible.
- The patch is correct and changes nothing else.

**m2: CONFIRMED (m, not M). The patch is modified.**

The gap is real.
- In (2) (33:2215–2227) the factor 1 − iCρ_sf⁻²L_h stands to the right of P_h*. So ‖B̃_0𝓛_h*ω‖ is not bounded by
  ‖B_1P_h*ω‖.
- The closing sentence of (1) does that step (33:2212), and "The iteration is the same" (33:2227) carries it over to
  (2), where it does not hold.
- Every later adjoint estimate reaches 𝓛_h* through this proof and shares the gap:
  - prop:iv5-3-1 (2) at 33:2278;
  - prop:iv5-4-1 (2) at 33:2321;
  - prop:iv5-5-1 (2) at 33:2370;
  - prop:iv5-5-2 (2) at 33:2433;
  - prop:iv5-5-3 (2) at 33:2475;
  - the backward cone estimate in sec:iv6 at 33:3468 (unit RR20).

The referee's parametrix repair is correct in idea but incomplete as worded.
- "B_0ω = B_0(1 − iCρ_sf⁻²L_h)Zω" holds only for the part of the statement's B_0 near o. WF′(B_0) reaches |ζ| < 1.
- Even near o, the argument bounds the quantisation of b_0 applied to Zω, not B_0(1 − …)Zω. Passing from one to the
  other is the elliptic estimate prop:np-10-65-a (e). This works because WF′(B_0(1 − …)) ⊂ WF′(B_0), where b_0 is
  elliptic for |ζ| ≤ 𝔛⁻¹, as in 33:2209–2211.
- The part of B_0 away from o needs prop:iv5-1-2 applied to ω, as in (1).

The final text states these steps. It also adds "The same reduction is made wherever 𝓛_h* is paired below", so the
later (2) parts and 33:3468 inherit the repair explicitly rather than through "the rest is the proof of
[[prop:iv5-2-1]]". The other steps check out:
- B̃_0𝓛_h*Zω = iB̃_0P_h*ω up to h^N, because (1 − …)Z − I is microsupported off a neighbourhood of o that contains
  supp a once 𝔛 is large.
- The F term of 33:2201 is covered by the same identity.
- The iteration remainder h^N‖B̃_(2N)Zω‖ is bounded by h^N‖χω‖, because Z has kernel in K × K.

On the grade, the referee's comment that the missing term is "of the size of the left side" is overstated. The
following is a sketch only; I did not check every lower-order part of L_h.
- Write 𝓛_h* = i(1 − iCρ_sf⁻²L_h)P_h* + C[P_h*, ρ_sf⁻²L_h].
- The scalar principal part G of P_h commutes with ℓ, and [ℓ(ζ), ℓ(ζ)] = 0. So the commutator is h times an operator
  whose principal symbol is homogeneous of degree at least 1 in ζ and vanishes at o.
- On supp a it is O(𝔛⁻¹) + O_𝔛(h), and it could be absorbed into the positive main term in the same way as the
  h²Q_1 term (lem:iv5-calc-garding).

Either route closes the gap in a few sentences with tools the chapter already has, and no statement changes. So the
grade is m, not M. The patch uses the parametrix, which does not depend on this sketch.

**m3: CONFIRMED (m). The patch is kept.**

- In (2) the a priori symbol e comes from ψ′. It is supported at |r − r_c| ∈ [(55/50)ε_c, (60/50)ε_c] and on
  supp χ_K(𝔛ρ_K), so it reaches ρ_K < 3δ: χ_K is supported in [0, 3) (33:2136) and δ = 𝔛⁻¹.
- The hypothesis at 33:2128 asks only for ρ_K ≤ 2δ, so 3δ is right.
- The set lies inside K = {ρ_K ≤ 4δ} (33:2119).
- The hypothesis becomes stronger, and its one use is prop:iv5-7-2 (vii) (33:2936). That use is covered by the
  new text of m4c, "ρ_K ≤ 3δ".
- sec:iv6 uses only the Q-terms of the proof (33:3461), not this set.

**m4: CONFIRMED (m, not M). All three patches are kept; m4c is rewrapped.**

Each of prop:iv5-2-1, prop:iv5-3-1 and prop:iv5-4-1 asserts a single δ (33:2118, 33:2234, 33:2286). The two chains
need opposite orderings:
- The forward chain needs δ_s ≤ δ′/2 (33:2883) and 2δ′ ≤ δ_0 (33:2880–2881).
- The adjoint chain needs:
  - 2δ′ ≤ δ_s (33:2924);
  - 2δ_0 < δ′, so that the E of prop:iv5-3-1 (2) at ρ_sf ≤ 2δ_0 (33:2243) lies where (ii) gives control;
  - t_1 ≥ 2/(δ_0δ_r) (33:2929);
  - δ_c < 1/(3t_2), so that the E of prop:iv5-2-1 (2) at ρ_K ≤ 3δ_c lies in t ≥ t_2.
- So one δ per proposition cannot serve both chains.

The proofs end "with δ := 𝔛⁻¹" (33:2213, 33:2276) and hold for every larger 𝔛. The text therefore proves the
every-small-δ form, and that is what m4a says. m4b and m4c add the two adjoint orderings; the forward orderings are
already stated at 33:2881 and 33:2883.

I checked every use of the three propositions against the repaired statements:
- in file 33: 33:2235, 2272, 2276, 2287, 2303, 2321, 2352, 2404, 2430–2431, 2464, the chains at 33:2869–2936, and
  33:3039;
- in sec:iv6: 33:3461, 3465, 3471 and 3488, which use them "by their proofs";
- outside file 33, only thm:iv5-7-3 is cited (71-explicit-constants.md:75).

All are consistent with the repaired statements, and no statement is weakened.

Cross-unit note for RR20, not patched here: the chains of sec:iv6 rely on the same sink/δ′ ordering without stating it,
δ_s ≤ δ′/2 forward and 2δ′ ≤ δ_s adjoint (33:3486–3488). This is consistent with m4a's reading.

**n1: CONFIRMED.**
- C₀ at 33:1928 is undefined in the lemma; it is a different C₀ from those at 33:301 and 33:1857.
- Θ_η is defined at 33:1923–1924, and (M + η)‖v‖² − Re⟨Tv, v⟩ = ‖Θ_ηv‖² + ⟨Rv, v⟩ by the definition of R at
  33:1925.
- The patch changes nothing else.

**n2: CONFIRMED.**
- The removed set at 33:2291 must be open for the remaining set to contain the closed supports of e₁ and e₂, which
  reach (5/4)δ_sf and (5/4)δ.
- Its use at prop:iv5-7-1 (x) states closed ranges that are covered.
- The patch changes nothing else.

**n3: CONFIRMED.**
- The causal past of supp φ in N contains points with t → −∞; only its part in {t ≥ 0} is compact, and that is the part
  the argument at 33:2982–2984 uses.
- The patch leaves a short source line, "min(min_(supp φ) r, r̂). Pairing the", which is harmless and passes lint.

### Own findings

M: none. m: none. n: none in the paper. One process observation:

- The referee's patch builder, build_patches.py, checks occurrence counts, line lengths and a few characters. It does
  not check wrap-start markers or that labels resolve, and that is how the m4c hit got past it. My checker adds both
  tests and a negative control.

### Checks run

The referee's checks were run with python3 -I at nice 19 with the job prefix, and each printed ALL OK.

| Check | What it shows | Can it fail? |
|---|---|---|
| ell_fibre.py | At ζ = (−1/3, 1, 1, 0, 0) and c = (−3/2, 1/2, 0, 0, 0): rank ℓ = 2, B-self-adjointness, real eigenvalues, det(1 + iCℓ) ≠ 0 at generic ζ, and (1 + iCtℓ)w = w on a kernel vector. Its ℓ is eq:s14-ell. | Yes. A genuine test for m1. |
| saddle_chain.py, Part 1 | χ_K(2.5) = 0.2086 > 0 and ψ′(1.15) = −200. | Yes. |
| saddle_chain.py, Part 2 | A grid search over b ≤ a/4 and a ≤ b/4. | No: it is a tautology and is not evidence. The m4 orderings rest on reading the text above. |
| star_cone.py | Steps the referee found right. | Yes, but they are not in dispute. |
| tform_sos.py (D = 3–6) | Steps the referee found right. | Yes, but they are not in dispute. |
| build_patches.py | Occurrence counts and line lengths. | Yes for those. It cannot fail on markers or labels. |

My own checks:

- **R2-J/checks/final_patches.py.** It builds the final set from patches.json and checks each patch:
  - the old text occurs once in the file as read, and once after the earlier patches;
  - every new line is at most 120 characters;
  - no new line, and no changed line of the patched file, starts with a lint wrap marker or a list marker;
  - there are no file names, backticks or backslashes;
  - every [[kind:key]] resolves.

  It writes the set and the patched chapter only when all of these pass and the referee's own set fails. Result: 9
  patches, ALL OK. The control fails as it must, at RR19-m4c's second line, which becomes patched line 2944, the
  coordinator's hit.
- **A copy of P under R2-J/tmpP** (chapters/, assemble.py, lint.py, OUTLINE.md) with the final set applied.
  - assemble.py --check: labels 5511, computations cited 0, problems 0, exit 0.
  - lint.py --chapters: 62 files, 5511 labels, **0 hits**, exit 0.
  - A diff against P shows changes only at the nine sites, and the other 61 chapter files are byte-identical.
- **By hand:**
  - the decomposition 𝓛_h = −L_h + J − iQ and its adjoint −L_h* + J + iQ;
  - the pairing formulas eq:iv5-2-adj;
  - the m3 support computation;
  - the m4 orderings, region by region in both chains;
  - a local look of about 20 lines at each m site and at the statements they cite (prop:np-10-13, prop:np-10-65-a,
    prop:iv5-1-2 and prop:iv5-2-1 to prop:iv5-5-3).

### Tools used

- Python 3.13.18 (python3 -I, nice 19, the job prefix).
- The referee's five check files.
- My final_patches.py.
- The paper's assemble.py --check and lint.py --chapters, run only on the copy.

I made no network use, wrote nothing in the repository, and spawned no subagents.
