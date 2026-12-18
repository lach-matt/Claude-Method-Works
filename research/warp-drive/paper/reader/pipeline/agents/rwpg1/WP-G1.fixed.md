WP-G1 report: G's side of Appendix C's closing chain at (1, D_A). This covers the m1 adapter, the 𝔣 port, and the row
constants R_ρ, R₀, r_Mρ, r_M0, C_ρε, c_εM.

The harness refused report files from this agent, so the report was returned as text. It has since been seated as
notes/reports/WP-G1.md and S/reader/reports/WP-G1.md. This fixed copy carries R-WP-G1's corrections
(S/reader/reviews/R-WP-G1.md). S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Times are UTC from `date
-u`; the work ran 2026-12-13, 02:11 to 05:16.

**Main findings**
- **Nothing is PROVED yet.** R_ρ and R₀ are built and run end to end. Their labels are FLOAT because three inputs are
  still stand-ins: F's two constants, f0/f1, and the letters.
- **On the stub at K = 50**, R₀ = C_(∞,0)·Φ = 1.85142e15. That is 7.9 times the case-file value (2.35164e14 at θ =
  0.6875). The per-cell R₀ is 1.10141e15 (4.7 times).
- **On the level-0 store, R₀ is about 600 times larger than on the stub.** This was measured on a copy holding 69 of 96
  chunks, with element (2,2) absent. The cause is the store's level-0 letter enclosures on the blend-strip rows, which
  G's cells meet in two narrow bands, not G's code. Whether this survives the store's refinement is open, and it decides
  η₀^♯'s middle term.
- **r_M0 hardly matters for η₀^♯.** It is below 10⁻⁶ of G's R₀ in every run here. Against the case file's own R₀ it is
  3.1·10⁻⁶ at θ = 0.6875, and at most 1.9·10⁻⁵ over the θ rows. So its FLOAT label moves η₀^♯ by a few parts in a
  million at G's θ. This rests on the carried FLOAT r_M0. R₀ is the critical constant.

Labels used:
- **PROVED**: an outward enclosure from proved producers (PORT-B's proved tables, the exact c, the port's interval
  forms).
- **CHOICE**: a selection the text leaves free. Here these are the weights z̲, z and 𝔫 in the j-forms.
- **computed**: a measured quantity that is not a bound.
- **FLOAT**: any value resting on the evaluator's float grid (the stub) or on a FLOAT input.
- **estimated**: a projection, not a run.

## 1. What was built (code under S/wpg1/code/)

**m1.py** (b2c56e4c) is the m1 adapter. Its M1Provider has SLAB-G's provider interface (names, cell, corners, scalar,
rates, label, labels) and wraps G's base: the stub, or WP-PROV2's SlabStore. For each G cell and each x node or x piece
of the base, it serves:
- **zfr**: the frame sup z, from PORT-B's sup_s1_A_o1.npz (fe9cfe91). PROVED on interval x pieces (the store). At x
  points (the stub) it is an enclosure in (u, v) only, labelled 'computed' in the fixed m1.
- **f2o, f2i**: from the 𝔣 port. PROVED for the CHOICE of weights, with the same qualification.
- Where a cell lies outside D^κ or meets no box, the base's value is served. The fixed m1 then reports the base's label
  (effective_labels).
- **f0, f1**: PROVED where a C0 table covers the cell; otherwise the base's (FLOAT), and the fall-back is counted.
- **C1, krec, CP0**: from an optional per-box table, the hook for WPF's EntryAleph.terms2.
- **"unit" mode**: unit constants, so WPP's products give G's own factor.

Box lookup uses the cell's polygon on PORT-B's 19,833 order-1 boxes, through the chart t(u), σ = (2v − 4)/3. It counts
cells outside D^κ, cells with no box, branch decisions, and j-form domination.

Status of G's fifteen inputs plus CP0 and CP00:

| Input | Status |
|---|---|
| zfr, f2o, f2i | PROVED |
| f0, f1 | PROVED only with the C0 table, which has not been run; FLOAT now |
| C1, krec, CP0 | hook only; no table supplied, so FLOAT |
| C1r, krecr, k2, C10, krec0, xpsiq | F's side; taken out of R_ρ and R₀ by the factorisation below |
| CP00 | taken out under the K₀ condition (below, and §8.1) |
| k1mu, xpsi | enter only k_A, which drops out of the factored R₀ under the K₀ condition; proving the condition needs k_A's upper end, so their producers are needed |

**fport.py** (c8fd0ca4) is the 𝔣 port, with Ω̂ = |T|/(2√c) enclosed per cell (|T| = 2√c Ω̂, 87:4562).
- 𝔣₀ = κ₀/c + ½|T|‖C_(·0)‖(1/z̲ + 1/c) and 𝔣₁ = κ₀ + ½|T|‖C_(·0)‖ (87:5825–5826).
- The 𝔣₂ branch of lem:tl5-hfv-conv is decided per cell by outward bounds of the test c/z̲² + 1/z̲ ≤ 2 (87:6398). It was
  "no" everywhere, so 𝔣₂ itself is taken.
- The j-forms of lem:tl5-hfj-conv (87:9236–9244), used by def:tl5-hfj-constants (9264–9272), take 𝔫 = min(z̲/c, 1), a
  CHOICE. It is admissible: it is continuous with values in [0, 1], and z̲/c ≤ 0.31 throughout, so the min never binds.
  Where they are dominated, min(𝔣, 𝔣₂) is served.

The other modules:
- **weights.py** (22d85cf3): the weights z̲, z with a verified bracket and box enclosures, from data/final3_s1.json.
- **nodes.py** (da776bc5): the evaluator's node table.
- **c0prod.py** (35b6f630): ‖C_(·0)‖ and ‖C_(·1)‖ upper and lower ends on boxes, from the background.
- **c0table.py** (d856caa6): the resumable C0 table over the 19,833 order-1 boxes. Not run. It depends on the order-1
  table and on c0prod.py, which its file records. The fixed copy refuses to resume a table made from other inputs.
- **g1run.py** (11b429e3): G's r_w with m1 in the loop. Rows are R_ρ, R₀ and Φ. It takes the store digest before and
  after (exit 1 if the store moved) and binds s1 exactly through WP-PROV2's s1_check.
- **rowc.py** (a819e3e3): `assemble` gives the six row constants with labels and text lines; `hconv` is the hook into
  H's case file; `selftest`.
