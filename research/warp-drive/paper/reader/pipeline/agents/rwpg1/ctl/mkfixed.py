import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
R = []
def r(old, new): R.append((old, new))
r('''The harness refuses report files from this agent ("Subagents should return findings as text, not write report files").
So S/reader/reports/WP-G1.md was not written, has no md5, and the whole report is here. S =''',
'''The harness refused report files from this agent, so the report was returned as text. It has since been seated as
notes/reports/WP-G1.md and S/reader/reports/WP-G1.md. This fixed copy carries R-WP-G1's corrections
(S/reader/reviews/R-WP-G1.md). S =''')
r('''- **On the level-0 store, R₀ is about 600 times larger than on the stub.** The cause is the store's level-0 letter
  enclosures in two narrow bands, not G's code.''',
'''- **On the level-0 store, R₀ is about 600 times larger than on the stub.** This was measured on a copy holding 69 of 96
  chunks, with element (2,2) absent. The cause is the store's level-0 letter enclosures on the blend-strip rows, which
  G's cells meet in two narrow bands, not G's code.''')
r('''- **r_M0 does not matter for η₀^♯.** It is below 10⁻⁶ of R₀ in every case, so its FLOAT label moves η₀^♯ by less than
  one part in a million. R₀ is the critical constant.''',
'''- **r_M0 hardly matters for η₀^♯.** It is below 10⁻⁶ of G's R₀ in every run here. Against the case file's own R₀ it is
  3.1·10⁻⁶ at θ = 0.6875, and at most 1.9·10⁻⁵ over the θ rows. So its FLOAT label moves η₀^♯ by a few parts in a
  million at G's θ. This rests on the carried FLOAT r_M0. R₀ is the critical constant.''')
r('''- **zfr**: the frame sup z, from PORT-B's sup_s1_A_o1.npz (fe9cfe91). PROVED.
- **f2o, f2i**: from the 𝔣 port. PROVED for the CHOICE of weights.''',
'''- **zfr**: the frame sup z, from PORT-B's sup_s1_A_o1.npz (fe9cfe91). PROVED on interval x pieces (the store). At x
  points (the stub) it is an enclosure in (u, v) only, labelled 'computed' in the fixed m1.
- **f2o, f2i**: from the 𝔣 port. PROVED for the CHOICE of weights, with the same qualification.
- Where a cell lies outside D^κ or meets no box, the base's value is served. The fixed m1 then reports the base's label
  (effective_labels).''')
r('''| CP00 | taken out under the K₀ condition (§2) |
| k1mu, xpsi | enter only k_A, which drops out under the K₀ condition |''',
'''| CP00 | taken out under the K₀ condition (below, and §8.1) |
| k1mu, xpsi | enter only k_A, which drops out of the factored R₀ under the K₀ condition; proving the condition needs k_A's upper end, so their producers are needed |''')
r('''- The j-forms of lem:tl5-hfj-conv (87:9236–9244), used by the closing at 9271–9272, take 𝔫 = min(z̲/c, 1), a CHOICE.''',
'''- The j-forms of lem:tl5-hfj-conv (87:9236–9244), used by def:tl5-hfj-constants (9264–9272), take 𝔫 = min(z̲/c, 1), a
  CHOICE. It is admissible: it is continuous with values in [0, 1], and z̲/c ≤ 0.31 throughout, so the min never binds.''')
r('''- **c0table.py** (d856caa6): the resumable C0 table over the 19,833 order-1 boxes. Not run.''',
'''- **c0table.py** (d856caa6): the resumable C0 table over the 19,833 order-1 boxes. Not run. It depends on the order-1
  table and on c0prod.py, which its file records. The fixed copy refuses to resume a table made from other inputs.''')
r('''- R₀ ≤ sup C_(P,0)^v · Φ, provided C_(P,0)^0 k_A ≤ C_(P,0)^v k_B''',
'''- R₀ ≤ sup C_(P,0)^v · Φ, provided C_(P,0)^0 k_A ≤ C_(P,0)^v k_B (the K₀ condition) and a^D_j ≥ 0, so that K^D is
  monotone in its first slot (C_(P,0)^0 ≤ C_(P,0)^v holds by construction)''')
