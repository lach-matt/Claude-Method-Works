# R-WP-F1: review of WP-F1 (the scale s_u of 𝔲₁, the row constants s_ρ and s_η0, case (1, D_A))

Reader R-WP-F1, 2026-12-13 (times UTC, from `date -u`), branch ccr-af9edcf6-9a60sz, HEAD 6eaba9e9 at the start and
09870fba at the end (other agents' commits; no file I read changed). Report under review: `notes/reports/WP-F1.md` (md5
b25e79c6a405a25d6a06cc522c557f3e, 426 lines), with WP-F1's code and outputs in `S/wpf1/`, WP-PROV2's provider copy and
plan in `S/wpprov2/`, the frozen provider `S/prov_p1A/`, COMB27's evaluator and `chapters/87-ten-l5.md` (md5
102eaeba528380ac7603eeddbef2c08b; line numbers are of that file). S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. No repository file was
edited and nothing was committed. All my work is in `S/rwpf1/`; `S/wpf1/` and every other agent's directory were only
read. Nothing was written under `S/wpdp/`, no claim or STOP file was touched, and no provider, worker or consumer ran
against `S/wpdp/runs/p1A`. One thing the coordinator should know: to build my store copies I read p1A's level-0 chunks
0–69 and three gphi files once with `cp`, and their .sha256 files with `cut` and `ls` (the copies date from 04:44Z).
Nothing was written there, and the copies are byte-identical to WP-F1's (`diff -r` against `S/wpf1/store/p1A_b` and
`p1Acopy46`), so I could have copied WP-F1's copies instead; every run of mine read the copies in `S/rwpf1/store/`.

## Verdict

**NOT CONFIRMED as delivered. CONFIRMED WITH THE FIXED COPY (`S/rwpf1/WP-F1.fixed.md`) AND THE FIXED CODE
(`S/rwpf1/code_fix/`).**

What holds. The choice of s_u meets the text: a positive constant, or the seam form, is positive and continuous on D̄
and fixed before the constants are evaluated, which is all lem:tl5-hfxi-choices and lem:tl5-hfpi-c1 ask; the least W
over finitely many fixed constants is a valid bound. sufix's enclosures are sound, its outward rounding holds when held
against exact rationals, the Lipschitz constant is 0.9375 as stated, and the negative control is caught. Every figure I
reran reproduces to the last digit: log10 W at s_u = 0.125 and 4 on the 70 chunks (12.692572821115485 and
13.309424442335565), the 46-chunk reproduction of 12.471567741961694 with provider code.md5 1eed1752, and s_ρ =
2.9179994230798504 × 10¹⁰ from WP-F1's own cells. The query cells cover D^κ, so the sup is over the right set. The PON
t-level 0.3162 is the evaluator's lookup, not a picked value. C_(0,0), C_(0,0)^h and C_(1,0)(ν) have no producer, as the
report says. The costs and counts in the report agree with the logs.

