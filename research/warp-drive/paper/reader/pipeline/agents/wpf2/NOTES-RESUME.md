# WP-F2: resume notes (the s_η0 producer, case (1, D_A))

Written 2026-12-13, 07:37 UTC, when the coordinator stopped the work: the author concluded the paper at its merged text
(07:34 UTC) and closed the beyond-the-seed work, this producer included, as open work to be kept for a later resumption.
Directory: S/wpf2/, where S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad.
Brief: S/brief_wpf2.txt. Working log: S/wpf2/NOTES.md. Partial report: S/reader/reports/WP-F2.md.
No job of mine is running. The last run (log logs/run_p70.log) was stopped by me at 07:35 UTC, in its EntryP0 build
(refinement level 4 of 12), after 74.1 CPU-s. It wrote no output; S/wpf2/out/ is empty.

## What is done

1. The text (chapters/87-ten-l5.md, md5 102eaeba528380ac7603eeddbef2c08b; proofs/P-APPC2.md, md5 a0e957744ba5f030344d021d992104e3):
   every quantity s_η0 depends on, with line numbers, and the choices the text leaves. Written up in the partial report
   §1 and in NOTES.md.
2. code/seta0.py (md5 bfae4cf0b76d392d5e507ec43007b779): the producer. arb (python-flint) with outward rounding to
   binary64; it builds the provider's EntryP0 exactly as wscan.py builds F's entry, checks the query cover and the N₀
   cover, reproduces F's C_S^f and C_S^h bit for bit, builds the sup 𝔳₀⁴ and sup 𝔳₀⁶ tables on N₀, takes Λ₁ and Λ₂
   from the store, forms k₁ in arb from cinf's per-cell values, and writes s_η0 with its label and its bindings. It also
   computes the bound at every θ row of H's case files (by_theta). Its selftest is `seta0.py --selftest`.
3. code/seta0_intake.py (md5 5aef7569273f99da7a0cb6931f4d9bff): H's intake. It sets s_η0 in a converted WPH/1 case file
   from drun's digests file of the seta0 step, writes a consumers block 'F2' in the form hbind.py checks, and refuses on
   any mismatch. Its selftest is `seta0_intake.py --selftest` (needs env SETA0_TMP).
4. code/job.sh (53f693e7…) and code/jobrun.py (6133b02a…): the job wrapper with the brief's rules, and a getrusage
   reporter (/usr/bin/time does not exist here).
5. Inputs copied with cp into in/ and store/ (md5s below), and WP-PROV2's provider copied into prov/ (without out/ and
   logs/); `cd S/wpf2/prov && md5sum -c code.md5` is clean, and code.md5's own md5 is 50e9f35fe28499eefe4fb4110c11c690.

## What was verified, and how

- `seta0.py --selftest` PASSES on md5 bfae4cf0 (logs/selftest3.log; 1.2 CPU-s, 75 MB): T1 outward rounding (control
  rounding off: detected); T2a, T2b the base forms C_(0,0)², C_(1,0)² against exact rationals with π bracketed to 36
  digits (controls 𝔭₂ dropped, 𝔭₃ dropped: detected); T3a own C_(E,0)(𝔶)² meets PORT-B's cached enclosure; T3b the 𝔶^h
  weight (control 𝔶₀^h halved: detected); T3c the 𝔗(𝔶)² factor, 36.945 at θ = 11/16 (control 𝔗 dropped: detected); T4 the
  assembly of C_((∞,0),ν) (control factor 4 → 2: detected); T5a the N₀ cover and T5b the query cover (control one cell
  removed: detected for each); T6 the sup 𝔳₀⁴ table against proved lower bounds at random points (control sup replaced by
  its value at one node: detected); T7 bindings (wrong store digest, cinf of other cells, s1 mismatch: each refused).
  selftest1 failed on a π bracket that was too wide (fixed), selftest2 passed on md5 2aed3c09, selftest3 on bfae4cf0.
- Smoke on the real inputs (tmp/smoke.py, logs/smoke1.log; 4.5 CPU-s, 109 MB): bind passes; Λ served on all 256 slabs
  of S_a from store/p70 (Λ₁ 0.48–3.81, Λ₂ 3.85–39.0, Λ₂^ν 1.75·10⁻⁴ to 1.39·10⁻³ at θ = 11/16); N₀ tables on 512 × 8
  cells, no empty slab, cover true; probe (largest proved lower bound over the table) 0.99929, so the table is an upper
  bound and tight to 0.07 %; k₁ in arb over cinf's k1_0nu equals 1 to within 1.3·10⁻¹⁵.
- NOT verified: a full run of seta0.py (none completed: no value of s_η0 exists); the by_theta code path (added at
  07:24 UTC, selftest passes but it runs only inside `run`); seta0_intake.py's selftest (written, never run, because a
  job was running and jobs run one at a time); the intake with hbind.py end to end.

