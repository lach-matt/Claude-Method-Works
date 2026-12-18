# WP-F1: the scale s_u of 𝔲₁ for F, and the row constants s_ρ and s_η0, case (1, D_A)

Builder WP-F1, 2026-12-13 (times UTC, from `date -u`). S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Work directory S/wpf1/;
code S/wpf1/code/ (code.md5 beside it); outputs S/wpf1/out/; resume file S/wpf1/NOTES.md. Text:
reader/chapters/87-ten-l5.md, md5 102eaeba528380ac7603eeddbef2c08b; line numbers are of that file.

**Fixed copy by R-WP-F1 (2026-12-13).** Changes are marked [R-WP-F1]; the review is S/reader/reviews/R-WP-F1.md. The
fixed code is in S/rwpf1/code_fix/ (md5s in §1). Everything not marked is WP-F1's text as delivered.

## 0. Summary

- **s_u, the scan.** W = sup μ⁻² e^(φ/2) E (E = `entry_txtPi1L2`) was scanned over s_u = 2^k, k = −6 … 12, with the
  frozen provider (S/prov_p1A copied read only, code.md5 1eed17529ea52e89d727bd8305c99c3a) on two stores:
  - WP-PROV's 46-chunk copy (S/rscopep/p1Acopy46). PORT-B's own scan gives 0.125 and reproduces **log10 W =
    12.471567741961694 bit for bit**, beside the adopted 12.471568, with the same provider md5. The least W over 2^k
    is at **s_u = 4: log10 W = 11.916035** (s_u = 2: 11.928498).
  - The store's 70 complete L00 chunks, copied from p1A at 02:54Z (every .npz equal to its .sha256; rundigest
    58ae48a0959506fff3b7f2a3c633e9aed5201de31608619de59379956d1b116e, 75 files). The least W is at **s_u = 0.125:
    log10 W = 12.692573**, the value PORT-B's own scan picks. s_u = 4 gives 13.309424 there.
- **The choice.** The minimum moved between the two stores, so the choice belongs to a store digest and is frozen per
  pass. Today's provisional choice is the constant **s_u = 0.125**, frozen in S/wpf1/out/su_choice.json (sha256
  75806bf7373bb47a21a9b25baa68f73f23728ed5077c7b965f8a8d092ae17ec8) with the digest it was chosen on. The production
  procedure (§7) rescans on the complete store and freezes its own file before any constant is evaluated.
- **The continuous form** (s_seam on the seam cells, 2 or 4 elsewhere, linear across a band) is built and tested, but
  **not recommended**:
  - W's maximum lies off the seam set at every s_u on both stores (W_seam/W_off ≤ 0.40 on the copy, ≤ 0.26 on the 70
    chunks).
  - On the 70-chunk store the constant chosen by W already is the small value.
  - Whether G needs the small value on the seam rows is not measured yet (WP-G1).
- **s_ρ** on the 70 chunks at s_u = 0.125: **3.586 × 10¹⁰, FLOAT** [R-WP-F1: with the k₁ the text prescribes, k₁^(0,ν,p)
  with 𝔨_♯K_rec (87:6865, 8790, 8802–8803), on cells refined by that constant (16 levels, 2,636 cells, last step 0.13 %;
  Job C of the review, under WP-PROV2's drun, W at the choice equal to F's bit for bit). On WP-F1's own 1,740 cells the
  same correction gives 3.916 × 10¹⁰, 1.342 times the 2.918 × 10¹⁰ delivered here, which used K_rec^r, a factor the text
  admits only in the first-order constants.] The evaluator stub gives 4.109 × 10⁹ (FLOAT, reproduced exactly). The
  letter-free part of C_(1,ϱ)^Π is PROVED (PORT-B's), and so are 𝔨_♯K_rec (PORT-B's lf3 per cell, [R-WP-F1]), z′ and
  r_♯; q₁, sup R³, 𝔵^z, 𝔰₁ and fx are FLOAT.
