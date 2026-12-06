## 2. The offset (item 2)

**Where the four quantities are formed (read from `comb27/levelM_dz.py`, 38c26247; confirmed).**
- HMAX at 849: `min(c_*κ/2, max over PAIRS of min(ϑ₁ c1coef, ϑ₂ c2coef))`, one number for the run, before the choice
  loop. It enters 𝔨_♯, (1 − 𝔥)⁻¹ and the recovery constants.
- R22 and R22Q at 924–979: maxima over the s_b list × θ list of the k3b/k3c ratios, entering 𝔵^ψ (kA, lD, lJ) and the
  factor 1/(1 − x R22Q) (1737).
- G1X at 1378: `(1 + 2 max(SBLIST)) if CON2 else 2.0` = 1.02 with s_b ∈ {10⁻⁴, 3·10⁻⁴, 10⁻³, 10⁻²}, entering CP0v, Csu,
  Cs0u and the G0r brackets (1452–1528).
- PREFLIGHT's copies override each one: `PF_HMAX` (pf7 972), `PF_R22`/`PF_R22Q` (1104–1107), `PF_G1X` (1509), and
  `PF_HCAP` (2656) to lift the cap for R2 (read from the diffs).

**The text forms each with the row's own numbers (read).**
- def:tl5-hftheta-constants (87:9774–9782): 𝔰₁ is chosen per row under eq:tl5-hftheta-s1,
  0 < 𝔰₁ ≤ min(𝔰_♭, c_*κ_m/2, 𝔰_(θ,Θ)), and "the constants with index Θ are the constants with index ψ formed with 𝔰₁ in
  place of 𝔰₁^v … in 𝔨_♯ and the numbers formed from 𝔥 = 𝔰₁^v …, in the factors (1 − 𝔰₁^v)⁻¹, in 𝔵^z, 𝔵^ψ and 𝔵^ψ_q".
  So HMAX's place is the row's 𝔰₁, and R22, R22Q go with the row's θ, s_b and 𝔰₁.
- def:tl5-hfs-bounds (87:5620): 𝔤₁ := 1 + 2𝔰_♭, with 𝔰_♭ the row's (def:tl5-hfg-graded). The program's 1.02 is the
  largest s_b of the list.
- PREFLIGHT's table (162–167) gives these lines. Agrees.

**Re-run (computed).** RR5, (1, D_A), seed 1, u = −2.0, μ = 10⁻⁵, restricted to XSC's row (θ 0.6875, ϑ₂ 0.03,
s_b 3·10⁻⁴, split 0.99) with the four list values PREFLIGHT's `pflt` field records
(HMAX 7.499894532733134·10⁻⁴, R22 3.3022092460338335·10⁻³, R22Q 5.782046592022565·10⁻², G1X 1.02), on PREFLIGHT's
evaluator copy pf5 (md5 e2ee917e): **−20.61750 / −20.46780 at θ 0.6875, x 0.2, the XSC record's rule row field for field** (the first 28 fields of the
  row identical, and identical to PREFLIGHT's R5; 15.6 minutes, peak RSS 1,056 MB).
- The same device in (1, D\*) (computed): RC7s, seed 1, u = −1.1, μ = 10⁻⁶, restricted to θ 0.8125, ϑ₂ 0.1,
  s_b 10⁻³ and 3·10⁻⁴, split 0.95, with the list values of the KF1 1S record (HMAX 1.735535883185363·10⁻⁴,
  R22 1.119341754762738·10⁻³, R22Q 3.402994242583593·10⁻², G1X 1.02), on pf7: C7p's (1, D\*) rule row, all 30 fields,
  and its same-floor row (item 3). So the restricted lists move nothing but the four list maxima in D\* too.
- These are the values levelM_dz.py forms from the full lists, as the KF1 record's `pflt` field holds them
  (`HMAX_list`, `R22_list`, `R22Q_list`, `G1X_list`; read).

**The other three cases (read and checked against the records).**
- R0, R1, R3, R4, R5 and R2 of PREFLIGHT's table (172–176) re-read from `pflt/run/levelV_*_R?.json`: every figure
  agrees to five decimals (computed).
- R5 equals the XSC record to all five decimals in all four cases.
- The split (180–182) re-computes from the records:
  - (1, D_A): HMAX 0.0014 / 0.0016, R22 and R22Q 0.0020 / 0.0020, G1X 0.0040 / 0.0040;
  - (1, D*): R22Q 0.0078 and R22 0.0067, with R4 = −27.69042 / −27.52179.

**"Conservative by 0.008–0.016 at their own rows" (computed from the records, R2 against XSC).**
- The figures: 0.00761 / 0.00789 (1, D_A); 0.01168 / 0.01199 (2, D_A); 0.01452 / 0.01453 (1, D*); 0.01642 / 0.01648
  (2, D*).
- The text's 0.0076–0.0164 for f and 0.0079–0.0165 for ϱ agree.
- The direction is right. Each constant is nondecreasing in the quantity it is formed from: HMAX in 𝔨_♯ and
  (1 − 𝔥)⁻¹; R22, R22Q in 𝔵^ψ and 1/(1 − x R22Q); 𝔤₁ in the brackets. So the list maximum gives an upper bound of each
  row's own constant (deduced).

**Two cautions (deduced).**
1. **R2 is the text's constants at that row (deduced from the code).**
   - R22 and R22Q depend only on (s_b, θ), and G1X only on s_b (924–979, 1378). So with the lists restricted to the row
     they are the row's own.
   - R2 then sets HMAX to the row's 𝔰₁ with the cap lifted.
   - So the offsets are the text's, but measured only at XSC's rows. As §3 says (190–193), the full rule would have to
     form them inside the choice loop, and none of §7's figures carries them.
2. **The offset helps the pins less than the corrections in item 1 hurt them.** In (1, D_A) the text's per-row constants
   give back about 0.008. M1's faces take about 0.07 (§3 below).