## What is not done

- No value of s_η0 on the store copy; hence no η₀^♯ third term and no answer to "does it bind".
- seta0_intake.py's selftest has not been run.
- code.md5 is written (S/wpf2/code.md5 for everything small, S/wpf2/code/code.md5 for the code), but no out/ files exist
  to bind.
- The production step is specified (partial report §5) but never run.

## The exact next step

1. Check the inputs: `cd S/wpf2 && md5sum -c code.md5` and `cd S/wpf2/prov && md5sum -c code.md5`.
2. Run the intake selftest (cheap, under 2 CPU-s):

       S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad; W=$S/wpf2
       mkdir $W/tmp/st1 && cd $W && SETA0_TMP=$W/tmp/st1 $W/code/job.sh $W/logs/intake_selftest.log 300 \
         python3 $W/code/seta0_intake.py --selftest

   It must print "PASS": true and exit 0.
3. The full run on the 70-chunk copy (the run that was stopped), in the background, one job at a time:

       mv $W/logs/run_p70.log $W/logs/run_p70_killed2.log
       cd $W && WPF1_PROV=$W/prov $W/code/job.sh $W/logs/run_p70.log 5400 python3 $W/code/seta0.py run \
         $W/in/wscan_cells_1_choice_cells.npz $W/in/cinf_jobC_ksharp.npz $W/store/p70 $W/out/seta0_p70_jobC

   Read out/seta0_p70_jobC.json: label (must start with PROVED), checks (query_cover, same_build_as_F, n0_cover true;
   n0_slabs_empty 0; n0_probe_max ≤ 1; lambda_refused empty; ce0_meets_provider and all_finite true), s_eta0, eta0_sharp
   (the third term at 𝔰₁ = 1.16365·10⁻⁴ and at 𝔰₁/5040 beside 2.126·10⁻¹⁸), by_theta, cost. The third term binds if
   s_η0 > 1.37·10¹³ (model 𝔰₁) or > 2.71·10⁹ (maxlev 𝔰₁).
4. Then the report's §4 and §6, and the production step F2 on the complete store (partial report §5).

## Inputs (paths relative to S/wpf2/, md5s)

| file | md5 | what |
|---|---|---|
| in/wscan_cells_1_choice_cells.npz | 40bd756f9e5dbd6f902225693018abde | F1-c cells of R-WP-F1's Job C (2,636 cells; meta s1 = 0.00011636501258745998, fx 1.0116993859736405, store digest 58ae48a0…) |
| in/cinf_jobC_ksharp.npz | 4877bbbd3eeff57dc4b794286e920e16 | cinf.py output of Job C (per-cell 𝔨_♯K_rec, 𝔷′, 𝔯_♯, k1_0nu at θ = 0.6875) |
| in/cinf_jobC_ksharp.json | a867f0f52cb6658090a6c224c0bd442e | its JSON |
| in/ksharp_jobC.npz | 88f3bb0817db5d2d34d24bfd3e4bcaf2 | ksharp.py output of Job C |
| in/su_choice.json (+ .sha256) | cf89f3e8de00b343e417e57e48755363 | the s_u choice of the cells |
| in/h.py | f9c4165bcd35a7f2730c3408ed102fca | R-WPH's h.py (for the intake selftest) |
| in/1DA_form_cr1.json | 0bcdf1aa601b871094b435bc77e54c59 | WPH/1 case file (1, D_A), for the intake selftest |
| store/p70/ | rundigest 58ae48a0959506fff3b7f2a3c633e9aed5201de31608619de59379956d1b116e (75 files, none incomplete) | copy of S/rwpf1/store/p70 (L00 chunks 0–69; serves every S_a query) |
| prov/ | code.md5 md5 50e9f35fe28499eefe4fb4110c11c690 | WP-PROV2's provider prov_p1A2 without out/ and logs/; pb/ce0_cache.json md5 fc03efc7ed590c23204de2a939da3228 (unchanged by every run) |

## Cost

Spent: about 110 CPU-s in all (three selftests 3.6, smoke 4.5, the first run stopped at 3 min of wall time about 25,
the second run stopped at refinement level 4 74.1 with VmHWM 390 MB).
Estimate for the full run: 150 to 300 CPU-s and about 450 MB (the EntryP0 build is most of it: R-WP-F1's Job C log gives
the cover "jets + tier2 + terms" 346 s of wall time and 206 CPU-s for the whole EntryAleph build, of which EntryP0 is
roughly half; the rest of seta0, measured in the smoke, is under 10 CPU-s, plus about 2 CPU-s per extra θ). At the load
average of 10 seen today the wall time is 20 to 40 minutes. The intake selftest is under 2 CPU-s.
