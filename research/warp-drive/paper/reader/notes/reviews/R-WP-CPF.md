# R-WP-CPF: review of WP-CPF (per-cell enclosures of the sixteen ℱ_(m,ϰ))

Reader: R-WP-CPF. Written 2026-12-12, 12:09 UTC (date -u).

Paths: S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, B = S/wpcpf
(the builder's directory, read only), R = S/rwpcpf2 (this reader's directory), P = S/wpdp (the jets pass, read only).

**Inputs.**
- The report: notes/reports/WP-CPF.md, md5 4a4908c4 (924 lines; "l.N" below is a line of it), committed in 98c6e92f.
  Its content is B/report/WP-CPF.md = S/reader/reports/WP-CPF.md (5f9a7ee2), rewrapped.
- The briefs: S/brief_wpcpf.txt and S/brief_wpcpfr.txt.
- The text: chapters/87-ten-l5.md (134adfed): def:tl5-hfxi-terms (10052–10072), lem:tl5-hfxi-couplings (10074–10103)
  with eq:tl5-hfxi-recursion (10083) and (c) (10098), lem:tl5-hfxi-rates (10237), eq:tl5-hf-k (4150–4176),
  def:tl5-hf-triples (4189), lem:tl5-hf-recovery (4216).
- Everything under B: NOTES.md, code/ (cpf.py 5e7a0f55, cpfp.py 9de73e43, cpfmod.py 58dc59e4080d7b688c0b69b41508a13d,
  cpfcheck.py 0727cda0b54563e5e11a0165182cdfee, cpfself.py 600c6e43, pinf.py 790b620a, memguard.py fa2c8e7d, ffloat.py
  37a6b204, cpl.py 39db23ad and the rest), addq/ (vm.py fb6bcf6e, wpdlike/wpd.py 1477e3e6 = P/wpd.py), pilot/, logs/,
  val/, report/, the q*.sh and addq*.sh scripts, draft_*.md.
- Also read: WP-CPL.md with R-WP-CPL.md and R-WP-CPL-correction.md (M1, M2, M3, the addq conditions), WP-Z.md and
  R-WP-Z.md, WP-D.md and R-WP-D.md, WPE.md (§5.3, §6) with R-WPE.md, WPE-K.md (Lemma 8) with R-WPE-K.md, WP-L4.md and
  R-WP-L4.md (§9's order, its fixed wpd.py c0bb1c5ac64fe0086fdba0b50f4e2675 at S/rwpl4/code_fix/wpdp/wpd.py),
  S/cplmod_p1A/code (cplmod.py 2d86d7dd, cpl.py a0a5a88b), P/run/wpd_run.sh, and p1A's config.json and levels/L00.npz
  (read, copied to R/p1Aread).

Labels follow the report: PROVED, computed, FLOAT, estimated.

**What this reader did not do.** Nothing in the repository was edited or committed. Nothing was run on S/wpdp/runs/p1A
or written into S/wpdp or any other agent's directory; p1A was read (config.json, levels/L00.npz, chunks.log, the
listing of blocks/) and nothing else. No process this reader did not start was signalled. Every job ran through
R/job.sh, one at a time (autogroup 10, oom_score_adj 800, nice 19, one BLAS thread, no bytecode, refused at 4,000 MB
available or less, a timeout on every job). The jobs took about 850 CPU-s in all; the largest VmHWM was 398 MB. R holds
21 MB. The tests ran on this reader's own fresh copies of S/wpd/pilot/s1 and tB2 and S/rwpcpl/fixrun/pilot/s1x (in
R/pilot), never on WP-CPF's copies.

## Verdict

**CONFIRMED WITH THE FIXED COPY AND FIXED CODE.**

- **Fixed copy:** R/WP-CPF.fixed.md, md5 053fe5b5074a5a3a59e8be409ea1524f, made from the repository's 4a4908c4. Every
  change is marked [R-WP-CPF].
- **Fixed code:** R/code_fix/cpfself.py, md5 94fc807dcadb5d09a03ebc4ef21499d6. It adds two selftest controls, `gram2`
  and `vertex2`, and changes nothing else; the module (cpfmod.py 58dc59e4), its PIN and every other file are unchanged,
  so the store binding and the run instructions stand. Rerun on R/t2/code: quick 2.8 CPU-s (68 MB), full 81.8 CPU-s
  (347 MB), all pass, every control caught (R/logs/selffix_quick.log, selffix_full.log).

The quantities are the text's, every proof holds against the code (I rebuilt the vertex bound and the Gram radius), the
axis is handled, the independent float is independent and contains, the module refuses what it says it refuses and is
safe on the store, and the selftest passes. One finding is graded M: the claim that near v = ½ the width of ℱ_(0,0) is
driven by σ alone, measured at one x on a cube, is false at the store's own leaf shapes at another x, and the strip plan
built on it does not hold on any leaf coarser than level 5 in t (M1). It is a FLOAT budget figure; no enclosure and no
line of the module changes. The m findings are two selftest controls that do not kill the wrong formula they guard
against (fixed), the run instructions' default MMAX = 2 against WPE's need for m = 0..3, no per-chunk time for the
long m = 3 chunks, three statements in the summary that the body contradicts, memory on p1A's background not measured,
and the report's statement that nothing was written in the repository.

