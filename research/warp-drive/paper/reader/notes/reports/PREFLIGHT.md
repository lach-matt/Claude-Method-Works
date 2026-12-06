# PREFLIGHT: the targets the proved route can reach, measured in float (WP-A of SCOPE-R)

> **Fixed copy (R-PREFLIGHT, 2026-12-06).** The committed report (md5 34f3da35) with the review's fixes
(S/reader/reviews/R-PREFLIGHT.md). > Every change is marked ⟦R: …⟧ or set in a paragraph that starts ⟦R⟧. Nothing else
was changed. Figures marked > "computed (R)" come from the reader's runs in S/rpflt/, chiefly RC7cr, which is C7p with
the text's faces. > Chapter 87 line numbers are 6a21e38a's, the text this report read. At 19:00 the chapter became
134adfed > (P-SLABTXT); text was added, so add 3 to lines after 3747 and 43–57 to lines after 6015.

S = the scratchpad. All work is in S/pflt/: NOTES.md, k3scan/, probe/, run/ and draft/. No repository file was edited,
nothing was committed, and nothing was written in the repository root. S/bsolv/ was not touched. S/prodprep/ was only
read (its configuration and the segment-0 check). No running process was touched. S/rig*, S/comb27/, S/scoper/ and
S/pres2/ were only read; what was needed was copied or imported read-only with bytecode writing off. Nothing under
method/, drive/, extracted/ or recovered/ was read. No Workflow tool and no subagents. Every computation ran alone, at
nice 19, autogroup 10, oom_score_adj 800, BLAS threads 1, under 2.5 GB ⟦R: an RSS watcher in run/runR.sh for the
evaluator runs; `ulimit -v` for the K₃ scans⟧, with at least 10,162 MB available at its start. Every background command
had a timeout under 100 minutes. In all: 64 evaluator runs, every one rc 0 (run/runs.done), with peak RSS at most 2,098
MB and wall times up to 43.9 minutes (9.4 hours in all). The longest runs came late, when the production rule and the
reference solve held most of the four cores and a nice-19 job got about a fifth of one. There were also 8 K₃ scan jobs,
all rc 0 (k3scan/jobs.done).

Sources: chapters/87-ten-l5.md (md5 6a21e38a; line numbers below are this text's), proofs/P-APPC2.md (md5 443c510e),
the reports SCOPE-R (S/reader/reports, md5 3b66c0ee), COMB27 (md5 54092958), RIG-LIE2 (md5 74090767), P-RES2 (md5
c25011a2) with its meas_tables.md (md5 82b3acb8), and B-SOLV (notes/reports, md5 842bca75). The code opened:
comb27/levelM_dz.py (md5 38c26247), rig4l2/nodeval.py, cells.py and k3b.py (imported, not copied), pres2/levelS.py.
SCOPE-R's findings were not taken on trust: each one used here was re-derived by a run of my own, and the report says
where they differ.

Labels: **(computed)** read from a run record or computed here; **(deduced)** read from the chapter or the code, or
argued from them; **(estimated)** a cost or size not measured; **(read)** taken from a report without re-deriving it.
Figures are log₁₀ f/10 and log₁₀ ϱ/10 (= log₁₀ ϱ_t) unless a table says otherwise. Case order is (1, D_A), (2, D_A),
(1, D*), (2, D*); Appendix C's own order is used only where its figures are quoted as printed. Run names: XSC is COMB27's
record; R* are §3's restricted controls; RG* are §4's; KF* are §2's; T5* are §5's; XF1 is §6's; C7, C7g, C7r and C7s*
are §7's.

## 0. Summary

**Provisional targets (computed: full-rule runs of COMB27's evaluator with all four changes; log₁₀ f/10 / log₁₀ ϱ_t,
rounded down to two decimals).** The rule row comes first; the same-floor row, the largest ϱ_t at the same rounded f, is
in brackets where it differs.

| case | present pins | all changes (C7; C7r in (2, ·)) | slack: K₃ = 1.08 L, per cell ×1.02 to ×1.08 | seed 1, chart g |
|---|---|---|---|---|
| (1, D_A) | −20.62 / −20.47 | **−21.13 / −21.09** (−21.13 / −20.37) ⟦R: with the text's faces (RC7cr, computed (R)): −21.20 / −20.95 (−21.20 / −20.26)⟧ | −21.14 to −21.16 / −21.06 to −21.09 (−20.35 to −20.56) | −20.87 / −20.52; slack 1.08: −20.91 / −20.58 |
| (2, D_A) | −19.53 / −19.41 | C7 **−19.98 / −19.41**; ⟦R: if a cover proves K₃ = L, the best case:⟧ C7r −19.98 / −19.98 (−19.98 / −18.88) ⟦R: with the text's faces, f ≈ −20.03 (estimated)⟧ | −19.98 to −20.01 / −19.95 to −19.98 (−18.93 at 1.08) | — |
| (1, D*) | −27.70 / −27.53 | **−28.31 / −28.05** (−28.31 / −28.04) | −28.32 to −28.35 / −28.11 to −28.13 | −27.96 / −27.69; slack 1.08: −28.00 / −27.84 |
| (2, D*) | −24.70 / −24.66 | C7 **−25.13 / −25.01**; ⟦R: if a cover proves K₃ = L, the best case:⟧ C7r −24.98 / −25.00 | −25.03 to −25.05 / −25.01 to −25.03 | — |

- **Every present f pin must move down** (computed). The f pins fall by 0.43–0.61 decades in the element charts (0.28 in
  (2, D*) with K₃ = L), and by 0.25 and 0.26 in seed 1's chart g. Almost all of it is 𝒢^Φ in place of the program's
  conversion. ϱ_t at the rule row falls by up to 0.62. The same-floor rows recover it in the D_A cases, but not in D*.
  ⟦R: Two corrections this report did not carry move f further. (i) The faces with the text's weight φ(τ₁, τ₂) and
  the inner face's corner: −0.071 in (1, D_A) (computed (R): RC7cr; ϱ_t at the rule and same-floor
  rows rises by 0.11–0.14 as the rule re-chooses x), about −0.05 in (2, D_A) (estimated from the
  face integrals at XSC's row), nothing in D\*. (ii) 𝒢^Φ as enclosures in place of P-RES2's node floats: up to −0.16
  more on every f (R-PHI-C, read). The ϱ_t figures are not moved by (ii).⟧
- **What each change costs, in f/10 / ϱ/10 at the rule row** (computed; each against its own baseline):

| change | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| K₃ floored at L (§2) | −0.002 / −0.095 | 0 / 0 | −0.005 / −0.146 | 0 / 0 |
| K₃ replaced by L, with all changes (§7, C7r − C7) | ≡ floor | +0.004 / −0.568 (ϱ binds) | ≡ floor | **+0.148** / +0.015 |
| 𝒢^Φ, chart e (§4) | −0.508 / 0 | −0.428 / 0 | −0.617 / 0 | −0.457 / −0.042 (x re-chosen) |
| 𝒢^Φ, chart g (§4) | −0.254 / 0 | — | −0.258 / 0 | — |
| (d) faces on τ-slabs, with the strip (§5) | +0.005 / +0.005 ⟦R: with the text's faces −0.066 (computed (R))⟧ | −0.018 / −0.018 ⟦R: ≈ −0.07 (estimated)⟧ | 0 / 0 | 0 / 0 |
| (b) one option per slab, on top of (d) (§5) | −0.00002 / −0.00002 | −0.00003 / −0.00003 | 0 (deduced; not run) | 0 (deduced; not run) |
| finer x grid, over K₃ ≥ L (§6) | +0.000 / +0.043 | 0 / 0 | +0.002 / −0.006 | 0 / 0 |
| slack ×1.02 / ×1.08, f only (§7) | −0.009 / −0.033 | −0.009 / −0.033 | −0.010 / −0.035 | −0.042 / −0.067 |

- **The offset (item 3; computed and deduced).** levelM_dz.py forms four constants as maxima over the *lists* of
  choices before the loop: HMAX (𝔥), R22 and R22Q (𝔵^ψ, 𝔵^ψ_q) and G1X (𝔤₁ = 1 + 2 max s_b). The text forms each with
  the row's own 𝔰₁, s_b and θ. Restricting the lists to one row lowers them, which raises the figure. Setting the four
  back to their list values reproduces the XSC records exactly in all four cases. **The per-row baseline is the text's.**
  The records are conservative by 0.008–0.016 decades at their own rows. That is not an error, but it gives targets away.
- **The production's margin (computed against read and estimated figures; §8).** In (1, D_A) the running production
  (p = 52, M = 184) has about seven decades on f. On ϱ the worst element, (2,1), has 1.26 decades at the present pin
  against an expected B₃ ≈ 1.2·10⁻²⁴, and 0.64 at C7's rule row. ⟦R: The "0.06 if B-SOLV's chart factor ×3.8 applies in
  full" is withdrawn: the chart factor is already inside 2𝒢^ϱ_ij. With the text's faces the rule row's margin is
  0.78, and R-PHI-C's allowance on the factor, up to −0.27 with the present enclosures, is not measured in D_A.⟧ It is
  1.2–2.5 decades at the same-floor row (1.36), in chart g (1.21), or with f pinned 0.05–0.10 lower on the front
  (2.3–2.5). The floor that p = 52 sets is 1.7 decades or more below every target, so p need not change; the own part at
  M = 184 is what is at stake. **In D\*** the present pins with P-RES2's worst-element factors need p ≈ 57–58 in (2,
  D\*) and 60–61 in (1, D\*), with one more in (1, D\*) at C7. That is two more than B-SOLV's sizing, which used older,
  looser targets. The (1, D\*) interior floor, ≈ 10⁻³³ once converged, then sits only 1.0 decade below the worst element
  (deduced).
