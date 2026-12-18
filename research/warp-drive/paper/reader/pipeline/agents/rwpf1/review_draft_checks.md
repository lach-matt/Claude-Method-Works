## 1. The choice of s_u (check 1)

lem:tl5-hfxi-choices (10307–10319) asks of 𝔲₁ only that it is positive, continuous on D̄ and fixed before the constants
are evaluated; no derivative or modulus of continuity is used. lem:tl5-hfpi-c1 (10882ff.) takes 𝔲₁ as "a positive
continuous function on D̄". Both forms WP-F1 built meet this: a positive constant, and the seam form
a + (b − a) min(1, d(p)/w), which is positive and Lipschitz with constant |b − a|/w (0.9375 at the tested settings,
measured 0.9375000000000125 on 20,000 pairs, inside the selftest's 10⁻⁹ tolerance). Choosing the least W over finitely
many constants is legitimate, because the theorem holds for each fixed function and the choice is made before the
pass's constants are evaluated; the condition is that the chosen function is then the only one the pass uses, for W,
C₁^Π, krec, C_(1,ϱ)^Π (so s_ρ), and G (n1). The two hook points are where s_u enters: `portrun.EntryPi3._scan` (line
131, called at 149) returns su2, and `_u1` (line 119, called at 126 and 157) forms 𝔲₁ from it with k_dir^Λ. I checked
that su2 feeds FT1L2, FT7L2 and FTrL2 and nothing else that W reads, and that the cover is built before either scan.
WP-F1's `wscan.py` query loop is the frozen `wpfrun.py` main's (lines 313–352) line for line.

## 2. sufix.py (check 2)

- Outward rounding: d_min and d_max are stepped down and up by 4u, f is evaluated at both, and the range is stepped
  outward by 8u relative. Held against exact rationals (f at the exact d_min and at the exact upper bound of d over each
  cell) on 3,000 cells, for b > a and for b < a, it has no failure (`breaks/fb3`, the fixed selftest with the original
  rounding). An error budget gives the same: the 4u steps on d cover the two roundings in (b − a)·min(1, d/w), and the
  8u step covers the sum. So the enclosure holds; the defect is that nothing tests it (m3).
- The const form's enclosure is exact; the seam form's is checked at 16 random points and the 8 corners of each of
  20,000 cells, and is positive. Lipschitz as above. The band is w = 2 cells of the median seam width; across it s_u is
  linear in d, and d is a minimum over boxes of a scaled L∞ distance, so s_u is continuous.
- The negative control (reading at the cell centre only) is caught.
- My own break (`breaks/b1`, md5 0800832d: the outward steps removed) passes the original selftest; a second break
  (`breaks/b2`, md5 95e5600f: d_max taken from the gap instead of the far distance) is caught. `sufix.py selftest`
  exits 0 even when it fails.

## 3. wscan.py and the reruns (check 3)

⟨RERUNS⟩

## 4. cinf.py against the text (check 4)

Traced line by line against 87:5309–5317 (graded C_∞, factor (2𝔐^(0))^½ = 4), 6243 and 5722–5734 (the ν-forms),
6656–6684 and 6569–6583 (k₂^z, 𝔵^z, the factor 1/(1 − 𝔵^z)), 7967–7972 (index f), 8875–8891 with 10898–10901
(C_(1,ϱ) at Π), 4367 and 3744 (the face integral ≤ 2π²(b − ½) sup R³), 9565–9567 (fx), 6884–6886 (𝔗) and 6415
(C_(P,ϱ)^v).
- Everything matches except k₁ (M1). The text's k₁ for C_((∞,ϱ),ν) is k₁^(0,ν,p) with 𝔨_♯K_rec (6865, 8790,
  8802–8803, 8558–8559); cinf uses the face constant k₁^(0,ν,r) with K_rec^r.
- The sup of the product inside C_(1,ϱ) is bounded by the product of sups (valid); the face integral by
  2π²(b − ½) sup R³ with b the cell's τ₂ upper end (valid, 3744).
- s_ρ is the maximum over wscan's query cells. These are an 8 × 8 × 8 grid of D^κ's t-range with the cells that cannot
  meet D^κ dropped (`dom.flags`) and the refined cells replaced by their children, so they cover D^κ: the sup is over
  the right set.
