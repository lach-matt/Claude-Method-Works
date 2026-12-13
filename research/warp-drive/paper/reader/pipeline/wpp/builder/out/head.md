Builder WPP, 2026-12-06 to 2026-12-11 (interrupted by the weekly pause), for the reader's edition of "Five-Dimensional
Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". Scope: SCOPE-R §1.1 rows P1–P4, and the factors of
M1–M4 that SLAB-G takes from its provider rather than forming. S is the session scratchpad; everything lives in `S/wpp/`
(§7). No repository file was edited, added or committed, and `assemble.py` was not run.

Inputs read: `chapters/87-ten-l5.md` (md5 134adfed, 12,077 lines); COMB27's evaluator `S/comb27/levelM_dz.py` (md5
38c26247, read only) and its records `levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json` (957e33e6, 78a135c4, cd280b4c,
69c73bb4 for (1, D_A), (2, D_A), (1, D*), (2, D*)); PORT-B's `aleph.py` (533039ab) and RIG4L2's `k3b.py` (e1793a79),
imported; SLAB-G's `slabg.py`, `provider.py`, `validate.py` and R-SLAB-G's fixed `integrals.py` (`S/rslabg/code_fix/`),
copied; SLAB-G's dumps of the four cases, copied; WPF's report and notes, for the names only.

Labels: every number of this report that comes from the evaluator's arrays is FLOAT (the evaluator is a float program
and the dumps are its values). WPP's Balls are rigorous enclosures of the forms evaluated at the inputs they are given;
on the evaluator's FLOAT inputs they are FLOAT as bounds of the text's quantities. No stub reading is called a bound.
Times are measurements (computed) on a shared machine.

## Summary

1. **Built (§1, §2).** Every quantity of P1–P4 and the point functions of M4 (𝔞_o, 𝔞_i and the four coefficients of
   𝔟_o, 𝔟_i), transcribed from the current chapter with line numbers through the replacement lists to the forms
   thm:tl5-hfaleph4 uses (11984–12016), in RIG-FAST's Ball arithmetic.
   - The counts are exact in ℚ(√5, √7) for exact letters, and 𝔠^Mq₁ ∈ ℚ(√5), 𝔠^Mq₂ ∈ ℚ are exact for every 𝔰_♭.
   - P2 is PORT-B's `aleph.py`, imported unchanged.
   - A provider with SLAB-G's interface encloses every output on a cell by monotonicity in every input, and carries its
     base's label (FLOAT in, FLOAT out).
   - Of M1–M4 nothing else is missing: SLAB-G forms the 𝔛's and 𝔜's itself; what its stub took whole were 𝔞_o, 𝔞_i
     and the 𝔟 coefficients, which are built here.
   - Three points are readings, not quotations (§1.2): 𝔨_B in 𝔎′ and 𝔎^ℵ is max(𝔷, 𝔤₁); 𝔮_(jj′) is formed as its
     bound 𝔮^Ξ_(jj′); the P3 "products" are the coefficient triples of the bounds in the proof of thm:tl5-hfaleph4.
2. **Selftests (§3).** Seven tests and PORT-B's own pass, each with negative controls that are caught: a second exact
   transcription of the counts over ℚ(√5, √7), the evaluator's float recursions and assembly, sampling inside cells,
   and SLAB-G's own `Cells` for the store. 21.9 CPU s, 55 MB.
3. **Validation (§4), all four cases at COMB27's choice.**
   - With the evaluator's own zeroth-order entries (mode E), all 119 quantities contain the evaluator's value at every
     node (13,320 or 26,640 a case), the worst signed relative difference being 3.7 × 10⁻¹⁴.
   - The dump copy of the evaluator writes records byte-identical to COMB27's.
   - Three differences remain, each from one of the evaluator's choices; in (a) and (b) the evaluator is above the
     text, and (c) is bounded:
     - (a) G1X = 1.02 in place of 𝔤₁ = 1 + 2𝔰_♭ in C_P⁰ and C_(P,0)⁰: +1.80 to +1.98 % there, and +0.0047 to +0.0066
       decades on the suprema of 𝔎^ℵ, 𝔞_o and 𝔞_i;
     - (b) 𝔵^ψ as the maximum over the run's (𝔰_♭, θ): 𝔨_A +0.06 to +0.21 %, no product supremum moves;
     - (c) 𝔵^ψ_q, whose ratio the record keeps only as its maximum over the run: not measurable per choice, and at
       most 0.0050 to 0.0097 decades on every product it multiplies.
   - No difference is attributed to the text.
4. **Costs (§5).** The assembly at the evaluator's nodes takes 1.3 to 3.5 CPU s a case (110 to 130 µs a node).
   - In the proved path the products cost about 0.11 CPU s per build of the per-cell store (0.08 s of it fixed, about 4
     cells a build, lean builds without the 𝔤's).
   - SLAB-G's S_F at K = 50 with WPP in the loop took 210 to 400 CPU s a case, against 1 to 2 s with the stub, at most
     484 MB; 𝔯_w at (2, D_A) took 263 s more. The two readings agree within 0.015 decades.
   - Projected (estimated): 0.3 to 0.7 CPU hours a case for S_F at K = 200 and 1.1 to 3.6 at K = 800.
   - The evaluator runs that fed the validation took 186 to 221 CPU s each, at most 1,846 MB.
5. **Left (§6).** The proved inputs (WP-D's letters and couplings, WPF's k₁'s and first-order constants, PORT-B's
   C_P⁰ and 𝔷, WP-H's absorptions), the rate factors 𝔣₀, 𝔣₁, 𝔣₂^o, 𝔣₂^i (not built), a decision to use the text's
   𝔤₁ in C_P⁰, and batching SLAB-G's refinements to cut the fixed cost of a build.