**Where the ℱ addq goes on p1A, in one line.** After the coupling addq, and after WP-L4's install has run and its L4/CF
workers have exited (between R-WP-L4 §9's step-7 worker exit and its step-7 verify and finish), alone, with
WPCPF_MMAX=3 WPCPF_FINE=3 WPCPF_BATCH=1 and a per-pass timeout long enough for one 32-cell chunk (about 4,970 CPU-s).
Nothing refuses under the patched wpd.py. The command lines are in §2.

## 1. Findings

### M

**M1. "Driven by σ alone" is false at the store's leaf shapes, and the strip plan fails on leaves coarser than level 5
in t.** Report l.46–48 (summary), l.337–338 (§3), l.506–507 and l.515–520 (§4.3), l.640–641 (§6), l.747–751 (§9.7);
the brief's claim "driven by σ alone, one or two σ-halvings beyond p1A's maxlev 5".

What is wrong. The anisotropy was measured on 2^-10 cubes at one point, (−0.3005, −0.984375, −0.5) (`aniso2`), and the
conclusion was carried to p1A's maxlev-5 leaves, which are about (2^-7.43, 2^-8.27, 2^-9) in (t, σ, x). x = −0.5 is a
mild x: on 2^-8 cubes F_0_0 is 0.30 % over the sampled maximum there against 1.47 % at (0.7442, x = 0.5) and 1.44 % at
x = −0.047 (vv9, read). Measured at the store's own leaf shapes (`aniso.py`, R/scripts/anisof.py for non-integer
exponents; the excess of the TMK upper end over the largest float value at the eight corners and the centre, FLOAT),
F_0_0's excess, against the 0.200 % (v = ½) to 0.229 % (v ∈ [0.51, 0.6)) the budget allows:

| box (t, σ, x half-widths as 2^-a) | (−0.3005, −0.984, −0.5) | (0.7442, −0.984, 0.5) | (0.7442, −0.984, −0.047) |
|---|---|---|---|
| (7, 8, 9) | 0.279 % | 1.554 % | 1.566 % |
| (7, 9, 9) | 0.125 % | 0.494 % | 0.559 % |
| (7, 10, 9) | 0.095 % | 0.217 % | 0.304 % |
| (7, 11, 9) | 0.095 % | 0.153 % | 0.246 % |
| (8, 10, 9) | 0.027 % | 0.109 % | 0.111 % |
| **(7.43, 8.27, 9)**, the maxlev-5 leaf | | | 1.025 % |
| (7.43, 9.27, 9), one σ-halving | | | **0.315 %** |
| (7.43, 10.27, 9), two σ-halvings | | | **0.127 %** |
| (7.43, 11.27, 9) | | | 0.080 % |
| **(6.43, 10.27, 8)**, a level-4 leaf, two σ-halvings | | | **1.286 %** |
| (6.43, 12, 8) | | | 1.298 % |
| (6.43, 10.27, 9) | | | 1.279 % |

(Logs R/logs/aniso.log, aniso_b.log, aniso_c.log, aniso_d.log; 36.5, 48.5, 45.7 and 49.7 CPU-s, VmHWM 320–375 MB.) So:
- at x = −0.047 with t at 2^-7, refining σ alone stops at 0.25 %, above the budget: t carries about 0.23 % there;
- on a maxlev-5 leaf, one σ-halving leaves 0.315 % (not enough), two give 0.127 % (enough);
- on a leaf one level coarser in t (level 4 near the strip), splitting σ does nothing at all (1.29 % at σ 2^-10.27,
  1.30 % at 2^-12); t drives it, and x does not (2^-8 against 2^-9: 1.286 % against 1.279 %).

The report's "2^-9.4 to 2^-9.5" is right for cubes (§3 below confirms it across x), and its affordability arithmetic
(l.640–641) already assumed two halvings. What fails is "driven by σ alone" and "one or two σ-halvings beyond maxlev 5"
as a plan for the store: it holds only where p1A's leaves in the strip have reached level 5, which the report itself
says is not known (l.527), and the summary's "the budget can be met at an affordable width on the store's own leaves
plus a σ refinement of a thin strip" (l.54) rests on it. This is R-WP-CPL's M2 again (a precision figure measured at
one x).

Fix (in the fixed copy): near v = ½, at the store's maxlev-5 leaf shape, ℱ_(0,0) needs two σ-halvings (to about
2^-10.3; one is not enough at the loosest x measured); on a leaf coarser than level 5 in t the split must halve t as
well (to about 2^-7.4), since σ alone stalls at about 1.3 %. The in-module split of §9.7 must therefore be a split in σ
and, where the leaf's t is coarser than about 2^-7.4, in t; and l.54 becomes conditional on the store's leaves in the
strip. All FLOAT; the enclosures are unaffected.

### m