r('''is G's single factor.
''',
'''is G's single factor.
- Without the condition, R₀ ≤ sup C_(P,0)^v·Φ + sup C_(P,0)^0·Ψ, with Ψ := μ^(−3/2)(∫sup f2o k_A K^D(0,1) + ∫sup f2i
  k_A K^D(0,1)). G's per-cell R₀ row needs no condition, and it is the smaller value in both runs.
''')
r('''- **S5** PORT-B cover of D^κ: volume 3.906340 against the rectangle's 3.906427 (the rectangle clipped by τ half-planes).
  No point of D^κ uncovered in 20,000; at most one box per point.''',
'''- **S5** PORT-B cover of D^κ: volume 3.906340 against the chart rectangle's 3.906427. D^κ is that rectangle clipped by
  the τ half-planes, and the deficit is the corner cut off. No point of D^κ was uncovered in 20,000 samples; at most one
  box per point.''')
r('''- **S7** port at the nodes: f0 3.3e-16, f1 2.2e-16. The branch test's minimum is 36.5 (> 2, branch never taken). The
  j-forms agree to 4.8e-16.
- **S8** m1 on 600 cells × 15 nodes is ≥ the evaluator everywhere. f2o and f2i: median +0.00055 decades, max +0.0094.
  zfr: median +0.023, max +0.066.''',
'''- **S7** the port's float twins (fpoint, fjpoint) at the nodes: f0 3.3e-16, f1 2.2e-16. The branch test's minimum is
  36.5 (> 2, branch never taken). The j-forms agree to 4.8e-16. S7 does not run fport, the interval form m1 serves; the
  fixed copy's S11 does (below).
- **S8** m1 on 600 cells × 15 nodes is ≥ the evaluator everywhere. But 45 of the cells lie outside D^κ, where m1 serves
  the base's own value. On the 555 inside (fixed copy), f2o and f2i have median +0.00063 decades and max +0.0094; zfr
  has median +0.023 and max +0.066.''')
r('''- **Negative controls NC1–NC4 all fail as required:** 𝔣₀ without its 1/c term; m1 with a lowered nT; the j-forms with 𝔫 =
  0.5; another weight parameter.''',
'''- **Negative controls NC1–NC4 all fail as required:** 𝔣₀ without its 1/c term; m1 with a lowered nT; the j-forms with 𝔫 =
  0.5; another weight parameter.
  - NC1 computes its bad 𝔣₀ inside the test and runs no code under test.
  - A copy of fport.py without the 1/c passes the original selftest in full, and so does an m1 that reduces nT's upper
    end by min over the boxes.
- **Added by R-WP-G1** (S/rwpg1/code_fix; selftest ALL PASS, 16.9 CPU-s):
  - S8b, m1's box reduction on 40 cells that each meet several boxes: 14,400 point–x pairs, 0 misses.
  - S11, the exact rational test of fport against 5825–5826, 6394–6399 and 9238–9244: 3,200 points, 0 misses.
  - Controls NC1p (fport without 1/c), NC5 (min reduction) and NC6 (meet without the t margin), all caught.''')
r('''rowc.py selftest: PASS 7/7. The control (a different s1 must be refused) is refused.''',
'''rowc.py selftest: PASS 7/7; 13/13 in the fixed copy, which adds the K₀ label, a moved store and bindcheck. The control (a
different s1 must be refused) is refused.''')
r('''- The copy served Lk1–3 and LR0–3 on 81,592 of 102,192 cell-pieces (80%). It never served Lk4, LR4 or H0–3, because it
  holds no l4 or cpl records.''',
'''- The copy served Lk1–3 and LR0–3 on 81,592 of 102,192 cell-pieces (80%). These counts include the 3,000-cell comparison
  pass. It never served Lk4, LR4 or H0–3, because it holds no l4 or cpl records.
- Element (2,2), which holds the i = 2 strip rows, is absent from the copy, and its cells fell back to the stub. The full
  level-0 store may give a larger R₀.''')
