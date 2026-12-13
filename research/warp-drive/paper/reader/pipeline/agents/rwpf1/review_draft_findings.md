## Findings

**M1 (k₁ in C_((∞,ϱ),ν) is formed with K_rec^r, where the text keeps 𝔨_♯K_rec).**
- Where: `S/wpf1/code/cinf.py` lines 16, 29 and 82–85 (`k1_0`), 160 and 168 (`store()` passes K_rec^r = C1G_Pi1L2/C1GL2 into
  `k1_0`); `S/wpf1/code/wscan.py` lines 226–228 (the WSCAN_CREF objective does the same); the report's §4.1 row "r and ℵ"
  (it cites lem:tl5-hfr-face 8544–8545) and §4.3's rows "K_rec^r 1.5587 PROVED" and "k₁ 1.843–6.394 PROVED".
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
- Measured: ⟨KSHARP⟩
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
- Fix: the procedure section of this review gives the procedure to use, aligned with WP-PROV2's step 5 (`cd $P/cons/wpf`, NAME
  `pass_k/F`, `WPF_OUT=$O/F`, an absolute path to `wpfrun.py`), with the fixed `cinf.py` (it reads the digest from the
  dict and refuses a missing one), and with the complete list of writes and the undo. Graded M because the brief asks
  whether the procedure is safe and the report states that it writes nothing outside its pass directory.

**m1 (Σ^Π: the 70 % on the 46-chunk copy is not comparable with the 22 % on the 70 chunks).** ⟨SIGMA⟩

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