**m1. The selftest's `gram` control does not kill R-WP-CPL M1's wrong radius.** B/code/cpfself.py l.5–6 (docstring)
and t_gram (l.56–75); report l.213–214 (P-F7) and l.707 (§8 table).
The member [[1, 0 ± 0.5]] needs the off-diagonal radius, and the control drops the radius entirely (1.0 < 1.25). The
wrong formula M1 actually found, the old off-diagonal radius 2 Σ|m_ki| r_kj (not symmetrised, valid on the diagonal
only), gives 1.693 on this member and so passes the test (R/scripts/mut.py, R/logs/mut.log). On R-WP-CPL's
own M1 model, Y = [[1, 0], [aδ, ½]] with a = ½ (largest λ_max (3/2 + √(5/4))/2 = 1.309017), the fixed bound gives
1.309017 and the old one 1.25, which is caught there. The code's bound is right (P-F7 checked by reading; 1.309017 on
that model); the test does not guard it. Fix: R/code_fix/cpfself.py adds `gram2`, the M1 model, with the old radius as
its control (bound 1.309017 ≥ 1.309017; the old radius gives 1.250000, rejected).

**m2. The selftest's `vertex` member has no remainder radius, so a bound that left the radius out would pass.**
cpfself.py l.7–9 and t_vertex (l.76–105); report l.231–233 and l.708.
‖hi‖₂ in P-F7b includes the TMK's rad, but the member has rad = 0. With rad = 0.05 on one entry, the bound gives
1.812311 against a sampled maximum of 1.809017, and with the radius dropped 1.762311, below it (mut.log). Fix: `vertex2`
in R/code_fix/cpfself.py (bound 1.812311, sampled 1.809017; remainder left out 1.762311, rejected).