- **What could not be settled** (§9): K₃ over D^κ (L is a proved lower bound, and 1.08 L an assumption); the strip
  extrapolation; which row is pinned once f binds; the production's certificates (none yet); B^Ξ under chart g; the
  per-element factors on layout B; the per-row constants inside the rule; and everything in D\*, which has no solve. ⟦R:
  Also two the report did not list: the faces with the text's weight and corner (§5), and 𝒢^Φ as enclosures (R-PHI-C)
  (§9 items 11 and 12).⟧

## 1. K₃: proved lower bounds against the evaluator's (item 1)

**How L was obtained (computed, k3scan/).** RIG-LIE2's point evaluator (rig4l2/nodeval.evaluate, T-words, Ball
arithmetic; imported read-only) was run on the boundary of D^κ exactly as RIG-LIE2's part1c places its points:
u_b(v) = min(u* − κ(v − ½), (7/2 − v)/κ − 10) − 10⁻⁷, σ on a grid (step 0.02 over [−1, 1], then a finer pass near the
maximum), x in a list. Each point stores its proved *lower* letters, so k3b.k3 (RIG-LIE2's, Ball arithmetic) can be
re-formed at any (s_b, θ, μ) afterwards (k3scan/reform.py). Only points proved inside D^κ (`sure`) count. k₃ is
nondecreasing in every letter, so each point's value is a proved lower bound of K₃ = sup_(D^κ) k₃ at that choice, and
L(θ, s_b) is the largest over the points: a proved lower bound, not the supremum.

- **Checks (computed).** The probe of SCOPE-R re-run reproduces 3,801.29 (1, D_A) and 7,002.10 (1, D*). At RIG-LIE2's
  own constants the scans give 8,614.37 (2, D_A) and 12,752.71 (2, D*), against RIG-LIE2's part1c maxima 8,573.04 and
  12,751.86 and its final points 8,614.12 and 12,753.06. RIG-LIE2's final points, re-formed at every (θ, s_b) of the
  rule (k3scan/cmpfinal.py), raise no entry of any table except (2, D*) at θ = 0.8125, by ×1.000027 (12,752.71 →
  12,753.06 at s_b = 10⁻⁴): immaterial.
- **At COMB27's rule rows (computed):**

| case | θ, s_b, μ | K₃ the evaluator used | L | ratio |
|---|---|---|---|---|
| (1, D_A) | 0.6875, 3·10⁻⁴, 10⁻⁵ | 2,749.65 | **3,801.29** | L = ×1.382 the value used |
| (2, D_A) | 0.75, 10⁻⁴, 3·10⁻⁵ | 8,209.20 | 5,644.98 | used = ×1.454 L |
| (1, D*) | 0.75, 10⁻³, 10⁻⁶ | 5,669.59 | **7,002.10** | L = ×1.235 the value used |
| (2, D*), rule's optimum | 0.875, 10⁻⁴, 3·10⁻⁶ | 14,363.91 | 7,649.88 | used = ×1.878 L |
| (2, D*), the pins' row | 0.8125, 10⁻⁴, 3·10⁻⁶ | 26,013.3 | 12,753.06 | used = ×2.040 L |

- **Over every (θ, s_b) of the rule (computed; 7 θ × 5 s_b per case, from the KF1 records' k3floor):**

| case | L / K₃ used, by θ = 0.5, 0.625, 0.6875, 0.75, 0.8125, 0.875, 1 (s_b ≤ 10⁻³; s_b = 10⁻² within 0.015) |
|---|---|
| (1, D_A) | 1.774, 1.503, 1.383, 1.282, 1.202, 1.143, 1.066 — **L above the evaluator everywhere** |
| (2, D_A) | 0.499, 0.586, 0.636, 0.688, 0.737, 0.784, 0.863 — the evaluator above L everywhere |
| (1, D*) | 1.679, 1.454, 1.337, 1.236, 1.161, 1.080, **0.974** — L above except at θ = 1 |
| (2, D*) | 0.350, 0.389, 0.417, 0.451, 0.490, 0.533, 0.623 — the evaluator above L everywhere |

- **What this settles and what it does not (deduced).** In (1, ·) the evaluator's K₃ is below a proved bound at every
  choice the rule could take (but θ = 1 in (1, D*)), so every target there must move. In (2, ·) no violation is shown:
  SCOPE-R's caveat 1 is answered at COMB27's θ. But L is a lower bound of the supremum, so "the evaluator is above L"
  does not prove the evaluator is above K₃. And the converse matters more: a proof uses the cover's upper bound U, not
  the growth model's float. If the cover proves U near L in (2, ·), as RIG-LIE2's covers came within ×1.33 of L in
  (1, ·), the proved K₃ is *lower* than the one the evaluator uses, by ×1.4–1.9 at the rows the rule takes. §7
  measures that too (K₃ replaced, not floored).

## 2. K₃ floored at L, 1.05 L, 1.10 L and 1.32 L, the rule re-choosing (item 2)

COMB27's evaluator was copied (run/levelM_dz.py, patched by run/patch1.py: md5 51d68408) with a table PF_K3T of
L(θ, s_b) and a factor PF_K3FAC; at each (θ, s_b) it uses max(K₃ evaluated, factor × L). The full rule then re-chooses
θ, θ₂, s_b, split and x. Without the switches the copy reproduces COMB27's XSC records exactly (run F0, computed).
Figures are log₁₀ f/10 and log₁₀ ϱ/10 of the rule's row (the row of largest min(f, ϱ), the first on ties).

| case | XSC (record) | K₃ ≥ L | ≥ 1.05 L | ≥ 1.10 L | ≥ 1.32 L |
|---|---|---|---|---|---|
| (1, D_A) | −20.61750 / −20.46780 | −20.61947 / −20.56320 | −20.61947 / −20.54201 | −20.62043 / −20.62189 | −20.62516 / −20.51559 |
| row: θ, x, 𝔰₁ | 0.6875, 0.2, 1.1637·10⁻⁴ | 0.6875, 0.3, 1.2626·10⁻⁴ | 0.6875, 0.3, 1.2025·10⁻⁴ | 0.6875, 0.35, 1.3391·10⁻⁴ | 0.625, 0.6, 1.3064·10⁻⁴ |
| (2, D_A) | −19.52882 / −19.40808 | = XSC (computed) | = XSC (deduced) | = XSC (deduced) | = XSC (computed) |
| (1, D*) | −27.69710 / −27.52847 | −27.70243 / −27.67421 | −27.72362 / −27.67421 | −27.72725 / −27.60208 | −27.77174 / −27.60236 |
| row: θ, s_b, x, 𝔰₁ | 0.75, 10⁻³, 0.65, cap | 0.75, 3·10⁻⁴, 0.75, 1.7276·10⁻⁴ | 0.75, 3·10⁻⁴, 0.75, 1.6453·10⁻⁴ | 0.75, 10⁻³, 0.85, cap | 0.8125, 10⁻³, 0.65, cap |
| (2, D*) | −24.69334 / −24.69048 | = XSC (computed) | = XSC (deduced) | = XSC (deduced) | = XSC (deduced) |

- **(2, ·) (deduced from §1's table):** factor × L is below the evaluator's K₃ at every (θ, s_b) for factors up to
  1.10 in (2, D_A) and up to 1.32 in (2, D*) (largest L/K₃ 0.631); at 1.32 in (2, D_A) the floor binds only at θ = 0.875
  and 1, which the rule does not take (computed: the run equals XSC).
- **f barely moves in (1, D_A); ϱ is incidental (computed, deduced from the code).** In D_A the closing sets f:
  lf = log split + log ε − log 𝒞_f (levelM_dz.py 2584), independent of K₃ and 𝔰₁ at a fixed row. K₃ moves
  f only by moving the rule to another row. Once f binds, the rule's ϱ is whatever that row carries: the rule keeps the
  first row of largest min(f, ϱ), not the largest ϱ among rows of equal f. So ϱ is not monotone in the factor
  (1.32 L's −20.51559 is above 1.10 L's −20.62189).
- **The rounded figures, taking the row of largest ϱ among the rows whose f rounds down to the rule row's two decimals**
  (the "pin row"; COMB27 §2 pinned (2, D*) this way, "at least as good in both figures"), from the records' best row per
  θ (computed):

| case | XSC | L | 1.05 L | 1.10 L | 1.32 L | present pins |
|---|---|---|---|---|---|---|
| (1, D_A) f / ϱ_t | −20.62 / −20.27 (θ 0.625) | −20.62 / −20.57 | −20.62 / −20.55 | −20.63 / −20.42 (θ 0.625) | −20.63 / −20.52 | −20.62 / −20.47 |
| (1, D*) f / ϱ_t | −27.70 / −27.53 | −27.71 / −27.68 | −27.73 / −27.68 | −27.73 / −27.61 | −27.78 / −27.61 | −27.70 / −27.53 |

- **Against the pins (computed).** K₃ at L already breaks (1, D_A)'s ϱ_t on the rule's own row (−20.57 against −20.47)
  and both pins of (1, D*) (f −27.71, ϱ_t −27.68 against −27.70, −27.53). These confirm SCOPE-R's §1.2 on the full rule
  rather than at a fixed choice; the full rule recovers little: (1, D_A) −0.0020 / −0.0954 against SCOPE-R's −0.0010 /
  −0.0945, and (1, D*) −0.0053 / −0.1457 against −0.0067 / −0.1473 (each against its own baseline).
- **An observation the pins did not use (computed).** At XSC itself the (1, D_A) record's θ = 0.625 row has f −20.61947,
  which rounds to the same −20.62, and ϱ −20.26312: the present ϱ_t pin could have been −20.27. Pinning the rule row
  rather than the pin row cost (1, D_A) 0.20 decades of ϱ_t that it now needs.

## 3. The offset (item 3)

**Which quantities depend on the lists of choices (deduced from the code, confirmed by runs).** levelM_dz.py forms four
quantities before the choice loop, as maxima over the lists of choices, not per row:

| quantity | where (levelM_dz.py) | formed as | the text's |
|---|---|---|---|
| HMAX (𝔥 in 𝔨_♯, (1 − 𝔥)⁻¹, k_tr, K_rec^r, …) | 849 | min(c_*κ/2, max over the (ϑ₁, ϑ₂) pairs of min(ϑ₁Σ₁, ϑ₂Σ₂)) | the row's 𝔰₁ (def:tl5-hftheta-constants, 87:9774–9782: "formed with 𝔰₁ in place of 𝔰₁^v … in 𝔨_♯ and the numbers formed from 𝔥 = 𝔰₁^v") |
| R22 (in 𝔵^ψ: kA, lD, lJ) | 924–979 | max over the s_b list × θ list of the k3b/k3c ratios | the row's s_b, θ, 𝔰₁ (ibid., "in 𝔵^z, 𝔵^ψ and 𝔵^ψ_q") |
| R22Q (in (1 − 𝔵^ψ_q)⁻¹, the factor fx = 1/(1 − x R22Q) at 1737) | 924–979 | the same maximum for 𝔵^ψ_q | as above |
| G1X = 𝔤₁ (CP0v, Csu, Cs0u, the G0r brackets: 1452–1528) | 1378 | 1 + 2 max(s_b list) = 1.02 | 1 + 2𝔰_♭ of the row (def:tl5-hfs-bounds, 87:5620) |

**The runs (computed; restricted to COMB27's row, the rule choosing x only, as SCOPE-R's C0).** R0 is the restricted
run (every list = the row); R1 sets HMAX, R22 and R22Q to the full lists' values; R5 also G1X; R2 sets the text's
per-row value h = 𝔰₁ exactly (PF_HMAX = row 𝔰₁ with the cap switched off).

| case | R0 | + HMAX (R3) | + R22, R22Q (R1) | + G1X (R5) | XSC record | R2 (text, per row) |
|---|---|---|---|---|---|---|
| (1, D_A) | −20.61018 / −20.46025 | −20.61158 / −20.46188 | −20.61354 / −20.46384 | **−20.61750 / −20.46780** | −20.61750 / −20.46780 | −20.60989 / −20.45991 |
| (2, D_A) | −19.51722 / −19.39618 | | | **−19.52882 / −19.40808** | −19.52882 / −19.40808 | −19.51714 / −19.39609 |
| (1, D*) | −27.68258 / −27.51394 | (HMAX = 𝔰₁ already) | **−27.69710 / −27.52847** | −27.69710 / −27.52847 | −27.69710 / −27.52847 | = R0 |
| (2, D*) | −24.67693 / −24.67402 | | | **−24.69334 / −24.69048** | −24.69334 / −24.69048 | −24.67692 / −24.67400 |

- **R5 reproduces the record exactly in all four cases**, so the offset is these four list maxima and nothing else.
  (1, D_A) splits as HMAX 0.0014 / 0.0016, R22 and R22Q 0.0020 / 0.0020, G1X 0.0040 / 0.0040. (1, D*) splits as R22Q
  0.0078 and R22 0.0067 (R4: R22Q alone, −27.69042 / −27.52179); G1X and HMAX do not move it there.
- **Which baseline is right (deduced).** The text forms these constants with the row's own 𝔰₁, s_b and θ, so the
  per-row value (R2) is the text's. The full-rule record is conservative by 0.0076 / 0.0079 (1, D_A), 0.0117 / 0.0120
  (2, D_A), 0.0145 / 0.0145 (1, D*) and 0.0164 / 0.0165 (2, D*) at its own row. Restricting the lists lowered these
  maxima; that is why a restriction raised the figure. The record is not wrong: a maximum over the lists is an upper
  bound of each row's own value, and every constant it enters is nondecreasing in it. It gives the targets away.
- **What this means for §7 (deduced).** Every run below, including the item-7 runs, uses the list maxima, as the
  record does. The text's per-row constants would raise each figure by about these offsets: 0.008–0.016 decades,
  measured only at XSC's rows. That can move a two-decimal pin by 0.01. Building them into the full rule means forming
  them inside the choice loop.

## 4. f with 𝒢^Φ at COMB27's own μ and choices (item 4)

The conversion 𝒞_f was re-formed from P-RES2's 𝒢^Φ_(j′) chunk files (pres2/cv/<case>_v4w<chart>/, read-only), exactly
as P-RES2's levelS does: 𝒞_f = Snorm(√(Σ_j μ^j (Σ_j′ qq[j][j′] μ^(−j′/2) 2𝒢_j′)²)) (run/patch1.py, PF_GRES), in place
of the program's 7^(j′/2) √15 ρ⁻¹. Restricted to COMB27's rows, the rule choosing x (computed):

| case, chart | log₁₀ 𝒞_f: program → 𝒢^Φ | Δ | f/10 | ϱ/10 |
|---|---|---|---|---|
| (1, D_A), e | 3.74712 → 4.25551 | +0.50839 | −20.61018 → −21.11857 | −20.46025, unchanged |
| (1, D_A), g | 3.74712 → 4.00151 | +0.25439 | → −20.86457 | unchanged |
| (2, D_A), e | 3.73973 → 4.16790 | +0.42816 | −19.51722 → −19.94538 | −19.39618, unchanged |
| (1, D*), e | 4.27684 → 4.89350 | +0.61666 | −27.68258 → −28.29923 | −27.51394, unchanged |
| (1, D*), g | 4.27684 → 4.53468 | +0.25785 | → −27.94042 | unchanged |
| (2, D*), e | 4.23941 → 4.71230 | +0.47289 | −24.67693 → −25.13407 | −24.67402 → −24.71618 (x 0.45 → 0.5) |

- **𝒞_f does not depend on the choices.** Re-formed at COMB27's μ it equals P-RES2's to every printed digit (P-RES2 ran
  at the same μ: 10⁻⁵, 3·10⁻⁵, 10⁻⁶, 3·10⁻⁶). So SCOPE-R's caveat 3 ("a few hundredths") is nil (computed).
- **In D_A f falls by exactly Δ log₁₀ 𝒞_f and ϱ does not move**, since lf = log split + log ε − log 𝒞_f (computed,
  deduced). In (2, D*) the rule re-chose x (0.45 → 0.5, 𝔰₁ to its cap) and recovered 0.016 of the 0.473: f −0.45714 and ϱ
  −0.04216 against R0 (−0.44073 and −0.02570 against the XSC record) (computed). In (1, D*) x stays at its cap level and
  f falls by the full Δ.
- **Seed 1's global chart g** recovers 0.25400 of 0.50839 in (1, D_A) and 0.35881 of 0.61666 in (1, D*) (computed).
  B^Ξ under g is not measured here (§9).
- P-RES2's 2 max_J 𝒢^ϱ factors (10^2.187, 10^2.187, 10^3.966, 10^3.492 for the four cases) do not enter the evaluator's
  ϱ. P-APPC2 moves them into the per-element targets ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) (eq:appc-target), so they appear in §8, not
  here (read).
- ⟦R⟧ **These are P-RES2's values at its lattice nodes, in float (R-PHI-C, read).** They give a lower estimate of each
  supremum, not an enclosure.
  - On 𝒞_f: at P-RES2's (1, D\*) maximum node the text is ×0.953 of P-RES2's v4w at k = 3; k = 4 was not measured.
    With the present enclosures in place of the floats, log₁₀ 𝒞_f rises by up to 0.16, so every f falls by up to 0.16
    more.
  - On the factor of ϱ_t: (1, D\*) 3.966 → ≥ 4.008 (+0.042); (2, D\*) ≤ +0.015; D_A not measured. With the present
    enclosures an element's allowance can fall by up to 0.27 decades.
  - 𝒢^ϱ_ij needs the production's ĝ (R-PHI-C F1).
  None of this is in the figures below, and the slack of §7 does not cover it: the slack leaves 𝒞_f unchanged.

## 5. Faces and options on τ-slabs (item 5)

**The switches (run/patch5.py over patch1; levelM_pf5.py md5 e2ee917e, levelM_pf7.py 04ddb396; deduced from the code).**
COMB27's evaluator forms the face integrals as trapezoids over grid nodes: S_F over the two faces, S_M, 𝔯_M (r_M^ρ,
r_M^0), ε_M, and C_(P,ϱ)^p's integral. The options are fixed per node. PF_TAU takes four switches:

| switch | what it does | its status |
|---|---|---|
| step | each cell of the nodes split into 4 slabs; on each slab the maximum of the piecewise-linear log values, times its width (an upper sum of the interpolant, not a trapezoid) | a bound on the interpolant, not on the function between nodes ⟦R: the code never reads this switch: the slabs are on whenever PF_TAU is non-empty⟧ |
| tau | the slabs taken in the text's τ: the outer face's column at v_j sits at τ = u + κ(v_j − ½) and ends at its own boundary of D^κ; the inner face's at τ = v + κ(u_i + 10); the u-on integrals take each slab's maximum over the window [e_k − κ(v_max − ½), e_(k+1)] | ⟦R: the text's faces in position only. Σ₂ is sampled on the grid's u-rows and the strip row, so its corner u = u* − κ(v − ½) is missed; the weight is the evaluator's φ(u, v), not the text's φ = Φ_o(τ₁) + Φ_i(τ₂) (SCOPE-R §4(d); SLAB-G (iii))⟧ |
| strip | every column continued linearly in log from its last node to u* | **estimated**: an extrapolation, not a bound |
| opt | the options fixed per slab, not per node: on each slab the option whose window maximum of S_M's integrand is least (the old option winning ties); 𝔯's choice follows S_M's | SCOPE-R §4(b)'s Borel choice; 195 options per slab |

(d) is step, tau and strip together; (b) is opt on top of (d). The runs are full-rule, at the evaluator's K₃ and the
program's 𝒞_f, so each is compared with the XSC record.

**The runs (computed: full rule, levelM_pf7.py, the evaluator's K₃ and the program's 𝒞_f; f/10 / ϱ/10 [rounded down]).**
(d) is against the XSC record; (b) is against (d).

| case | XSC (record) | (d): step, tau, strip | Δ (d) | (b): + opt | Δ (b) |
|---|---|---|---|---|---|
| (1, D_A) | −20.61750 / −20.46780 [−20.62 / −20.47] | −20.61250 / −20.46280 [−20.62 / −20.47] (same row) | **+0.00500 / +0.00500** | −20.61252 / −20.46282 (same row) | −0.00002 / −0.00002 |
| (2, D_A) | −19.52882 / −19.40808 [−19.53 / −19.41] | −19.54695 / −19.42621 [−19.55 / −19.43] (same row) | **−0.01813 / −0.01813** | −19.54698 / −19.42624 (same row) | −0.00003 / −0.00003 |
| (1, D\*) | −27.69710 / −27.52847 [−27.70 / −27.53] | −27.69710 / −27.52847 [−27.70 / −27.53] (same row) | **0 / 0** (to 10⁻⁵) | not run | 0 (deduced) |
| (2, D\*) | −24.69334 / −24.69048 [−24.70 / −24.70] | −24.69334 / −24.69048 [−24.70 / −24.70] (same row) | **0 / 0** (to 10⁻⁵) | not run | 0 (deduced) |

**Each quantity's part, at the rule row (computed from the records' pft and row fields with run/s5attr.py; the
attribution is deduced from levelM_pf5.py 2700–2775).** The slab values are compared with the node trapezoid at the same
row, in log₁₀:

| case | ΔS_F | ΔS_M | Δ𝔯_M^ϱ | Δ𝔯_M^0 | Δε_M | S_M's share of S_F + S_M (slab values) | f and ϱ from S_F / from S_M |
|---|---|---|---|---|---|---|---|
| (1, D_A) | −0.073 | +0.053 | +0.052 | +0.046 | +0.047 | 0.58 | +0.035 / −0.027 |
| (2, D_A) | −0.010 | +0.044 | +0.041 | +0.036 | +0.033 | 0.53 | +0.005 / −0.023 |
| (1, D\*) | −0.793 | +0.015 | +0.015 | +0.015 | +0.015 | 0.77 | closing slack: 0 / 0 (it would be +0.353 / −0.005 if the closing bound) |
| (2, D\*) | −0.385 | +0.012 | +0.012 | +0.011 | +0.012 | 0.50 | closing slack: 0 / 0 (it would be +0.237 / −0.004 if the closing bound) |

- **How each enters (deduced from the code).**
  - **S_F and S_M** enter f only through their sum, in the closing: ε = min(0.1/(K_c(S_F + S_M)), the 𝔰₁ route).
  - **ε_M** enters ϱ's first route only, as ε_M η₀ against the convergence term. At every rule row of XSC and C7 that
    term is 9 to 12 decades below the convergence term, so ε_M's change cannot move ϱ.
  - **𝔯_M^ϱ** enters the second route. That route stands 0.8–3.3 decades above the binding first route at those rows,
    so 𝔯_M^ϱ cannot move ϱ either.
  - **𝔯_M^0** enters only through η₀, inside the ε_M term.
