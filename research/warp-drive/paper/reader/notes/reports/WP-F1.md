# WP-F1: the scale s_u of 𝔲₁ for F, and the row constants s_ρ and s_η0, case (1, D_A)

Builder WP-F1, 2026-12-13 (times UTC, from `date -u`). S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Work directory S/wpf1/;
code S/wpf1/code/ (code.md5 beside it); outputs S/wpf1/out/; resume file S/wpf1/NOTES.md. Text:
reader/chapters/87-ten-l5.md, md5 102eaeba528380ac7603eeddbef2c08b; line numbers are of that file.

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
- **s_ρ** on the 70 chunks at s_u = 0.125: **2.918 × 10¹⁰, FLOAT**. The evaluator stub gives 4.109 × 10⁹ (FLOAT,
  reproduced exactly). The letter-free part of C_(1,ϱ)^Π is PROVED (PORT-B's), and so are K_rec^r, z′ and r_♯; q₁,
  sup R³, 𝔵^z, 𝔰₁ and fx are FLOAT.
- **s_η0** is not built on the store. C_(0,0), C_(0,0)^h and C_(1,0)(ν) have no producer (87:4506, 4348, 7962–7972,
  6243). The evaluator stub's value, **3.328 × 10⁸ (FLOAT)**, is reproduced exactly.
- **Cost.** A scan costs 284–300 CPU-s and 440 MB VmHWM; the build is about 165–171 CPU-s of that and each s_u about
  6 CPU-s. A production F run with the frozen choice costs about the build, and cinf takes under 1 CPU-s.
- **Hook points.** Two methods are patched, and three entry points take over from them (§5).

## 1. What was built

| file (S/wpf1/) | md5 | what it is |
|---|---|---|
| code/sufix.py | 3e7c90d4d6b8363d788ce7a55320b3b9 | s_u as a fixed choice for every consumer of C₁^Π: the const and seam forms, cell enclosures, the choice file (canonical JSON + .sha256), `install`/`uninstall` at the two hook points, `choose` (least W of a scan), selftest |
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

## 2. Selftests

| test | result |
|---|---|
| sufix.py selftest (out/logs/sufix_selftest2.log, 0.3 CPU-s, 136 MB) | **PASS**. The seam form's cell enclosure contains the function's values at 20,000 random points per cell; the form is positive. Its value is 0.125 on the seam and 2 far from it. Its Lipschitz constant measured 0.9375 against the bound 0.9375 (1e-9 tolerance), and it is continuous across the band. The const form's enclosure is exact. **Negative control**: reading the function at the cell centre only, instead of its min/max over the closed cell, is caught. |
| cinf.py selftest (out/cinf_selftest.json, 0.8 CPU-s, 110 MB) | **PASS**. **A**: the evaluator's lrs reproduced from the WPF dump, 23.52277402354433 against WPH's 23.52277402354433, with the PON t-level 0.31623 (the first TLEV ≥ q₃ 𝔗_ν, q₃ 0.0408067, 𝔗_ν 6.078222). **B**: les reproduced, 21.00944334771929 against 21.00944334771929. This is a lower bracket, since C_(1,0)(ν) and C_(0,0) are not dumped, and it is already equal. The store formula for C_((∞,ϱ),ν) applied to the evaluator's node ingredients gives back its value to a ratio in [1, 1 + 1e-15]. k₁ is outward rounded; 𝔗_μ = 1; 𝔗_ν matches; 𝔵^z ≥ 1 is refused. **Negative controls, each caught**: no t-level (23.281), 𝔗 at μ (21.533), k₁ at μ (23.194), k₂ dropped (23.519), and 1/(1 − 𝔵^z) dropped (smaller). |
| wscan reproduction on the 46-chunk copy | 'auto' gives log10 W = 12.471567741961694 against the adopted 12.471568 (A46: 12.471567741961694), with the same provider code.md5 1eed1752 |
| sufix.choose on the p70 scan | picks 0.125, as the inline choice did; it refuses scan lines that disagree on store digest, s1 or provider md5s |
| sufix_run.py (F's wpfrun main with su_choice.json on the 70 chunks; out/logs/sufixrun_p70.log) | **PASS**: the log prints the choice and its sha256 75806bf7…; F's output (wscan's copy prov_p1A/cons/wpf/out/wpfrun_s1_A.json, md5 173d095b72f01dfa767fca4836332563) has su2 0.125 and log10 W[entry_txtPi1L2] = 12.692572821115485, equal bit for bit to the scan's line for s_u = 0.125 |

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
- With 70 chunks the provider serves more of ℵ's letters from the store and fewer from the stub. Σ^Π is then proved on
  22.0 % of the 24,928 cover cells, against 70.0 % on the copy.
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
  the file's sha256 in their logs and meta.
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
| C_(1,ϱ) | eq:tl5-hfa-c1 8875–8891, and j → Π with s_Π² for |∂_γ|² (10898–10901): 43 C_(E,0)(𝔶)² 𝔗(𝔶)² 𝔴₀⁶ sup_(Σ₁(a,b))(𝔳₀⁶R⁻³𝔲₁⁻¹s_Π²(k₂^z)²/(1 − 𝔵^z)²) · ∫_(Σ₁(a,b)) dμ dτ₂/(1 − κκ′), "with 𝔗(𝔶) that of the lemma in use". On the face dμ dτ₂/(1 − κκ′) = R³ dω dv (4367), and v ≤ τ₂ ≤ b on Q(a, b) (3744), so the integral is at most 2π²(b − 1/2) sup R³ |
| ψ | def:tl5-hfpsi-constants 9565–9567: (1 − 𝔵^ψ_q)⁻¹ replaces (1 − 𝔵^z)⁻¹ in front of the maxima of eq:tl5-hfq-small; the (1 − 𝔵^z)⁻² inside C_(1,ϱ) and in 𝔩 is unchanged |
| C_(P,ϱ)^v | lem:tl5-hfv-rec 6415: C_(P,ϱ)^v := 2 max(C_(1,ϱ), 𝔨_rec^ϱ + k₂), the μ-form G's R_ρ reads (WPP §1.1) |

### 4.2 The forms built

With fx := (1 − 𝔵^ψ_q)⁻¹, at a point p:

    C_((∞,ϱ),ν)(p) = fx max(C_(1,ϱ)^Π(ν), 4 k₁(p) C_(1,ϱ)^Π(ν) + k₂^z(p)),
    C_((∞,0),ν)(p) = fx max(C_(P,0)⁰, C_(1,0)(ν), 4 k₁(p) max(C_(0,0)^h, C_(0,0), C_(1,0)(ν))),
    k₁(p) = K_rec^r (1 + ν^(1/2) 𝔷′) + (1 − 𝔰₁)⁻¹ ν^(1/2) 𝔯_♯,
    C_(1,ϱ)^Π(ν) ≤ 43^(1/2) 𝔗_ν CrL2 (k₂^z)_sup/(1 − 𝔵^z) (2π²(b − 1/2) sup R³)^(1/2).

The inputs per query cell come from wscan's cells:
- CrL2 = (C_(E,0)(𝔶)² 𝔴₀⁶ sup_face 𝔳₀⁶R⁻³𝔲₁⁻¹s_Π²)^(1/2) is PORT-B's letter-free part (PROVED), at the cells'
  s_u.
- K_rec^r ≤ C1G_Pi1L2/C1GL2, rounded up. This is valid because C1G_Pi1L2 = rup(K_rec^r C1GL2).
- z′ and 𝔯_♯ are the provider table's (supbb's proved bounds).
- b is the cell's τ₂ upper end.

The sup of the product inside C_(1,ϱ) is bounded by the product of the sups. That is valid, and looser than the
evaluator's joint face maximum.

### 4.3 Values on the partial store

| quantity | value | label |
|---|---|---|
| s_ρ, 70 chunks, s_u = 0.125 (the choice), cells refined by C_((∞,ϱ),ν) to 1,740 | **2.918 × 10¹⁰** (ln 24.0967) | FLOAT |
| s_ρ, 70 chunks, s_u = 2 / 4 | 7.347 × 10⁹ / 5.216 × 10⁹ | FLOAT |
| s_ρ, 46 chunks, s_u = 0.125 / 2 / seam (unrefined cells, 848) | 3.598 × 10¹⁰ / 9.048 × 10⁹ / 1.013 × 10¹⁰ | FLOAT |
| s_ρ, evaluator stub (WPH row th0.6875, e^lrs/4) | 4.109 × 10⁹ | FLOAT (the evaluator) |
| s_η0, store | not built | — (§4.5) |
| s_η0, evaluator stub (e^les/4) | 3.328 × 10⁸ | FLOAT (the evaluator) |
| C_(1,ϱ)^Π(ν), 70 chunks at 0.125: max over cells / at s_ρ's cell | 257.8 / 152.3 | FLOAT (letter-free part PROVED) |
| k₁^(0,ν,r,ℵ) range over cells | 1.843 – 6.394 | PROVED |
| K_rec^r at s_ρ's cell | 1.5587 | PROVED |
| CrL2 at s_ρ's cell | 0.0013483 | PROVED |
| k₂^z = (1 − 𝔰₁)⁻¹ max q₁ | 9.1976 | FLOAT (the dump's nodes; the store holds no q₁, 87:4486) |
| sup R³ | 1615.14 | FLOAT (the dump's nodes; PORT-B keeps no upper end of R) |
| 𝔵^z | 0.2 | FLOAT (the evaluator's design x; see §4.6) |
| 𝔰₁ | 1.1636501258745998 × 10⁻⁴ | FLOAT (the dump's k_s1) |
| fx | 1.0116994 | FLOAT (1/(1 − 𝔵^ψ_q), the dump's x_fx, as F) |
| 𝔗_ν, ν | 6.078222, 3.6517 × 10⁻⁴ | computed (exact arithmetic, rounded outward) |

- s_ρ's cell is t ∈ [−0.0997, −0.0844], σ ∈ [0.1875, 0.2188], x ∈ [−0.0625, −0.0313].
- The term 4k₁C_(1,ϱ) + k₂^z leads on every cell.
- The refinement (the top 16 cells bisected per level) moved s_ρ from 4.957 × 10¹⁰ to 2.918 × 10¹⁰ in eight levels. It
  was still moving 0.9 % per level, so more levels would lower it a little.

**Why the store's s_ρ is 7.1 times the stub's.**
- At s_ρ's cell, C_(1,ϱ)^Π is 4.2 times the evaluator's largest node value of the same term (t·C1rx_ = 36.4).
- k₁ is 1.5 times the evaluator's largest (6.30 against at most 4.24).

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

### 4.6 𝔵^z and the store's k₃

𝔵^z = 𝔰₁ sup k₃^z (6662). H's s1 run takes x_z as its first argument, and R-WP-PROV step 2b runs it at 0.2, so with
H's 𝔰₁^Ξ the condition 𝔵^z ≤ 0.2 holds by construction. cinf then takes x_z from the s1 file (`--s1-file`, checked
against the cells' s1 and store digest).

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
| `k1_0nu`, `K_rec_r`, `zp`, `rsharp` | k₁^(0,ν,r,ℵ) and its inputs |
| `face_int` | the face integral bound |
| `k2z` | k₂^z |
| `meta` | JSON: s1 exactly, the store digest, every label, md5s |

The current file is out/cinf_p70_auto.npz (md5 f5f975f60d161d0593b37907f43b2069).

G's μ-form is `cinf.cpv_rho(C1rho_mu, krec_rho, k2z, fx)` = fx max(C_(1,ϱ)(μ), 𝔨_rec^ϱ + k₂^z) (6415). G supplies
𝔨_rec^ϱ; WP-G1's notes find C_(P,ϱ)^v = 𝔨_rec^ϱ + k₂ on every node.

## 5. Hook points

1. `portrun.EntryPi3._scan(self, I, kd_u, e7)` returns s_u. `sufix.install(spec, PR)` replaces it so that it returns
   the choice (a `SuVal`, a float carrying the spec), with no scan.
2. `portrun.EntryPi3._u1(self, I, kd, su)` returns (𝔲₁ upper, 𝔲₁⁻¹ upper) per cell. The patch calls PORT-B's own code
   for a constant and `SuSpec.cell_range` for the seam form. `sufix.uninstall` restores both methods.
3. `sufix_run.py CHOICE SHA wpfrun.py 1 A` runs F's own main with the choice. It refuses when the file's sha256, the
   .sha256 beside it and the named sha differ. It works with WP-PROV2's patched wpfrun (s1 from WPPROV_S1), which it
   does not duplicate.
4. `wscan.py`:
   - candidate `choice` (WSCAN_CHOICE, WSCAN_CHOICE_SHA) writes the C_∞ cells with the frozen choice;
   - WSCAN_CREF refines those cells by C_((∞,ϱ),ν);
   - it sets `wpfrun.CASE` for WP-PROV2's s1 hook.
5. `cinf.py`: the functions `tfrak`, `face_int`, `c1rho`, `k1_0`, `cinf_rho`, `cinf_0`, `cpv_rho`; `store(cells, out,
   theta, s1_file)`; `stub_rows`.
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

## 7. Run procedure (post-pass, pass k)

This follows R-WP-PROV §3's table, with RUN = S/wpdp/runs/p1A, P the provider copy that step 5 uses (S/wpprov after
step I, or S/wpprov2/prov_p1A2) and F1 = S/wpf1. Every job goes through job1.sh or drun.sh, one at a time, with
`free -m` above 4,000 MB. Nothing is written under RUN.

**Preconditions** (R-WP-GF §8, then R-WP-PROV steps 1, 1a, 2, 2b and 2c):
- DONE.json says `complete: true`, and refine.log's last line says `hot: 0`;
- the four installs and the gphi records of all four elements are in place;
- `rundigest.py $RUN --out $P/out/pass_k/digest.json` gives D_k;
- K₃ comes from `storeprov.py k3`, and H's s1 run at x_z = 0.2 has been written as an s1 file:
  `s1file.py make-h $P/out/pass_k/s1.json --case 1 A --store-digest D_k -- 0.2 <K₃> 0.0003 0.001875
  0.00022499683598199398 6`, with its .sha256;
- the dumps at 𝔰₁^Ξ exist (step 2c). cinf's FLOAT stubs (q₁, R) are read from the dump named in the cells' meta.

**F1-a. The scan** (once per pass, before any constant):

    cd S/wpf1/code
    WPF1_PROV=$P WPPROV_PATH=$P/prov WPPROV_STORE=$RUN WPPROV_PURE=1 WPPROV_CASE=1A \
    WPPROV_S1=$P/out/pass_k/s1.json WPPROV_ACCT=S/wpf1/out/pass_k/scan_acct.json WSCAN_OUT=S/wpf1/out/pass_k \
    WSCAN_SAVE=none ./job1.sh scan_k.log 5400 python3 wscan.py scan_k
    python3 sufix.py choose S/wpf1/out/pass_k/wscan_scan_k.jsonl S/wpf1/out/pass_k/su_choice.json pass_k

- Inputs: RUN at digest D_k, s1.json (its sha256), P's code.md5.
- Output: wscan_scan_k.jsonl, then su_choice.json and its .sha256. `choose` prints SHA_u.
- Checks: 20 lines, each with store_digest D_k, s1 = 𝔰₁^Ξ and one set of provider md5s (`choose` refuses otherwise).
  Record SHA_u before step F1-b.

**F1-b. F_k with the frozen choice.** This replaces step 5's command, everything else as R-WP-PROV writes it:

    $P/drun.sh $RUN F_k $P/cons/wpf/out/wpfrun_s1_A.json pass_k_f.log 5400 env WPPROV_STORE=$RUN WPPROV_PURE=1 \
      WPPROV_S1=$P/out/pass_k/s1.json WPPROV_ACCT=… python3 S/wpf1/code/sufix_run.py \
      S/wpf1/out/pass_k/su_choice.json SHA_u wpfrun.py 1 A

Checks:
- rc 0, `moved: false`, digest D_k;
- the log's line `SUFIX choice … sha256 SHA_u`;
- the output's su2 is the choice;
- log10 W equals the scan's line for that s_u bit for bit (the same computation; checked on the 70 chunks, §2).

**F1-c. The C_∞ cells and the row constants:**

    WPF1_PROV=$P WPPROV_PATH=$P/prov WPPROV_STORE=$RUN WPPROV_PURE=1 WPPROV_CASE=1A WPPROV_S1=$P/out/pass_k/s1.json \
    WPPROV_ACCT=S/wpf1/out/pass_k/cells_acct.json WSCAN_OUT=S/wpf1/out/pass_k WSCAN_CANDS=choice \
    WSCAN_CHOICE=S/wpf1/out/pass_k/su_choice.json WSCAN_CHOICE_SHA=SHA_u WSCAN_SAVE=choice WSCAN_CREF=16 \
    ./job1.sh cells_k.log 5400 python3 wscan.py cells_k
    ./job1.sh cinf_k.log 600 python3 cinf.py store S/wpf1/out/pass_k/wscan_cells_k_choice_cells.npz \
      S/wpf1/out/pass_k/cinf_k --s1-file $P/out/pass_k/s1.json --dump <the dump at 𝔰₁^Ξ>
    ./job1.sh cinf_selftest_k.log 300 python3 cinf.py --selftest

Checks:
- cells_k's W equals F_k's;
- cinf refuses unless the s1 file's sha256, its value and its store digest equal the cells' meta;
- 𝔵^z is taken from the file's x_z;
- s_ρ is finite;
- the selftest passes;
- record the md5s of cinf_k.npz and cinf_k.json.

**F1-d. The consumers.**
- G (WP-G1) reads cinf_k.npz (C_((∞,ϱ),ν), C1rho_mu, k2z) and su_choice.json by SHA_u.
- H takes s_ρ from cinf_k.json.
- G's and H's outputs record SHA_u and the md5 of cinf_k.npz beside D_k.
- If the digest moves between F1-a and R-WP-PROV step 9, the pass is repeated from step 1, as R-WP-PROV says.

**Undo**: delete S/wpf1/out/pass_k. Nothing else is written.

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
- On the 70 chunks, Σ^Π is proved on 22 % of the cover cells against 70 % on the copy, and W at 0.125 rises from
  12.4716 to 12.6926. That is PORT-B's bracket on the store-served letters; I report it and did not look further.
- On the 70 chunks the data-defined seam set (28 cells at t ∈ [−0.145, −0.023]) is not SCOPE-P's set of K₃-hot leaves.
  I did not hold it against the k3 letters.
- ν = μ^θ with θ = 11/16 is taken from WPH's row and the WPF dump. cinf takes `--theta`; θ is not chosen here.
- The bound for C_(1,ϱ)^Π is decoupled (§4.3). The refinement of the C_∞ cells was still moving 0.9 % per level at
  level 8.
- The store's s_ρ and the stub's are both FLOAT. They are not compared as measurements.