**m3. The run instructions' default leaves out four of WPE's sixteen inputs.** Report l.654, l.659, l.668 ("Keep FINE
= MMAX (the default)"), l.735 ("WPE §5.3 makes m = 3 the least needed"); cpfmod.py l.40 (default '2').
WPE §6 (WPE.md l.685) lists `F_m_k` for m = 0..3, or `FD_m`, `FY_m` for m = 0..3. §5.3 says the rates barely feel
m ≥ 1, not that m = 3 may be absent: WPE needs an outward upper end for each. With the default MMAX = 2 the store gets
12 of the 16, and adding m = 3 later needs a second NAME (addq refuses a second md5 under a name, and cpfmod refuses a
resume under other settings), so a second full pass. Fix: §7 recommends WPCPF_MMAX=3 WPCPF_FINE=3 WPCPF_BATCH=1 for a
store WPE will read.

**m4. §7 gives no per-chunk time, and at MMAX = 3 a chunk is longer than the usual pass timeout.** Report l.654–686.
addq writes one sidecar per chunk; a pass killed inside a chunk (timeout, memguard) keeps nothing of it (l.676–678,
true). At 155.4 CPU-s per cell a 32-cell chunk is about 4,970 CPU-s (estimated); a nice-19 job got 15–25 % of a core
under the load the report measured (l.595), so a chunk takes about 1.4 h of wall time on an idle core and up to 9 h
under that load. A pass under `timeout 5900` (R-WP-L4's addq line) would then never finish a chunk and never make
progress. Fix: §7 states the chunk cost and that each pass needs a timeout of at least several hours at MMAX = 3.

**m5. "It refuses before any write" (summary) holds for the import-time refusals only.** Report l.69.
The import-time refusals (env, NAME, RUN, function, settings, engine, PIN, earlier sidecars' settings) all run before
addq's config.json write: tested, R/logs/modtest.log, eight refusals with rc 1 and the tree unchanged. The run-time
refusals (a parent sidecar missing or not bound, a chunk spanning two elements, a level-0 cell with a parent, a child
outside its parent, boxes that are not cells) and memguard's exit 86 come after addq has registered NAME in
config.json. Tested: a tampered parent sidecar was refused after 17.2 CPU-s of compute with no L01 sidecar written;
memguard at a 100 MB cap exited 86 after the registration, with no sidecar and no tmp file. Nothing is half-written,
but the registration stays, and verify (check_extras, wpd.py l.799–809) then reports every chunk without the sidecar,
so `wpd_run.sh finish` refuses to pack (wpd_run.sh l.72–74) until the addq has been completed. §5 (l.547–551) describes
this correctly; the summary does not. Fix: say "refuses at import, before any write, everything except a parent
sidecar that is not bound and the structural checks, which refuse at run time after NAME is registered; a store with
NAME registered does not pass verify until the addq completes".

**m6. The summary says verify passes on s1x; §5 says it does not.** Report l.70 against l.583.
verify on s1x stops with KeyError 'nchunk' (the fixture's fabricated level 1, R-WP-CPL n5), reproduced here on the s1x
copies under both v1 and the patched wpd.py. Fix: "passes `wpd.py verify` on s1, s2, tB2 and tB2b (s1x's level-1
fixture lacks `nchunk`, so verify cannot read it)".

**m7. "Nothing was written in the repository" is false.** Report l.5–7 and l.758–760.
WP-CPF wrote its report into notes/reports/WP-CPF.md at 10:46Z (B/NOTES.md l.140–143: "report written:
/home/user/…/notes/reports/WP-CPF.md … the write was allowed … Nothing committed"), against its brief's "Edit no
repository file" (S/brief_wpcpf.txt l.67) and its hand-over path S/reader/reports/ (l.61). The coordinator then saved a
rewrapped copy and committed it (98c6e92f, 10:47:55). Fix: "The report was also written into notes/reports/ (uncommitted
by WP-CPF); nothing else was written in the repository or in another agent's directory." The other statements of fact
about files hold: all 127 md5s of §10 match the files (55 also by byte count), and no file of the original pilots was
changed (checked twice; 0 files newer than 03:09).

**m8. Memory on p1A's background is not measured.** Report l.66, l.604–613, l.686.
Every production figure is on tB2, whose reference case is 1.1 MB; p1A's is a 363 MB case with five 21 MB blocks per
element, loaded from disk on each call (prodbg.py l.357–367, cache_C off). m ≤ 2 at batch 8 in production was never
run. At m = 3, batch 1, the 890 MB measured on tB2 plus p1A's background is estimated at 1.0–1.3 GB, under the 2,400 MB
memguard and the 2.5 GB limit, but it is an estimate. Fix: label l.66 and l.686 "provisional background and tB2";
read the VmHWM of the first pass on p1A (§2 runs it under vm.py).

**m9. FINE runs the wrong way for this store, and level 0's m ≥ 1 values cost the most and are useless.** cpfmod.py
l.263 (`m_here = mmax if L == 0 else fine`); report l.668–671.
Level 0 is always computed at MMAX, and FINE ≤ MMAX applies below it. On p1A at MMAX = 3 that is 2,880 × 155.4 ≈
124 CPU-h (estimated) for level-0 values that are 5 to 112 times the sampled maximum at m ≥ 1 (§5 below, cell 936), and
every interior cell of levels 1 to 4 is computed too. No bound is wrong; it is cost. Suggestion, not required for the
verdict: a later module revision could take a WPCPF_COARSE level below which m ≥ 1 is written as +∞ (a child then
keeps its own raw value), with cpfcheck taught to accept it; that changes the module md5 and needs a new NAME.

### n

**n1.** Report l.52 and l.669: "26 to 134 times the value" is against the centre value (l.486 says so). Against the
largest of the centre and eight corners the factors are 5.3, 22 and 112 (R/logs/c936.log: centre F_0_0 13.8823 and
F_1_0 50.8773, reproducing 13.88 and 50.9; maxima 15.34 and 60.82; F_2_0 395.6 at the corner of largest F_1_0). Say
"the centre value".

**n2.** l.623 "90 chunks" and l.746 "10 of 90 chunks": p1A's level 0 has 96 chunks (88 of 32 cells and 8 of 8; no
chunk spans two elements), and at 11:10 UTC 31 were complete. The sidecars come to about 2.1 MB at m ≤ 2 and about
2.7 MB at m ≤ 3 for level 0 (estimated).

**n3.** l.622: the least-squares fit to the four measured sidecars is 11,468 B plus 336 B per cell, so a 32-cell chunk
is about 22.2 KB, not 22.5.

**n4.** l.25 "never smaller": lemma (c) proves it for the true values. For the enclosures it is an observation: over all
864 stored pairs (ten sidecars), U(F_m_k) divided by the (c) bound from U(FD_m) is 0.115 to 0.80. WPE can take the
per-cell minimum of the two; on every stored cell that is F_m_k. 11.5× is right at the mid-domain point (0.7071 ×
63.7632 / 3.93001 = 11.47).

**n5.** l.628–631: 100 x-cells per (t, σ) sub-box understates an isotropic cover (256 at 2^-8, 1,024 at 2^-10), so the
18,000–344,000 CPU-h are lower bounds; the conclusion only gets stronger.

**n6.** l.558–560: the pilot copies are not self-contained. Their config.json `run` still names the originals, and
Prod.load reads case_cache.npz and blocks/ there (and would write a missing cache there). Nothing was written (the
caches exist; checked), but anyone repeating the tests should know.

**n7.** cpfself's `containA`/`containB` control (the centre value × (1 − 10⁻⁶), tested at the centre) tests the
comparison, not a wrong formula. The three-point check itself does kill wrong formulas: the centre value is rejected on
10 of 10 quantities (A) and 5 of 5 (B), and the centre value plus half the TMK's excess on 10 of 10 and 2 of 5
(R/scripts/contctl.py, R/logs/contctl.log, 41.6 CPU-s). The centre value would be the stronger control.

**n8.** cpfmod.py l.11 (FINE = 0 advice) and l.15–16 (1.3/1.6 GB) are stale; §9.9 says so, and leaving them keeps the
md5 the test sidecars are bound to. The fixed copy keeps that decision.

**n9.** cpfmod._settings_check reads only the first sidecar of NAME it finds, and _engine_check ignores the store
record's `wpd.py` key, so it neither refuses under nor vouches for the wpd.py that runs it. Both are harmless (addq
refuses a second md5 under a name; cpfcheck and verify check the result), and the second is why the module runs
unchanged under WP-L4's wpd.py (§2).

**n10.** On R-WP-Z, not WP-CPF: R-WP-Z's list of the cpl.py helpers ℱ uses (R-WP-Z l.311–316) omits jets_rho, frame,
sym_top, tsparse, tstack, _BW and P0. All of them are byte-identical between 39db23ad and a0a5a88b (the diff touches
only the header, `import seedr`, WEIGHTS/TRACE and the Rj lines of side_quantities), so R-WP-Z's conclusion holds.

**n11.** B/code/eng and B/code/g0 hold __pycache__ directories. The PIN checks sources, not .pyc files; the frozen copy
for p1A should drop them (§2).

## 2. The order on p1A and the command lines

**State now.** p1A runs the jets pass on v1 (2 workers since 04:41; at 11:10 UTC 31 of 96 level-0 chunks complete, no
level 1). Its engine record has 14 keys: `wpd.py` 1477e3e6 and 13 code/ files, every one of which matches B/code
(checked), so cpfmod's import check passes on p1A. p1A keeps no jets; the module computes its own (cpl.jets_rho, ĝ
through prodbg), so that does not matter.