r('''- All the growth sits in v ∈ [1.74, 1.87] and [2.13, 2.26], with u from −4.6 to −2.0 and x pieces in [−0.25, 0.125].''',
'''- All the growth sits in v ∈ [1.74, 1.87] and [2.13, 2.26], with u from about −7.1 to −2.0 and x pieces in [−0.25,
  0.125]. These G cells meet the level-0 leaves of the blend-strip σ rows (K3-DEC §2's hot leaves) along a sliver of
  about 0.0026 in v. Those leaves straddle the strip edges.''')
r('''and 1.1e-9 (store), so R₀ alone matters. On the level-0 store, the factored R₀ is 5,470 times the record's.''',
'''and 1.1e-9 (store). Against the case file's R₀ it is 3.1e-6 at θ = 0.6875. So R₀ alone matters. On the level-0 store,
the factored R₀ is 5,470 times the record's.''')
r('''   of the case file at θ 0.6875 only. It records consumers.rowc (path, sha256, rows set) for h_conv to bind like its
   other consumers.''',
'''   of the case file at θ 0.6875 only, and records consumers.rowc (path, sha256, rows set).
   - h_conv does not keep that record: line 152 replaces the consumers block with {F, G}, and hbind binds only F and G.
   - So, until hbind takes rowc as a named input, three things are needed (R-WP-G1 §5): rowc hconv applied to h_conv's
     output ($O/h.json → $O/h_g.json), H run on h_g.json, and `rowc.py bindcheck` run on hbind's set.''')
r('''4. **Case rows at θ ≠ 0.6875** keep the evaluator's values, because G's inputs are at θ = 0.6875.''',
'''4. **Case rows at θ ≠ 0.6875** keep the evaluator's values, because G's inputs are at θ = 0.6875. Φ itself does not
   depend on θ, so every row can be set once F gives C at each θ.''')
r('''1. **The K₀ condition** C_(P,0)^0 k_A ≤ C_(P,0)^v k_B. It is measured, at ≤ 0.66 on every dump node, but not proved. It
   must be checked on F's cells, because the factored R₀ rests on it.''',
'''1. **The K₀ condition** C_(P,0)^0 k_A ≤ C_(P,0)^v k_B, with a^D_j ≥ 0.
   - It is measured, at ≤ 0.66 on every dump node, but not proved. It must be checked on F's cells, because the factored
     R₀ rests on it.
   - A sufficient per-cell condition is k_A ≤ Z_LO = 3.2247, the minimum of PORT-B's proved zfr lower end over the
     order-1 boxes. The node maximum of k_A is 2.7198, a margin of 0.074 decades. The check needs upper ends of k1mu and
     xpsi.
   - The fixed rowc labels R₀ FLOAT unless `--k0` names a PROVED k0check.py file for this G output.
   - The per-cell R₀ needs no condition.''')
r('''pi2_s1_A.npz d77e61ca, wppdump 5a7bd812, sgdump f2f9841f, final3_s1.json 4207c2a6.''',
'''pi2_s1_A.npz d77e61ca, wppdump 5a7bd812, sgdump f2f9841f, final3_s1.json 4207c2a6. data/ also holds
portrun_s1_A_cells.npz 9980f446.

R-WP-G1's fixed code is S/rwpg1/code_fix (code.md5 dfd341fe). The review's §6 lists the md5 of each changed file.''')
for old, new in R:
    n = t.count(old)
    assert n == 1, (n, old[:80])
    t = t.replace(old, new)
a = t.index('## 6. Post-pass run procedure'); b = t.index('## 7. What waits')
P6 = '''## 6. Post-pass run procedure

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

'''
t = t[:a] + P6 + t[b:]
open(dst, 'w', encoding='utf-8').write(t)
print('ok', len(R), 'replacements')
