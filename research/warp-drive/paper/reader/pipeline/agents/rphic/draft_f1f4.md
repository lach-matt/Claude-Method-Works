**F1 (the numbers depend on ĝ): true; its remedy is unsupported.**
- True. 𝒢^Φ_J(V) is formed from the 𝒲_q, which are built from R, Ω, S, s, w and b of the approximant, and from p^(i),
  built from P, Q and S (10509–10525); P-APPC2 1209–1213 says the Lie derivatives of Ric(ĝ) are bounded "with suprema
  there of explicit functions of the fields' jets". So 𝒢^ϱ_ij needs ĝ, not only U_ij, and SCOPE-R §3 (357–358: "𝒢^ϱ_ij
  needs the element domains U_ij … not the production's values. So 𝒢^ϱ_ij belongs to L1/L2, not L5") is wrong on this
  point: 𝒢^ϱ_ij belongs to L5, beside the certificates, or to whatever level first fixes ĝ.
- Unsupported (m2): "Production's ĝ is loaded by pointing `CL.APP[seed]` at its file, which has the same format and
  chart." `CL.Background` (eng/cells.py 135–140) reads one global Chebyshev tensor per field, (41, 49, 16), in the chart
  `Chart(−10, −1.1, 0.5, 3.5)`. Production's ĝ is not that: PROD-PREP §1 has, for (1, D_A), a configuration of its own
  (ξ_e = −3421/500, v_e = 7171/2000, segments of 32 × 30) with four layout-B elements at (N_t, N_s) = (104, 136), and
  its element file for segment 0 alone is 1.14 GB (PROD-PREP §6 items 2–3). Loading it needs a reader that evaluates ĝ per element in its own
  chart (and a cell → element map), not a path change. The report should say that, and that its timings are for the
  provisional background's (40, 48, 15) degrees, which production's elements will not share.

**F3 (the t-width cliff): the cliff is real; the stated cause is wrong in its one fact and is not the mechanism I find.**
- The figures stand (the builder's `out/t12_A10.json`: thin 31.26, iso4 4,840 at k3, ×154.8; iso5 ×1.25).
- "The background's 264 Chebyshev modes in t" is false (m1). The background has 41 modes in t (degree 40): its tensors
  are (41, 49, 16) (`appC_R528_264_40_48.npz`; 264 is part of the file's name, not a degree).
- ⟦FDIAG⟧

**F4 (σ and x no wider than 2⁻⁴): the failure is real and loud; the summary overstates it** (n2).
- At σ half-width 0.256 and x half-width 0.5 the TMK enclosure of the frame stops: `TMK recip: range contains 0`
  (tmk.py 419) in `sD.recip`. That is an assertion, so there is no silent wrong result.
- 2⁻³ was never run. "Cells must be no wider than 2⁻⁴ in σ and x" (summary) should read "half-widths of 0.256 and 0.5
  fail; 2⁻⁴ is the widest tested". The body (F4, and §6 item 6) already says so.