- **diag_store.py** (8c63241a): the store-versus-stub attribution.
- **selftest.py** (79f2209d) and **run_g1.sh** (e79f6c1b).
- Vendored copies with their own SOURCE.md5: vendor/ (WPP and lib from WP-PROV2's prov_p1A2), pb/ (PORT-B, 62 files),
  g0/.
- code/code.md5 (a49ca925) lists all 97 files and holds.

**The factorisation that splits G from F.** WPP forms K^D_ρ = KDf(C_(P,ρ)^v, C_(P,ρ)^v k_B) = C_(P,ρ)^v·K^D(1, k_B)
(def:tl5-hfd-constants 7413–7416; wpp.py 616559af). So b_ρo = C_(P,ρ)^v·(f0 + f2o·K^D(1, k_B)), and likewise for the
inner form. This gives:
- R_ρ ≤ sup C_(P,ρ)^v · Φ
- R₀ ≤ sup C_(P,0)^v · Φ, provided C_(P,0)^0 k_A ≤ C_(P,0)^v k_B (the K₀ condition) and a^D_j ≥ 0, so that K^D is
  monotone in its first slot (C_(P,0)^0 ≤ C_(P,0)^v holds by construction)
- where Φ := μ^(−3/2)(∫sup(f0 + f2o K^D(1,k_B)) + ∫sup(f1 + f2i K^D(1,k_B))) is G's single factor.
- Without the condition, R₀ ≤ sup C_(P,0)^v·Φ + sup C_(P,0)^0·Ψ, with Ψ := μ^(−3/2)(∫sup f2o k_A K^D(0,1) + ∫sup f2i
  k_A K^D(0,1)). G's per-cell R₀ row needs no condition, and it is the smaller value in both runs.

C_(∞,ϱ) = C_(P,ρ)^v (87:5824 puts C_(P,ϱ)^♮ := C_((∞,ϱ),μ)) and C_(∞,0) = C_(P,0)^v are F's side. F's producer does not
exist yet (WP-F1 at S/wpf1 is building it), so they are taken as named inputs. The stand-ins are the WPP dump's sups,
FLOAT: sup C_(P,ρ)^v = 502.833 and sup C_(P,0)^v = 41.0713.

## 2. Selftests (all pass on the final code)

selftest.py: out/selftest_final.json (062f944a), ALL PASS, 9.0 CPU-s.
- **S0** text check, md5 102eaeba: lines OK.
- **S1** c exact: max relative error 0.
- **S2** |T| = 2√c Ω̂: max relative error 2.4e-16.
- **S3** weights at the seed R: 5.8e-16 and 2.1e-16.
- **S4** weight boxes: 200,000 points, 0 misses.
- **S5** PORT-B cover of D^κ: volume 3.906340 against the chart rectangle's 3.906427. D^κ is that rectangle clipped by
  the τ half-planes, and the deficit is the corner cut off. No point of D^κ was uncovered in 20,000 samples; at most one
  box per point.
- **S6** PORT-B at the 13,320 evaluator nodes: nT inside 100%, zfr and κ₀ upper ends ≥ the evaluator's at 100%. The κ₀
  margin has a median of 0.0055 decades.
- **S7** the port's float twins (fpoint, fjpoint) at the nodes: f0 3.3e-16, f1 2.2e-16. The branch test's minimum is
  36.5 (> 2, branch never taken). The j-forms agree to 4.8e-16. S7 does not run fport, the interval form m1 serves; the
  fixed copy's S11 does (below).
- **S8** m1 on 600 cells × 15 nodes is ≥ the evaluator everywhere. But 45 of the cells lie outside D^κ, where m1 serves
  the base's own value. On the 555 inside (fixed copy), f2o and f2i have median +0.00063 decades and max +0.0094; zfr
  has median +0.023 and max +0.066.
- **S9** monotonicity: child minus parent is at most 0, and the port is monotone.
- **S10** C0 producer on 12 boxes (43 node-box pairs): minimum margin 0.036 decades, looseness median 1.97 (max 5.95),
  0.12–0.135 CPU-s per box.
- **Negative controls NC1–NC4 all fail as required:** 𝔣₀ without its 1/c term; m1 with a lowered nT; the j-forms with 𝔫 =
  0.5; another weight parameter.
  - NC1 computes its bad 𝔣₀ inside the test and runs no code under test.
  - A copy of fport.py without the 1/c passes the original selftest in full, and so does an m1 that reduces nT's upper
    end by min over the boxes.
- **Added by R-WP-G1** (S/rwpg1/code_fix; selftest ALL PASS, 16.9 CPU-s):
  - S8b, m1's box reduction on 40 cells that each meet several boxes: 14,400 point–x pairs, 0 misses.
  - S11, the exact rational test of fport against 5825–5826, 6394–6399 and 9238–9244: 3,200 points, 0 misses.
  - Controls NC1p (fport without 1/c), NC5 (min reduction) and NC6 (meet without the t margin), all caught.

rowc.py selftest: PASS 7/7; 13/13 in the fixed copy, which adds the K₀ label, a moved store and bindcheck. The control (a
different s1 must be refused) is refused. Run-time controls also refused,
with no output written: rowc hconv given a different s1, and rowc assemble given the stub's G output against the store's
digest.

## 3. Values

All runs: case (1, D_A), μ = 1e-5, s_flat = 3e-4, θ = 0.6875, s1 = 8586222425339459/73786976294838206464 (s1_dump.json
0baff117, equal to the dumps' k_s1), K = 50, f2 = j-forms.

**On the stub.** out/G1_stub_K50.json (a82643fe); rowc out/rowc_stub_K50.json (1e11ff0d).

| Quantity | Value | Label | Note |
|---|---|---|---|
| Φ | 4.50781e13 (exactly 45078078628718.1796875) | FLOAT | 4,966 cells, 158 CPU-s |
| R_ρ = C_(∞,ϱ)·Φ | 2.26667e16 (22666743078111240) | FLOAT | with the stand-in 502.833 |
| R_ρ per cell | 5.84403e15 | FLOAT | the base's C_(P,ρ)^v; 16,295 cells, 272 CPU-s |
| R₀ = C_(∞,0)·Φ | 1.85142e15 (1851416594562304.75) | FLOAT | with the stand-in 41.0713; rests on the K₀ condition |
| R₀ per cell | 1.10141e15 | FLOAT | 10,156 cells, 201 CPU-s |

Comparators at θ = 0.6875: the case file 1DA_form_cr1.json has R_rho 1.65172e15 and R_0 2.35164e14; the SG dump has
g_Rrho 1.599e15 and g_R0 2.354e14.
- The per-cell values are 3.54× (R_ρ) and 4.68× (R₀) the record.
- The factored values are 13.7× and 7.9×.
- Splitting sup C from Φ costs 3.9× on R_ρ and 1.7× on R₀ against the per-cell values.

m1 on this run:
- 16,295 cells, 0 outside, 0 without a box.
- Branch "no" at all 244,425 cell-nodes; j-forms dominated everywhere.
- m1 over the stub in decades (45,000 samples): f2o median +0.0019, 0.08% of samples below by at most 0.0033; f2i median
  +0.0030; zfr median +0.030, none below. The stub is a float grid, so "below" is the stub's own error.

**On the store copy (level 0).** out/G1_store_K50.json (bec85d42); rowc out/rowc_store_K50.json (ee8610b0). The store
digest was f10569a9… before and after; the store did not move.
- R₀ per cell = 6.56257e17 (5,615 cells, 239 CPU-s).
- Φ = 3.13047e16.
- R_ρ = 1.57410e19 and R₀ = 1.28573e18 from rowc, all FLOAT.
- The copy served Lk1–3 and LR0–3 on 81,592 of 102,192 cell-pieces (80%). These counts include the 3,000-cell comparison
  pass. It never served Lk4, LR4 or H0–3, because it holds no l4 or cpl records.
- Element (2,2), which holds the i = 2 strip rows, is absent from the copy, and its cells fell back to the stub. The full
  level-0 store may give a larger R₀.

**Why R₀ and Φ grow on the store.** diag_store.py ran on the 785 stub grid rectangles that meet D^κ
(out/diag_store.json, 3f4896ac):
- The stub re-read on the store's 16 x pieces moves sup b₀ₒ by at most 0.029 decades, so the pieces are not the cause.
- The store's letters move it by up to 3.67 decades per cell (median 0); K^D(1, k_B) moves by the same 3.67.
- All the growth sits in v ∈ [1.74, 1.87] and [2.13, 2.26], with u from about −7.1 to −2.0 and x pieces in [−0.25,
  0.125]. These G cells meet the level-0 leaves of the blend-strip σ rows (K3-DEC §2's hot leaves) along a sliver of
  about 0.0026 in v. Those leaves straddle the strip edges.
- There the level-0 letters stand above the stub on the same piece by about 1.75 decades per order: Lk3 +6.1, LR3 +5.8,
  Lk2 +4.2, LR2 +3.9, Lk1 +2.6, LR1 +2.2, LR0 +0.5. This matches WP-PROV's earlier measurement (Lk3 max +6.44, LR3
  +6.15).

Going from K = 3 to K = 50 divides R₀ by 4.8 on the store, against 1.5 on the stub.

**Effect on η₀^♯ = min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/(4s_η0)).** r_M0/R₀ is 6.7e-7 (stub per cell), 4.0e-7 (stub factored)
and 1.1e-9 (store). Against the case file's R₀ it is 3.1e-6 at θ = 0.6875. So R₀ alone matters. On the level-0 store,
the factored R₀ is 5,470 times the record's.

**The four constants not built** (carried from the case file's θ = 0.6875 row, FLOAT, marked NOT BUILT in rowc.json):

| Constant | Value | Defined at | Why not built |
|---|---|---|---|
| r_Mρ | 7.65217e13 | 87:7197–7198; r_M 4993 | SLAB-G's r_M needs about twenty point functions of S_M (Ω, m, v6R3, v8R3, kk2, k2p, k0u, kmu, w1, w2, lG, lJG, LP2, D, dg2, kg, l2, v4R3, v6, v4, k2z, vol); none has a producer |
| r_M0 | 7.39578e8 | 87:7197–7198; r_M 4993 | as r_Mρ |
| C_ρε | 39.975 | 87:6486 | S_norm on the same family (k2, g_ρ^v); no producer |
| c_εM | 5.25466e7 | 87:7199; ε_M 4994 | same sums as r_Mρ |

R_ρ and R₀ are defined at 87:5833–5837 (r_(w,s), b_(o,s)) with r_w at 4621–4622, in the ℵ form of 11990 with K^D kept at
11985. The text determines all six quantities at those lines. WPH 135 notes that none of the six names occurs in chapter
87.

## 4. Hook points (no file of WP-PROV2 or H was edited)

1. **wpp_e2e.base_provider's return** (vendor/wpp/wpp_e2e.py 21–39): g1run wraps it in M1Provider. WP-PROV2's
   wpprov_base and SlabStore (45–60) sit beneath, unchanged.
2. **WPPProvider(keep = bro, bri, b0o, b0i, CPr) plus g1run.PhiProvider**: serves Φ's integrands, bro/CPr and bri/CPr at
   the upper ends.
3. **wpp_e2e's r_w rows** (121–125): replaced by g1run's rows "rho", "0" and "phi" on IG.Assembly(mode = 'tau', dmax =
   6), using integrals.r_w (bd46f5fd).
4. **h_conv's row loop** (S/wpprov2/prov_p1A2/cons/wph/h_conv.py 159–187): `rowc.py hconv` writes R_ρ and R₀ into a copy
   of the case file at θ 0.6875 only, and records consumers.rowc (path, sha256, rows set).
   - h_conv does not keep that record: line 152 replaces the consumers block with {F, G}, and hbind binds only F and G.
   - So, until hbind takes rowc as a named input, three things are needed (R-WP-G1 §5): rowc hconv applied to h_conv's
     output ($O/h.json → $O/h_g.json), H run on h_g.json, and `rowc.py bindcheck` run on hbind's set.
5. **WP-F1's cinf.py output**: either scalars to `rowc --cinf-rho / --cinf-0 VALUE:LABEL`, or per-box C1r, krecr, k2,
   C10, krec0, CP00 through `m1.BoxTable(extra=…)` for per-cell rows.
6. **WPF's EntryAleph.terms2 per-box tables** (C1L2, krec_Pi1L2, CP0_Pi1): `BoxTable(extra)` for C1, krec, CP0.
7. **c0table.py's output**: `g1run --c0`, or run_g1.sh's 7th argument, makes f0 and f1 PROVED.
8. **WP-PROV2's drun digests**: `rowc assemble --G-digests` checks rc, the digest before and after, and the output
   sha256.

## 5. Cost (CPU-seconds; jobs ran at about 12–14% of a core, so 1 CPU-s took 7–8 s of wall time)

Measured:
- **Stub, K = 50**: 633 CPU-s for Φ, R₀ and R_ρ; VmHWM 295 MB; 86 minutes of wall time.
- **Store copy, K = 50** (69 of 96 level-0 chunks): 280 CPU-s for R₀ and Φ (Φ took 40 because its cells were cached);
  351 MB; 36 minutes.
  - m1's own share is 8.2 CPU-s (3%).
  - Per built cell, the store costs 0.0425 CPU-s against the stub's 0.039. The store's enclosure adds about 10%; WPP's
    products dominate.
- **K = 3**: 60 CPU-s on the stub (three rows) and 31 on the store (two rows).

Estimated:
- **The full level-0 store (96 chunks)**: 300–400 CPU-s for R₀ and Φ, or 600–700 with the per-cell R_ρ; under 0.5 GB.
- **After a refinement**: G's cost follows its own cell count (K, and where the integrand's mass sits), not the store's
  depth. The enclosure grows with the store leaves each cell meets: 2–3 per (cell, piece) at level 0, and up to 8 times
  more per level where the store refines. Estimated 300–600 CPU-s for R₀ and Φ once the two bands reach levels 2–3.
- **The C0 table**: 19,833 boxes × 0.114–0.135 CPU-s = 2,300–2,700 CPU-s, once per 𝔰₁ and background, independent of the
  store, resumable.

Used: about 1,030 CPU-s across the measured runs. Files total 26 MB.

## 6. Post-pass run procedure

This is R-WP-G1's composed procedure (S/reader/reviews/R-WP-G1.md §5). It replaces the one first given here.
- It runs the fixed code in S/rwpg1/code_fix (GC).
- It never opens S/wpdp/runs/p1A.
- It writes only under a new directory GO outside S/wpdp.
- $O, $P and $H are WP-PROV2's (§10).

0. Preconditions:
   - WP-PROV2 1a READY;
   - D_k from step 1;
   - $O/s1.json with its sidecar (step 2b);
   - SLAB-G's dumps at 𝔰₁^Ξ (step 2c);
   - WP-F1's cinf_k (F1-c);
   - `md5sum -c GC/code.md5` holds;
   - GO does not exist.
1. `GC/copy_store.sh $RUN $GO/store`. It reads complete files only and writes nothing in RUN. Its digest must equal D_k.
2. Optional: `GC/c0table.py $GO/c0.npz --cpu-limit 3000`, repeated until complete (2,300–2,700 CPU-s).
3. `GC/k0check.py --nodes --out $GO/k0_nodes.json`. It should show kA_max ≤ Z_LO. This is a measurement, not a proof.
4. Run G as two jobs; rowc needs Φ in each output.
   - First: `NAMES=phi EXPECT_DIGEST=D_k CINF_JSON=<cinf_k.npz>:<sha256> GC/run_g1.sh $GO/store $O/s1.json $GO/out_phi
     CINF_RHO:LABEL CINF_0:LABEL $H/cases/1DA_form_cr1.json [$GO/c0.npz] 50`.
   - Then the same with NAMES=0,phi into $GO/out_0.
   - run_g1.sh refuses on any of these: the live root; a self-named store; a digest other than D_k; an incomplete file;
     the code or data md5s; the s1 sidecar; memory; a store that moves during G; an 𝔰₁ other than the dumps'.
   - After G it exits 4 on any m1 fall-back or letter fall-back.
5. Checks:
   - SHA256SUMS verifies;
   - run_g1.log says "post-G check: clean";
   - the digest is D_k before and after;
   - Φ is equal in both outputs.
6. After WP-PROV2 step 7's h_conv:
   - `GC/rowc.py hconv $O/h.json $GO/out_0/rowc.json $O/h_g.json --store $GO/store --s1 $O/s1.json`;
   - then h.py run and hbind bind on h_g.json in place of h.json;
   - then `GC/rowc.py bindcheck $O/hset.json $O/h_g.json $GO/out_0/rowc.json --h $O/h.json`, which must print ok.

Undo: `rm -r $GO $O/h_g.json $O/h_res.json $O/hset.json`. Nothing of G is written under RUN or S/wpdp.

Tested end to end at K = 3 on p1Acopy (out/postpass_K3/): exit code 0, G took 30.9 CPU-s and 250 s, VmHWM 322 MB, the
store did not move, and SHA256SUMS verifies. R-WP-G1 repeated the run with the fixed run_g1.sh and got the same values bit
for bit; the post-G check reports the letter fall-backs.

## 7. What waits, and on what

1. **F's sup C_(P,ρ)^v and sup C_(P,0)^v on proved inputs (WP-F1).**
   - C_(P,ρ)^v = 2max(C_(1,ϱ), 𝔨_rec^ϱ + k₂) (6415). 𝔨_rec^ϱ (6413) is a product of F's K_rec and C_(1,ϱ). Neither side
     forms it yet, and it carries C_(P,ρ)^v at every dump node.
   - For C_(P,0)^v, the pieces C_(0,0), C_(0,0)^h and C_(1,0)(ν) have no producer.
2. **The C0 table (CPU).** Needed for f0 and f1 to be PROVED.
3. **A pure run on the complete store.** It needs l4 and cpl records (Lk4, LR4, H0–3) and no fall-back (WPPROV_PURE=1).
4. **The store's refinement of the two bands.** At level 0 they carry R₀ and Φ up by about 600 times.
5. **SLAB-G's dumps at the post-pass 𝔰₁, if it differs from 1.16365e-4.** G refuses otherwise, by WP-PROV2's policy.
6. **Producers for r_M's point functions and for S_norm's.**

## 8. What is left open

1. **The K₀ condition** C_(P,0)^0 k_A ≤ C_(P,0)^v k_B, with a^D_j ≥ 0.
   - It is measured, at ≤ 0.66 on every dump node, but not proved. It must be checked on F's cells, because the factored
     R₀ rests on it.
   - A sufficient per-cell condition is k_A ≤ Z_LO = 3.2247, the minimum of PORT-B's proved zfr lower end over the
     order-1 boxes. The node maximum of k_A is 2.7198, a margin of 0.074 decades. The check needs upper ends of k1mu and
     xpsi.
   - The fixed rowc labels R₀ FLOAT unless `--k0` names a PROVED k0check.py file for this G output.
   - The per-cell R₀ needs no condition.
2. **𝔫 = min(z̲/c, 1)** is a CHOICE (the evaluator's rule). The lemma allows any continuous 𝔫 in [0, 1].
3. **The weights** are a CHOICE, so the port is PROVED for that choice only.
4. **Case rows at θ ≠ 0.6875** keep the evaluator's values, because G's inputs are at θ = 0.6875. Φ itself does not
   depend on θ, so every row can be set once F gives C at each θ.
5. **Whether the store's 600 times survives refinement** is open.

## 9. Files (S/wpg1/) and md5s

Code: as listed in §1 and code/code.md5 (a49ca925). The as-run m1 for the stub run is out/m1_as_run_stubK50.py
(d65ebfee); it differs from the final m1 only by a CPU counter.

Outputs (S/wpg1/out/):
- G1_stub_K50.json a82643fe, G1_store_K50.json bec85d42
- rowc_stub_K50.json 1e11ff0d, rowc_store_K50.json ee8610b0
- case_rowc_stub_K50.json a6f160da, case_rowc_store_K50.json 1ba7bc93
- diag_store.json 3f4896ac
- selftest_final.json 062f944a, selftest.json ed85d452
- smoke_stub_K3.json 3a977f2a
- postpass_K3/: G1_store_K3.json 82a7f0f7, rowc.json 0e813f87, case_rowc.json e0530be0, SHA256SUMS 34be5b52
- ctrl_s1.json bf6e4dcd (the refusal control's input)

Notes: S/wpg1/NOTES.md (25fbbd2f). Logs: S/wpg1/logs/.

Data copies (S/wpg1/data/, SOURCE.md5): s1_dump.json 0baff117, 1DA_form_cr1.json 0bcdf1aa, sup_s1_A_o1.npz fe9cfe91,
pi2_s1_A.npz d77e61ca, wppdump 5a7bd812, sgdump f2f9841f, final3_s1.json 4207c2a6. data/ also holds
portrun_s1_A_cells.npz 9980f446.

R-WP-G1's fixed code is S/rwpg1/code_fix (code.md5 dfd341fe). The review's §6 lists the md5 of each changed file.

Store copy: S/wpg1/p1Acopy (73 of 73 files sha256-verified, digest f10569a9…).

Rules: nothing was run against S/wpdp/runs/p1A, nothing was written there, and no claim or STOP file was touched. No
other agent's process was signalled. The repository is unchanged: git status is clean on branch ccr-af9edcf6-9a60sz,
whose HEAD moved from 712a9292 to 57f4c013 during the session through other agents' commits. Every job ran with
autogroup 10, oom_score_adj 800, nice 19, one thread, one at a time, with more than 4,000 MB free and an explicit
timeout.