- **So in D_A the whole of (d) is S_F + S_M through the closing**, which binds there (by 0.011 and 0.009 decades at
  XSC's rows), and ϱ moves with f because its first route carries the same ε. In (1, D_A) the upper sum lowers S_F by
  more than it raises S_M: f gains 0.005. In (2, D_A) S_F barely moves, S_M rises, and f loses 0.018.
- **In D\* the closing is slack at COMB27's rows**, by 0.72 decades (1, D\*) and 1.00 (2, D\*). There (d) cannot move
  either figure at a fixed row (deduced), and only a re-choice of row can. The runs agree (computed): the rule keeps
  XSC's row in both D\* cases, and the figures are unchanged to 10⁻⁵. The slabs lower S_F by 0.79 and 0.39 decades and
  widen the closing's slack to 1.06 and 1.23 ⟦R: an artefact of the missed corner. With the text's faces S_F moves by
  −0.02 and +0.004, and the slack stays within a few hundredths of 0.72 and 1.00 (computed (R) / estimated)⟧. That slack
  is room the D\* targets do not use, because f there is set by the 𝔰₁ route, through sup W, which item 5 leaves a
  maximum over nodes (§9).
- ⟦R⟧ **The faces with the text's weight and corner (computed (R)).** On SLAB-G's dumps of XSC's rows, the report's
  `pf_sf` body reproduces the ΔS_F above to four decimals. Two switches added in S/rpflt/run/levelM_pf7c.py repair it:
  - `corner` refines the inner face's rows to 5·10⁻⁴ through the corner;
  - `tauw` puts φ(τ₁, τ₂) at each node.
  ΔS_F against the record, 4 slabs:

  | case | as above | + corner | + corner + φ(τ) | direct quadrature, φ(τ) |
  |---|---|---|---|---|
  | (1, D_A) | −0.0731 | −0.0015 | +0.0795 | +0.0664 |
  | (2, D_A) | −0.0101 | +0.0127 | +0.0878 | +0.0670 |
  | (1, D\*) | −0.7933 | −0.7224 | −0.0244 | −0.0765 |
  | (2, D\*) | −0.3846 | −0.3468 | +0.0036 | −0.0267 |

  So in D_A the text's S_F is above the record, as SLAB-G found, and (d)'s +0.005 in (1, D_A) is an artefact.
  The rule with both switches (RC7cr) is in §7.
- **(b) costs nothing measurable.** The evaluator already takes, at each node, the pointwise least of its options. One
  option per slab can only be worse, and it is worse by 2–3·10⁻⁵ decades (computed). S_M at the row is unchanged at
  three decimals, and Δ𝔯_M^ϱ moves by at most 0.004.
- **(b) was not run in D\*** (deduced nil). One option per slab can only raise S_M and 𝔯, and in D_A that moved the
  figures by 10⁻⁵. In D\* S_M enters only through the closing, which is slack, and 𝔯 only through routes that do not
  bind.
- **The strip is in every (d) and (b) figure**, and it is an extrapolation, not a bound (§9).

## 6. A finer x grid near the needed 𝔵^z (item 6)

**The levels (computed, run/mk6.py on the KF1 record).** The rule takes x from a list of 31 levels (0 to 0.95) and
sets 𝔰₁ = min(𝔰_max, x/(0.625K₃ + x)) with 𝔰_max = min(s_b, c_*κ_m/2, capv) (levelM_dz.py 2498–2507, read by
SCOPE-R). The text allows any 𝔵^z in [0, 1). XF1 is KF1 (K₃ floored at L) with three additions:
- the level xcap at which 𝔰₁ meets its cap on the KF1 row: 0.534669, 0.384830, 0.753451 and 0.467444 in case order;
- steps of 0.01 between the chosen level's neighbours: 0.25–0.35, 0.2–0.3, 0.7–0.8 and 0.4–0.5;
- nine levels added in each case.

**The runs (computed: XF1 against KF1, full rule, K₃ floored at L, levelM_pf7.py; [rounded down: f / ϱ_t]).**

| case | KF1 rule row | XF1 rule row | Δ f / Δ ϱ | XF1 same-floor row | XF1 next-floor row |
|---|---|---|---|---|---|
| (1, D_A) | −20.61947 / −20.56320 (x 0.3) [−20.62 / −20.57] | −20.61909 / −20.52062 (θ 0.6875, x 0.28) [−20.62 / −20.53] | +0.00038 / +0.04258 | = rule row | −20.62233 / −20.37010 [−20.63 / −20.38] (θ 0.625, x 0.45) |
| (2, D_A) | −19.52882 / −19.40808 (x 0.25) [−19.53 / −19.41] | = KF1 | 0 / 0 | = rule row | [−19.54 / −19.07] (θ 0.6875, x 0.45) |
| (1, D\*) | −27.70243 / −27.67421 (x 0.75) [−27.71 / −27.68] | −27.70056 / −27.68036 (x 0.753451 = xcap, 𝔰₁ at its cap) [−27.71 / −27.69] | +0.00188 / −0.00615 | −27.70793 / −27.65684 [−27.71 / −27.66] (x 0.74) | [−27.72 / −27.63] (x 0.72) |
| (2, D\*) | −24.69334 / −24.69048 (x 0.45) [−24.70 / −24.70] | = KF1 | 0 / 0 | −24.69631 / −24.48248 [−24.70 / −24.49] (θ 0.8125, split 0.9, x 0.85) | as same-floor |

- **What the finer grid recovers (computed).** In (1, D_A) it recovers 0.043 of the 0.095 that K₃ ≥ L cost ϱ at the
  rule row. The rule takes x 0.28, between the default levels 0.25 and 0.3; f is unchanged at two decimals. In (1, D\*)
  the rule takes the cap level itself, and f rises by 0.0019, to −27.70056. That is short of the present pin −27.70 by
  0.0006. **No finer x grid saves the (1, D\*) f pin** (deduced from 𝔰₁ = min(𝔰_max, x/(0.625K₃ + x))) ⟦R: true of x
  alone. The text's per-row constants (§3: +0.0145 at XSC's row) would put this row near −27.686 (estimated). No printed
  figure rests on the present pin, since 𝒢^Φ moves it to −28.31 anyway⟧. At the cap level 𝔰₁ is as large as it can be at
  that row, and a larger x only adds cost. The cap levels of the neighbouring rows (0.7597 at s_b = 10⁻³) lie within
  0.0003 of a level XF1 has (0.76). In (2, ·) the floor does not bind and the rule's levels are unchanged, so nothing
  moves.