- [R-WP-F1] **Σ^Π.** On both stores Σ^Π is proved exactly on the cover cells where ϖ′ falls back to the stub (22.0 % and
  70.0 % are the stub shares of ϖ′ in WP-F1's own accounting). Where the store serves ϖ′, its lower end is −1.5 × 10⁻³²³
  (outward rounding of 0), and `wpfrun.EntryAleph._bo_lo` takes √(2ϖ′_lo) = NaN, so Σ^Π fails closed there. The move of
  the minimum between the stores follows from that, not from the background (§3.2).
- **s_η0** is not built on the store. C_(0,0), C_(0,0)^h and C_(1,0)(ν) have no producer (87:4506, 4348, 7962–7972,
  6243). The evaluator stub's value, **3.328 × 10⁸ (FLOAT)**, is reproduced exactly.
- **Cost.** A scan costs 284–300 CPU-s and 440 MB VmHWM; the build is about 165–171 CPU-s of that and each s_u about
  6 CPU-s. A production F run with the frozen choice costs about the build, and cinf takes under 1 CPU-s.
- **Hook points.** Two methods are patched, and three entry points take over from them (§5).

## 1. What was built

| file (S/wpf1/) | md5 | what it is |
|---|---|---|
| code/sufix.py | 3e7c90d4d6b8363d788ce7a55320b3b9 | s_u as a fixed choice for every consumer of C₁^Π: the const and seam forms, cell enclosures, the choice file (canonical JSON + .sha256), `install`/`uninstall` at the two hook points, `choose` (least W of a scan), selftest [R-WP-F1: the two scans ran with sufix.py md5 a6202297, before `choose` was added at 03:52; that version is not kept.] |
| code/wscan.py | 39e1771d7d16070a6eb16a37ace7310c | builds F's entry once (wpfrun.EntryAleph on the store hybrid, as wpfrun.py main), then for each s_u re-forms PORT-B's ported tables and reruns wpfrun's query loop; candidates auto, 2^k, seam, choice; optional refinement of the query cells by C_((∞,ϱ),ν) (WSCAN_CREF); saves the cells with meta (s1, store rundigest, md5s) and the table's z′, r_♯ |
| code/old/wscan_c39d8203.py | c39d820377d2e5b993f575a4b1a5e27f | the version the 46-chunk scan ran (no meta, no table columns, no 'choice', no refinement; the same computation otherwise) |
| code/cinf.py | 026610dcdc8b11b496c57e8c435ef74a | the C_∞ family at (m, N) = (0, 4) with index ℵ, s_ρ, s_η0, C_(P,ϱ)^v for G, as outward-rounded functions; the stub reproduction; the store driver over wscan's cells; selftest |
| code/sufix_run.py | 1f2ccbc489fbb44c35007f6f03757acf | runs a provider's wpfrun.py main unchanged with s_u from a choice file bound by sha256 (F's own output) |
| code/job1.sh, code/cpurun.py | 4fd2f20927cd9fc5cdfb6a0efa9e6856, 608b9f9fa5696eb8083e99d500a998ac | the job wrapper (autogroup 10, oom 800, nice 19, one thread, refuses under 4,000 MB) and its CPU/peak-RSS reporter |
| out/su_choice.json | cc6226d1c4b03b8408d5915f19c9fbb1 (sha256 75806bf7…) | the frozen choice: const 0.125, chosen on rundigest 58ae48a0… |
| out/wscan_c46.jsonl, out/wscan_p70.jsonl | ca6bed2ced816cd19d0723581b874030, d99bd08536102623a044ffb39a6df607 | one line per candidate: W, query history, W's cell, seam statistics, CrL2, lead fractions, cell-over-node ratios, CPU |
| out/wscan_{c46,p70}_{auto,2,4,seam}_cells.npz | (out/out.md5 lists every output) | the query cells and every term, for cinf |
| out/cinf_{c46,p70}_*.json / .npz | p70 auto: 36362980fa81f72f7f723ec52efdf0f7 / f5f975f60d161d0593b37907f43b2069 | s_ρ, labels, and the interface for G (§4.7) |
| out/cinf_selftest.json | 67ea90141a3f5c5f1f2857bf0d10ecb3 | cinf's selftest result |
| store/p1Acopy46, store/p1A_0225, store/p1A_b | | read-only copies: 46 chunks (from S/rscopep), 67 chunks at 02:25Z (not scanned; superseded by p1A_b), 70 chunks at 02:54Z |
| prov_p1A/ | code.md5 1eed1752 (checked) | the frozen provider, copied (test/ excluded); its cons/wpf/out was moved to out.copied_from_prov_p1A before the launcher test wrote a fresh out/ |

[R-WP-F1] The fixed code (S/rwpf1/code_fix/), with md5s:

| file | md5 | change |
|---|---|---|
| code_fix/cinf.py | 890ad5f70a195f23b368d5346a67d24c | k₁ with 𝔨_♯K_rec (from --ksharp, else the cells' Ksharp_tab, else the bound c(h)K_rec^r), each labelled; the s1 file's dict digest read, a missing one refused; refuses an existing output; records the cells' su_spec; fx and x_z sources labelled; selftest tests face_int, store() and the fixes, exits 1 on failure |
| code_fix/ksharp.py | 77d14aa3b7f514e109d91331cdd1184e | new: 𝔨_♯K_rec per query cell with PORT-B's lf3.item4 at u = 1, h = 2 × 10⁻⁴; checks K_rec^r against the cells; refuses an existing output |
| code_fix/sufix.py | 1e28e98a1c9f49a634948463b029c1dc | outward rounding tested against exact rationals; absolute final step; write refuses existing files and missing directories; install keeps the originals per module and refuses foreign patches and overriding subclasses; `installed`; choose checks the candidates, the store digest and (unless --allow-hybrid) that the letters were read from the store, and records the code md5s; exits 1 on failure |
| code_fix/sufix_run.py | b0af96d8901579748bad10b38d71e315 | only wpfrun.py; absolute OUT; runs under `installed`; checks the hook ran and the output su2; writes the choice, its sha256 and the code md5s into the output JSON |
| code_fix/wscan.py | 09ebb797ddb03202741eeba33bce4d3c | absolute WSCAN_OUT, refused inside the store; 𝔨_♯K_rec in the CREF objective and in the saved cells; letter status in the jsonl; uninstalls in a finally |
| code_fix/test_hooks.py | 68a2d2362a4877619e0e873fd74eff0a | new: the hook fixes on fake modules, 12 checks |

## 2. Selftests

| test | result |
|---|---|
| sufix.py selftest (out/logs/sufix_selftest2.log, 0.3 CPU-s, 136 MB) | **PASS**. The seam form's cell enclosure contains the function's values at 20,000 random points per cell; the form is positive. Its value is 0.125 on the seam and 2 far from it. Its Lipschitz constant measured 0.9375 against the bound 0.9375 (1e-9 tolerance), and it is continuous across the band. The const form's enclosure is exact. **Negative control**: reading the function at the cell centre only, instead of its min/max over the closed cell, is caught. [R-WP-F1: the points are 16 random points and the 8 corners of each of 20,000 cells. The selftest does not test the outward rounding: with the steps removed it still passes. The rounding holds when held against exact rationals (3,000 cells, both directions); the fixed selftest adds that check and exits 1 on failure.] |
| cinf.py selftest (out/cinf_selftest.json, 0.8 CPU-s, 110 MB) | **PASS**. **A**: the evaluator's lrs reproduced from the WPF dump, 23.52277402354433 against WPH's 23.52277402354433, with the PON t-level 0.31623 (the first TLEV ≥ q₃ 𝔗_ν, q₃ 0.0408067, 𝔗_ν 6.078222). **B**: les reproduced, 21.00944334771929 against 21.00944334771929. This is a lower bracket, since C_(1,0)(ν) and C_(0,0) are not dumped, and it is already equal. The store formula for C_((∞,ϱ),ν) applied to the evaluator's node ingredients gives back its value to a ratio in [1, 1 + 1e-15]. k₁ is outward rounded; 𝔗_μ = 1; 𝔗_ν matches; 𝔵^z ≥ 1 is refused. **Negative controls, each caught**: no t-level (23.281), 𝔗 at μ (21.533), k₁ at μ (23.194), k₂ dropped (23.519), and 1/(1 − 𝔵^z) dropped (smaller). [R-WP-F1: `face_int` and `store()` are not tested: sup R³ dropped from face_int, or K_rec^r halved in store(), still passes. The fixed selftest tests both, the 𝔨_♯ factor and the s1 file's dict digest; 20 items PASS.] |
| wscan reproduction on the 46-chunk copy | 'auto' gives log10 W = 12.471567741961694 against the adopted 12.471568 (A46: 12.471567741961694), with the same provider code.md5 1eed1752 |
| sufix.choose on the p70 scan | picks 0.125, as the inline choice did; it refuses scan lines that disagree on store digest, s1 or provider md5s [R-WP-F1: it checks only that the lines agree with one another; it does not hold them against D_k or 𝔰₁^Ξ, nor check that the letters came from the store. The fixed `choose` refuses those cases.] |
| sufix_run.py (F's wpfrun main with su_choice.json on the 70 chunks; out/logs/sufixrun_p70.log) | **PASS**: the log prints the choice and its sha256 75806bf7…; F's output (wscan's copy prov_p1A/cons/wpf/out/wpfrun_s1_A.json, md5 173d095b72f01dfa767fca4836332563) has su2 0.125 and log10 W[entry_txtPi1L2] = 12.692572821115485, equal bit for bit to the scan's line for s_u = 0.125 [R-WP-F1: tested with the frozen wpfrun only, and the output JSON does not carry the choice's sha256. The fixed sufix_run was run as F1-b under WP-PROV2's drun with its patched wpfrun (903f8356) on the review's copies: rc 0, `moved: false`, su2 0.125, the choice's sha256 recorded in the output, which drun hashed, and log10 W = 12.692572821115485 bit for bit.] |

## 3. The scan and the choice of s_u

### 3.1 Where s_u enters

W depends on s_u only through `portrun.EntryPi3._scan` → `su2`, the u1 rule with k_dir^Λ. su2 feeds the ported tables
FT1L2, FT7L2 and FTrL2, hence C1L2, C1GL2, krec_Pi1L2, CrL2 and the entry. entry_pi2's own scan (`su`, the old
tables) feeds only diagnostic keys. The cover is built before either scan, so it does not depend on s_u. Each
candidate therefore needs only `port()` and the query: about 6 CPU-s.

### 3.2 W over s_u = 2^k

log10 W (W's cell is off the seam set in every row):

| s_u | 46 chunks | 70 chunks |
|---|---|---|
| 2⁻⁶ | 12.922771 | 12.939150 |
| 2⁻⁵ | 12.772282 | 12.808325 |
| 2⁻⁴ | 12.621841 | 12.710198 |
| **2⁻³ (PORT-B's scan)** | 12.471568 | **12.692573** |
| 2⁻² | 12.321922 | 12.760588 |
| 2⁻¹ | 12.174670 | 12.877863 |
| 1 | 12.036416 | 13.015696 |
| 2 | 11.928498 | 13.161116 |
| **4** | **11.916035** | 13.309424 |
| 8 | 12.053168 | 13.458924 |
| 16 | 12.200639 | 13.608954 |
| 32 … 4096 | 12.350 … 13.403 (+0.1505 per doubling) | 13.759 … 14.813 (+0.1505 per doubling) |
| seam form | 11.928498 (0.125 on seam, 2 off) | 13.155435 (0.125 on seam, 4 off) |

**What changed between the stores.**
- [R-WP-F1, replacing WP-F1's explanation] The ℵ letters (alphaA, aA1, aA7) fall back to the stub on every cover cell on
  both stores; only ϖ′ is served by the store, on 7,480 cells of the copy and 19,447 of the 70 chunks (WP-F1's acct
  files). Σ^Π is proved on 22.0 % of the 24,928 cover cells, against 70.0 % on the copy: exactly the cells where ϖ′ fell
  back (5,481 and 17,448). On every store-served cell ϖ′'s lower end is −1.5 × 10⁻³²³, √(2ϖ′_lo) is NaN in `_bo_lo`, and
  Σ^Π fails; on every stub cell the lower end is a node value (FLOAT, > 0) and Σ^Π holds. With ϖ′'s lower end clamped at
  0, Σ^Π holds on every one of the 24,928 cover cells on both stores (the review's Jobs B and C). So the 22 % against 70
  % measures the store's coverage, not the background, and on the complete store under WPPROV_PURE=1 Σ^Π would hold on
  no cell. ϖ′ = 6ρ₁′² + 36ρ₂′² ≥ 0 (87:6523), so max(ϖ′_lo, 0) is a valid lower end; that is a change to the frozen
  provider and is for its owner.
- Where Σ^Π is not proved, s_Π² is the larger max(|d_γ|, d_γ¹)². The 𝔲₁ term then leads, and W rises with s_u above
  0.125.
- On both stores krec leads the entry on 83–100 % of the query cells. W's cell is t ∈ [−0.054, −0.023],
  σ ∈ [0.8125, 0.875] or nearby.
- The entry on the cells against the evaluator's nodes:
  - 70 chunks at 0.125: median 0.57, max 1.69.
  - 70 chunks at 4: median 2.31, max 8.14.
  - Copy at 2: median 0.16, max 5.77.

### 3.3 The seam

The seam set is defined from data and frozen with the choice: the cover cells whose PORT-B bracket at s_u = 2 lies
within 0.3 decades of its maximum.
- **On the copy** it is the 49 cells SCOPE-P names, all on K₃-hot leaves (t near −0.6).
- **On the 70 chunks** it is 28 cells at t ∈ [−0.145, −0.023]. I did not check those against the store's k3 letters.

On neither store is the seam where W peaks:

| | W_seam/W_off |
|---|---|
| copy, 0.125 | 0.022 |
| copy, 4 | 0.387 |
| copy, s_u ≥ 8 | 0.402 at most |
| 70 chunks, any s_u | 0.246–0.262 |

The seam form at the copy's settings changes W by 6 × 10⁻¹⁶ relative. It does lower the cells' excess over the
evaluator nodes on the seam rows: krec max ratio 3.57 against 6.76 for the constant 2.

### 3.4 The choice, and the reader's checks

The first form is chosen: **a constant, the least W over 2^k on the store's complete chunks**. Today that is
**0.125**, on rundigest 58ae48a0…; on the 46-chunk copy it would be 4. Every constant gives a valid W for its own fixed
[R-WP-F1: and the one chosen function is then the only one the pass uses: for W, C₁^Π, krec, C_(1,ϱ)^Π (so s_ρ) and G.]
𝔲₁, so the least of finitely many is a valid bound.

The reader's checks:
- **𝔲₁ positive and continuous on D̄, fixed before the constants are evaluated** (lem:tl5-hfxi-choices 87:10307–10318;
  lem:tl5-hfpi-c1 87:10882). 𝔲₁ = s_u ((k_dir^Λ + μk₂′)/(μk₂′))^(1/2), PORT-B's rule. With a positive constant s_u and
  continuous k_dir^Λ, k₂′ > 0, it is positive and continuous. The seam form is a positive 1-Lipschitz function of the
  L∞ distance to finitely many closed boxes, joined linearly to a positive constant, so it is continuous. A production
  run reads the frozen file (`sufix.load` refuses any other sha256) and never scans: `_scan` is replaced, not run.
- **Each cell's upper ends of 𝔲₁ and 𝔲₁⁻¹ use the function's max and min over the closed cell, rounded outward.** For a
  constant this is PORT-B's own `_u1`, called with the same float, bit-identical. For the seam form,
  `SuSpec.cell_range` takes the exact minimum distance over the closed cell, and an upper bound for the maximum,
  through the monotone map. Both are rounded outward (d × (1 ∓ 4u), the result × (1 ∓ 8u)). The selftest's negative
  control is the centre-only reading.
- **The same 𝔲₁ reaches G's adapter and H.** Every reader loads one file by its sha256: `sufix.load(path, sha)`, then
  `spec.cell_range(boxes)`, or `spec.value` for the const form. F's run and the C_∞ cells take it through the hooks (§5).
  G's adapter has to make the same call; WP-G1 has not reached that point yet (§8). H reads F's W and s_ρ, which carry
  the file's sha256 in their logs and meta. [R-WP-F1: as delivered, F's output JSON and cinf's JSON carry su2 but not
  the sha256 (only F's log has it). The fixed sufix_run writes the choice and its sha256 into F's output before drun
  hashes it; the fixed cinf copies the cells' su_spec (the choice's path and sha256).]
- **W on the 46-chunk copy beside 12.471568 with the same provider md5**: 12.471567741961694, code.md5 1eed1752 (§2).

### 3.5 The continuous form

s_u(p) = a + (b − a) min(1, d(p)/w), where:
- d(p) is the L∞ distance from p to the union of the seam boxes, scaled per axis by the median seam-cell width;
- a = s_seam (PORT-B's scan value), b = s_off, w = 2 cells.

It plugs into the same two hook points. The ported tables are formed per cell from `cell_range`. The old tables get
the float s_off, so that `port()`'s assertion holds; those tables are diagnostics, not read by W, C_(1,ϱ)^Π or krec^Π.

It ran end to end on both stores (the 'seam' rows above). I do not recommend it now: the measurements of §3.3 do not
call for it. It becomes worth using only if WP-G1 finds that G needs the small value on rows where W's constant is
large; on the 70-chunk store that cannot happen, since the constant is the small value.

## 4. The row constants

### 4.1 Their text

| item | text |
|---|---|
| s_ρ and s_η0 | the coefficients of ϱ(p) and η₀ in 𝔰_(*,q) (eq:tl5-hfq-constants 6314–6315): s_ρ = sup ν⁻² C_((∞,ϱ),ν)^(0), s_η0 = sup ν⁻² C_((∞,0),ν)^(0); then 𝔰_(*,q) ≤ … + s_ρ sup ϱ + s_η0 η₀ |
| ν-forms | "with the constants of eq:tl5-hfs-linfty for μ and for ν" (6243). lem:tl5-hfs-linfty (5722–5734) forms them with k₁^(m,·) and Λ₂^· at that argument, so the ν-form uses k₁^(0,ν) and 𝔗 at ν: 𝔗(𝔶)² = (ν²𝔶₀ + 6ν𝔶₁ + 36)/43 (6884–6886); 𝔗_ν = 6.0782 at ν = μ^(11/16) = 3.6517 × 10⁻⁴, and 𝔗_μ = 1 |
| graded C_∞ | eq:tl5-hfg-cinf 5309–5317: C_(∞,ϱ)^(m) := 2 max(C_(1,ϱ), k₁^(m)(2𝔐^(m))^(1/2) C_(1,ϱ) + k₂), and C_(∞,0)^(m) := 2 max(2C_(0,0), C_(1,0)^g, k₁^(m)(2𝔐^(m))^(1/2) max(C_(0,0), C_(1,0)^g)); 𝔐^(0) = 8, so the factor is 4 |
| z | def:tl5-hfz-constants 6656–6684: k₂^z := (1 − 𝔰₁^v)⁻¹ q₁, k₃^z := (5/8)(1 − 𝔰₁^v)⁻¹ k₃, 𝔵^z := 𝔰₁^v sup k₃^z; the factor 2 becomes 1/(1 − 𝔵^z) (lem:tl5-hfy-abs 6569–6583, lem:tl5-hfz-abs 6688–6694) |
| f | def:tl5-hff-constants 7967–7972: 2C_(0,0) becomes C_(P,0)⁰ := max(𝔤₁C_(0,0)^h, C_(0,0)), and max(C_(0,0)^h, C_(0,0)) replaces C_(0,0)^p in the η₀ parts |
| r and ℵ | lem:tl5-hfr-face 8544–8545: k₁^(j,ν′,r) := K_rec^r(1 + ν′^(1/2)𝔷′) + (1 − 𝔰₁^v)⁻¹(ν′^(1/2)𝔯_♯ + α_𝔄^(j,ν′)); at index ℵ, α^(0,ν′,ℵ) = 0 (eq:tl5-hfaleph-alpha 11898–11902; def:tl5-hfaleph-constants 11970–11974) |
| [R-WP-F1] the ϱ part at a point | the face constant above is not the k₁ of C_((∞,ϱ),ν). K_rec^r takes the place of 𝔨_♯K_rec "in k₁^D, in k₁^p and in the bounds of the second derivatives that the first-order step uses" (8790); "the constants k₁^(j,·,p) wherever they enter other than through the first-order constants, among them the products and the parts with ϱ and η₀ of the bounds at a point" are unchanged (8802–8803; lem:tl5-hfr-face (c), 8558–8559). So C_((∞,ϱ),ν) takes k₁^(0,ν,p) := 𝔨_♯K_rec(1 + ν^(1/2)𝔷′) + (1 − 𝔰₁^v)⁻¹ν^(1/2)𝔯_♯ (6865), α^(0,ν,ℵ) = 0, K_rec = max(|T|⁻¹, λ_M^(−1/2)) (4219); the evaluator does the same (levelM_dz.py 855, 896) |
| C_(1,ϱ) | eq:tl5-hfa-c1 8875–8891, and j → Π with s_Π² for |∂_γ|² (10898–10901): 43 C_(E,0)(𝔶)² 𝔗(𝔶)² 𝔴₀⁶ sup_(Σ₁(a,b))(𝔳₀⁶R⁻³𝔲₁⁻¹s_Π²(k₂^z)²/(1 − 𝔵^z)²) · ∫_(Σ₁(a,b)) dμ dτ₂/(1 − κκ′), "with 𝔗(𝔶) that of the lemma in use". On the face dμ dτ₂/(1 − κκ′) = R³ dω dv (4367), and v ≤ τ₂ ≤ b on Q(a, b) (3744), so the integral is at most 2π²(b − 1/2) sup R³ |
| ψ | def:tl5-hfpsi-constants 9565–9567: (1 − 𝔵^ψ_q)⁻¹ replaces (1 − 𝔵^z)⁻¹ in front of the maxima of eq:tl5-hfq-small; the (1 − 𝔵^z)⁻² inside C_(1,ϱ) and in 𝔩 is unchanged |
| C_(P,ϱ)^v | lem:tl5-hfv-rec 6415: C_(P,ϱ)^v := 2 max(C_(1,ϱ), 𝔨_rec^ϱ + k₂), the μ-form G's R_ρ reads (WPP §1.1) |

### 4.2 The forms built

With fx := (1 − 𝔵^ψ_q)⁻¹, at a point p:

    C_((∞,ϱ),ν)(p) = fx max(C_(1,ϱ)^Π(ν), 4 k₁(p) C_(1,ϱ)^Π(ν) + k₂^z(p)),
    C_((∞,0),ν)(p) = fx max(C_(P,0)⁰, C_(1,0)(ν), 4 k₁(p) max(C_(0,0)^h, C_(0,0), C_(1,0)(ν))),
    k₁(p) = 𝔨_♯K_rec (1 + ν^(1/2) 𝔷′) + (1 − 𝔰₁)⁻¹ ν^(1/2) 𝔯_♯,        [R-WP-F1; WP-F1 had K_rec^r]
    C_(1,ϱ)^Π(ν) ≤ 43^(1/2) 𝔗_ν CrL2 (k₂^z)_sup/(1 − 𝔵^z) (2π²(b − 1/2) sup R³)^(1/2).

The inputs per query cell come from wscan's cells:
- CrL2 = (C_(E,0)(𝔶)² 𝔴₀⁶ sup_face 𝔳₀⁶R⁻³𝔲₁⁻¹s_Π²)^(1/2) is PORT-B's letter-free part (PROVED), at the cells'
  s_u.
- K_rec^r ≤ C1G_Pi1L2/C1GL2, rounded up. This is valid because C1G_Pi1L2 = rup(K_rec^r C1GL2).
- z′ and 𝔯_♯ are the provider table's (supbb's proved bounds).
- b is the cell's τ₂ upper end.
- [R-WP-F1] 𝔨_♯K_rec per cell is PORT-B's lf3.item4 at u = 1 on the same order-0 jets (`code_fix/ksharp.py`, h = 2 ×
  10⁻⁴ ≥ 𝔰₁, 𝔨_♯ increasing in h); it is 1.474–1.574 times K_rec^r on these cells. Without it, 𝔨_♯K_rec ≤ c(h)K_rec^r
  with c(h) = (k_s²/(k_s² − 3k_t²))^(1/2) ≤ √2.5 is the sound fallback.

The sup of the product inside C_(1,ϱ) is bounded by the product of the sups. That is valid, and looser than the
evaluator's joint face maximum.

### 4.3 Values on the partial store

| quantity | value | label |
|---|---|---|
| s_ρ, 70 chunks, s_u = 0.125 (the choice), cells refined by C_((∞,ϱ),ν) with 𝔨_♯K_rec, 16 levels to 2,636 [R-WP-F1] | **3.586 × 10¹⁰** (ln 24.3028) [R-WP-F1; on WP-F1's 1,740 cells, refined with K_rec^r: 3.916 × 10¹⁰ corrected, 2.918 × 10¹⁰ as delivered] | FLOAT |
| s_ρ, 70 chunks, s_u = 2 / 4 | 9.841 × 10⁹ / 6.979 × 10⁹ [R-WP-F1; WP-F1: 7.347 × 10⁹ / 5.216 × 10⁹] | FLOAT |
| s_ρ, 46 chunks, s_u = 0.125 / 2 / seam (unrefined cells, 848) | 4.537 × 10¹⁰ / 1.139 × 10¹⁰ / 1.466 × 10¹⁰ [R-WP-F1; WP-F1: 3.598 × 10¹⁰ / 9.048 × 10⁹ / 1.013 × 10¹⁰] | FLOAT |
| [R-WP-F1] s_ρ, 70 chunks at 0.125, WP-F1's cells, with the fallback c(h)K_rec^r in place of ksharp.py | 4.081 × 10¹⁰ | FLOAT |
| s_ρ, evaluator stub (WPH row th0.6875, e^lrs/4) | 4.109 × 10⁹ | FLOAT (the evaluator) |
| s_η0, store | not built | — (§4.5) |
| s_η0, evaluator stub (e^les/4) | 3.328 × 10⁸ | FLOAT (the evaluator) |
| C_(1,ϱ)^Π(ν), 70 chunks at 0.125: max over cells / at s_ρ's cell | 257.8 / 147.9 [R-WP-F1: s_ρ's cell of the refined cells] | FLOAT (letter-free part PROVED) |
| k₁^(0,ν,p,ℵ) range over cells [R-WP-F1] | 2.873 – 8.048 (WP-F1's k₁^(0,ν,r,ℵ): 1.843 – 6.394) | PROVED given 𝔰₁ (FLOAT; it enters as (1 − 𝔰₁)⁻¹) [R-WP-F1] |
| 𝔨_♯K_rec / K_rec^r at s_ρ's cell [R-WP-F1] | 2.3719 / 1.5666 | PROVED |
| CrL2 at s_ρ's cell | 0.0013252 [R-WP-F1] | PROVED |
| k₂^z = (1 − 𝔰₁)⁻¹ max q₁ | 9.1976 | FLOAT (the dump's nodes; the store holds no q₁, 87:4486) |
| sup R³ | 1615.14 | FLOAT (the dump's nodes; PORT-B keeps no upper end of R) |
| 𝔵^z | 0.2 | FLOAT (the evaluator's design x; see §4.6) |
| 𝔰₁ | 1.1636501258745998 × 10⁻⁴ | FLOAT (the dump's k_s1) |
| fx | 1.0116994 | FLOAT (1/(1 − 𝔵^ψ_q), the dump's x_fx, as F) |
| 𝔗_ν, ν | 6.078222, 3.6517 × 10⁻⁴ | computed (exact arithmetic, rounded outward) |

- s_ρ's cell is t ∈ [−0.0844, −0.0692], σ ∈ [0.1563, 0.1875], x ∈ [−0.0625, −0.0313] [R-WP-F1: of the 2,636 cells
  refined with 𝔨_♯K_rec, next to WP-F1's cell t ∈ [−0.0997, −0.0844], σ ∈ [0.1875, 0.2188], x ∈ [−0.0625, −0.0313]. On
  WP-F1's 1,740 cells the corrected maximum sits on an unrefined cell, t ∈ [−0.145, −0.023], σ ∈ [0, 0.25], x ∈ [0.5,
  0.75], because their refinement was steered by K_rec^r.]
- The term 4k₁C_(1,ϱ) + k₂^z leads on every cell.
- The refinement (the top 16 cells bisected per level) moved s_ρ from 4.957 × 10¹⁰ to 2.918 × 10¹⁰ in eight levels. It
  was still moving 0.9 % per level, so more levels would lower it a little. [R-WP-F1: with 𝔨_♯K_rec in the objective, 16
  levels moved it from 6.245 × 10¹⁰ (844 cells) to 3.586 × 10¹⁰ (2,636 cells), the last step 0.13 %.]

**Why the store's s_ρ is 7.1 times the stub's** [R-WP-F1: 8.7 times with the text's k₁ on the refined cells, 9.5 on
WP-F1's].
- At s_ρ's cell, C_(1,ϱ)^Π is 4.1 times the evaluator's largest node value of the same term (t·C1rx_ = 36.4) [R-WP-F1:
  147.9 at the refined cell; WP-F1's cell gave 152.3, 4.2 times].
- k₁ is 1.9 times the evaluator's largest (7.97 against at most 4.24) [R-WP-F1: with 𝔨_♯K_rec; WP-F1 had 6.30 with
  K_rec^r].

Two causes stand behind these. First, the decoupled bound: the global sups of q₁ and R³ and the factor 2π²(b − 1/2)
take the place of the evaluator's joint face maximum and its trapezoid face area. Second, the cells are boxes, not
nodes, and the table's z′ is a box maximum. The FLOAT inputs are the stub's, so the comparison is between two FLOAT
numbers, not a measurement of either.

### 4.4 s_ρ depends on s_u

C_(1,ϱ)^Π carries 𝔲₁⁻¹, so CrL2 scales as s_u^(−1/2) (CrL2 max 0.002781 at 0.125, 0.000492 at 4 on the 70 chunks).
The choice by W fixes s_ρ with it. A choice made for s_ρ would favour large s_u, against W on the 70 chunks. I chose
by W, as the brief asks.

### 4.5 s_η0

s_η0 needs C_(0,0), C_(0,0)^h and C_(1,0)(ν), in the forms the chain reaches at Π and ℵ:
- C_(0,0)² := 86π² C_(S,0)², with C_(S,0)(p)² := 6C_(S³)²𝔭₂𝔴(p)⁴ sup_(S_a)𝔳⁴ (4348).
- C_(1,0)² := 516π² C_(S³)²𝔭₃𝔴⁶ sup_(S_a)𝔳⁶(1 + 6Λ)² (4506).
- The p-forms replace 6C_(E,r)² by C_(E,r)(𝔶)²𝔗² (6887–6888).
- C_(0,0)^h comes from the terms on S_a with the weights 𝔶^h (7958–7962).
- Index f is at 7967–7972; Λ₂^ν for the ν-form follows 6243.

No program builds any of them on the store. PORT-B builds C_S^(f,Ω) and C_S^(h,Ω), which are the face constants, not
the S_a ones. The text determines them, so this is a missing producer, not an undetermined definition.

The evaluator stub value is reproduced exactly (selftest B). Its two undumped terms (C_(1,0) at ν, and C_(0,0) beside
C_(0,0)^h) do not lead at its maximum.

`cinf.cinf_0` takes the three as named inputs. The store columns of C_((∞,0),ν) are +∞ with the reason in the meta.

[R-WP-F1] η₀^♯ = min(𝔰₁/2, the 𝔯 term, 𝔰₁/(4s_η0)) cannot be bounded without the producer: a lower bound on η₀^♯ needs
an upper bound on s_η0. Conditionally: with the stub s_η0 = 3.328 × 10⁸ and 𝔰₁ = 1.16365 × 10⁻⁴ the third term is 8.74 ×
10⁻¹⁴, 4.1 × 10⁴ times the 𝔯 term (2.126 × 10⁻¹⁸), so it binds only if s_η0 > 1.37 × 10¹³; at the maxlev 𝔰₁ (about 5,040
times smaller) it binds once s_η0 > 2.71 × 10⁹, 8.2 times the stub.

### 4.6 𝔵^z and the store's k₃

𝔵^z = 𝔰₁ sup k₃^z (6662). H's s1 run takes x_z as its first argument, and R-WP-PROV step 2b runs it at 0.2, so with
H's 𝔰₁^Ξ the condition 𝔵^z ≤ 0.2 holds by construction. cinf then takes x_z from the s1 file (`--s1-file`, checked
against the cells' s1 and store digest).
[R-WP-F1] As delivered, `cinf.py store --s1-file` compares the file's `store` (a dict {digest: …}, as `s1file.make_h`
writes it) with a string, so it refuses every s1 file made with --store-digest; the fixed cinf reads the digest from the
dict and refuses a missing one.

Today's numbers do not satisfy it:
- The dump's 𝔰₁ is 1.16365 × 10⁻⁴.
- The 70 chunks' max k3_1A is 1.854 × 10⁷. Leaves stand above the threshold 21,332.03 that the refinement has not yet
  reached.
- Together these give 𝔰₁ sup k₃^z ≈ 1.35 × 10³.

So 0.2 is the evaluator's design value, and the label stays FLOAT until the pass of §7.

### 4.7 The interface for WP-G1

out/cinf_<tag>.npz carries, one row per query cell:

| key | content |
|---|---|
| `boxes`, `tr` | the cells (t, σ, x) and their τ₁, τ₂ ranges |
| `C_inf_rho_nu` | C_((∞,ϱ),ν) upper ends |
| `C_inf_0_nu` | +∞: not built |
| `C1rho_nu`, `C1rho_mu` | C_(1,ϱ)^Π at ν and at μ |
| `k1_0nu`, `Ksharp_Krec`, `K_rec_r`, `zp`, `rsharp` | k₁^(0,ν,p,ℵ) and its inputs [R-WP-F1: with 𝔨_♯K_rec; K_rec^r kept beside it] |
| `face_int` | the face integral bound |
| `k2z` | k₂^z |
| `meta` | JSON: s1 exactly, the store digest, every label, md5s |

The current file is out/cinf_p70_auto.npz (md5 f5f975f60d161d0593b37907f43b2069). [R-WP-F1: the fixed files, with
𝔨_♯K_rec, are S/rwpf1/out/cinf_jobC_ksharp.npz (md5 4877bbbd3eeff57dc4b794286e920e16), on the 2,636 cells refined with
𝔨_♯K_rec, and S/rwpf1/out/cinf_p70_auto_fix2.npz (md5 2b51dadd51f26d9dd9dbb9b8b09ede51), on WP-F1's cells.]

G's μ-form is `cinf.cpv_rho(C1rho_mu, krec_rho, k2z, fx)` = fx max(C_(1,ϱ)(μ), 𝔨_rec^ϱ + k₂^z) (6415). G supplies
𝔨_rec^ϱ; WP-G1's notes find C_(P,ϱ)^v = 𝔨_rec^ϱ + k₂ on every node.

## 5. Hook points

1. `portrun.EntryPi3._scan(self, I, kd_u, e7)` returns s_u. `sufix.install(spec, PR)` replaces it so that it returns
   the choice (a `SuVal`, a float carrying the spec), with no scan.
2. `portrun.EntryPi3._u1(self, I, kd, su)` returns (𝔲₁ upper, 𝔲₁⁻¹ upper) per cell. The patch calls PORT-B's own code
   for a constant and `SuSpec.cell_range` for the seam form. `sufix.uninstall` restores both methods. [R-WP-F1: the
   patch is on the class, so it reaches every EntryPi3 and subclass in the process; as delivered the originals are
   captured once without a check and wscan never uninstalls. The fixed sufix keeps the originals per module, refuses a
   foreign patch or an overriding subclass, and offers `installed`; the fixed wscan uninstalls in a finally.]
3. `sufix_run.py CHOICE SHA wpfrun.py 1 A` runs F's own main with the choice. It refuses when the file's sha256, the
   .sha256 beside it and the named sha differ. It works with WP-PROV2's patched wpfrun (s1 from WPPROV_S1), which it
   does not duplicate. [R-WP-F1: untested with WP-PROV2's wpfrun as delivered; The fixed sufix_run was run as F1-b under
   WP-PROV2's drun with its patched wpfrun (903f8356) on the review's copies: rc 0, `moved: false`, su2 0.125, the
   choice's sha256 recorded in the output, which drun hashed, and log10 W = 12.692572821115485 bit for bit. It cannot
   run W-L2's wdrun2 (self-import), so W-L2's W stays at its own s_u and is a check only.]
4. `wscan.py`:
   - candidate `choice` (WSCAN_CHOICE, WSCAN_CHOICE_SHA) writes the C_∞ cells with the frozen choice;
   - WSCAN_CREF refines those cells by C_((∞,ϱ),ν);
   - it sets `wpfrun.CASE` for WP-PROV2's s1 hook.
5. `cinf.py`: the functions `tfrak`, `face_int`, `c1rho`, `k1_0`, `cinf_rho`, `cinf_0`, `cpv_rho`; `store(cells, out,
   theta, s1_file)`; `stub_rows`. [R-WP-F1: the fixed store() also takes `ksharp` (ksharp.py's output for the same
   cells, checked by md5 and boxes).]
6. G's adapter: `sufix.load(path, sha)`, then `spec.cell_range(boxes)`.
7. H: `s_rho` from cinf's JSON. s_η0 stays the case file's until §4.5's producer exists.

## 6. Cost

All CPU figures are CPU-s at nice 19, measured by cpurun; VmHWM is peak RSS.

| job | CPU-s | VmHWM | wall |
|---|---|---|---|
| scan, 46-chunk copy, 21 candidates | 284 (build 163; 5.5–6.1 per candidate) | 439 MB | 2,278 s (about 13 % of a CPU) |
| scan, 70 chunks, 21 candidates, 4 refined by C_∞ (8 levels) | 300 (build 171; 5.5–7.8 per candidate) | 440 MB | 2,450 s |
| cinf store driver, per cells file | 0.3–0.5 | 111–138 MB | 3–5 s |
| selftests (sufix, cinf) | 0.3, 0.8 | 136, 110 MB | |
| F's wpfrun main with the choice (sufix_run, 70 chunks) | 211 | 412 MB | 1,765 s |
| [R-WP-F1] ksharp.py (𝔨_♯K_rec per cell), per cells file | 0.9–2 | about 65 MB | |

**The full store.** The build is set by the seed background's jets over the cover (16,384 → 24,928 cells), not by the
store. The store adds ℵ's letter lookups: +8 CPU-s from 46 to 70 chunks, about 0.33 CPU-s per 32-cell chunk. At 90
chunks (estimated):
- the build is about 178 CPU-s;
- a full scan is about 300–310 CPU-s;
- the production pair is about 400 CPU-s (F with the choice, about 215, plus the C_∞ cells, about 185), and cinf under
  1 CPU-s;
- memory stays near 440 MB.

**After a refinement** (estimated from the same slope):
- splitting n level-0 cells into 8n leaves adds about 0.08 n CPU-s to each build, so a refinement of a few hundred
  cells adds tens of CPU-s;
- a rescan of s_u adds about 125 CPU-s beyond the build (21 × 6).

My jobs used about 800 CPU-s in all, one at a time; the sub-second checks ran beside them.

## 7. Run procedure (post-pass, pass k) [R-WP-F1: replaced]

[R-WP-F1] WP-F1's procedure did not run as written: drun.sh refuses the NAME F_k and an existing OUTPUT, F1-b set no
WPF_OUT and no working directory, cinf refused every make-h s1 file, and the undo missed the logs, the digests, F's
outputs in P's tree and the PORT-B cache. The procedure below replaces it.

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

## 8. What waits, and on what

- **The final choice of s_u** waits on p1A's DONE.json (70 of 90 L00 chunks were complete at 02:54Z), the installs and
  D_k (F1-a). The minimum moved from 4 to 0.125 between 46 and 70 chunks.
- **𝔵^z ≤ 0.2 as H's condition**, and 𝔰₁^Ξ in every input, wait on R-WP-PROV steps 2–2c: the refined store with K₃ below
  21,332.03, H's s1 file, and the dumps at 𝔰₁^Ξ.
- **s_η0 and C_((∞,0),ν) on the store** wait on a producer of C_(0,0), C_(0,0)^h and C_(1,0)(ν) at the indices Π and ℵ
  (§4.5). It would read 𝔴₀ and 𝔳 over S_a through PORT-B's forms; not written.
- **A tighter C_(1,ϱ)^Π** waits on two things. One is q₁ on the store: no program writes 𝔔_CJ or q₁; the .cpl and .ax
  sidecars hold neither. The other is an upper end of R per cover cell: PORT-B forms S['R'] inside `_face_terms` but
  keeps only the upper end of R⁻³. With both, the product of sups becomes a face maximum.
- **G's use of s_u** waits on WP-G1: the adapter call of §5 item 6, and whether G needs the small value on the seam
  rows. That measurement decides whether the continuous form is ever used.
- **G's C_(P,ϱ)^v** needs 𝔨_rec^ϱ, which is G's input; the text chain is 6892, 8176 and 8684, then the indices a, j, Π.

## 9. What is left open

- The choice depends on the store: on 46 chunks s_u = 4, on 70 chunks 0.125. Freezing per pass (§7) keeps every
  consumer on one 𝔲₁. Whether the final store keeps 0.125 is not known.
- [R-WP-F1] On the 70 chunks, Σ^Π is proved on 22 % of the cover cells against 70 % on the copy: exactly the cells
  where ϖ′ falls back to the stub; on the store-served cells a NaN from ϖ′'s lower end −1.5 × 10⁻³²³ makes Σ^Π fail
  (§3.2). W at 0.125 rises from 12.4716 to 12.6926 with it.
- On the 70 chunks the data-defined seam set (28 cells at t ∈ [−0.145, −0.023]) is not SCOPE-P's set of K₃-hot leaves.
  I did not hold it against the k3 letters.
- ν = μ^θ with θ = 11/16 is taken from WPH's row and the WPF dump. cinf takes `--theta`; θ is not chosen here.
- The bound for C_(1,ϱ)^Π is decoupled (§4.3). The refinement of the C_∞ cells was still moving 0.9 % per level at
  level 8. [R-WP-F1: with 𝔨_♯K_rec in the objective, 0.13 % at level 16.]
- The store's s_ρ and the stub's are both FLOAT. They are not compared as measurements.
