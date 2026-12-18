R-WP-G1: review of WP-G1's report and code (G's side of Appendix C's closing chain at (1, D_A))

S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Times are UTC from
`date -u`; the review ran on 2026-12-13 and was finished at 06:20. My working files are in S/rwpg1/, and S/rwpg1/NOTES.md
is the running log.

Read:
- the report, notes/reports/WP-G1.md (md5 0dc97a23, 292 lines), which has the same words as S/reader/reports/WP-G1.md
  (0abb174d);
- WP-G1's code in S/wpg1/code (97 files; code.md5 a49ca925 holds), its data, outputs and NOTES.md (25fbbd2f);
- chapter 87 (md5 102eaeba) at the lines cited;
- WP-PROV2's h_conv.py (78dcf05e) and hbind.py (f15ced58);
- WP-PROV2.md §3 and §10, WP-F1.md §4.7 and §7, K3-DEC.md.

Line numbers below are the report's ("R:n") or the original code's (S/wpg1/code); the fixed code is in S/rwpg1/code_fix.

## 1. Verdict

**CONFIRMED WITH THE FIXED COPY AND THE FIXED CODE.**

The figures hold:
- Every value in §3 reproduces from the outputs.
- The K = 3 stub run reproduces bit for bit.
- The fixed run_g1.sh reproduces the post-pass K = 3 values bit for bit.
- fport is a correct transcription of 87:5825–5826, 6394–6399 and 9238–9244. This is shown by an exact rational test
  that catches seven deliberate mutations.
- m1's box reduction is an outward enclosure. This is shown by a new test that catches two deliberate breaks.
- The factorisation is valid in the direction claimed.
- "Nothing is PROVED" is right.

Two findings are major:
- **M1.** The selftest never exercises the port it claims to test.
- **M2.** G's rows do not reach H's bound set bound to anything.

Both are fixed in the code copy and in the procedure of §5. M2 is fully settled only when WP-PROV2's hbind binds rowc as
a third named input. Until then, the bindcheck step in §5 does that job, and it must be run.

## 2. Findings

Grades: M = an enclosure that does not hold, a test that does not prove what it claims, a false figure, a hazard, a FLOAT
labelled PROVED, or a step that could lose or corrupt data; m = a gap or mislabel that changes no figure; n = wording.

### M

**M1. S7 and NC1 do not test the port that m1 serves** (selftest.py:112–119 and :185; R:98–99, R:105).
- What S7 tests:
  - It checks `fpoint`/`fjpoint`, the float twins of fport.
  - Their inputs are backed out of the dump's own f0 and f1, so it reproduces the dump to 3.3e-16.
  - It never calls `fport`/`fjport`, the interval forms m1 serves.
- What NC1 does: it computes a "bad" f0 by formula inside the test and compares it with the dump. No code under test
  runs.
- I broke a copy of fport.py by dropping 1/c from 𝔣₀ (S/rwpg1/brk_f0). The original selftest still passed in full, NC1
  included (logs/selftest_brk_f0.log).
- Effect now: no figure changes, because m1 serves only zfr, f2o and f2i in every G run (there is no C0 table). Once the
  C0 table makes f0 and f1 PROVED, they would rest on a transcription no test covers.
- Fix (in code_fix):
  - test_fport_exact.py transcribes 5825–5826, 6394–6399 and 9238–9244 in exact rationals, compares square roots through
    their squares, runs 400 boxes × 8 points, and checks seven mutations of fport.py itself;
  - selftest S11 runs it;
  - new control NC1p (fport without the 1/c) must fail;
  - the old NC1 is renamed NC1d, and S7's note now says it covers the float twins.
- Result on the original fport.py: all 3,200 points pass, all seven mutations are caught, 3.0 CPU-s
  (out/fport_exact_orig.json). **The port is correct**; only the test was missing.

**M2. G's rows reach H's bound set with no binding** (R:182–184, hook 4; rowc.py:186).
- The report says rowc's `consumers.rowc` record is "for h_conv to bind like its other consumers". That does not happen:
  - h_conv.py line 152 (`C['consumers'] = cons`) replaces the consumers block with {F, G};
  - hbind.py checks only the named inputs F and G, and ignores any other entry.
- Consequence: a set can be BOUND and certify η₀^♯ with an R₀ taken from another store digest or another 𝔰₁, and nothing
  refuses. This is a binding hazard.
- run_g1.sh also writes case_rowc.json from the original case file, not from h_conv's output. So it is a side product,
  not the file H runs.