What does not. Two findings are graded M. **M1**: C_((∞,ϱ),ν) takes k₁ with K_rec^r where the text keeps 𝔨_♯K_rec
(87:8790, 8802–8803, 8558–8559, 6865), a dropped factor of 1.47–1.57 per cell; on WP-F1's own cells s_ρ is low by a
factor of 1.26–1.45 in all seven cells files (p70 at the choice: 3.916 × 10¹⁰, not 2.918 × 10¹⁰), and K_rec^r and k₁ are
labelled PROVED as inputs of a different constant. On cells refined by the corrected constant (Job C, run as the fixed
F1-c under WP-PROV2's drun on my copies) s_ρ is 3.586 × 10¹⁰, 8.7 times the stub. **M2**: the run procedure's F1-b and
F1-c do not run as written against WP-PROV2's `drun.sh` and patched `wpfrun.py` (NAME refused, OUTPUT exists, no
WPF_OUT, no working directory, cinf refuses every s1 file `make-h` writes), and its undo misses writes outside the pass
directory. Beside them, ten m findings, among them **m1**: the Σ^Π share (22 % on 70 chunks against 70 % on 46) is an
artefact: it is exactly the share of cover cells where ϖ′ fell back to the stub, because on store-served cells the
provider meets ϖ′'s lower end −1.5 × 10⁻³²³ and takes a NaN square root, so Σ^Π fails closed there; the report's
explanation (more of ℵ's letters served) is wrong, since the ℵ letters are never served on either store. With the lower
end clamped at 0 (valid, ϖ′ ≥ 0) Σ^Π holds on every cover cell of both stores. No bound is wrong by it, but s_u can only
be chosen on the complete store, under WPPROV_PURE=1, after the frozen provider's owner decides on that clamp. Four n
findings are wording.

The fixed copy corrects every statement, gives the corrected s_ρ values and replaces §7 with the procedure given below.
The fixed code carries each fix with a test that fails on a break of the code it names; the affected selftests and runs
were repeated with it (the sufix, cinf and hook selftests; ksharp.py and cinf.py on all seven of WP-F1's cells files;
the fixed F1-c and F1-b end to end under WP-PROV2's drun on my copies).

## Findings

**M1 (k₁ in C_((∞,ϱ),ν) is formed with K_rec^r, where the text keeps 𝔨_♯K_rec).**
- Where: `S/wpf1/code/cinf.py` lines 16, 29 and 82–85 (`k1_0`), 160 and 168 (`store()` passes K_rec^r = C1G_Pi1L2/C1GL2
  into `k1_0`); `S/wpf1/code/wscan.py` lines 226–228 (the WSCAN_CREF objective does the same); the report's §4.1 row "r
  and ℵ" (it cites lem:tl5-hfr-face 8544–8545) and §4.3's rows "K_rec^r 1.5587 PROVED" and "k₁ 1.843–6.394 PROVED".
- What is wrong: 8544–8545 define the face constant k₁^(j,ν′,r), which belongs to the recovery at the index r. The text
  says where K_rec^r may stand for 𝔨_♯K_rec: "in k₁^D, in k₁^p and in the bounds of the second derivatives that the
  first-order step uses" (8790). It keeps "the constants k₁^(j,·,p) wherever they enter other than through the
  first-order constants, among them the products and the parts with ϱ and η₀ of the bounds at a point" (8802–8803), and
  lem:tl5-hfr-face (c) says the same: "their parts with ϱ(p) and η₀ being unchanged" (8558–8559). C_((∞,ϱ),ν) is the part
  with ϱ of the bound at a point. Its k₁ is therefore k₁^(0,ν,p) = 𝔨_♯K_rec(1 + ν^½𝔷′) + (1 − 𝔰₁^v)⁻¹ν^½𝔯_♯ (6865), with
  α^(0,ν,ℵ) = 0 and K_rec = max(|T|⁻¹, λ_M^(−½)) (4219). The evaluator agrees: `levelM_dz.py` line 855 forms
  KSK = 𝔨_♯·K_rec, line 896 builds K1M from KSK, and K_rec^r (KRR) appears only in the first-order constants (lines
  1019–1021 and 1048–1050). K_rec^r is smaller than 𝔨_♯K_rec by a factor in [√(2/5), 1]; on the evaluator's nodes the
  ratio KSK/KRR lies in [1.4759, 1.5768]. So s_ρ as built can fall below the text's constant, and the labels PROVED on
  K_rec^r and k₁ are attached to the inputs of a different constant. The k₁ row is also a FLOAT labelled PROVED in a
  second way: k₁ carries (1 − 𝔰₁)⁻¹ν^½𝔯_♯ with the dump's 𝔰₁ (FLOAT). Taking 𝔰₁ = 2·10⁻⁴ instead (the h at which
  𝔨_♯ is evaluated, above any 𝔰₁ in view) would make it PROVED outright, and moves k₁ by at most 3.3·10⁻⁵ relative on
  the refined cells; the fixed copy labels the row "PROVED given 𝔰₁ (FLOAT)".
- Measured: `S/rwpf1/code_fix/ksharp.py` on WP-F1's seven cells files (0.9 to 2 CPU-s and about 65 MB each; logs
`S/rwpf1/out/logs/ksharp_*.log`): K_rec^r recomputed with lf3 agrees with the cells' C1G_Pi1L2/C1GL2 to 4 × 10⁻¹⁶
relative, and 𝔨_♯K_rec/K_rec^r lies in [1.4739, 1.5744] (median 1.5205) on the 70-chunk cells at the choice. The fixed
`cinf.py store --ksharp` on the same cells gives s_ρ = **3.91565 × 10¹⁰** (ln 24.3908) at s_u = 0.125, 1.342 times
WP-F1's 2.918 × 10¹⁰ and 9.53 times the stub, and 1.259 to 1.447 times WP-F1's value on the other six files (check 4). k₁
runs over 2.873–8.048, not 1.843–6.394. The maximising cell moves to an unrefined cell, t ∈ [−0.145, −0.023],
σ ∈ [0, 0.25], x ∈ [0.5, 0.75] (C_(1,ϱ)^Π 252.7, k₁ 5.097, 𝔨_♯K_rec 2.4672 against K_rec^r 1.6447), because WP-F1's
refinement was steered by the K_rec^r objective. The sound fallback c(h)K_rec^r gives 4.08103 × 10¹⁰. On cells refined
by the corrected constant (Job C: the fixed wscan's CREF objective with 𝔨_♯K_rec, 16 levels, 844 → 2,636 cells, last
step 0.13 %) the fixed cinf gives s_ρ = **3.58554 × 10¹⁰** (ln 24.3028), 1.229 times WP-F1's value and 8.73 times the
stub, with the same result from the cells' own 𝔨_♯K_rec column and from `ksharp.py` run on them. Its cell is t ∈
[−0.0844, −0.0692], σ ∈ [0.1563, 0.1875], x ∈ [−0.0625, −0.0313], next to WP-F1's, with C_(1,ϱ)^Π 147.9, k₁ 7.974,
𝔨_♯K_rec 2.3719 against K_rec^r 1.5666.
- Fix: `S/rwpf1/code_fix/ksharp.py` produces 𝔨_♯K_rec per cell with PORT-B's own lf3 (u = 1, h = 2·10⁻⁴), checking that
  K_rec^r agrees with the cells file. `code_fix/cinf.py` takes it (`--ksharp`) or falls back to the sound bound
  𝔨_♯K_rec ≤ c(h)·K_rec^r with c(h) = (k_s²/(k_s² − 3k_t²))^½ ≤ √2.5, and labels which one it used. `code_fix/wscan.py`
  uses it in the CREF objective and saves it with the cells. The report's §4.1 and §4.3 are corrected in the fixed copy.
  Graded M: a factor of k₁ is dropped (the brief's own example of grade M), and inputs of the wrong constant are labelled
  PROVED.

**M2 (the run procedure F1-b to F1-c does not run as written, and its undo is wrong).**
- Where: the report's §7, F1-b, F1-c and "Undo".
- What is wrong:
  - F1-b calls `$P/drun.sh $RUN F_k …`. WP-PROV2's `drun.sh` (md5 8343db35) refuses any NAME that is not `pass_K/NAME`
    (exit 8, nothing run). It also refuses an OUTPUT that already exists, and `S/wpprov2/prov_p1A2/cons/wpf/out/
    wpfrun_s1_A.json` exists, so with P = prov_p1A2 the step stops twice.
  - F1-b sets no `WPF_OUT`. WP-PROV2's patched `wpfrun.py` (md5 903f8356, line 37) then writes into `$P/cons/wpf/out`,
    the provider's own tree, not the pass directory that WP-PROV2's step 5 uses (`WPF_OUT=$O/F`).
  - F1-b has no `cd $P/cons/wpf`. `sufix_run.py` resolves `wpfrun.py` against the caller's directory, and neither
    `drun.sh` nor `job.sh` changes it.
  - F1-c's `cinf.py store … --s1-file $P/out/pass_k/s1.json` always refuses with the s1 file the preconditions make.
    `s1file.make_h` writes `store` as a dict `{digest: …}` (`s1file.py` lines 119–120), and `cinf.py` compares it with a
    string (`assert d['store'] == meta['store_digest']['digest']`), so the assertion fails whenever both are present.
  - "Undo: delete S/wpf1/out/pass_k. Nothing else is written" is false. Also written: job1's logs under
    `S/wpf1/out/logs/` (overwritten without a check), drun's digests and before/after files under `$P/out/` and its log
    under `$P/logs/`, F's three outputs under `$P/cons/wpf/out` (the .log is appended to), and, if a dump brings new
    (𝔶₀, 𝔶₁), `$P/cons/wpf/pb/ce0_cache.json` (`pb/cs.py` line 61), which is in another agent's directory when P is
    WP-PROV2's copy.
- Fix: the procedure section of this review gives the procedure to use, aligned with WP-PROV2's step 5 (`cd
  $P/cons/wpf`, NAME `pass_k/F`, `WPF_OUT=$O/F`, an absolute path to `wpfrun.py`), with the fixed `cinf.py` (it reads
  the digest from the dict and refuses a missing one), and with the complete list of writes and the undo. Graded M
  because the brief asks whether the procedure is safe and the report states that it writes nothing outside its pass
  directory.

**m1 (Σ^Π: the 22 % on 70 chunks against 70 % on 46 is the stub share of ϖ′, and the report's reason is wrong).**
- Where: the report's §3.2 (lines 95–96) and §9 (lines 419–420); the mechanism is in the frozen provider,
  `cons/wpf/wpfrun.py` `EntryAleph._bo_lo` (S/prov_p1A, about line 207; WP-PROV2's copy lines 221–226, the same code) and
  `prov/adapters.py` line 165.
- What is wrong: the report says that with 70 chunks the provider serves more of ℵ's letters from the store. WP-F1's own
  accounting files say otherwise: alphaA, aA1 and aA7 fall back to the stub on all 24,928 cover cells on both stores
  (`wscan_p70_acct.json`, `wscan_c46_acct.json`); only ϖ′ is served, on 19,447 cells of the 70 chunks and 7,480 of the
  copy. Σ^Π is proved exactly where ϖ′ fell back. On the 70 chunks my rerun's cross-tabulation of inL against "ϖ′ from
  the stub" has 5,481 cells true–true and 19,447 false–false and no others (Job A); on the copy 17,448 true–true and
  7,480 false–false and no others (Job B). On every store-served cell ϖ′'s lower end is −1.5 × 10⁻³²³, the store's 0
  rounded outward twice by `adapters.py`; `_bo_lo` takes √(2ϖ′_lo), which is NaN, so bo_lo is NaN and bP_up ≤ bo_lo is
  false: Σ^Π fails closed. On stub cells the lower end is a node value (FLOAT, positive) and Σ^Π holds on every one of
  them. So 22.0 % and 70.0 % are the stub shares of ϖ′ (5,481 and 17,448 of 24,928), not a property of the background.
- What follows: no bound is wrong (it fails closed). But (a) the move of W's minimum from 4 to 0.125 between the stores
  follows the store's coverage of ϖ′, not the background; (b) under WPPROV_PURE=1 on the complete store nothing falls
  back, Σ^Π holds on no cell, s_Π² is max(d_γ, d_γ¹)² everywhere, and the scan measures that; (c) clamping the lower end
  at 0 is valid, since ϖ′ = 6ρ₁′² + 36ρ₂′² ≥ 0 (`wpf.varpip`, 87:6523); with it, Σ^Π holds on every one of the 24,928
  cover cells on both stores (Jobs B and C: 100 % against 70.0 % and 22.0 % unclamped). So s_u can be chosen only on the
  complete store, under PURE, with the provider code F will use, after the provider's owner has decided on the clamp; a
  choice made on a hybrid store measures the stub's share.
- Fix: the fixed copy's §0, §3.2 and §9 say this. The fixed `choose` refuses a scan whose letters were not all read from
  the store (unless `--allow-hybrid`, for measurements). The clamp (in `_bo_lo`, `vp_lo = max(vp_lo, 0)` with 87:6523
  cited) belongs to the frozen provider's owner, not to WP-F1, and is not in my code fixes. Graded m: a wrong statement
  of fact behind the choice, with no bound wrong.

**m2 (a relative WSCAN_OUT is written inside the provider).** `wscan.py` line 37 takes WSCAN_OUT as given. `main()`
creates the directory and opens the log before `os.chdir(WR.PB)`, and writes the jsonl, the cells npz and su_choice
after it, so a relative path splits the outputs between the caller's directory and the provider's `pb/`. The report's
commands write `S/wpf1/out/pass_k` as shorthand. Fix: `code_fix/wscan.py` makes OUTD absolute at import.

**m3 (sufix: the selftest does not test the outward rounding, and failure exits 0).** Removing the outward steps from
`cell_range` (`S/rwpf1/breaks/b1/sufix.py`, md5 0800832d) leaves the original selftest at PASS, and `sufix.py selftest`
exits 0 when `pass` is false. The rounding itself holds: held against exact rationals on 3,000 cells for both b > a and
b < a, the original rounding has no failure (`breaks/fb3`). Fix: `code_fix/sufix.py` adds that exact check
(`rounding_exact_bad`, `rounding_ok`), which catches removing all the steps (596 and 626 failing cells, `breaks/fb1`)
and removing the step on f only (1 and 26, `breaks/fb2`), and exits 1 on failure. It also uses an absolute final step,
16u·max(a, b), which covers the cancellation in a + (b − a)m without relying on the steps on d.

**m4 (cinf: the selftest does not test `face_int` or `store()`).** Dropping sup R³ from `face_int`
(`S/rwpf1/brk_c1/cinf.py`) or halving K_rec^r in `store()` (`brk_c2/cinf.py`) leaves the original selftest at PASS. The
first break moves s_ρ on WP-F1's own cells from 2.918·10¹⁰ to 7.94·10⁸. The fifth negative control (1/(1 − 𝔵^z)
dropped) checks only that the result is smaller; it does catch the drop. k₁ is never held against the evaluator's K1M.
Fix: `code_fix/cinf.py` adds `face_int` against exact rationals with a bracket on π², `store()` on a synthetic cells
file with and without `--ksharp`, the fallback factor against the dump's KSK/KRR, the dict digest, and a refusal of a
ksharp file made for other cells. Each of four breaks of the fixed file (`brkf_f1` to `brkf_f4`) is caught.

**m5 (the hook: class-wide, captured once, not removed, not verified).** `sufix.install` patches `portrun.EntryPi3`
itself, so every instance and subclass in the process takes the choice (W-L2's `EntryW` inherits `_u1` through
`wpfrun.EntryAleph`). `_ORIG` is captured at the first install with no check that the methods are PORT-B's; `wscan.py`
never uninstalls and has no try/finally; `sufix_run.py` does not check that the run took the choice, and its output JSON
does not carry the choice's sha256 (only the log does), so a drun digest of the output does not bind the choice. Fix:
`code_fix/sufix.py` keeps the originals per module, refuses a foreign patch or a subclass that overrides a hook point,
and adds `installed` (a context manager); `code_fix/wscan.py` uninstalls in a finally; `code_fix/sufix_run.py` counts
the hook's calls, checks the output's su2, and writes the choice, its sha256 and the code md5s into the output JSON
before drun hashes it. `code_fix/test_hooks.py` tests all of this on fakes (12 checks, PASS).

**m6 (W-L2 is not hooked, and the procedure does not say so).** `sufix_run.py` loads its target under the module name
`wpfrun`; W-L2's `wdrun2.py` imports `wpfrun` itself, so it cannot be run this way. WP-PROV2's step 5b runs W-L2 with its
own scan. H takes W from F only (`--F`, step 7), so W-L2's W is a check, made at its own s_u, and must not be combined
with constants at the frozen choice. Fix: `code_fix/sufix_run.py` refuses any script other than `wpfrun.py` (rc 4), and
the procedure below says W-L2 is check-only.

**m7 (`choose` does not check what the report says it checks).** The report says `choose` refuses lines that lack
D_k, 𝔰₁^Ξ or one set of provider md5s. It checks only that the lines agree with one another: it does not hold them
against D_k or 𝔰₁^Ξ, and it does not check that the scan read the store's letters (WPPROV_PURE=1), that the store
digest has no incomplete files, or that the candidates are exactly 2⁻⁶ … 2¹². The choice file records no code md5s and
names the scan by a relative path. Fix: `code_fix/sufix.py choose` refuses each of these (`--allow-hybrid` for
measurements), and records the md5s of wscan, sufix and storeprov; `code_fix/wscan.py` writes each letter's status into
the jsonl.

**m8 (`sufix.write` takes any path).** It writes PATH.sha256 beside whatever it is given; a test call with /dev/null
wrote `/dev/null.sha256`. No program of WP-F1 writes under `S/wpdp/runs/p1A`: the store is opened for reading only
(`storeprov.py`, `rundigest.py` without `--out`), and every write goes to WSCAN_OUT, a `--out` path, OUT/WPF_OUT, the
provider's `pb/ce0_cache.json` or WPPROV_ACCT, so a write into the store needs one of those set to a path in it. Fix:
`code_fix/sufix.py write` refuses an existing target or .sha256 and a path whose directory does not exist, and writes
through a temporary name and a rename.

**m9 (code versions).** The two scans ran with `sufix.py` md5 a6202297 (the logs say so); the file was edited at 03:52 to
add `choose` and is now 3e7c90d4, the md5 in the report's table, and the version that ran is not kept. Fix: say so in
§1 (fixed copy).

**m10 (cinf's inputs and labels).** 𝔵^z is taken from H's argv (x_z = 0.2), which is an upper bound by construction and
should be labelled as such; the meta's fx is preferred over the dump's x_fx without saying which was used; the fallback
table path is hard-coded as HERE/../prov_p1A. Fix: `code_fix/cinf.py` labels the fx source and the x_z source.

**n1 (the argument for the least of finitely many).** §3.4 says "every constant gives a valid W for its own fixed 𝔲₁, so
the least of finitely many is a valid bound". That is right (lem:tl5-hfxi-choices, 10307–10319: the hypotheses are
continuity and positivity of a function fixed before the constants are evaluated), but it should add that the one
chosen function is then used for the whole chain: W, C₁^Π, krec, C_(1,ϱ)^Π and so s_ρ, and G.

**n2.** §2 says the sufix selftest uses "20,000 random points per cell". It uses 20,000 cells, with 16 random points and
the 8 corners in each.

**n3.** F1-b omits WPPROV_CASE; it defaults to 1A.

**n4.** The PON t-level 0.31623 is the evaluator's lookup, not a picked value: TLEV is the grid exp(linspace(log 10⁻³,
log 10⁴, 57)), and q₃𝔗_ν = 0.24803 rounds up to its next point, 10^(−½).

## Checks

### 1. The choice of s_u (check 1)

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

### 2. sufix.py (check 2)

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

### 3. wscan.py and the reruns (check 3)

I read `wscan.py` in full against the frozen `wpfrun.py` main (its query loop is that main's lines 313–352, line for
line), PORT-B's `portrun.py` and `sufix.py`. The build forms the cover and the background before either scan; each
candidate then re-forms the ported tables from su2 and queries W. All four reruns used my own verified copies of the
chunks (`S/rwpf1/store/p70`, 75 files, rundigest 58ae48a0…; `S/rwpf1/store/p46`, 49 files, rundigest 344387bc…, every
chunk equal to its .sha256) and my copies of the providers, through `S/rwpf1/code/rwscan_diag.py`, which runs the
script under test and saves the per-cell terms of Σ^Π.

| run | code | result | cost |
|---|---|---|---|
| Job A: 70 chunks, s_u = 0.125 and 4 | WP-F1's wscan.py (39e1771d), frozen provider | log10 W = **12.692572821115485** and **13.309424442335565**, equal bit for bit to WP-F1's lines; inL 0.21987 at both | 217 CPU-s (build 204), 451 MB |
| Job B: 46 chunks, PORT-B's own scan (auto) | WP-F1's wscan.py, frozen provider (code.md5 1eed1752 checked) | log10 W = **12.471567741961694**, equal bit for bit to WP-F1's and to A46 (the adopted 12.471568), with code.md5 1eed1752 printed in the log; inL 0.6999 | 215 CPU-s (build 209), 448 MB |
| Job C: 70 chunks, the frozen choice 0.125, CREF 16, under WP-PROV2's drun | fixed wscan.py, WP-PROV2's provider copy (wpfrun 903f8356) | drun rc 0, `moved: false`, before = after = 58ae48a0…, output sha256 122c91e9…; log10 W at the choice **12.692572821115485**, equal bit for bit to Job A and WP-F1 (so WP-PROV2's patches leave W unchanged); 2,636 cells with 𝔨_♯K_rec and the choice's sha256; s_ρ 3.58554 × 10¹⁰ by the fixed cinf | 218 CPU-s (build 206), 452 MB |
| Job D: F1-b, F's main with the choice, under WP-PROV2's drun | fixed sufix_run.py, WP-PROV2's patched wpfrun | drun rc 0, `moved: false`, output sha256 7f88fade… (it covers the sufix record); su2 0.125, choice sha256 31ea16ad… and one hook call recorded in the output; log10 W[entry_txtPi1L2] **12.692572821115485**, bit for bit; the old F outputs in the provider tree and `ce0_cache.json` unchanged | 222.6 CPU-s, 437 MB |

The Σ^Π figure is an artefact of the partial store (m1): 22 % and 70 % are the shares of cover cells where ϖ′ fell back
to the stub. For when s_u can be chosen this means: on the complete store, under WPPROV_PURE=1, with the provider code F
uses, after the clamp is decided. A choice made today measures the store's coverage.

### 4. cinf.py against the text (check 4)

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
  ratio is rounded up; it is PROVED as a bound on K_rec^r, which is the wrong quantity here (M1). The k₁ row is labelled
  PROVED although k₁ carries the dump's 𝔰₁ (FLOAT), which can move it by at most 3.3·10⁻⁵ (M1). No other FLOAT is
  labelled PROVED.
- Reproduction: the original `cinf.py store` on WP-F1's p70 auto cells gives s_ρ = 29,179,994,230.798504, equal bit for
  bit to WP-F1's `cinf_p70_auto.json`, every array of the npz equal (`S/rwpf1/out/cinf_p70_auto_repro.*`).

**The 7.1× gap to the stub, and whether it can be closed.** With the text's k₁ the gap is 8.7 times on the cells refined
by the corrected constant (Job C) and 9.5 times on WP-F1's cells. It cannot be closed soundly today. At s_ρ's refined
cell C_(1,ϱ)^Π is 4.1 times the evaluator's largest node value of the same term (147.9 against t·C1rx_ = 36.4) and k₁
1.9 times its largest (7.97 against 4.24). The excess comes from (i) the decoupled bound: the global sup of q₁ (FLOAT;
no program writes 𝔔_CJ or q₁ on the store) and the global sup R³ with the factor 2π²(b − ½), in place of the evaluator's
joint face maximum; (ii) boxes in place of nodes, with z′ a box maximum. Sound ways to narrow it, with their costs: (a)
an upper end of R per cover cell in place of sup R³ (PORT-B forms S['R'] in `_face_terms` and keeps only R⁻³'s upper
end; a change in its owner's code, then one build, about 170–180 CPU-s); (b) more refinement by the corrected objective
(Job C's 16 levels brought s_ρ from 6.245 × 10¹⁰ to 3.586 × 10¹⁰, the last level moving it 0.13 %, inside one build of
about 210 CPU-s; more levels gain little); (c) q₁ per cell, which needs a producer of 𝔔_CJ or q₁ on the store (a new
program and its review; the largest item). What cannot be done soundly is to take node values for box sups, or K_rec^r
for 𝔨_♯K_rec. The stub is FLOAT, so the ratio is not a measurement in either direction.

### 5. Selftests and negative controls (check 5)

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

### 6. s_η0 (check 6)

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

### 7. Hazards (check 7)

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

### 8. The run procedure (check 8)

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

### 9. The report's statements of fact (check 9)

Checked against the files: every md5 in §1's table (code.md5 and out.md5 pass, `cc6226d1` for su_choice.json, sha256
75806bf7…); the store copies (sha256 of every chunk; chunks 0–69 equal to p1A's own .sha256; rundigest 58ae48a0… over
75 files for p70 and 344387bc… over 49 for the 46-chunk copy, recomputed on my copies); the scan table (every log10 W
equals the jsonl and the logs); the costs (284 CPU-s with a 163 s build, 300 with 171, 211 for sufix_run with wall
1,765 s, selftests 0.3 and 0.8 CPU-s; VmHWM 439, 440, 412 MB); the cell counts (1,740 refined at p70 auto, 848 at c46);
s_ρ 2.918·10¹⁰ (reproduced bit for bit); the stub values 4.109·10⁹ and 3.328·10⁸ (the selftest reproduces them). Wrong
or incomplete: the sufix md5 the scans ran with (m9); "20,000 random points per cell" (n2); `choose`'s checks (m7);
the undo (M2); Σ^Π (m1).

## The run procedure the coordinator should use

This replaces the report's §7. It runs inside WP-PROV2's run plan (`notes/reports/WP-PROV2.md` §10): F1-a comes after
its step 2c and before step 5, F1-b replaces step 5's command, F1-c comes after step 5, and F1-d is steps 6–9 with the
bindings below. Names: RUN = S/wpdp/runs/p1A; P = the provider copy step 5 uses (S/wpprov2/prov_p1A2); O = $P/out/pass_k
(absolute); C = a frozen copy of `S/rwpf1/code_fix/` (its md5s are in the review's Files section and in the fixed copy's
§1; check them before starting). Every heavy step goes through `$P/drun.sh`, so each one has the store's digest before
and after it, its exit status and its output's sha256, and each refuses to overwrite. One job at a time, `free -m` above
4,000 MB, timeouts under 100 minutes. Nothing is written under RUN; drun's `moved: false` checks that for every step.

**Preconditions** (WP-PROV2's run plan, `notes/reports/WP-PROV2.md` §10, steps I, 0, 1a, 1, 2, 2b and 2c):
1. Step I: `cd $P && md5sum -c code.md5` passes, and code.md5's own md5 is 50e9f35fe28499eefe4fb4110c11c690 (WP-PROV2's
   §11). It lists `cons/wpf/wpfrun.py` 903f8356 and `drun.sh` 8343db35, the versions this procedure was checked against.
   (My copy, taken before WP-PROV2 regenerated the list, agrees with it on every file but one new test file.)
2. Step 0's selftests pass; step 1a has made `$O` (it must not have existed) and precheck says READY.
3. Step 1: `rundigest.py $RUN --out $O/digest.json` gives D_k, with `incomplete` empty.
4. Step 2b: `$O/s1.json` and its .sha256 exist, made by WP-PROV2's step 2b command (`s1file.py make-h … --store-digest
   D_k -- 0.2 K3 0.0003 0.001875 0.00022499683598199398 6`), and `s1file.py show` loads it.
5. Step 2c: the dumps at 𝔰₁^Ξ exist (not produced yet, WP-PROV2 §12). Until they do, cinf's `--dump` is the WPF dump and
   its labels say so.
6. Record the md5 of `$P/cons/wpf/pb/ce0_cache.json` (a cache PORT-B writes when it meets new (𝔶₀, 𝔶₁)).
7. Σ^Π (m1): on store-served cells the provider's `_bo_lo` meets ϖ′'s lower end −1.5 × 10⁻³²³ and fails closed, so under
   WPPROV_PURE=1 on the complete store Σ^Π holds on no cell. The owner of the frozen provider decides whether to clamp
   ϖ′'s lower end at 0 (valid, 87:6523) before F1-a; the choice of s_u is made after that decision and with the code
   that F uses, never before.
8. None of the log names below exists in `$P/logs/` (job.sh overwrites a log; drun refuses an existing one).

**F1-a. The scan** (once per pass, before any constant; about 310 CPU-s, 440 MB):

    cd $C
    $P/drun.sh $RUN pass_k/F1a $O/F1a/wscan_scan_k.jsonl pass_k_F1a.log 5400 env WPF1_PROV=$P WPPROV_PATH=$P/prov \
      WPPROV_STORE=$RUN WPPROV_PURE=1 WPPROV_CASE=1A WPPROV_S1=$O/s1.json WPPROV_ACCT=$O/F1a/acct.json \
      WSCAN_OUT=$O/F1a WSCAN_SAVE=none python3 $C/wscan.py scan_k
    python3 $C/sufix.py choose $O/F1a/wscan_scan_k.jsonl $O/F1a/su_choice.json pass_k

- `choose` refuses unless the 19 constants are exactly 2⁻⁶ … 2¹², all lines agree on store digest, s1 and code md5s,
  the store digest has no incomplete file, and every ℵ letter was read from the store (status PROVED, i.e.
  WPPROV_PURE=1). It prints SHA_u and exits 0.
- Check by hand: drun rc 0, `moved: false`, before = D_k; every line's `store_digest.digest` = D_k and `s1_used` names
  $O/s1.json with its sha256; acct.json has `fell_back` empty and no refusals. Record SHA_u.
- Untested so far: the WPPROV_S1 path through wscan (WP-PROV2's s1 hook, reached by `wpfrun.CASE`) has been run neither
  by WP-F1 nor by me, since no s1 file exists for the copies. On the first pass check that the log prints
  `s1 used: … from $O/s1.json`. If the least W lies at an end of the grid the choice is still valid; widening the grid
  is a later pass's decision, and `choose` refuses any other grid.
- Writes: $O/F1a/ (jsonl, log, acct.json, su_choice.json and .sha256), $O/F1a.{before,after,digests}.json,
  $P/logs/pass_k_F1a.log.

**F1-b. F with the frozen choice** (replaces step 5's command; about 215 CPU-s):

    cd $P/cons/wpf
    $P/drun.sh $RUN pass_k/F $O/F/wpfrun_s1_A.json pass_k_F.log 5400 env WPF_OUT=$O/F WPPROV_STORE=$RUN \
      WPPROV_CASE=1A WPPROV_PURE=1 WPPROV_ACCT=$O/F/acct.json WPPROV_S1=$O/s1.json \
      python3 $C/sufix_run.py $O/F1a/su_choice.json SHA_u $P/cons/wpf/wpfrun.py 1 A

- Checks: drun rc 0, `moved: false`, before = D_k; the output's `su2` is the choice and its `sufix.choice_sha256` is
  SHA_u (sufix_run refuses otherwise, rc 6); log10 W[entry_txtPi1L2] equals the F1-a line for that s_u bit for bit;
  acct.json `fell_back` empty.
- Writes: $O/F/ (wpfrun_s1_A.json, .log, _cells.npz, acct.json), $O/F.{before,after,digests}.json,
  $P/logs/pass_k_F.log. drun's output_sha256 now covers the choice.

**F1-c. The C_∞ cells and s_ρ** (about 200 CPU-s for the cells with 16 refinement levels, under 2 CPU-s for cinf):

    cd $C
    $P/drun.sh $RUN pass_k/F1c $O/F1c/wscan_cells_k_choice_cells.npz pass_k_F1c.log 5400 env WPF1_PROV=$P \
      WPPROV_PATH=$P/prov WPPROV_STORE=$RUN WPPROV_PURE=1 WPPROV_CASE=1A WPPROV_S1=$O/s1.json \
      WPPROV_ACCT=$O/F1c/acct.json WSCAN_OUT=$O/F1c WSCAN_CANDS=choice WSCAN_CHOICE=$O/F1a/su_choice.json \
      WSCAN_CHOICE_SHA=SHA_u WSCAN_SAVE=choice WSCAN_CREF=16 python3 $C/wscan.py cells_k
    $P/job.sh pass_k_ksharp.log 3000 env WPF1_PROV=$P python3 $C/ksharp.py \
      $O/F1c/wscan_cells_k_choice_cells.npz $O/F1c/ksharp_k.npz
    $P/job.sh pass_k_cinf.log 600 python3 $C/cinf.py store $O/F1c/wscan_cells_k_choice_cells.npz $O/F1c/cinf_k \
      --s1-file $O/s1.json --dump <the dump at 𝔰₁^Ξ> --ksharp $O/F1c/ksharp_k.npz
    $P/job.sh pass_k_cinf_selftest.log 300 env CINF_TMP=$O/F1c python3 $C/cinf.py --selftest

- ksharp.py and cinf.py refuse an existing output (ksharp with rc 8, cinf with an error), so a rerun needs pass k+1.
- Tested end to end on my copies (Job C: the 70-chunk copy, P = my copy of WP-PROV2's provider, hybrid because PURE
  cannot run on a partial store): drun rc 0, `moved: false`, W at the choice equal to F's bit for bit, 2,636 cells with
  𝔨_♯K_rec and the choice's sha256, ksharp 1.4 CPU-s, cinf 0.4 CPU-s, s_ρ 3.58554 × 10¹⁰.
- Checks: drun rc 0, `moved: false`; cells_k's W equals F's bit for bit; ksharp exits 0 (K_rec^r agrees with the cells,
  𝔨_♯K_rec ≥ K_rec^r, all finite); cinf exits 0, its label names the ksharp file as the source of 𝔨_♯K_rec (not the
  fallback), and it has checked the s1 file's sha256, value and store digest against the cells' meta; its `su_spec` names
  su_choice.json with SHA_u; s_ρ finite; the selftest passes. Record the md5s of cinf_k.npz and cinf_k.json.
- Writes: $O/F1c/ (cells npz, jsonl, log, acct.json, ksharp_k.npz, cinf_k.npz, cinf_k.json),
  $O/F1c.{before,after,digests}.json, $P/logs/pass_k_{F1c,ksharp,cinf,cinf_selftest}.log.

**F1-d. The consumers.**
- H takes W from F's digests (`--F $O/F.digests.json`, step 7) and s_ρ from $O/F1c/cinf_k.json. s_η0 stays the case
  file's (no producer).
- G reads $O/F1c/cinf_k.npz (C1rho_mu, k2z; and C_((∞,ϱ),ν) if it uses it) and su_choice.json by SHA_u.
- G's and H's outputs record SHA_u and the md5 of cinf_k.npz beside D_k.
- W-L2 (step 5b) runs at its own s_u (PORT-B's scan inside wdrun2); sufix_run cannot hook it. Its W is a check: report
  it with its s_u, and never combine it with constants at the chosen s_u.
- If the digest moves between F1-a and step 9, the pass is repeated from step 1.

**Undo** (everything the pass wrote, and nothing else): `rm -r $O/F1a $O/F $O/F1c`, `rm $O/F1a.*.json $O/F.*.json
$O/F1c.*.json`, `rm $P/logs/pass_k_F1a.log $P/logs/pass_k_F.log $P/logs/pass_k_F1c.log $P/logs/pass_k_ksharp.log
$P/logs/pass_k_cinf.log $P/logs/pass_k_cinf_selftest.log`; if the md5 of `$P/cons/wpf/pb/ce0_cache.json` changed,
say so (it only gained keys; it is not in code.md5).

## Costs

CPU-s are user + sys of the job's children at nice 19 (cpurun), VmHWM their peak RSS. All jobs ran one at a time with
`free -m` above 4,000 MB.

| job | CPU-s | VmHWM | wall |
|---|---|---|---|
| Job A: WP-F1's wscan, 70 chunks, s_u = 0.125 and 4, with diagnostics | 217.6 (build 204) | 451 MB | 1,749 s |
| Job B: WP-F1's wscan, 46 chunks, auto, with diagnostics | 215.8 (build 209) | 448 MB | 1,527 s |
| Job C: fixed F1-c (fixed wscan, choice, CREF 16) under WP-PROV2's drun | 218.3 (build 206) | 452 MB | 1,656 s |
| Job D: fixed F1-b (fixed sufix_run, WP-PROV2's wpfrun) under drun | 222.6 | 437 MB | 1,505 s |
| ksharp.py, eight cells files | 0.6–1.4 each | 61–72 MB | 4–11 s |
| cinf.py store (original reproduction, fixed on seven files, fallback, Job C twice, recheck) | 0.4–0.6 each | 112–130 MB | 2–5 s |
| selftests (sufix and cinf, original and fixed) and the breaks | 0.1–1.9 each | 31–136 MB | 1–17 s |

In all 42 logged jobs, 907 CPU-s (0.25 CPU-hours), plus the sub-second break checks run without the wrapper. My files
take 30 MB.

## Files

Under S/rwpf1/ unless a path says otherwise.

| file | md5 | what |
|---|---|---|
| WP-F1.fixed.md | d85c78db0b4b01f254459b046c1d88a6 | the fixed copy of the report |
| code_fix/cinf.py | 890ad5f70a195f23b368d5346a67d24c | fixed cinf |
| code_fix/ksharp.py | 77d14aa3b7f514e109d91331cdd1184e | new: 𝔨_♯K_rec per cell |
| code_fix/sufix.py | 1e28e98a1c9f49a634948463b029c1dc | fixed sufix |
| code_fix/sufix_run.py | b0af96d8901579748bad10b38d71e315 | fixed sufix_run |
| code_fix/wscan.py | 09ebb797ddb03202741eeba33bce4d3c | fixed wscan |
| code_fix/test_hooks.py | 68a2d2362a4877619e0e873fd74eff0a | tests of the hook fixes |
| code/rwscan_diag.py | a44cea2becd042c80e5a569e3ea9d0ae | runs a wscan with the Σ^Π diagnostics (v2, clamp measured) |
| code/rjob.sh | 55f1b0e024ee8aad33fa62db577076e6 | my job wrapper (refuses an existing log) |
| code/jobA.sh | 7c3ab390ae93d2f6765f96abff539377 | Job A |
| code/jobB.sh | 53a04e45829dd9fd2c26ff4a3f131bb4 | Job B |
| code/jobC.sh | 73ade96e8d812b9e1aaf0b58a98f5bbe | Job C (fixed F1-c under drun) |
| code/jobD.sh | 3ac2fed134c487f11bf62a35b89a1dc9 | Job D (fixed F1-b under drun) |
| breaks/b1/sufix.py | 0800832d64ba309954111c22caa7759c | break: outward steps removed (original selftest passes) |
| breaks/b2/sufix.py | 95e5600fec06a188cb4dab88c36894e4 | break: d_max from the gap (caught) |
| breaks/fb1/sufix.py | 5c186e2a9420dbc682b5e82aa653cf4d | fixed selftest, all steps removed (caught) |
| breaks/fb2/sufix.py | d76961cba76a31d33a4b289a59876634 | fixed selftest, step on f removed (caught) |
| breaks/fb3/sufix.py | 4014cdbdb3f61f34551c744576b7bc42 | fixed selftest with the original rounding (passes: the rounding holds) |
| brk_c1/cinf.py | 5162fd0c7b1e36773f7f26516153d98f | break: sup R³ dropped from face_int (original selftest passes) |
| brk_c2/cinf.py | cc0b907fd60d5e1a59121e69570f9584 | break: K_rec^r halved in store() (original selftest passes) |
| brkf_f1/cinf.py | 0c4ac4ccdc9025d36f6aa91db848df02 | break of the fixed cinf: face_int without R³ (caught) |
| brkf_f2/cinf.py | d62f2f2fdb19d53369c741720cc8ad09 | break of the fixed cinf: K halved (caught) |
| brkf_f3/cinf.py | 31af3b7b6f64210ba3c07af4e2995e2e | break of the fixed cinf: K_rec^r for 𝔨_♯K_rec (caught) |
| brkf_f4/cinf.py | 90e10ba363d6501097e9086b75db4c7b | break of the fixed cinf: digest compared as a dict (caught) |
| out/p70/wscan_p70r.jsonl | 9df5c273ef2318f65e1eb7f3bae2ff03 | Job A lines |
| out/p70/diag_p70.npz | 811f68a77bb116abfc748c61c3344bac | Job A diagnostics |
| out/p46/wscan_p46r.jsonl | 8cf31a6ceef2daa3231950f392277f5b | Job B line |
| out/p46/diag_p46.npz | 7630d0c8b5be00ad376ce03b60276e03 | Job B diagnostics (with the clamp) |
| prov_p1A2/out/pass_1/F1a/su_choice.json | cf89f3e8de00b343e417e57e48755363 | the choice used by Jobs C and D (fixed choose --allow-hybrid on WP-F1's p70 scan; sha256 31ea16ad…) |
| prov_p1A2/out/pass_1/F1c.digests.json | 142c1b3b9806c9de563ffd1f9ccc57ac | Job C drun record |
| prov_p1A2/out/pass_1/F1c/wscan_cells_1_choice_cells.npz | 40bd756f9e5dbd6f902225693018abde | Job C cells (2,636) |
| prov_p1A2/out/pass_1/F1c/diag_p70_P2.npz | c82dcafce3e549558b211e6b82dadb65 | Job C diagnostics (with the clamp) |
| prov_p1A2/out/pass_1/F.digests.json | 306eb3c727ca8e442029fe092cd1c698 | Job D drun record |
| prov_p1A2/out/pass_1/F/wpfrun_s1_A.json | 8de9147bd38c069da0fd6761f8b8bc3e | Job D output (F with the choice) |
| out/ksharp_jobC.npz | 88f3bb0817db5d2d34d24bfd3e4bcaf2 | 𝔨_♯K_rec on Job C cells |
| out/cinf_jobC_ksharp.json | a867f0f52cb6658090a6c224c0bd442e | s_ρ on Job C cells |
| out/cinf_jobC_ksharp.npz | 4877bbbd3eeff57dc4b794286e920e16 | interface file for G, Job C cells |
| out/cinf_p70_auto_fix2.json | b5e8eb426305c14edb633e890b6649b1 | s_ρ on WP-F1's p70 cells, fixed cinf |
| out/cinf_p70_auto_fix2.npz | 2b51dadd51f26d9dd9dbb9b8b09ede51 | same, npz |
| out/cinf_p70_auto_fallback.json | 3181bf785f5331ef73a0c893b4f42dae | fallback c(h)K_rec^r |
| out/cinf_p70_auto_repro.json | 2f22b0f9ac3d7148509a6bffd2f56ef0 | original cinf on WP-F1's cells (reproduces 2.918e10) |
| out/cinf_p70_2_fix.json | 8fb31b06987805c817b2d83ac426968b | fixed s_ρ, p70 s_u = 2 |
| out/cinf_p70_4_fix.json | 47b953f002075663d49712a4d293e378 | fixed s_ρ, p70 s_u = 4 |
| out/cinf_p70_seam_fix.json | 15b946491fdb3594ade4f3e53265c893 | fixed s_ρ, p70 seam |
| out/cinf_c46_auto_fix.json | e611f74d7189bc6060886e1bfb27b0a5 | fixed s_ρ, c46 auto |
| out/cinf_c46_2_fix.json | 3d827e2f0d0194de8ffa869eb288dbb8 | fixed s_ρ, c46 s_u = 2 |
| out/cinf_c46_seam_fix.json | 0a7a90e3bf8632471f4ebf14869a40d7 | fixed s_ρ, c46 seam |
| out/logs/cinf_fix_selftest4.log | eda8f122d894ca08498592231484ee46 | fixed cinf selftest (current code) |
| out/logs/sufix_fix_selftest2.log | 25e8db890a62f6beff62277b1c1ffe43 | fixed sufix selftest |
| out/logs/test_hooks.log | 042b265d70770aea2e7748bf871ae22f | hook tests |
| mkfixed.py | 0d8a96f26ebbde5ca6dfdaacb3612322 | makes the fixed copy (line edits checked against the original) |
| mkvals.py | cf2cf74ab409e17ab903e8af826b7b17 | values for mkfixed |
| mkreview.py | e8fca0cd1acb28dabd9dc2047bdd87f4 | assembles this review |
| mktail.py | c646712da845868c2c529f81fb97d7ae | this section |
| NOTES.md | not pinned (I keep writing it) | resume notes |