- **SCOPE-R's needed value is re-derived (computed, deduced).** The level at which 𝔰₁ meets its cap is
  x = cap·0.625K₃/(1 − cap). That gives 0.7597 at K₃ = L = 7,002.10 (s_b = 10⁻³, COMB27's row, SCOPE-R's figure) and
  0.753451 at the KF1 row's L = 6,944.90 (s_b = 3·10⁻⁴), which is the level XF1 added and the rule took.
- **An observation the pins did not use, again (computed).** In (2, D\*) the recorded front (levelM_pf7.py records every
  row, not only the best per θ) has a row at f −24.69631, which rounds to the same −24.70, with ϱ −24.48248: ϱ_t
  −24.49 against the pin's −24.66. It is a row at split 0.9, which the best-per-θ records of COMB27 do not show.
- In the item-7 runs the finer grid is in place (mk6.py levels from KF1). Its part of C7's change is inside "the rest"
  of §7's decomposition.

## 7. All changes together: provisional targets and slack (item 7)

**The runs (computed).** C7 puts the four changes into one full-rule run per case:
- K₃ floored at L(θ, s_b) (§2);
- 𝒞_f from 𝒢^Φ, element charts e (§4);
- all four slab switches, step, tau, opt and strip (§5);
- the finer x grid of §6 (mk6.py levels from the KF1 record: the default 31, the level xcap at which 𝔰₁ meets its cap
  on the KF1 row, and steps of 0.01 between the chosen level's neighbours).

Each was run twice, under levelM_pf5.py (C7) and levelM_pf7.py (C7p, which also records the (f, ϱ) Pareto front over
*every* row the rule evaluates at cr = 1, not only the best row per θ). The two give identical rule rows in all four
cases (computed). Also:
- **C7g** is C7 with seed 1's global chart g.
- **C7r** is C7 with K₃ *replaced* by L in (2, ·) (levelM_pf8.py, PF_K3SET), where floor and replacement differ (§1).
- **C7s1.02 and C7s1.08** are the slack: K₃ replaced by 1.08 L, and every face integral, 𝔯, ε, R_ϱ, R₀ and sup W
  multiplied by 1.02 or 1.08 per cell (PF_CELLF), x levels moved with K₃ (mk6r.py). In (1, ·), replacing by 1.08 L is
  the same as flooring at it, since 1.08 L exceeds the evaluator's K₃ at every (θ, s_b) there (§1's table: smallest
  L/K₃ 0.974).

**Which row is the target.** The rule's row maximises min(f, ϱ). In every case but (2, D_A)-with-C7r f binds there, so
the row's ϱ is incidental. The recorded front shows how much ϱ another row carries at the same rounded f, or at a
slightly lower one. Three rows are given:
- the rule row;
- the **same-floor row**: the largest ϱ among rows whose f/10 rounds down to the rule row's two decimals, as COMB27
  pinned (2, D*) ⟦R: the same criterion, not the same search. P-APPC2 1361–1364 took the pins' θ, whose pair was the
  looser as printed⟧;
- the **next-floor row**: the same, one hundredth of f lower.


**The provisional targets (computed).** Each figure is unrounded, then [rounded down to two decimals: f / ϱ_t].