- Labels: s_ρ is FLOAT, as stated. q₁ and sup R³ are maxima over the dump's nodes (FLOAT, so labelled), 𝔰₁ is the dump's
  (FLOAT), fx the dump's x_fx (FLOAT). K_rec^r ≤ C1G_Pi1L2/C1GL2 is valid, as C1G_Pi1L2 = rup(K_rec^r·C1GL2), and the
  ratio is rounded up; it is PROVED as a bound on K_rec^r, which is the wrong quantity here (M1). The k₁ row is labelled PROVED although k₁
  carries the dump's 𝔰₁ (FLOAT), which can move it by at most 3.3·10⁻⁵ (M1). No other FLOAT is labelled PROVED.
- Reproduction: the original `cinf.py store` on WP-F1's p70 auto cells gives s_ρ = 29,179,994,230.798504, equal bit for
  bit to WP-F1's `cinf_p70_auto.json`, every array of the npz equal (`S/rwpf1/out/cinf_p70_auto_repro.*`).

**The 7.1× gap to the stub, and whether it can be closed.** ⟨GAP⟩

## 5. Selftests and negative controls (check 5)

- The PON t-level 0.31623 is the evaluator's, not a picked value: TLEV is the grid exp(linspace(log 10⁻³, log 10⁴, 57))
  (steps of 1/8 decade) and the evaluator rounds q₃𝔗_ν = 0.24803 up to the next grid point, 10^(−½). cinf does the same
  lookup.
- The four stub controls (no t-level, 𝔗 at μ, k₁ at μ, k₂ dropped) are variants of the reproduction formula; each gives
  a different number (23.281, 21.533, 23.194, 23.519 against 23.52277) and is caught. The fifth (1/(1 − 𝔵^z) dropped)
  checks that the result is smaller, which it is, so the drop is caught.
- My breaks: `brk_c1/cinf.py` (sup R³ dropped from `face_int`) and `brk_c2/cinf.py` (K_rec^r halved in `store()`) both
  pass the original selftest (m4). On WP-F1's cells the first gives s_ρ 7.94·10⁸ instead of 2.918·10¹⁰.
- Fixed selftest (`code_fix/cinf.py --selftest`, 1.7 CPU-s, 118 MB): all 20 items PASS. Breaks of the fixed file, each
  caught: `brkf_f1` (face_int without R³, md5 0c4ac4cc), `brkf_f2` (K halved, d62f2f2f), `brkf_f3` (K_rec^r in place of
  𝔨_♯K_rec, 31af3b7b), `brkf_f4` (the digest compared as a dict, 90e10ba3).

## 6. s_η0 (check 6)

- Confirmed at the cited lines: C_(0,0)² := 86π²C_(S,0)², C_(S,0)(p)² := 6C_(S³)²𝔭₂𝔴(p)⁴ sup_(S_a)𝔳⁴ (4344–4349);
  C_(1,0)² := 516π²C_(S³)²𝔭₃𝔴⁶ sup_(S_a)𝔳⁶(1 + 6Λ)² (4505–4506); C_(0,0)^h from the terms on S_a with weights 𝔶^h
  (7954–7972). No program on the store or in PORT-B builds them: PORT-B's C_S^(f,Ω) and C_S^(h,Ω) are face constants,
  not the S_a ones. The text determines them, so the gap is a missing producer, not a missing definition.
- What a producer needs: on S_a (the initial sphere family on N₀), the sups of 𝔴(p)⁴ and 𝔴(p)⁶ over the relevant
  points, sup 𝔳⁴ and sup 𝔳⁶(1 + 6Λ)², the constants C_(S³), 𝔭₂ and 𝔭₃, and the weights 𝔶^h for C_(0,0)^h; in the
  p-form, 6C_(E,r)² becomes C_(E,r)(𝔶)²𝔗² (6887–6888). All of these are functions of the background on N₀ (one
  dimension fewer than the bulk) and the provider already evaluates 𝔳 and 𝔴 on cells, so the cost is of the order of one
  cover pass on N₀, a few CPU-minutes, plus the review of a new program. I did not build it.
- η₀^♯ = min(𝔰₁/2, the 𝔯 term, 𝔰₁/(4s_η0)) (eq:appc-budgets; S-DATA §1.4). Its value 2.126·10⁻¹⁸ (FLOAT) is set by
  the 𝔯 term, whose R₀ and r_M0 are not built either. With the stub s_η0 = 3.328·10⁸ and 𝔰₁ = 1.16365·10⁻⁴ the third
  term is 8.74·10⁻¹⁴, 4.1·10⁴ times the 𝔯 term: it binds only if s_η0 > 1.37·10¹³. But 𝔰₁ falls with K₃: at maxlev
  (𝔰₁ about 5,040 times smaller, R-SCOPE-W M2) it binds once s_η0 > 2.71·10⁹, 8.2 times the stub, and s_ρ grew 7.1
  times from the stub to the store. So η₀^♯ cannot be bounded without a producer: a lower bound on η₀^♯ needs an upper
  bound on s_η0, and the stub is FLOAT. What can be said is conditional: at today's model 𝔰₁ the third term does not bind
  unless the store's s_η0 is more than 4·10⁴ times the stub's.