- Fix:
  1. Apply `rowc.py hconv` after WP-PROV2's step 7 h_conv, to $O/h.json, giving $O/h_g.json.
  2. Run h.py and hbind on h_g.json.
  3. Then run the new `rowc.py bindcheck HSET h_g.json rowc.json --h h.json` (code_fix rowc.py d73256cb). It refuses
     unless all of these hold:
     - hset's conv is h_g.json;
     - h_g.json carries this rowc.json;
     - rowc read hset's store digest and 𝔰₁;
     - the G output rowc read is unchanged on disk;
     - the θ row holds rowc's values;
     - h_g.json differs from h.json only there and in consumers.rowc.
  - Its selftest has one positive case and two controls (a changed rowc.json; a set on another store); rowc selftest is
    13/13.
  - WP-PROV2 should add rowc as a third named input to hbind (`--input G1=…` with the same digest checks). Until then the
    bindcheck step is mandatory.

### m

**m1. The K₀ condition: an unstated precondition, a misstated status, and an unlabelled dependence** (R:50–51, R:79,
R:259; rowc.py:142).
- The unstated precondition. The factored R₀ also uses a^D_j ≥ 0 (with b^D_j·K ≥ 0), so that K^D is monotone in its first
  slot when C_(P,0)^0 is replaced by C_(P,0)^v.
  - a^D_j = Σ μ^((j−j')/2) q_(jj') c_D7(j') and q ≥ 0 (H ≥ 0, wpp.py:89–91).
  - The values are positive at every dump node, but not shown on the cells.
- The misstated status. "k1mu, xpsi … drop out" (R:51) is not so. Proving the condition needs an upper end of
  k_A = (k1mu + 2xpsi)/(1 − xpsi), so their producers are needed.
- The unlabelled dependence. rowc labels R₀ as weakest(G, C_(∞,0)) and ignores the condition. Once G and C_(∞,0) are
  PROVED, R₀ would read PROVED while the condition is measured only.
- Fix (code_fix):
  - k0check.py measures the condition at the nodes:
    - Z_LO = 3.2247 is the minimum over all 19,833 order-1 boxes of PORT-B's proved zfr lower end;
    - max kA = 2.7198;
    - max ratio C_(P,0)^0 k_A / (C_(P,0)^v k_B) = 0.66189, which confirms the 0.66;
    - margin 0.074 decades.
  - `k0check.py --G … --kA-up X:LABEL` writes the proof file. A sufficient per-cell condition is kA ≤ Z_LO, because
    C_(P,0)^0 ≤ C_(P,0)^v by construction (fx ≥ 1) and k_B ≥ zfr.
  - `rowc --k0 FILE` labels R₀ FLOAT unless that file is PROVED and names this G output's sha256.
  - Without the condition the bound fails at any cell where C_(P,0)^0 k_A > C_(P,0)^v k_B. A condition-free bound is
    R₀ ≤ sup C_(P,0)^v·Φ + sup C_(P,0)^0·Ψ, with
    Ψ = μ^(−3/2)(∫sup f2o k_A K^D(0,1) + ∫sup f2i k_A K^D(0,1)) (triangle inequality on the norm). It needs k_A's upper
    end too.
  - G's per-cell R₀ row ("0") needs no condition at all, and it is the smaller of the two in both runs: 1.10e15 against
    1.85e15 on the stub, 6.56e17 against 1.29e18 on the store. It takes F's quantities per cell, not as one sup. Once
    WP-F1 supplies them per box (hook 5, `BoxTable(extra=…)`), that route is preferable: it is tighter and needs no
    condition. Today its per-cell C values are the dump's (FLOAT).

**m2. S8 counts vacuous cells** (selftest.py:121–140; R:100).
- 45 of the 600 cells lie outside D^κ. For them m1 serves the base's own value (675 cell-nodes), so "≥ the evaluator
  everywhere" holds trivially there.
- Fix: S8 drops them and requires outside = nobox = 0. The result is 555 cells, median +0.00063 decades, still passing.

**m3. The box reduction is untested** (m1.py, the max/min over boxes meeting the cell).
- I broke a copy so that the upper end of nT is reduced by min over the boxes (S/rwpg1/brk_min). The original selftest
  still passed: S8's 10⁻⁶ cells meet one box each, and S9 survives because the c-interval tightens.
- Fix:
  - new S8b, 40 cells of 0.02–0.3 that each meet several boxes; 14,400 point–x pairs; m1's reduced kap, nTu, nTl and zfr
    against every box that holds a sample point; 0 misses;
  - controls NC5 (min reduction) and NC6 (meet without the t margin), both caught.

**m4. m1 labels PROVED where the value is not an enclosure over the cell** (m1.py:150).
- The two cases:
  - at x points (the stub's nodes), where the value is enclosed only in (u, v);
  - on cells served the base's value (outside D^κ or no box).
- No row label changes, because every row is FLOAT.
- Fix: x points are labelled 'computed'; a new `effective_labels()` weakens f2o, f2i and zfr (and f0 and f1 on C0
  fall-back) to the base's label when a fall-back occurred; g1run writes those labels.

**m5. PROVED is unreachable on a pure store** (rowc.py:133).
- A store run's label is capped at MIXED whatever happened.
- Fix: PROVED is kept only if store_account shows no fall-back and every m1 label is PROVED; otherwise MIXED.

**m6. The r_M0 claim is scoped to G's inflated R₀** (R:17–18, R:158).
- r_M0/R₀ is below 10⁻⁶ only against G's R₀ values: 6.7e-7, 4.0e-7 and 1.1e-9.
- Against the case file's own R₀ it is 3.1e-6 at θ = 0.6875, and 4.1e-7 to 1.9e-5 over the seven θ rows.
- The conclusion stands: η₀^♯ moves by a few parts in a million at G's θ. But "below 10⁻⁶ in every case" is not right as
  written, and it rests on the carried FLOAT r_M0.
- A producer bounding r_M0 to within 3,200× of the carried value would keep it under 1% of the record's R₀.
- Fix: in the fixed copy.

**m7. store_account's fall-back counts are inflated** (g1run.py:87–94 and :168).
- compare_cells calls base.cell on 3,000 cells for its comparison. This adds 3,000 to the f2o, f2i and zfr "fell back"
  counts (and, through the base, to the letters).
- R:144's 80 % is read from the letter counts, which are also inflated by that pass.
- Fix: say so in the report; better, run compare in a separate provider.

**m8. A C0 table is resumed and read without checking what made it** (c0table.py:24–30; m1.py:94–97).
- A resume checks only the box geometry, and m1.BoxTable checks only the boxes.
- A table extended after c0prod.py or the order-1 table changed would mix two sets of inputs under one PROVED label.
- c0table.py's docstring says the table "serves every s1"; R:208 and R:220 say "once per 𝔰₁".
- Fix (code_fix):
  - a resume is refused unless the stored src equals the current one;
  - BoxTable refuses a C0 table whose src names another order-1 md5;
  - both were tested on a 2-box table with a forged src.

**m9. c0prod.py:12 claims a check that does not exist.** It says "b = 1 reproduces PORT-B's C1 exactly (checked in the
selftest)". No selftest checks it. Fix: add the check, or drop the claim.

**m10. run_g1.sh relies on comments for its safety** (run_g1.sh:18–35; R:216–243).
- Its gaps:
  - "never the live run" is a comment only;
  - the copy step is a comment;
  - the copy's digest is not bound to the pass digest D_k;
  - CINF is typed by hand, with no file or hash;
  - there is no `ulimit -v`;
  - the post-G checks (outside, nobox, letters served) are by eye.
- A run pointed at S/wpdp/runs/p1A would read a live store, and its OUT could be written under S/wpdp.
- The timeout of 5,700 s is tight at 7–8 s of wall per CPU-s:
  - a run with "rho" (600–700 CPU-s) needs 4,600–5,600 s;
  - a refined store at 600 CPU-s needs about 4,600 s.
- Fix (code_fix run_g1.sh a46428cf):
  - STORE and OUT are refused under LIVE_ROOT (default S/wpdp), before any mkdir;
  - a STORE that is the run its own config.json names is refused;
  - `ulimit -v 2500000`;
  - EXPECT_DIGEST must equal the copy's digest, with no incomplete file;
  - CINF_JSON=PATH:SHA256 is checked and logged;
  - the post-G check is fatal (exit 4) unless ALLOW_FALLBACK=1;
  - K0=FILE is passed to rowc;
  - copy_store.sh makes the copy;
  - in §5, the rows run as two jobs under the timeout (rowc needs Φ in each G output, so every job carries phi).
- Tests:
  - T1–T5 refuse, with rc 2 and nothing created: STORE under LIVE_ROOT, OUT under LIVE_ROOT, a self-naming store, a wrong
    EXPECT_DIGEST, and an incomplete sidecar;
  - the end-to-end K = 3 run is in m-check 4 below.

**m11. The 600× comes from a partial store** (R:14, R:141–145, R:196).
- The copy holds 69 of 96 level-0 chunks.
- Element (2,2), u ∈ [−4.41, −1.94] with v ≥ 1.877, is absent in full. Its cells fell back to the stub, and it holds the
  i = 2 strip rows.
- The full level-0 store may therefore give a larger R₀ than 6.56e17, plausibly up to about 2×.
- Fix: say so.

**m12. The composition with WP-F1 is not closed** (R:82–84, R:185–186).
- What WP-F1 expects (§4.7, F1-d): G reads cinf_k.npz (C1rho_mu, k2z), supplies 𝔨_rec^ϱ itself, and records SHA_u and
  cinf_k's md5.
- What WP-G1 has:
  - its rowc takes scalars only;
  - it records neither SHA_u nor cinf_k's md5;
  - its report says neither side forms 𝔨_rec^ϱ (R:248).
- The cinf_k keys:
  - `C_inf_rho_nu` is C_((∞,ϱ),ν), at ν, not the μ-form C_(P,ϱ)^v = C_((∞,ϱ),μ) that R_ρ uses (87:5824);
  - `C_inf_0_nu` is +∞.
- So both C_∞ inputs stay FLOAT stand-ins after the pass.
- Fix:
  - §5 records cinf_k by CINF_JSON;
  - the owner of 𝔨_rec^ϱ must be named;
  - CINF_RHO must be the sup of cinf.cpv_rho(C1rho_mu, 𝔨_rec^ϱ, k2z, fx), never sup C_inf_rho_nu.

**m13. Φ is θ-independent, but hconv sets only θ = 0.6875** (rowc.py:178–185; R:263). The other rows keep the
evaluator's R values although G's factor does not depend on θ; only F's C(θ) does. Fix: once F gives C at each θ, set
every row.

### n

1. R:4–5. It says the report "was not written, has no md5". It has since been seated as notes/reports/WP-G1.md
   (0dc97a23) and S/reader/reports/WP-G1.md (0abb174d).
2. R:57. "the closing at 9271–9272" is def:tl5-hfj-constants (9264–9272).
3. R:50. "(§2)" should be §1 (the factorisation) and §8.1. §2 is the selftests.
4. R:151. The growth's u range is about −7.1 to −2.0, not −4.6 to −2.0: band 2 reaches u ≈ −7.06.
5. R:94. S5's parenthesis attaches "clipped by τ half-planes" to the rectangle. The 3.906427 is the unclipped chart
   rectangle; D^κ is the clipped one; the deficit is the cut corner.
6. R:283–284. data/ also holds portrun_s1_A_cells.npz (9980f446), which §9 does not list.
7. rowc.py:166–170 (hconv docstring). Its wording on "the four not built" was unclear (now reworded). The original hconv
   refusal is an uncaught traceback (rc 1), not a clean refusal; the fixed code catches it and returns 3.
8. R:5–7 and §9. The `.part` checkpoint is left in OUTDIR (listed at R:235) and not covered by SHA256SUMS. This is
   harmless, but it is worth saying that it is a checkpoint and not an output.

## 3. Checks by item

**Item 1: fport against the text.**
- Read against 87:5825–5826 (𝔣₀, 𝔣₁, 𝔣₂), 4562 (|T| = 2√c Ω̂), 6394–6399 (lem:tl5-hfv-conv: the branch test
  c/z̲² + 1/z̲ ≤ 2) and 9238–9244 (lem:tl5-hfj-conv: k_o = max(1/c, 𝔫/z̲), k_i = max(1, (1 − 𝔫)/z)). Correct, and the
  exact test agrees (M1).
- The exact test's 400 random boxes take z̲ over [0.003, 3], so both sides of the branch test occur (branch codes −1: 2,
  0: 337, 1: 61) and both are checked. In G's runs the branch is "no" at every cell-node, as stated.
- 𝔫 = min(z̲/c, 1) is admissible. It is continuous on D̄ with values in [0, 1]. z̲/c ≤ 0.31 throughout, so 𝔫 = z̲/c
  everywhere and the min never binds.
- 𝔎₀ in WPP is max(C_(P,0)^0 𝔨_A, C_(P,0) 𝔨_B). This is 5831's form after 7732–7783 and 7967–7970, and 12028 confirms it.

**Item 2: m1 in full.**
- Box lookup is the cell's polygon on the 19,833 order-1 boxes through the chart, with the meet widened by a t margin.
  Reductions: max over boxes for upper ends, min for lower ends.
- Fall-backs are counted (outside, nobox, c0_fall, extra_fall) and served from the base.
- The outward chart enclosure c_iv: 60,000 points u ∈ [−10, −2] checked in exact rationals, 0 misses, minimum margin 0.84
  ulp (lower) and 0.93 ulp (upper), against two nextafter steps.
- My two breaks: fport f0 without 1/c (M1), and nTu reduced by min (m3). The original tests catch neither; the fixed
  tests catch both, and NC6 also catches a meet without the t margin.

**Item 3: the factorisation.**
- KDf(CP, K) = (Σ_j (a^D_j CP + b^D_j K)²)^½ (wpp.py:172–178, def:tl5-hfd-constants 7413–7416) is jointly homogeneous of
  degree 1.
- For ρ: K^D_ρ = KDf(C, C k_B) = C·K^D(1, k_B) exactly (C ≥ 0). Then b_ρo = C(f0 + f2o K^D(1, k_B)), and
  R_ρ ≤ sup C·Φ, because the sup of a product of non-negative factors is at most the product of the sups.
- For 0, two inequalities are added:
  - K₀ = C_(P,0)^v k_B (the K₀ condition);
  - KDf(C_(P,0)^0, ·) ≤ KDf(C_(P,0)^v, ·), which needs C_(P,0)^0 ≤ C_(P,0)^v (true by construction) and a^D ≥ 0 (m1).
- The direction is right throughout. What fails without the condition, and the cheap route, are in m1.

**Item 4: the values.**
- K = 3 stub rerun (final code; 71.1 CPU-s, 528 s, VmHWM 294 MB; out/smoke_stub_K3_rerun.json c4c4622a): rho
  1.1924738530216062e16, 0 1.6559047423079675e15 and phi 54915723246861.484, equal to smoke_stub_K3.json bit for bit. The
  recorded run used m1 d65ebfee and g1run 5434b3cc.
- K = 50 outputs:

  | quantity | value |
  |---|---|
  | stub Φ | 4.5078e13 |
  | stub R₀ per cell | 1.10141e15 |
  | stub R_ρ per cell | 5.84403e15 |
  | store R₀ per cell | 6.5626e17 |
  | store Φ | 3.1305e16 |
  | rowc store R_ρ | 1.57410e19 |
  | rowc store R₀ | 1.28573e18 |

- Every ratio in R:129–131, R:156 and R:159 holds: 3.54, 4.68, 13.7, 7.9, 3.9, 1.7, 4.8, 1.5 and 5,467.
- The attribution is right as far as it goes. The re-read on the store's pieces moves sup b₀ₒ by at most 0.029 decades;
  the letters move it by up to 3.67.
- Where the hot letters sit, in my copy of the store:
  - the hot letters (L3 about 10⁸, k3 about 1.8·10⁷) sit on the blend-strip σ rows: (x,1) row 8, v ∈ [1.8667, 2.0375],
    and (x,2) row 0, v ∈ [1.9625, 2.1334];
  - these are exactly K3-DEC §2's 288 hot leaves;
  - G's hot cells, v ∈ [1.7395, 1.8693] and [2.1307, 2.2605], meet those level-0 leaves along a sliver of about 0.0026
    in v at their edges. The leaves straddle the strip edges (1.8769 and 2.1231).
- 'thr' refines exactly those leaves. The estimate is in §4.

**Item 5: r_M0 and the four constants.**
- From the θ = 0.6875 case row: r = 0.001, 𝔰₁ = 1.1637e-4, s_η0 = 3.328e8, R₀ = 2.35164e14, r_M0 = 7.39578e8. The three
  η₀^♯ terms are 5.8e-5, 2.13e-18 and 8.7e-14; the middle one binds. The scope finding is m6.
- The four constants are carried exactly from that row, labelled FLOAT and NOT BUILT in rowc.json:

  | constant | value |
  |---|---|
  | r_Mρ | 76521669998279.25 |
  | r_M0 | 739577720.48… |
  | C_ρε | 39.9746… |
  | c_εM | 52546577.7… |

- What producing them needs:
  - for r_Mρ, r_M0 and c_εM: SLAB-G's r_M (87:7197–7199, 4993–4994), whose roughly twenty point functions of S_M listed
    at R:165 have no producer;
  - for C_ρε: S_norm on (k2, g_ρ^v) (6486).
- r_M0 needs only a crude bound (m6).

**Item 6: selftests and controls.**
- Original selftest: all pass, 9.0 CPU-s (062f944a). It also passes under both of my breaks, which is M1 and m3.
- Fixed selftest (out/selftest_fix3.json e0f95b04, 16.9 CPU-s): ALL PASS.
  - S0–S7 and S9–S10 equal to the original's numbers;
  - S8 on 555 cells;
  - S8b with 0 misses;
  - S11 with 0 misses.
  - NC1p, NC5, NC6, NC1d and NC2–NC4 all fail as required.
- rowc selftest: original 7/7, fixed 13/13.
- rowc on real outputs (postpass_K3's G output, my copy of the store):
  - assemble reproduces WP-G1's rowc.json rows;
  - 𝔰₁ + 1 ulp is refused, rc 3, no file;
  - a store with one chunk removed (digest 162854f5…) is refused by assemble (rc 3, no file) and by hconv (a traceback,
    nothing written);
  - hconv with 𝔰₁ + 1 ulp is refused.

**Item 7: the procedure.** See §5. What the report's §6 lacks:
- the copy as a command;
- binding the copy to D_k;
- a guard against the live root;
- a machine check after G;
- the step where G's rows enter H's case file (M2);
- the K₀ file;
- an undo.

**Item 8: statements of fact.**
- Every md5 in §1 and §9 matches.
- Every count and cost I checked matches:
  - 633/280/31 CPU-s; VmHWM 295/351/322 MB; wall 86 and 36 minutes;
  - m1's 8.2 CPU-s;
  - 0.0425 and 0.039 CPU-s per built cell;
  - about 1,030 CPU-s; 26 MB;
  - 81,592 of 102,192;
  - 69 chunks;
  - the work ran 02:11 to 05:16;
  - commits 712a9292 and 57f4c013 exist.
- The exceptions are n1, n4, n6 and m6.

**End to end (the fixed run_g1.sh at K = 3).**
- Run on my copy (S/rwpg1/p1Acopy_r, digest f10569a9…, equal to WP-G1's) with EXPECT_DIGEST set and ALLOW_FALLBACK=1,
  from 05:58:42 to 06:03:07, with G at 33.0 CPU-s.
- G's 0 row is 3.1207074728862444e18 and its phi row 1.8080649983404413e17, equal to WP-G1's post-pass bit for bit.
- rowc's rows are identical except the new R₀ condition_label FLOAT.
- SHA256SUMS verifies.
- The post-G check prints NOT CLEAN (seven letters fell back on 8,203 cell-pieces each), and exits 1 → 4 without
  ALLOW_FALLBACK.
- That run used m1 49f24822 and rowc 52b6ef70. The later changes (the BoxTable C0 src check and bindcheck) are off its
  path.

## 4. R₀ after refinement, and what it means for η₀^♯ and the K₃ decision

Everything in this section is estimated, not run.

**The excess to remove.** The store's per-cell R₀ is 596× the stub's (2.78 decades); the factored value is 694×.

**Model A: gradual contraction.** At the brief's child/parent 0.36–0.79 per level, coming within 3× of the stub takes 5
levels (0.36) to 22 levels (0.79). On this store the letters contract at different rates by order:
- Lk3 near 0.36 (0.45 decades per level);
- Lk2 and LR2 at 0.22–0.29 decades;
- Lk1 and LR1 near 0.79 (0.10–0.13 decades).

K^D follows at about 0.26 decades per level, which gives about 9 levels.

'thr' completes by maxlev 5 (K3-DEC §3). That leaves 10^(2.78 − 5·d) with d = 0.2–0.4 decades per level: **6× to 60×
the stub, 30× at the central rate.** So per-cell R₀ ≈ 7e15–7e16 (3.3e16 central).

**Model B: the strip edge.**
- The hot values reach G's cells only through level-0 leaves that straddle the strip edge.
- The strip edge lies 0.0126 (row (x,1)8) and 0.0120 (row (x,2)0) in σ inside rows 0.21 and 0.20 wide.
- So at level 5 (σ width 0.0066 and 0.0063), the leaves that G's hot cells meet no longer contain strip points.
- 'thr' refines the edge child through level 4 because it still holds strip points, and stops at level 5.
- If the letters on such a leaf fall to the non-strip level (median L3 about 10²), the excess at those cells vanishes
  rather than contracting. R₀ then returns to G's stub level, 1.1e15 per cell, or up to about 3× that.
- The open point: why G's cells inside the strip show no growth in diag_store is not explained. Model B depends on it.

**Estimate.** After 'thr', per-cell R₀ is between about 1.1e15 (model B) and 7e16 (model A's slow end). Against the
record (2.35e14) that is 4.7× to 280× per cell, and 1.7× more for the factored form.

**η₀^♯'s middle term**, (r/2)/R₀ with r = 0.001:

| case | per cell | factored |
|---|---|---|
| record | 2.1e-18 | |
| G on the stub | 4.5e-19 | 2.7e-19 |
| level-0 copy | 7.6e-22 | 3.9e-22 |
| after 'thr' | 4.5e-19 to 7e-21 | 2.7e-19 to 4e-21 |

The middle term already binds (against 5.8e-5 and 8.7e-14), so η₀^♯ falls by the same factor: 0.7 to 2.5 decades below
the record's, even in model B. 0.67 decades of that is G's own per-cell looseness on the stub (4.7×), which refinement of
the store cannot remove.

**The K₃ decision.**
- K3-DEC's rule at DONE (§6) tests ϱ_t and f margins only. It has no η₀^♯ term.
- 'thr' (B) refines the very leaves that carry R₀'s excess, so B is not wrong on R₀'s account. Option A would refine them
  further, at 175+ CPU-h.
- But B stops on k3 ≤ thr, not on the letters G reads. DONE therefore does not guarantee that R₀'s bands are tight.

Recommendation: add to the DONE rule one G run (rows 0 and phi, 300–400 CPU-s at K = 50) on a copy at D_k, and compare
its η₀^♯ with H's η₀ budget before keeping B. If R₀ is still more than about 10× the stub, the remedies are:
- a named refinement of the strip-edge leaves driven by b₀ₒ (WP-PROV2 step 4, the owner's); or
- on G's side alone, cell edges aligned with the store's leaf edges at v = 1.8667 and 2.1334, so that G's cells outside
  the strip meet no strip-row leaf.

A tighter K₃ tolerance is not the remedy.

## 5. The post-pass procedure for G

Conventions: RUN = S/wpdp/runs/p1A (never opened by G), P and O as in WP-PROV2 §10, GC = the accepted G code
(S/rwpg1/code_fix, or a copy of it with its code.md5), GO = a new directory for G's pass k (outside S/wpdp). Every job
follows the brief's job rules: autogroup 10, oom_score_adj 800, nice 19, one thread, `ulimit -v 2500000`, one at a time,
free -m above 4,000 MB, an explicit timeout under 100 minutes.

**G0. Preconditions.**
- WP-PROV2 1a READY: the workers stopped, DONE.json complete, hot 0.
- Step 1's D_k is in $O/digest.json.
- Step 2b's $O/s1.json and its .sha256 exist.
- SLAB-G's dumps exist at 𝔰₁^Ξ (step 2c; not yet produced, and G exits 3 without them).
- WP-F1's F1-c is done: cinf_k.npz and cinf_k.json, with their md5s and SHA_u.
- `cd GC && md5sum -c code.md5` holds.
- GO does not exist.

**G1. Copy.**
- Command: `GC/copy_store.sh $RUN $GO/store`.
- It refuses an existing DEST. It reads only files whose sha256 equals their sidecar and writes nothing in RUN. It prints
  the digest.
- Check: the digest equals D_k, with 0 incomplete.
- Writes: $GO/store.
- Undo: `rm -r $GO/store`.

**G2. The C0 table (optional; makes f0 and f1 PROVED).**
- Command: `python3 GC/c0table.py $GO/c0.npz --cpu-limit 3000`, repeated as separate jobs until it prints 19,833 of
  19,833.
- Cost: 2,300–2,700 CPU-s.
- A resume on other inputs is refused.
- Undo: `rm $GO/c0.npz`.

**G3. K₀ at the nodes.**
- Command: `python3 GC/k0check.py --nodes --out $GO/k0_nodes.json`.
- Check: kA_max ≤ Z_LO.
- This is not a proof. Once producers give kA's upper end, run `k0check.py --G $GO/out_0/G1_store_K50.json --kA-up
  X:LABEL --out $GO/k0.json` after G4, then rerun G5's assemble with `--k0 $GO/k0.json`.

**G4. G, as two jobs, each under the timeout.** rowc refuses a G output without the phi row, so every job carries phi.
- Job a (the rows): `NAMES=phi EXPECT_DIGEST=D_k CINF_JSON=<cinf_k.npz>:<sha256> GC/run_g1.sh $GO/store $O/s1.json
  $GO/out_phi CINF_RHO:LABEL CINF_0:LABEL $H/cases/1DA_form_cr1.json [$GO/c0.npz] 50`.
- Job b (the per-cell R₀, which needs no K₀ condition): the same with `NAMES=0,phi` into $GO/out_0. Its Φ must equal job
  a's bit for bit.
- Optional job c, the per-cell R_ρ: `NAMES=rho,phi` into $GO/out_rho.
- The CASE argument is the original case file. run_g1.sh's own hconv output (case_rowc.json) is a side product; the case
  H runs is made in G6.
- CINF_RHO is sup cinf.cpv_rho(C1rho_mu, 𝔨_rec^ϱ, k2z, fx) when 𝔨_rec^ϱ has a producer; until then 502.833:FLOAT.
  CINF_0 is 41.0713:FLOAT while C_inf_0_nu is +∞. Never pass sup C_inf_rho_nu (m12).
- Cost:
  - on the full level-0 store, 300–400 CPU-s for job b (40–55 minutes of wall), less for job a;
  - after a refinement, up to 600 CPU-s (about 77 minutes). If job b would pass the timeout, raise it in a copy of
    run_g1.sh to under 100 minutes.
- run_g1.sh refuses on:
  - the live root;
  - a self-named store;
  - the copy's digest ≠ D_k;
  - code.md5 or SOURCE.md5;
  - the s1 sidecar;
  - memory;
  - the store moving during G;
  - 𝔰₁ ≠ the dumps' k_s1.
- After G it exits 4 on any outside, nobox, branch_open or j_not, or any letter fall-back. Set REQUIRE_L4=1 once the
  store has l4 and cpl records.
- Writes: $GO/out_*.
- Undo: `rm -r $GO/out_*`.

**G5. Checks.**
- In each out directory, `sha256sum -c SHA256SUMS`.
- The run_g1.log line "post-G check: clean".
- The G output's store_before = store_after = D_k.
- rowc.json's store_digest = D_k and its s1 = 𝔰₁^Ξ.
- The labels: R₀ is FLOAT unless K0 was given and PROVED.
- Φ in out_phi and out_0 equal bit for bit.
- The per-cell R₀ (out_0's R_0.per_cell) set beside the factored one. If the factored value exceeds it, the per-cell
  value is the bound that needs no condition. rowc carries both, and H takes the `hi` (factored) field.

**G6. Into H (after WP-PROV2 step 7's h_conv, before its h.py run).**
- `python3 GC/rowc.py hconv $O/h.json $GO/out_0/rowc.json $O/h_g.json --store $GO/store --s1 $O/s1.json` (rc 3 on any
  refusal, nothing written). Use out_phi's rowc.json if job b did not run.
- Then WP-PROV2's step 7 second half and step 8 on h_g.json in place of h.json:
  - `h.py run $O/h_g.json $O/h_res.json`;
  - `hbind.py bind $O/h_g.json $O/h_res.json --out $O/hset.json --store $RUN --input F=… --input G=… --s1-used …`.
- Then `python3 GC/rowc.py bindcheck $O/hset.json $O/h_g.json $GO/out_0/rowc.json --h $O/h.json`. It must print ok;
  rc 3 refuses.
- Step 9 (hbind check) follows as WP-PROV2 writes it.
- Writes: $O/h_g.json, h_res.json, hset.json.
- Undo: delete those three, which leaves step 7's h.json as it was.

**Composition and undo.**
- With WP-PROV2:
  - G0 follows step 2c;
  - G1–G5 run beside steps 3–6, one job at a time, and read only the copy;
  - G6 sits between step 7's two commands.
- If any digest moves between steps 5 and 9, the pass is abandoned (WP-PROV2's rule), and G's directory goes with it.
- With WP-F1: G4 records cinf_k by CINF_JSON. F1-d's SHA_u is recorded in the same line by hand until rowc takes it as an
  argument.
- Undo of the whole of G's pass: `rm -r $GO $O/h_g.json $O/h_res.json $O/hset.json`. Nothing of G is ever written under
  RUN or S/wpdp.

**What is still missing to make this just a matter of running it:**
- SLAB-G's dumps at 𝔰₁^Ξ;
- F's 𝔨_rec^ϱ owner and C_(∞,0);
- l4 and cpl records in the store;
- k_A's upper ends for a K₀ proof;
- WP-PROV2 taking rowc as a third hbind input, which would retire bindcheck.

## 6. Fixed code and fixed copy

S/rwpg1/code_fix is a full copy of S/wpg1/code with the changes below. Its code.md5 (dfd341fe, 100 lines) holds. The
unified diff is S/rwpg1/code_fix.diff (696b6146).

| file | original | fixed | change |
|---|---|---|---|
| m1.py | b2c56e4c | 37149935 | 'computed' labels at x points; red_last; effective_labels(); BoxTable C0 src check |
| g1run.py | 11b429e3 | 2f55eeea | m1_labels from effective_labels() |
| selftest.py | 79f2209d | 9b2165f1 | S7 note; S8 drops outside cells; S8b; S11; NC1p, NC5, NC6; NC1 → NC1d |
| rowc.py | a819e3e3 | d73256cb | store PROVED rule; --k0; hconv refusal caught (rc 3) and docstring; bindcheck; 6 more selftest checks |
| run_g1.sh | e79f6c1b | a46428cf | live-root and self-run guards; ulimit; EXPECT_DIGEST; CINF_JSON; fatal post-G check; K0 |
| c0table.py | d856caa6 | 6cc580d8 | a resume on other inputs is refused |
| test_fport_exact.py | — | d2fd09ef | the exact port test with seven mutations |
| k0check.py | — | 0e4a7c5b | the K₀ condition at the nodes; the proof file for rowc --k0 |
| copy_store.sh | — | f542b6aa | the store copy (complete files only), refusing an existing DEST |

Tests rerun on the fixed code:
- selftest ALL PASS (out/selftest_fix3.json e0f95b04);
- rowc selftest 13/13;
- test_fport_exact ALL PASS with all seven mutations caught;
- run_g1.sh guards T1–T5 refuse;
- the end-to-end K = 3 run reproduces WP-G1's post-pass values;
- c0table and BoxTable refuse a forged src.

The fixed copy of the report is S/rwpg1/WP-G1.fixed.md (md5 66ad31dd, 340 lines). It corrects R:4–5, 14–18, 33–35,
49–51, 57, 64, 79–80, 94, 98–108, 144, 151, 158, 182–184, §6, §8.1, §8.4 and §9, as listed in §2, and §6 there is
replaced by the procedure of §5 here.

## 7. Rules and resources

- Nothing was run against S/wpdp/runs/p1A, nothing was read there, and nothing was written under S/wpdp. My store copies
  were made from WP-G1's copy, S/wpg1/p1Acopy.
- No claim and no STOP file was touched. S/bsolv/s1C_r was not touched.
- No process I did not start was signalled.
- No repository file was edited and nothing was committed. Nothing in method/, drive/, extracted/ or recovered/ was read.
- One slip: a ~10 CPU-s exact check of c_iv overlapped the end-to-end job for about a minute, against "one at a time".
- All other jobs ran one at a time with autogroup 10, oom_score_adj 800, nice 19, one thread, `ulimit -v 2500000`, more
  than 4,000 MB free and an explicit timeout.
- CPU used: about 260 CPU-s in all. Files: 44 MB in S/rwpg1.