| case | present pins f / ϱ_t | C7, rule row | C7, same-floor row | C7, next-floor row |
|---|---|---|---|---|
| (1, D_A) | −20.62 / −20.47 | −21.12201 / −21.08148 **[−21.13 / −21.09]** (θ 0.75, x 0.25) | −21.12633 / −20.36570 **[−21.13 / −20.37]** (θ 0.625, x 0.45) | as same-floor |
| (2, D_A) | −19.53 / −19.41 | −19.97478 / −19.40240 **[−19.98 / −19.41]** (θ 0.75, x 0.24) | = rule row | −19.98048 / −18.98911 [−19.99 / −18.99] (θ 0.6875) |
| (1, D*) | −27.70 / −27.53 | −28.30874 / −28.04449 **[−28.31 / −28.05]** (θ 0.8125, s_b 10⁻³, x 0.5) | −28.30874 / −28.03585 **[−28.31 / −28.04]** (s_b 3·10⁻⁴) | −28.31909 / −27.67421 [−28.32 / −27.68] (θ 0.75, x 0.75) |
| (2, D*) | −24.70 / −24.66 | −25.12709 / −25.00637 **[−25.13 / −25.01]** (θ 0.875, x 0.467444) | = rule row | −25.13370 / −24.99998 [−25.14 / −25.00]; at −25.15: −24.78351 [−24.79] (θ 0.8125, the pins' θ) |

**Seed 1 in the global chart g (computed: C7g runs; the same rows from C7p's front shifted by Δ log₁₀ 𝒞_f).**
In every row f = log split + log ε − log 𝒞_f with one 𝒞_f per μ. Changing the chart therefore shifts every row's f by
the same 0.25400 (1, D_A) or 0.35881 (1, D*), and the C7p front shifted so reproduces both C7g rule rows exactly.

| case | C7g rule row | same-floor | next-floor |
|---|---|---|---|
| (1, D_A) | −20.86867 / −20.51581 **[−20.87 / −20.52]** (θ 0.6875, x 0.28) | = rule row | −20.87233 / −20.36570 [−20.88 / −20.37] |
| (1, D*) | −27.95840 / −27.68036 **[−27.96 / −27.69]** (θ 0.75, x 0.753451 = xcap) | = rule row | −27.96578 / −27.65684 [−27.97 / −27.66] |

**(2, ·) with K₃ replaced by L (computed: C7r).** In (2, ·) a proof would use the cover's bound, not the growth
model's float. With K₃ = L in place of the evaluator's ×1.45 / ×1.88 larger value:

| case | C7r rule row | same-floor | against C7 |
|---|---|---|---|
| (2, D_A) | −19.97038 / −19.97078 [−19.98 / −19.98] (θ 0.8125, x 0.12; ϱ binds) | −19.97514 / −18.87902 **[−19.98 / −18.88]** (θ 0.6875) | f unchanged at two decimals (the closing sets it); same-floor ϱ_t +0.53 |
| (2, D*) | −24.97935 / −24.99153 **[−24.98 / −25.00]** (θ 0.875, s_b 3·10⁻⁴, split 0.8, x 0.75) | = rule row | f +0.15, ϱ_t +0.01 |

**The slack (computed: K₃ = 1.08 L, per-cell factor 1.02 and 1.08).** In (2, ·) the baseline is C7r.

| case | C7 or C7r [rule; same-floor] | slack 1.02 [rule; same-floor] | slack 1.08 [rule; same-floor] |
|---|---|---|---|
| (1, D_A) | [−21.13 / −21.09; −21.13 / −20.37] | −21.13061 / −21.05666 [−21.14 / −21.06; −21.14 / −20.35] | −21.15544 / −21.08148 [−21.16 / −21.09; −21.16 / −20.56] |
| (1, D_A), chart g | [−20.87 / −20.52; −20.87 / −20.52] | [−20.88 / −20.56; −20.88 / −20.54] | [−20.91 / −20.58; −20.91 / −20.37] |
| (2, D_A) | [−19.98 / −19.98; −19.98 / −18.88] | −19.97898 / −19.94596 [−19.98 / −19.95; same] | −20.00381 / −19.97078 [−20.01 / −19.98; −20.01 / −18.93] |
| (1, D*) | [−28.31 / −28.05; −28.31 / −28.04] | −28.31902 / −28.10053 [−28.32 / −28.11; −28.32 / −28.10] | −28.34384 / −28.12535 [−28.35 / −28.13; −28.35 / −28.12] |
| (1, D*), chart g | [−27.96 / −27.69; same] | [−27.97 / −27.82; same] | [−28.00 / −27.84; −28.00 / −27.83] |
| (2, D*) | [−24.98 / −25.00; same] | −25.02137 / −25.00013 [−25.03 / −25.01; same] | −25.04619 / −25.02496 [−25.05 / −25.03; same] |


**What the slack costs (computed, rule rows against C7, or C7r in (2, ·)).**

| case | Δf at 1.02 | Δf at 1.08 | where it comes from |
|---|---|---|---|
| (1, D_A) | −0.00860 | −0.03342 | exactly log₁₀ of the per-cell factor: the closing sets f, and its ε scales inversely with the face integrals; K₃ at 1.08 L costs f nothing at fixed row |
| (2, D_A) | −0.00860 | −0.03342 | the same |
| (1, D*) | −0.01028 | −0.03510 | log₁₀ of the factor, plus 0.0017 from K₃ (𝔰₁ sits at its cap, so K₃ barely enters) |
| (2, D*) | −0.04202 | −0.06684 | log₁₀ of the factor, plus log₁₀ 1.08 = 0.0334 from K₃ (𝔰₁ set by x, f following 𝔰₁ ∝ 1/K₃) |

So at the slack's far end the f pins fall by a further 0.03–0.07 decades, and ϱ_t at the rule row moves by at most
0.05 (incidental). Rounded down, the slack moves the f pins by 0.01–0.05: (1, D_A) −21.13 → −21.14 to −21.16;
(2, D_A) −19.98 → −19.98 to −20.01; (1, D*) −28.31 → −28.32 to −28.35; (2, D*) −24.98 → −25.03 to −25.05.

⟦R⟧ **The slack is not an envelope of the text's forms.** It leaves 𝒞_f unchanged, which R-PHI-C shows can move
f by up to 0.16. And its far end, ×1.08 on the face integrals (0.033 decades), is below the 0.08 by which the text's
S_F stands above the record in D_A (§5).

**The front: what a hundredth of f buys in ϱ_t (computed, C7p; largest ϱ/10 among rows with f/10 at least the pin).**

| case | f at the rule row's floor | −0.01 | −0.05 | −0.10 | further |
|---|---|---|---|---|---|
| (1, D_A) | −21.13: −20.37 | −21.14: −20.37 | −21.18: −19.44 | −21.23: −19.21 | −21.63: −19.00; ϱ saturates near −18.8 |
| (2, D_A) | −19.98: −19.41 | −19.99: −18.99 | −20.03: −18.37 | −20.08: −18.09 | −20.48: −18.03; saturates near −17.9 |
| (1, D*) | −28.31: −28.04 | −28.32: −27.68 | −28.36: −27.33 | −28.41: −27.04 | −28.81: −25.55; −29.31: −25.03 |
| (2, D*) | −25.13: −25.01 | −25.14: −25.00 | −25.18: −24.49 | −25.23: −24.19 | −25.63: −23.01; −26.13: −22.21 |

The lever is mostly the split of the closing's budget between f and ϱ, from 0.99 down to 0.8–0.9, and then θ and x.
The rule's max-min row stops where f and ϱ meet. Past the point where f binds, a few hundredths of f buy tenths or whole
decades of ϱ_t. §8 shows that in (1, D_A) the production has about seven decades of room on f, and on ϱ 0.6 to 2.5,
depending on the row pinned.

**Provisional targets against the present pins (rule row, rounded down; same-floor row in brackets where it differs;
computed).**

| case | present pins f / ϱ_t | all four changes (C7; C7r in (2, ·)) | Δ f / Δ ϱ_t | slack range, f / ϱ_t | seed 1, chart g |
|---|---|---|---|---|---|
| (1, D_A) | −20.62 / −20.47 | −21.13 / −21.09 (−21.13 / −20.37) | −0.51 / −0.62 (+0.10) | −21.14 to −21.16 / −21.06 to −21.09 (−20.35 to −20.56) | −20.87 / −20.52; slack −20.88 to −20.91 / −20.56 to −20.58 (−20.37 at 1.08) |
| (2, D_A) | −19.53 / −19.41 | C7 −19.98 / −19.41; C7r −19.98 / −19.98 (−19.98 / −18.88) | −0.45 / 0.00 (C7r +0.53) | −19.98 to −20.01 / −19.95 to −19.98 (−18.93 at 1.08) | — |
| (1, D*) | −27.70 / −27.53 | −28.31 / −28.05 (−28.31 / −28.04) | −0.61 / −0.52 | −28.32 to −28.35 / −28.11 to −28.13 | −27.96 / −27.69; slack −27.97 to −28.00 / −27.82 to −27.84 |
| (2, D*) | −24.70 / −24.66 | C7 −25.13 / −25.01; C7r −24.98 / −25.00 | C7r −0.28 / −0.34 | −25.03 to −25.05 / −25.01 to −25.03 | — |

**Every present f pin falls, by 0.28–0.61 decades (computed).**
- Against XSC, C7's f falls by 0.505, 0.446, 0.612 and 0.434. Of that, 𝒢^Φ alone is 0.508, 0.428, 0.617 and 0.473 (§4)
  ⟦R: the last is Δ log₁₀ 𝒞_f; f itself moved by 0.457, the rule re-choosing x⟧.
- The rest (K₃, the slabs, the finer grid and the rule's re-choice) moves f by −0.018 to +0.039.
  - In D_A that rest is §5's (d) almost exactly: +0.005 and −0.018, plus §2's −0.002 in (1, D_A) ⟦R: with the text's
    faces (1, D_A)'s (d) is −0.066 (computed (R)), and (2, D_A)'s about −0.07 (estimated)⟧.
  - In D\* the slabs move nothing (§5). The rest, +0.005 and +0.039, is the rule re-choosing its row under 𝒢^Φ. In
    (1, D\*) it moves to θ 0.8125. In (2, D\*) it takes the cap level x = 0.467444 that §6's grid added, which XF1 did
    not take without 𝒢^Φ.
- The slack takes a further 0.009–0.067.
- In (2, D*), replacing K₃ by L gives back 0.148.

ϱ_t falls by up to 0.62 at the rule row. The same-floor rows recover all of it in (1, D_A) and more in (2, D_A) with
C7r. In every case the front offers far more ϱ_t for a little f.

⟦R⟧ **C7 with the text's faces, (1, D_A) (computed (R): RC7cr).**
- The evaluator is levelM_pf7c.py: the report's levelM_pf7.py with the switches `corner` and `tauw`, every other
  setting C7p's.
- The lists are restricted to θ 0.625, 0.6875, 0.75, ϑ₂ 0.03, s_b 3·10⁻⁴ and split 0.99, 0.9, 0.8, which hold C7p's
  rule, same-floor and front rows. The four list maxima are set to C7p's values, the device of §3 that reproduces a
  full-rule row exactly (re-run: RR5).
- A full-rule run did not finish in 90 minutes under the present load.
- The full rule's max-min is at least the restricted one's, so its f target is −21.20 or higher.

Each run's rows at its own floor:

| row | C7p, full rule (the report) | RC7cr, the text's faces (restricted) | (2,1) margin, C7p → RC7cr |
|---|---|---|---|
| rule | −21.12201 / −21.08148 [−21.13 / −21.09] (θ 0.75, split 0.99, x 0.25) | −21.19323 / −20.94121 [−21.20 / −20.95] (θ 0.75, split 0.99, x 0.17) | 0.64 → 0.78 |
| same-floor | −21.12633 / −20.36570 [−21.13 / −20.37] (θ 0.625, split 0.99, x 0.45) | −21.19661 / −20.25430 [−21.20 / −20.26] (θ 0.625, split 0.99, x 0.35) | 1.36 → 1.47 |
| next-floor | −21.12633 / −20.36570 [−21.13 / −20.37] (θ 0.625, split 0.99, x 0.45) | −21.20539 / −20.24386 [−21.21 / −20.25] (θ 0.625, split 0.99, x 0.34) | 1.36 → 1.48 |
| floor − 0.05 | −21.16929 / −19.43547 [−21.17 / −19.44] (θ 0.625, split 0.9, x 0.45) | −21.24746 / −19.36821 [−21.25 / −19.37] (θ 0.625, split 0.9, x 0.34) | 2.29 → 2.36 |
| floor − 0.10 | −21.22578 / −19.20356 [−21.23 / −19.21] (θ 0.6875, split 0.8, x 0.27) | −21.28886 / −19.22148 [−21.29 / −19.23] (θ 0.6875, split 0.8, x 0.25) | 2.52 → 2.50 |

So f falls by 0.071 at the rule row and 0.070 at the same-floor row, which matches the face integrals at XSC's row
(−0.0707). ϱ_t rises by 0.11–0.14 there, as the rule re-chooses x, and the (2,1) margin at the rule row becomes 0.78.
The f pin −21.13 is out of reach with the text's faces. (2, D_A) was not re-run; from its face integrals its f falls
by about 0.05 (estimated).

## 8. The production's margin (item 8)

**What is running (read: S/prodprep/cfg/s1A.cfg, run_s1A/finish.log and check_00/ACCEPTED.md).**
- Case (1, D_A), layout B, p = 52 (q = 10⁻⁵²), M = 184, p_ξ/p_v = 26/39.
- (N_o, N_i) = (9, 25) in segment 0 and (9, 50) in segments 1–5.
- Segment 0 (480 cells) was accepted at 03:12 UTC by the coordinator's recorded decision. Its cell criterion failed at
  3 cells, by up to 1.09 decades ⟦R⟧; the hand-off agrees with the quad-double reference to 7.2·10⁻⁴².
- Segment 1 is running. No certificate of the production exists.

**What its certificate B^ϱ will consist of, by part (read from B-SOLV §12, 12.L and 12.M, except where marked):**

| part | measured on the M = 124 reference (layout B, p = 52) | at the production's M = 184 |
|---|---|---|
| quantum part, interior ξ-strip of (2,2) / (2,1) | Λ₃ 9.86·10⁻²⁶ / 2.41·10⁻²⁶ | the same: fixed by p (deduced) |
| corners of (2,2) / (2,1) | 7.87·10⁻²⁸ / 9.16·10⁻²⁸ | the same (deduced) |
| v-strip between (2,1) and (2,2) | 2.02·10⁻²² / 1.76·10⁻²², the reference's x-truncation (max dF 3.1·10⁻⁴¹, eleven decades above q) | ≈ 20 decades less (B-SOLV: 2.1⁻¹²⁴ ≈ 10⁻⁴⁰ against 2.1⁻¹⁸⁴ ≈ 2·10⁻⁶⁰), so at the quantum level, ≈ 10⁻²⁵ (estimated) |
| own part of (2,2) | B₃ 1.12·10⁻²³, 98 % the reference's x-truncation | the tail at the sizing N ≈ (126, 256, 326): ≈ 10⁻²⁴ (B-SOLV, deduced) |
| own part of (2,1) | not certified; majorant 6.1·10¹⁶ against (2,2)'s 2.7·10¹² | a larger N for the same tail (estimated) |

So B₃ of (2,1) and (2,2) is expected near **1.2·10⁻²⁴** (own part 10⁻²⁴ plus the strips; estimated). Below **≈ 10⁻²⁵**
nothing can go without a larger p: that is the part the running production fixes.

**Margins in (1, D_A) (computed from the figures above).** The per-element targets are ϱ_ij = ϱ_t/(2𝒢^ϱ_ij), with
P-RES2's factors on layout A: 10^0.527, 10^0.324, 10^2.187 and 10^1.830 (read). The table gives log₁₀ of ϱ_ij against
the expected B₃ = 1.2·10⁻²⁴, then against the floor 10⁻²⁵ that p = 52 fixes. "× 3.8" subtracts B-SOLV's chart factor
at order 3 (log₁₀ 3.8 = 0.58), in case the certificate's derivatives need it. ⟦R: They do not: 𝒢^ϱ_ij is formed with
the element's chart t, σ (P-APPC2 1219–1221), and lem:tl5-hfphi-residual's n_α carries |t_(α₁b)| |h′|^(−α₂). So the
chart factor is already in 10^2.187, and the "× 3.8" columns count it twice. Read the margins without them. With the
text's faces, the rule row of RC7cr gives 0.78 at (2,1).⟧

| ϱ_t pinned at | (2,1): ϱ_21 | margin to 1.2·10⁻²⁴ (× 3.8) | to the p-floor | (2,2): ϱ_22 | margin (× 3.8) | to the p-floor |
|---|---|---|---|---|---|---|
| −20.47, the present pin | −22.66 | 1.26 (0.68) | 2.34 | −22.30 | 1.62 (1.04) | 2.70 |
| −21.09, C7's rule row | −23.28 | **0.64 (0.06)** | 1.72 | −22.92 | 1.00 (0.42) | 2.08 |
| −20.37, C7's same-floor row | −22.56 | 1.36 (0.78) | 2.44 | −22.20 | 1.72 (1.14) | 2.80 |
| −20.52, C7g's rule row | −22.71 | 1.21 (0.63) | 2.29 | −22.35 | 1.57 (0.99) | 2.65 |
| −21.09 / −20.56, slack 1.08 (rule / same-floor) | −23.28 / −22.75 | 0.64 / 1.17 | 1.72 / 2.25 | −22.92 / −22.39 | 1.00 / 1.53 | 2.08 / 2.61 |
| −19.21, C7's front at f = −21.23 | −21.40 | 2.52 (1.94) | 3.60 | −21.04 | 2.88 (2.30) | 3.96 |

- **p = 52 suffices for every provisional target.** The quantum part that p = 52 fixes is 1.7 decades or more below the
  strictest per-element ϱ_ij of any row above (deduced from B-SOLV's figures). p need not change; whether the production
  meets the targets turns on the own part.
- **What is at stake is the own part.** At C7's rule row ϱ_21 is 5.3·10⁻²⁴, and the own part expected at B-SOLV's
  sizing is ≈ 10⁻²⁴. That leaves 0.6 decades ⟦R: the chart factor is already in the factor. What can still lower ϱ_21 is
  R-PHI-C's allowance (up to 0.27, not measured in D_A), PHI-G's layout-B factor on the production's ĝ, and the text's
  faces (§7, RC7cr)⟧. The same-floor row, the global chart or a row a few hundredths lower in f each restore 1.2–2.5
  decades (estimated: the own parts are not certified at M = 184).
- **(1,1) and (1,2)** have 2.3 and 2.5 decades even at the rule row (factors 10^0.527 and 10^0.324). Their layout-B
  overlaps were not done by B-SOLV.
- **f does not bind.** B^Ξ_ij ≤ μ²Λ₄ ≈ 1.7·10⁻²⁹ at μ = 10⁻⁵ on the M = 124 reference's v-strip, the largest weighted
  term; μ^(3/2)Λ₃ there is 6.4·10⁻³⁰. Against f_ij ≥ f = 10^(−21.13) that is 7.6 decades (computed from the read
  figures), and still 7.5 at f = 10^(−21.23). The production meets f with about seven decades to spare. ϱ is the target
  it can miss.

**(2, D_A).** No production has started. The case has the same largest factor, 10^2.187 at (2,1). Seed 2's x-rate
(≥ 2.3 against seed 1's ≈ 2.1, B-SOLV) makes the x-truncation part smaller at equal M. Its targets moved less than
(1, D_A)'s: C7's rule row keeps ϱ_t at −19.41, the present pin, and C7r's same-floor row raises it to −18.88. So at
p = 52 its margins should be at least (1, D_A)'s (estimated).

**D\*: what can be said without a production (deduced, unless marked).** No D\* solve exists. B-SOLV sized it from
(1, D_A): the quantum part needs Λ₃/q ≈ 10²⁷–2·10²⁸ (read, B-SOLV §12 item 5 ⟦R⟧), and Λ₃ ≤ ϱ_ij/10 then fixes p. The
table gives the worst element's ϱ_ij, which is (2,1) in (2, D\*) and (3,2) in (1, D\*), with P-RES2's factors 10^3.492
and 10^3.966 (read). It also gives the p that element needs.

| case | ϱ_t pinned at | worst ϱ_ij | p needed (worst element) | other elements |
|---|---|---|---|---|
| (2, D\*) | −24.66, present pin | −28.15 | 57–58 | 55–57 |
| | −25.01, C7's rule row (C7r's −25.00 the same) | −28.50 | 57–58 | 55–58 |
| | −25.03, slack 1.08 | −28.52 | 57–58 | 55–58 |
| | −24.79, C7's next-floor row (θ .8125) | −28.28 | 57–58 | 55–58 |
| | −24.19, C7's front at f = −25.23 | −27.68 | 56–57 | 54–57 |
| | −23.01, C7's front at f = −25.63 | −26.50 | 55–56 | 53–56 |
| (1, D\*) | −27.53, present pin | −31.50 | 60–61 | 57–61 |
| | −28.05, C7's rule row | −32.02 | 61–62 | 57–61 |
| | −28.13, slack 1.08 | −32.10 | 61–62 | 58–61 |
| | −27.69, C7g's rule row | −31.66 | 60–61 | 57–61 |
| | −27.04, C7's front at f = −28.41 | −31.01 | 60–61 | 56–60 |
| | −25.55, C7's front at f = −28.81 | −29.52 | 58–59 | 55–59 |

- **B-SOLV's p ≈ 55–56 and 58–59 were sized against the targets then in force** (read): 10^−26.01 for (2, D\*) and
  10^−29.10 for (1, D\*), compared with the certificate directly ⟦R: these are G0v's targets, from B-SOLV's "state at
  02:00". §12 item 5 sized p against G0t's 10^−26.10 and 10^−29.17, so the shortfall is 2.05 and 2.33 decades and the
  p ranges do not change⟧. With today's pins divided by P-RES2's worst 2𝒢^ϱ_ij,
  the worst element's target is 2.1 and 2.4 decades lower (computed). So at the present pins the worst element needs
  **p ≈ 57–58 and 60–61, two more than B-SOLV's sizing** (deduced). C7 adds one more in (1, D\*) and none in
  (2, D\*).
- **Only the front gives B-SOLV's p back.** The pin has to move to f = −25.63 in (2, D\*) and to f = −28.81 in (1, D\*),
  that is 0.50 decades of f below C7's rule row in each case (computed).
- **The (1, D\*) interior floor is the closer limit.** B-SOLV expects ≈ 10⁻³³ once the N₁ data are converged (deduced
  there, not measured). Against C7's worst ϱ_ij of 10^−32.02 that leaves 1.0 decade, and 0.9 with the slack. B-SOLV's own
  figure was 3.5 decades, against 7.9·10⁻³⁰. In (2, D\*) the margin is 4.48 decades or more ⟦R⟧. ⟦R: With R-PHI-C's
  +0.042 on the (1, D\*) factor, the worst ϱ_ij at C7's rule row is −32.06, and the floor's 1.0 becomes 0.96 (deduced).
  Under the quantum part's own rule Λ₃ ≤ ϱ_ij/10 the floor leaves nothing.⟧
- **The f side in D\* is not measured.** No D\* Λ₄ exists. The weights help, since μ is 10⁻⁶ and 3·10⁻⁶ against 10⁻⁵ in
  (1, D_A) (read). Suppose D\*'s Λ₄ were no larger than (1, D_A)'s 1.7·10⁻¹⁹ (an assumption, not a measurement).
  Then the weighted term μ²Λ₄ would be ≈ 10^−30.8 in (1, D\*) and 10^−29.8 in (2, D\*), 2.5 and 4.7 decades below C7's f
  (estimated). In (1, D\*) that is close enough that f could bind before ϱ does.
- The per-element factors used here are P-RES2's, on each case's own layout (read). The production layout for D\* (B,
  per B-SOLV) may move the other elements' factors, but not the worst one's. That factor is the case's maximum over every
  node (read, meas_tables), and whichever element holds the maximising node attains it in any layout (deduced). ⟦R: The
  factor is taken over the element's use set U_ij (P-APPC2 1219–1221; P-RES2 took the maximum over its nodes). Layout B
  moves box ends only, so the use sets are the same. What can move the factor is node against supremum (+0.042 at (1,
  D\*)'s maximum node) and the background ĝ.⟧

## 9. What could not be settled

1. **K₃ over D^κ.** Every L here is a proved lower bound at points, and every "1.08 L" is the brief's assumption about
   the cover, not a cover. The (2, ·) rows are the clearest case. There the evaluator's K₃ is ×1.45–1.88 above L at the
   rows the rule takes, so a tight cover would *raise* those targets (§7, C7r). Whether it is tight there is exactly
   what the cover (the jets pass) decides.
2. **W and K₃ over D^κ are not changed by item 5.** The slab switches act on the face integrals S_F, S_M, 𝔯 and ε and on
   the option choice. The suprema of W, of the C_S constants and of K₃ stay maxima over grid nodes. PF_CELLF puts a
   per-cell factor on the face integrals and on W, but it is a stand-in for an enclosure, not one (estimated).
3. **The strip is an extrapolation.** With 'strip' every column is continued linearly in log from its last node to u*
   (or to its own end in D^κ). That piece is an estimate, not an upper sum, and it is inside every item-5 and item-7
   figure (estimated).
4. **Rule tie-breaking and the pinned row.** The rule keeps the first row of largest min(f, ϱ). Once f binds, ϱ is
   whatever that row carries. Which row is pinned moves ϱ_t by up to 0.6 decades at the same f pin (§2, §7). The
   present pins took the rule row in three cases and the same-floor row in (2, D*). This report gives both and does not
   choose.
5. **The production's certificates do not exist yet.** Segment 1 of 6 is running. The reference at M = 184 (s1C_r),
   whose certificates replace s1B_r's, was not finished when B-SOLV last reported. So B₃ for (1, D_A) is B-SOLV's
   deduced ≈ 1e-24 plus layout B's measured overlaps, not a certificate (estimated). (2,1)'s own part is not certified
   in any layout: its majorant is ×2·10⁴ (2,2)'s (read).
6. **B^Ξ under the global chart.** The global chart g lowers 𝒞_f (§4), but the certificates B^Ξ_ij are formed in the
   element charts. Whether moving to g raises them, and by how much, is not measured.
7. **The per-element factors were taken on layout A.** P-RES2's 2𝒢^ϱ_ij are maxima over layout A's element boxes. Layout
   B's boxes are inside A's at the moved ends, so A's factors bound B's if the factor is a supremum over the box. But
   P-RES2 measured them at nodes (deduced). ⟦R: The argument is from the wrong set. The factors are maxima over the
   nodes of the use set U_ij, not the box, and layout B leaves the use sets unchanged. What is open is node against
   supremum and the production's ĝ in place of P-RES2's provisional background (R-PHI-C F1), which PHI-G measures.⟧
8. **The text's per-row constants are not in the item-7 runs.** §3's offset (0.008–0.016 decades) was measured only at
   XSC's rows. The item-7 figures carry the list maxima, as COMB27's records do.
9. **The chart factor between B-SOLV's (t, σ, x)-derivatives and the certificate's.** B-SOLV allowed up to ×10 and
   measured the chart factors at ≤ 3.8 at order 3 (read). §8's margins are given without it and with ×3.8. ⟦R:
   Withdrawn. The chart factor is inside 2𝒢^ϱ_ij (lem:tl5-hfphi-residual (a), n_α), so the ×3.8 margins count it twice.⟧
10. **D\* has no solve.** No D\* production, reference or pilot exists. §8's p ranges are deduced from B-SOLV's
    Λ₃/q, which was measured in (1, D_A), and from its deduced interior floor. Two further gaps:
    - The f side in D\* rests on an assumption about Λ₄.
    - B-SOLV sized p ≈ 55–56 and 58–59 against targets that were then 2.1 and 2.4 decades looser than today's
      worst-element targets. At the present pins that sizing falls short by about two orders of p (deduced). The short
      qd pilots B-SOLV proposed (Λ₃/q at the rule's degrees and the converged inter-element floor) would settle this.
11. ⟦R⟧ **The faces with the text's weight and corner.** The tau switch keeps φ(u, v) and misses the inner face's
    corner. With both repaired (RC7cr), (1, D_A)'s f moves by −0.071 (computed (R)). (2, D_A) is estimated at
    −0.05, and D\* does not move. The strip (item 3) is still inside.
12. ⟦R⟧ **𝒢^Φ as enclosures.** Every 𝒢^Φ here is a P-RES2 node float. R-PHI-C measured the text ×0.953 at k = 3 at
    one node, and up to +0.16 on log₁₀ 𝒞_f with the present enclosures. So every f can fall by up to 0.16 more. The
    factor of ϱ_t can rise by +0.042 at (1, D\*)'s node, and an element's allowance can fall by up to 0.27 decades.

## 10. Files (all under S/pflt/; md5, first eight hex digits)

- **The evaluators (copies of comb27/levelM_dz.py, md5 38c26247, patched):**
  - run/levelM_dz.py = patch1 applied; it holds PF_K3T/PF_K3FAC, PF_GRES, PF_HMAX/PF_R22/PF_R22Q and PF_HCAP.
  - run/levelM_pf5.py = patch5 (PF_TAU, PF_SLABM) + patch6 (PF_CELLF) + PF_G1X.
  - run/levelM_pf7.py = pf5 + patch7, the recorded front.
  - run/levelM_pf8.py = pf7 + patch8, PF_K3SET.
  - Controls: patch1 is inert without its switches (F0 = XSC, computed); on pf5, R5 reproduces XSC in all four cases
    (computed); pf7's C7p equals pf5's C7 in all four cases (computed); patch8 changes nothing unless PF_K3SET = 1
    (deduced from the code).
  - md5s: 51d68408 `run/levelM_dz.py`; e2ee917e `run/levelM_pf5.py`; 04ddb396 `run/levelM_pf7.py`; 7e07d359
    `run/levelM_pf8.py`; 4d565f66 `run/patch1.py`; f1bc54b5 `run/patch5.py`; 22469f63 `run/patch6.py`; 5368e97a
    `run/patch7.py`; 530a6242 `run/patch8.py`
- **The run drivers:** 2daa3806 `run/pf.sh`; 7e50419a `run/runR.sh`; 1d8b3e1e `run/one.sh`, and the batch scripts
  run/batch*.sh. Every start and end, with rc and peak RSS, is in run/runs.done, and each run's log is run/j_*.log.
- **Analysis:** 102124cd `run/cost.py`; b34cba76 `run/collect.py`; 6f6e7887 `run/front.py`; 619eaf42 `run/frontsel.py`;
  0a4d9fa6 `run/t7.py`; d21aef7b `run/mk6.py`; 82c108e9 `run/mk6r.py`; 74d56c88 `run/s5tab.py`; 2841127d
  `run/s5attr.py`; 4e52c6af `run/ceq.py`; 885328dd `run/rd.py`; 0abdf3e5 `item8.py`; 20e2e79c `runstats.py`
- **K₃ lower bounds:** 8bbf9ae4 `k3scan/scan.py`; 36d1df02 `k3scan/reform.py`; 263823fd `k3scan/cmpfinal.py`; 44d89129
  `probe/probe.py`; 1ea52d1b `k3scan/L_1A.json`; d8c2d40c `k3scan/L_2A.json`; d96ea5f0 `k3scan/L_1S.json`; c9a62e26
  `k3scan/L_2S.json`. The scans are k3scan/scan_*_{glob,fine,final}.npz.
- **Records:** run/levelV_s<seed>_4_<u>_vq_dDK_<run>.json, for the runs F0, R0–R5, RGE, RGG, KF1, KF1.05, KF1.10,
  KF1.32, XF1, T5step_tau_strip, T5step_tau_opt_strip, T5all, C7, C7p, C7g, C7r, C7s1.02 and C7s1.08 (u = −2.0 for D_A,
  −1.1 for D*). The XSC records are COMB27's, in S/comb27/ (read only).
- **Notes and drafts:** NOTES.md and draft/.