**Where it goes.** Each addq rewrites config.json once, at its start, and must run alone: no worker, no retol, enable or
other addq (R-WP-CPL, R-WP-L4). In R-WP-L4 §9's numbering:
1. DONE.json, both workers exited (step 2).
2. The coupling addq, cplcheck, verify (step 3). Run it first: it is scheduled there, it is cheaper (about 10 CPU-h on
   level 0, WP-CPL.md l.84, against about 124), and the two addqs do not read each other (separate NAMEs, separate
   frozen directories, separate sidecars), so their order does not matter otherwise.
3. Optional finish for the K3 hand-off (step 4). It must come before the ℱ addq starts, or after it has completed: from
   the moment the ℱ addq registers `cpf`, verify reports every chunk without a cpf sidecar and finish refuses (m5).
4. WP-L4's install, enable, resume (step 5); the L4/CF jobs, 39–61 h.
5. **When the workers have exited again (step 7's exit): the ℱ addq, repeated until done, then cpfcheck.**
6. verify, finish (step 7).

Nothing refuses under the patched wpd.py. cpfmod checks only the code/ keys of the engine record, and the install
leaves code/ alone; addq is unchanged except that it refuses the name `l4`; its glob `c?????.npz` does not reach
cNNNNN.l4.npz. Tested on copies: under c0bb1c5a on s1x (rc 0, 3 chunks, cpfcheck 0 problems, 51 arrays compared with
the v1 run, 0 differ), and after `enable --l4 0` under c0bb1c5a (rc 0, 3 chunks, 34.1 CPU-s, VmHWM 398 MB; config.json
keeps l4 and wpl4 and gains cpf; 51 arrays, 0 differ) (R/logs/modtest.log, queue3.log).

Why after the install and not before it: the ℱ addq is one process, about 124 CPU-h on level 0 alone at MMAX = 3
(estimated), so at least five days of wall time; before the install it would delay Λ₄ and C_f by that. If WPE's ℱ
inputs are wanted before Λ₄ and C_f, it can go between steps 3 and 4 instead, under v1, with the same lines. Running it
beside the L4/CF workers is technically harmless (after DONE.json the c?????.npz set is fixed, the workers do not write
config.json, and addq writes it only at its start), but it breaks the standing "no worker" condition and adds a third
heavy process; if the coordinator chooses it, start the addq only after `enable` and the resume have finished.

**Settings.**
- `WPCPF_NAME=cpf`, `WPCPF_MMAX=3`: WPE needs m = 0..3 (m3).
- `WPCPF_FINE=3`: level 0 is computed at MMAX in any case; with FINE < MMAX the refined cells would inherit level-0
  m ≥ 1 values that are 5 to 112 times the value.
- `WPCPF_BATCH=1`: m = 3 is measured at batch 1 (890 MB on tB2, 978 MB provisional); the default 8 is capped to 2 at
  m = 3, estimated at 1.9 GB and not measured.
- `WPCPF_MEMCAP_MB=2400` (the default): under the 2.5 GB limit; a pass that crosses it exits 86 with nothing
  half-written, and the next pass resumes.
- A per-pass timeout of at least one chunk: about 4,970 CPU-s per 32-cell chunk, 1.4 h of wall time on an idle core
  and up to 9 h at the 15–25 % of a core a nice-19 job got under load. 43,200 s (12 h) is proposed. If the per-job rule
  of 100 minutes must hold, MMAX = 3 cannot run on p1A: a 5,900 s pass would never finish a chunk. That is the
  coordinator's decision; the workers themselves run chunks under WPD_CHUNK_TIMEOUT = 14,400 s.

**Cost on the finished levels (estimated).** Every complete chunk of every level is computed, interior cells included.
At MMAX = 3, 155.4 CPU-s per cell: level 0 alone 2,880 × 155.4 = 447,552 CPU-s ≈ 124 CPU-h, and each refined cell
another 155 CPU-s (1,000 cells ≈ 43 CPU-h). The total is 155.4 × N, N the cells over all levels at DONE.json, which the
store gives (line 1 of step B below). At m ≤ 2 it would be 23.3 × N (level 0: 18.6 CPU-h), without m = 3. The sidecars
add about 28 KB per 32-cell chunk at m ≤ 3 (2.7 MB for level 0, estimated).

**Hot leaves at maxlev 5.** For correctness the addq need not wait: it binds every chunk that exists, and a chunk added
by a later pass gets its sidecar from a later addq pass, its parent's sidecar being there. For cost: a further
refinement pass would turn hot leaves into interior cells whose 155 CPU-s then buy nothing WPE reads, and a retol must
never overlap an addq. So if the coordinator plans a further refinement pass, run it first and the ℱ addq once after its
workers exit; if not, do not wait. A refinement at maxlev 5 does not give the strip near v = ½ what ℱ_(0,0) needs
there (M1: two σ-halvings below level 5); only an in-module split, not yet written, would.

**The command lines** (under the brief's job conventions; S, P, RUN as in R-WP-L4):

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A

# A. once, any time before (now is fine): the frozen module directory, kept for the life of the store
mkdir -p $S/cpfmod_p1A && cp -a $S/wpcpf/code $S/cpfmod_p1A/code && cp $S/wpcpf/addq/vm.py $S/cpfmod_p1A/vm.py
find $S/cpfmod_p1A/code -name __pycache__ -prune -exec rm -rf {} +
F=$S/cpfmod_p1A/code
md5sum $F/cpfmod.py $F/cpfcheck.py $F/cpl.py $F/cpf.py $F/cpfp.py $S/cpfmod_p1A/vm.py
#   58dc59e4080d7b688c0b69b41508a13d 0727cda0b54563e5e11a0165182cdfee 39db23ad7f7c34be9c487ed82f1c7a49
#   5e7a0f5502ff7c974ad170e4b03e255a 9de73e4352568cd1b2dd7616399e7a0f fb6bcf6e8931f6a10e40ff4d51bf8527
(cd $F && find . -type f | sort | xargs md5sum) > $S/cpfmod_p1A/code.md5    # the record of the frozen copy
# (cpfmod's PIN checks its 23 files at every import and refuses any that differs)

# B. after R-WP-L4 step 7's worker exit (or, by choice, between its steps 3 and 4):
bash $P/run/wpd_run.sh status $RUN             # no worker running; a "DONE:" line
test -f $RUN/DONE.json || exit 1
python3 -c "import numpy as np,glob; print(sum(len(np.load(f)['box']) for f in sorted(glob.glob('$RUN/levels/L??.npz'))))"
#   N, the cells over all levels: the pass costs about 155.4 x N CPU-s
md5sum $P/wpd.py                               # c0bb1c5ac64fe0086fdba0b50f4e2675 after the install (1477e3e6 before it)
python3 -c "import json;print(sorted(json.load(open('$RUN/config.json')).get('extras',{})))"   # cpl, and no cpf yet
free -m | awk '/^Mem:/ {exit !($7 > 4000)}' || exit 1
WPCPF_RUN=$RUN WPCPF_NAME=cpf WPCPF_MMAX=3 WPCPF_FINE=3 WPCPF_BATCH=1 WPCPF_MEMCAP_MB=2400 \
  timeout 43200 nice -n 19 python3 $S/cpfmod_p1A/vm.py $P/wpd.py addq $RUN cpf $F/cpfmod.py F >> $S/cpfmod_p1A/addq.log 2>&1
#   repeat the line until its log ends "extra cpf: 0 chunks written"; a pass that was killed prints no such line.
#   vm.py adds "[vm] VmHWM ... kB, CPU ... s": read the first pass's VmHWM (m8). Exit 86 is memguard: nothing is
#   half-written; rerun with the same settings.
python3 $F/cpfcheck.py $RUN cpf 58dc59e4080d7b688c0b69b41508a13d 3 3     # rc 0, "0 problems"
python3 $P/wpd.py verify $RUN                  # "verify: 0 problems"

# C. then R-WP-L4 step 7's finish
bash $P/run/wpd_run.sh finish $RUN
```

Never change NAME, MMAX or FINE between passes (the module refuses a resume under other settings), and never run the
addq beside enable, retol or another addq. If cpfcheck reports a non-finite value, a cell failed and was written as +∞
by design (cpfmod l.12); that chunk's sidecar must be removed by hand with its .sha256 before a rerun can redo it.

## 3. What was checked, item by item

**1. The quantities.** Confirmed by reading cpf.py, cpfp.py and P-F1 to P-F6 against 87:10052–10103 and 4150–4216.
The norm is the operator norm of (D, Y) ↦ (𝔭²_K(ℛ^D D + ℛ^Y Y) + 𝔭¹_K D + 𝔭⁰_K Y)_K over the words of length m + 1,
λ_max(Σ_K M_KᵀM_K) of the stacked blocks, on the family the text names (T75's columns w₊ = D(E₀) + D(E₁) = ξ₊ with
weights ½, ½; ξ∥ = D(f_j); Y; TD's columns d_A for ℱ^D), so the norms are |ξ_ϰ| and |D| as in the text. ℛ^D and ℛ^Y
are lem:tl5-hf-recovery's, through WP-CPL P4. I derived cpfp's compact form P, a, B, c, G from □_e + 2R_e with
∇ = D̂ − C and it matches P-F3 term by term; the index specs of algebra() check; Q = η′ − (η′h)Q is right. 𝔭_K is the
top ε-coefficient of L̂[ĝ + Σ ε^B π^B], a polynomial identity in the jets (h, D̂h, D̂²h, Q) and not an agreement at
points, and the triple is unique since P is symmetric (P-F2). The recursion route (cpf.Ops, the text's 𝔏) agrees with
it: rerun at m ≤ 1 on one 2^-12 cell, largest relative midpoint difference 5.2 × 10⁻¹⁴, every interval overlapping
(R/logs/route.log, 112.9 CPU-s, 260 MB). WPE reads either `F_m_k` (16) or `FD_m`, `FY_m` (8) (WPE.md l.685); 11.5 is
right (n4).

**2. Outwardness.** P-F1 to P-F8 read against the code; they hold.
- P-F7 (Gram): the off-diagonal radius |m_ki| r_kj + r_ki |m_kj| + r_ki r_kj is valid for every entry, diagonal or not
  (R-WP-CPL M1 is fixed in the code), the 2 × 2 compression and Gershgorin step are right, and every step is rounded
  up. On R-WP-CPL's M1 model it gives exactly the true 1.309017.
- P-F7b (vertex), rebuilt: write the member as L(δ) + H(δ) + e(δ) with L of degree ≤ 1. δ ↦ ‖L(δ)‖ is convex, so its
  maximum over the cube is at a vertex. For |α| ≥ 2, |δ^α| ≤ 1 on [−1, 1]³ because tmk.py's basis is plain monomials in
  normalised δ (checked in tmk.py), so |H + e| ≤ hi entrywise with hi = Σ_(|α|≥2)|c_α| + rad, and ‖X‖₂ ≤ ‖hi‖₂ for
  |X| ≤ hi. The "degree ≥ 2 assumption" is therefore not an assumption about the function but this bound, proved for
  the whole cube; the vertices are used only for the affine part. The rounding of the vertex matrices (γ₃ S₁ ≤ 4U S₁),
  the Gram accumulation (E1) and sym_top's eigenvector-basis bound are right; Perron–Frobenius gives the ‖hi‖ step. The
  excess is O(h²) against the Gram bound's O(h). The selftest did not guard rad (m2, fixed).
- P-F5/P-F6 (weights): exact-rational check passes, θ/U = 2.0 for Wk, WG, WB, WR; the control at 10U is caught.
- P-F8 (nesting, binding): Q = min(raw, parent) is valid on the child and isotone; a parent is used only when bound
  (selftest `bind`: five alterations refused, the bound sidecar accepted; on a store copy a parent with an altered
  background in its meta and a rewritten sha256 was refused, no L01 sidecar written, config.json unchanged).

**3. The axis.** The enclosure covers x = ±1 by construction (the box padded by 2^-30 in x, re-parametrised by ρ with
x = 2ρ² − 1 or 1 − 2ρ², ρ = 0 included; cpl.rho_plan read). The 17 first-run failures are all at the 16 axis corners,
x = ±(1 − 2^-30), of the four 2^-6 axis cells (valan on B/val/va_s1.json); the float there gives F_0_0 ≈ 4 × 10⁴ and
F_1_0 ≈ 10¹⁰, and its F_0_par of 1.58–9.9 is corrupted too (1.45 at 2^-16 inside). I ran the float at cell 21 of va_s1
(1A, x-centre +0.984375, side B): its four axis corners at 1 − 2^-16 are contained (largest value/upper end
0.926–0.985); one corner at 1 − 2^-22 gives 0.9846, at 2^-26 F_1_0 = 216 (6.3 times the upper end), at 2^-28 and 2^-30
F_0_0 = 2.0 × 10⁴ and 4.0 × 10⁴; on the x = −1 side (cell 0) 0.981 at 2^-16 and F_1_0 = 1.0 × 10¹⁰ at 2^-30
(R/logs/axis.log, 44.7 CPU-s, 181 MB). The breakdown is the float's coordinate singularity (lie5.field_M carries
√((1 − x)/(1 + x))), as the report says.

**4. The independent float.** ffloat imports only rig/g0 (the background data) and nothing of the enclosure code, and
builds ℱ from the coordinate operator (ad_W), another route. valan over vv9_s1, va_s1x and va_s2 gives exactly 1,120
upper ends, 13,280 point checks and 0 failures (l.33). Reruns: near v = ½ at x = 0.75 and 0.953125, side B, m = 0,
k = 6..12 (R/m2/vx_s1.json, 104.5 CPU-s, 392 MB): 80 upper ends, 1,680 point checks, 0 failures; at a tightest cell, side
B: cell 21 above; the axis cell 936 at m ≤ 1 at its centre and eight corners and at m ≤ 2 at one corner: contained
(c936.log, 70.2 CPU-s, 273 MB). Route against recursion: item 1.

**5. Precision and the budget.** The ε_req table reproduces exactly from the stub_*.log rows, which come from WPE's own
dumps (S/wpe/ev, 120 nodes per case); the node counts match. The widths, rerun across x (R-WP-CPL's M2) at x = 0.75 and
0.953 beside the report's −0.953 to 0.5: k(0.199 %) at worst F_0_p 9.42, F_0_m 7.52, F_0_par 9.03, F_0_0 9.39, FD_0
8.38, all within the report's worst (10.14, 7.59, 9.48, 9.50, 8.92), so 2^-6, 2^-6.4, 2^-9.4–9.5 and 2^-10.2 stand for
cubes, labelled FLOAT and computed correctly. The anisotropy does not (M1). The 18,000–344,000 CPU-h are WP-CPL's
sub-box counts × 100 x-cells × the measured per-cell cost, labelled estimated (n5). FINE = 0 is wrong for p1A, and the
factor is reproduced (n1). The in-module σ split is valid as described (a leaf's upper end is the largest of its
sub-boxes' because the leaf is their union, and the intersection with the parent stays valid). What it would take:
the split must also cover t on leaves coarser than about 2^-7.4 (M1); sub-box endpoints rounded outward so that the
sub-boxes cover the leaf exactly; a setting carried in the sidecars and refused on resume like MMAX and FINE; m = 0
only, so the cost is 2^j times 3.5 CPU-s in production; a new module md5 and hence a new NAME (or a decision before the
ℱ addq starts on p1A), with WPE reading the smaller of the two names per cell; and selftest controls that fail for
the right reason (the minimum over sub-boxes in place of the maximum; one sub-box left out).

**6. The module and the store.** cpfmod.py read in full. Refusals: m5. The PIN holds 23 files, among them cpl.py
39db23ad, WP-CPL's original; every helper cpf.py and cpfp.py take from it (EB, ETAV, LETTER, P0, PF, SYM, _BW,
bulk_weights, frame, gram_top, jets_rho, qtq_eps, sym_top, tein, to_frame, top2, tsparse, tstack, tsum, tzeros, unscale,
upr, word_plan) is byte-identical in WP-Z's a0a5a88b, so pinning the original is consistent with R-WP-Z (n10). Binding:
item 2. memguard: a thread that calls os._exit(86) when VmRSS passes the cap, imported after the import-time checks;
tested at 100 MB. Atomic sidecars and resume: tested (3 chunks, 37.5 CPU-s, 396 MB; a second pass writes 0; cpfcheck
0 problems on 16 cells, 96 values, 48 child-parent checks). Settings mismatch on resume: refused at import, tree
unchanged. Own jets: the jets argument is ignored; jets_rho and prodbg build them. Production: my tB2 copy at MMAX = 0,
1 chunk, 8.6 CPU-s, 124 MB, cpfcheck 0 problems, values identical to WP-CPF's tB2b cpfm0 (17 arrays), verify 0 problems.

**7. The order on p1A.** §2.

**8. The selftest.** Rerun on R/w/code (a copy of B/code): all pass, every control caught, 70.8 CPU-s, 347 MB
(R/logs/self.log). The controls: `vertex` fails for the right reason (without hi, or with the centre for the vertices,
the bound drops below the sampled maximum) but does not guard rad (m2); `gram` fails for the right reason but does not
kill M1's formula (m1); `bind` refuses each of the five alterations and accepts the bound sidecar, and the store test
above refuses an unbound parent; `containA` fails for the right reason, its control is weak but the check bites (n7);
`refuse` and `pin` were also confirmed on store copies. The fixed selftest is in the verdict.

**9. Costs.** From B/logs: t4v_m3 163.8 CPU-s, VmHWM 977,812 kB; q12 cpf3 310.8 CPU-s for 2 cells (155.4 each), VmHWM
889,648 kB at batch 1; cpfm0 3.455 CPU-s per cell. Sidecars 12,812 / 14,156 / 16,844 / 12,268 B (4, 8, 16, 2 cells),
15,416 B (cpf3, 2 cells), 5,988 B (cpfm0), 9,480 B (cpf0, 4 cells), all as stated (n2, n3).

**10. The report's statements.** m6, m7; the 127 md5s of §10 match.

## 4. This reader's files (all in R)

| file | md5 | what |
|---|---|---|
| WP-CPF.fixed.md | 053fe5b5074a5a3a59e8be409ea1524f | the fixed copy (from 4a4908c4, kept as fixsrc/WP-CPF.4a4908c4.md) |
| code_fix/cpfself.py | 94fc807dcadb5d09a03ebc4ef21499d6 | the selftest with `gram2` and `vertex2` |
| scripts/mkfixed.py | 42a2d15b6f6f3af4600f2c562fdb5d4c | builds the fixed copy by 28 exact replacements |
| scripts/mut.py | bcf6428b0049e85c78431c75e7dde53c | m1, m2: the old radius and the dropped rad on both members |
| scripts/axis.py | 188d921066f8cb4a46eb693ccbec0863 | item 3: the float at axis corners (axis/axis.json a149dd8b) |
| scripts/c936.py | 8d0cbbebec63bf0defa5f1fb0695a2a4 | n1: cell 936 (c936/c936.json ddbb7867) |
| scripts/anisof.py | 1bc1ca1a38d1819cd24d3a27b9ecc6f2 | M1: aniso.py with non-integer exponents (aniso/leaf_d.json 962dd969) |
| scripts/contctl.py | 066fcae3260275dc559baa2c0ac01743 | n7: wrong formulas against cpfself's contain check (contctl/contctl.json 42140bac) |
| scripts/modtest.sh | f99990c6b66a76756c16d1742bcc56eb | item 6: refusals, memguard, resume, settings, tampered parent, patched wpd.py, tB2 |
| scripts/queue2.sh … queue6.sh | 1486b2f9, 514982d8, 7ffc6307, c744295d, 876730a8 | the later jobs, in order |
| job.sh | dde2e9be5c4011b539382d56c3c114bb | the job wrapper |
| m2/vx_s1.json | ad3f72dcd4011723ccab881d2ffd8695 | item 5: widths at x = 0.75 and 0.953 |
| aniso/leaf.json, leaf_b.json, leaf_c.json | 0b247f74, 7b9fa4c7, 2421cd50 | M1 |
| logs/ | | every job's log, named in the text |
| NOTES.md | | running notes |

The copies the tests ran on are R/w (B/code and B/addq, 87 files, md5s identical), R/t2/code (with the fixed selftest),
R/wpdp4 (R-WP-L4's fixed wpd.py c0bb1c5a with code/ and l4/) and R/pilot/{s1x, s1xk, s1xp, s1xt, s1xe, tB2, s1}.