## 7. Hazards (check 7)

- `/dev/null.sha256`: written by `sufix.write`, which wrote PATH.sha256 beside any PATH. It no longer exists (checked
  05:11Z). The fixed `write` refuses an existing target, an existing .sha256 and a missing directory.
- Writes under `S/wpdp/runs/p1A`: none possible without a user-given output path inside it. The store is opened for
  reading (`storeprov.py`; `rundigest.py` writes only with `--out`). The programs' writes are: wscan → WSCAN_OUT (jsonl,
  log, cells npz, seam npz, su_choice files); wpfrun's hook → WPPROV_ACCT at exit; wpfrun main → OUT/WPF_OUT; cinf →
  its `out` argument; sufix.write → its path; PORT-B → `pb/ce0_cache.json` under the provider in use, when it meets new
  (𝔶₀, 𝔶₁). So nothing is written under RUN or another agent's directory unless one of those paths points there. Two do
  in the report's own procedure: F1-b's output goes to `$P/cons/wpf/out` (no WPF_OUT), and with WPF1_PROV=$P a new key
  goes into `$P/cons/wpf/pb/ce0_cache.json` (M2). The cache is not in code.md5 and is unchanged since 2026-12-05 in all
  three copies.
- install/uninstall: class-wide (every EntryPi3, EntryAleph and W-L2's EntryW in the process), originals captured once
  without a check, never removed by wscan, exceptions not handled (m5). It composes with WP-PROV2's patches: those are
  edits to the source of `wpfrun.py`, `drun.sh` and others, not runtime patches of `EntryPi3`; the one runtime patch I
  found (`cons/wl2/wdself3.py` line 22, on `WR.EntryAleph._u1`) is W-L2's selftest in its own process. In WP-PROV2's
  `wpfrun.py` neither EntryAleph nor anything else overrides `_u1` or `_scan`, so the class patch reaches F's entry. The
  fixed install refuses a subclass that overrides a hook point (it would bypass the choice silently) and a first
  original that is not PORT-B's own.

## 8. The run procedure (check 8)

Step by step, against WP-PROV2's `drun.sh` (8343db35), `job.sh`, patched `wpfrun.py` (903f8356) and `draft_plan.md`
step 5:
- Preconditions: right, and the s1 file they make carries `store` as a dict, which the original cinf cannot read (M2).
  Missing: a check of P's code against WP-PROV2's record; the md5 of `ce0_cache.json` before the pass.
- F1-a: runnable (cd into the code, job1.sh, absolute WSCAN_OUT intended). Missing: a binding of the scan to D_k
  (no digest before/after; WP-F1's own wrapper does not record one); `choose` does not check what the checks say it does
  (m7); job1.sh overwrites its log without a check.
- F1-b: not runnable as written (NAME, existing OUTPUT, no WPF_OUT, no cd) and writes into P's tree (M2). Its check
  "the output's su2 is the choice" is right but the output does not carry the choice's sha256 (m5).
- F1-c: wscan runnable; cinf refuses always (M2); the CREF objective has M1.
- F1-d: H takes W from F only (WP-PROV2 step 7), right. Missing: W-L2 is not hooked and runs at its own s_u (m6).
- Undo: wrong (M2).
The procedure to use follows the checks.

## 9. The report's statements of fact (check 9)

Checked against the files: every md5 in §1's table (code.md5 and out.md5 pass, `cc6226d1` for su_choice.json, sha256
75806bf7…); the store copies (sha256 of every chunk; chunks 0–69 equal to p1A's own .sha256; rundigest 58ae48a0… over
75 files for p70 and 344387bc… over 49 for the 46-chunk copy, recomputed on my copies); the scan table (every log10 W
equals the jsonl and the logs); the costs (284 CPU-s with a 163 s build, 300 with 171, 211 for sufix_run with wall
1,765 s, selftests 0.3 and 0.8 CPU-s; VmHWM 439, 440, 412 MB); the cell counts (1,740 refined at p70 auto, 848 at c46);
s_ρ 2.918·10¹⁰ (reproduced bit for bit); the stub values 4.109·10⁹ and 3.328·10⁸ (the selftest reproduces them). Wrong
or incomplete: the sufix md5 the scans ran with (m9); "20,000 random points per cell" (n2); `choose`'s checks (m7);
the undo (M2); Σ^Π (m1).
