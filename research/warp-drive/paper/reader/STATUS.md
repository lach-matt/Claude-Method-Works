# Chapter status (coordinator's record; not part of the paper)

**Title kept (2026-12-18, 15:50 UTC).** The author confirmed the title as published, "Five-Dimensional Vaidya Black
Holes as High-Frequency Limits of Vacuum Spacetimes", with its subtitle, and asked that it be recorded
(notes/DECISIONS.md, the entry of that date). No text changes.

**Full re-read and repairs applied (2026-12-18, 11:03 UTC).** Before the edition went on the author's site it was read
again in full: the publication audits of the front matter and the references, and the referee's re-read in 67 units
(RR01–RR67) with 32 second readers. Every repair went through a writer and an independent reader, and through a
confirming reader wherever the reader changed it. The repairs that needed new argument:
- RR12-M1 (Chapter 18, the sign of b₊ on a neighbourhood);
- RR45-M1 (Chapter 51, lem:class-leaf-states at axis points);
- N-S04-M1 (Chapter 14, the neighbourhood sign for (B), and its uses);
- RR49-M1 and RW49-m2 (Chapter 53, thm:loc-t5, the statement kept);
- N-S06 (Chapter 16, Step 6 below t_* = 1, inherited from [Hin26c]);
- F-R2O-46 (Chapter 38, step (ii) of thm:iv3-2-1).

Chapter 49's count stands at d = 20,180. The record is pipeline/fullread-2026-12-18/: its README.md, STATUS.tsv (every
hand-back), REPAIRS.tsv, FLAGS.tsv and merge/DECISIONS.tsv (every merge decision). The merge, merge/run.sh:
- 81 lists and 478 patches, 0 conflicts, 2 ids skipped by decision;
- written to chapters/, changing 57 of the 62 files (1,347 lines in, 827 out);
- assemble.py: 0 problems, 5,511 labels; lint.py --chapters and --paper: 0 hits; PAPER.md md5 96a1e9c6;
- the PDF rendered at 2,461 A4 pages with no element over the measure
  (pdf/FIVE-DIMENSIONAL-VAIDYA-READERS-EDITION.pdf, md5 882a35b2).

The optional n notes the readers left without a patch are in their reviews (R-NS06, C-RWM2, C-NS04, R-RWM2).

**Concluded (2026-12-13, 07:39 UTC).** The author concluded the edition at its merged text (notes/DECISIONS.md, the
entry of that date): the commission is met and the warp work needs nothing beyond it (notes/reports/WARP-553.md). The
edition is the chapters and appendices A and B as merged; Appendix C (proofs/P-APPC2.md), the beyond-the-seed theorem
(proofs/P-CONT.md) and the proved evaluation at (1, D_A) behind them are open work, indexed with how to resume them in
OPEN-WORK.md (md5 a4449bdf). assemble.py --check: 0 problems, 5,511 labels; lint.py --chapters: 0 hits. Asked at 07:34
UTC to stop and hand back: R-K3-DEC, CONFIRMED WITH THE FIXED COPY but PARTIAL (notes/reviews/R-K3-DEC.md; the fixed
copy adopted as notes/reports/K3-DEC.md; the DONE rule does not wait for WP-F2, s_η0 entering only the data check 2a);
R-WP-DN0, PARTIAL with no verdict and no M against WP-DN0 (notes/reviews/R-WP-DN0.md; the pilot's 𝒢 is 1.2–1.8 × 10⁻²⁸,
not S-DATA's 10⁻³¹, and η₀ ≤ 3.02 × 10⁻²⁷ sits 8.8 decades below η₀^♯ on (1, D_A), computed); R-WP-PROV2, PARTIAL with 6
M, chiefly that the binding of F's and G's outputs into H can be fooled (notes/reviews/R-WP-PROV2.md; the fixed copy
adopted as notes/reports/WP-PROV2.md, its fixed code untested in S/rwpprov2/code_fix/, its run plan in the review's
§11); WP-F2, PARTIAL: the producer of s_η0 built and selftested, no value (notes/reports/WP-F2.md); WP-DN3, PARTIAL: no
Ξ_k computed (notes/reports/WP-DN3.md); WP-DN2, PARTIAL: the validated development over N₁ built, nothing proved
(notes/reports/WP-DN2.md). The message to WP-E2 was refused by the session's permission check, so WP-E2, the jets pass
p1A (level 1 at chunk 7 of 80) and the reference rerun s1C_r (23 of 30 columns) run on until the author confirms
stopping them; the preservation of the agents' directories and run states follows that. Final build of the concluded
edition (2026-12-13, 07:49 UTC): the front matter's date set to December 2026, PAPER.md rebuilt (md5 c20dcebe, 5,511
labels, 0 problems; lint.py --paper 0 hits), the PDF rendered at 2,454 A4 pages
(pdf/FIVE-DIMENSIONAL-VAIDYA-READERS-EDITION.pdf, md5 1a634192).

**Final build (2026-11-20).** Every chapter CONFIRMED. PAPER.md assembled (4,579 labels, 0 problems; paper lint 0 hits; md5 ed137936047ddf5c5bd45a2fe9fe4fa3); PDF 1,948 A4 pages, no element over the measure, committed as research/warp-drive/paper/pdf/FIVE-DIMENSIONAL-VAIDYA-READERS-EDITION.pdf.

## Work in progress (2026-12-11, resumed at 05:40 UTC after the weekly pause)

**Merged since the resumption** (chapter 87: 12,093 lines, md5 102eaeba, 5,511 labels, 661 crosswalk rows; lint 0 hits;
assemble --check 0 problems; the in-memory check [] 0):
- sec:tl5-hftheta (Section 57.37, round 23, P-GRD23): the thresholds, thm:tl5-hftheta4 and thm:tl5-hftheta;
- sec:tl5-hfxi (Section 57.38, P-RIG0): the honest conversion of the residual and the constants, stated for a proved
  evaluation;
- lem:tl5-hfxi-theta (Lemma 57.305, P-XITH): sec:tl5-hfxi extended to the round-23 theorems;
- sec:tl5-hfphi (Section 57.39, P-RES2): the Lie derivatives of the residual bounded component by component,
  lem:tl5-hfphi-residual;
- sec:tl5-hfpi (Section 57.40, round 24, P-GRD24): the direction-resolved first-order step, thm:tl5-hfpi4 and
  thm:tl5-hfpi;
- sec:tl5-hfomega (Section 57.41, round 25, P-GRD25, reader R-P-GRD25: 0 M, 1 m, 5 n, fixed copy adopted): the
  zeroth-order step through the leaves (level six) and the level-four products against their energies, thm:tl5-hfomega4
  (for every choice of options; containment for an admissible choice) and thm:tl5-hfomega. Gains (s1 D_A / s2 D_A /
  s1 D* / s2 D*): level six +0.209 / +0.134 / +0.065 / +0.029; level four +0.384 / +0.304 / +0.117 / +0.036 for the
  free choice, +0.248 / +0.170 / +0.117 / +0.036 for the admissible one.
- sec:tl5-hflambda (Section 57.42, round 26, P-GRD26, reader R-P-GRD26: 0 M, 0 m, 2 n, fixed copy adopted): the column
  of ∂_γ through its Gram matrix (both levels), the level-four remainders of 𝔛₁ under one supremum and a choice of
  options admissible in products, and υ in [9 − √79, 7] at level six; thm:tl5-hflambda4 and thm:tl5-hflambda. Gains
  (s1 D_A / s2 D_A / s1 D* / s2 D*): level four +0.152 / +0.234 / +0.009 / +0.006, level six +0.002 / +0.005 / +0.009
  / +0.006. After it every case is bound by the recovery entry (𝔨_rec at level four, 𝔐^(2) at level six) or, at level
  four D_A, lies within 0.022 of it; the remaining room there is S_F's.
- sec:tl5-hfaleph (Section 57.43, round 27, P-GRD27, reader R-P-GRD27: 0 M, 2 m, 1 n, fixed copy adopted): the products
  of level four counted by the kinds of their factors (𝔰_P without its second-order term wherever Φ₁ is not a second
  derivative; the count split in five by the kind of Φ₂), and at both levels the part of a word's couplings at its own
  level taken on the Euclidean family of jets, with no Schur factor; thm:tl5-hfaleph4 and thm:tl5-hfaleph. Gains with the
  inputs of round 26 (s1 D_A / s2 D_A / s1 D* / s2 D*): level four +0.100 / +0.339 / +0.022 / +0.009, level six +0.024 /
  +0.006 / +0.039 / +0.016.
- Upper integrals and 𝔲_M per slab (P-SLABTXT, reader R-P-SLABTXT: 1 M, 2 m, 1 n; confirming reader R2-P-SLABTXT: 0 M, 2
  m, 1 n; its fixed copy merged at df59b2bb): the two gaps R-SLAB-G found, closed. The integrals over t and over a face
  are upper integrals, by a paragraph after the proof of lem:tl5-hft-face (pointed to where the faces are defined) that
  proves the three properties the proofs use and splits each bootstrap's bulk into a measurable part, a part bounded by
  Tonelli and the part split by the face weights; this covers both the face numbers and the bounds at the point Λ, Λ_k,
  Λ^R_k and λ_k, which the text leaves free. lem:tl5-hfxi-choices admits 𝔲_M as a function of τ₁ alone, constant on
  finitely many intervals that cover its values. No statement, constant or pin changes.
- No further round is planned (coordinator, 2026-12-06, from COMB27): in D* the targets are bound by 𝔰_* through the
  recovery entry, for which SCOPE-L found no other construction, and in D_A the closing binds with 𝔰_* within 0.011
  decade, so a sharper closing (SCOPE-L's S1 included) could gain at most that much.
- T-87 (reader R-T-87: 0 M, 3 m, 7 n, fixed copy adopted; the merged files reproduced from the fixed copy before they
  replaced the bases): the nine changes the reports and reviews since the final build call for, in six edits, three of
  them in chapter 87. In (a) of lem:tl5-hfxi-couplings, a clause, with its proof, that every constant formed with the
  𝔮_(jj′) is nondecreasing in them, so that forming it with the bound 𝔮^Ξ bounds the text's (the reader's first minor
  finding, that the closure step needs its terms nonnegative, fixed); in def:tl5-hfaleph-constants, 𝔨_B in 𝔎′ and 𝔎^ℵ
  read as max(𝔷, 𝔤₁), with why the kinds lemma still holds. The chapter gains 16 lines and no label; its crosswalk rows
  record source lines and none moves. No proved constant, pinned target or closing condition changes, and no printed
  value moves.

**Edited, not merged.** proofs/P-APPC2.md (Appendix C, 1,605 lines, md5 a0e95774), its targets re-pinned once more, to
round 27, at 5784fa86 (A-APPC4, reader R-A-APPC4: 0 M, 2 m, 7 n, fixed copy adopted): the closing conditions of
thm:tl5-hfaleph4 at a stated free choice of options (Θ_Ω, U_Ω, and at each face the option of least evaluated 𝔜^Λ,
whatever its 𝔜′), from COMB27's records with the proved inputs at grid points; no containment claimed. ϱ_t / f =
10^(−20.47) / 10^(−20.62), 10^(−24.66) / 10^(−24.70), 10^(−27.53) / 10^(−27.70) for (1, D_A), (2, D*), (1, D*), and
10^(−19.41) / 10^(−19.53) for (2, D_A): looser than the round-25 pins in both targets in every case, by 0.22 to 0.73
decades. (2, D*) is pinned at the round-25 pins' own data (θ = 0.8125), not at the optimum: the same f, a ϱ_t looser by
0.034. Round 24's alternative pair for (2, D*) is withdrawn, the new pair being looser in both. The counts of (1, D_A)
are now by segment, (9, 25) in segment 0 and (9, 50) in segments 1 to 5, with what was measured and what inferred
stated; the D* cases stay provisional. The reader's two minor findings were over-strong wording (a lower bound stated as
a maximum; an inferred figure labelled measured), fixed in the Placement. Its notes on the evidence led to corrections
of segment 0's acceptance record (checkpoint branch, 588850b): four figures of the column-16 measurement, and the late
defect of a cell found to shift by up to 1.4 decades when the cell before it ran with other counts, although its data
differ only at 10⁻⁸⁰; hypothesis, not traced: the binary64 inner solve's roundings. The rule stays exact and
reproducible; counts for the other cases should be measured with the production's own counts. T-87's other three edits
are applied to it (reader R-T-87, below): where the targets come from, with the split of the closing budget
(eq:appc-split) and the budgets formed from it (eq:appc-budgets); a new lemma, lem:appc-closing, proving from the
targets that (a) and (c) of thm:tl5-hfaleph4 hold strictly, with where (b) comes from, since the certificates do not
show it (the reader's second minor finding); and the choice paragraph made precise, its intervals of t disjoint (the
third). Its crosswalk rows gain the three new labels and the row of sec:appc-spot moves from line 1257 to 1322; every
row was checked against its label's line. Its lint hits rise from 219 to 248, all of them references to chapter 87's
labels (each defined there once), pending markers of the targets, and the new rows' paths and widths, the kinds its
other rows already carry.

**Constants proved, not sampled (S-RIG).** Proved: the caps on 𝔰₁ (RIG-S2, audited by RIG-AUD1), Λ^R_0 over D^κ in all
four cases (RIG-COND), and the fast engine (RIG-FAST, audited by RIG-AUD2; its fixes adopted). Reports in notes/reports/
and notes/reviews/.

**Resumed (author's request, 2026-12-11).** The machine had restarted during the pause, its disk intact and its clock
stopped at 2026-12-06 21:52 UTC, so neither run was alive and nothing was lost. The reference rerun was restarted from
its checkpoint of 19:37 UTC on 2026-12-06 (the end of its fourteenth column, 420 cells, RESUME confirmed in its log),
and segment 1 of the production from its 148 finished cell files (the rule resumes from checksummed cells); the watcher
was restarted on it. The part of its fifteenth column done between the checkpoint and the stop is recomputed, about 2
hours. WPF, WPP, WPE, WPH and PHI-F were relaunched at 05:42 UTC with their briefs, a resume notice and their own notes,
each continuing in its own directory; WPF is to finish the remaining three cases and update its interim report in place,
and WPE to keep every job under 2.5 GB. The pause's record stays on the checkpoint branch (commits 8ef9a58, c506acc,
fb654a7, 567c516) as the restore point.

**Done since the resumption.** WPF, all four cases (notes/reports/WPF.md, adopted from the fixed copy of R-WPF,
notes/reviews/R-WPF.md: CONFIRMED WITH THE FIXED COPY; the reader reran validate, the selftests, the branch and bound
and one proved-parts run, every key equal; one major finding, that the runs took 𝔤₁ = 1.0006, the text's only at (1,
D_A), so at (1, D*), where the text's is 1.002, C_P⁰ was 6 × 10⁻⁴ decades below the text's; fixed in the code and rerun,
no W moves by more than 2 × 10⁻¹⁶ decades; and one minor, two validation rows that were consistency checks, relabelled,
with a selftest mutant moved to an independent row): every leaf of F3–F9 and G6 reproduces the evaluator to 5 × 10⁻¹⁵,
𝔨_rec and W's node maximum reproduce the record exactly, and the text's W differs from the record by +0.0499, +0.0670,
−0.0602 and +0.0036 decades in (1, D_A), (2, D_A), (1, D*) and (2, D*), each split into three measured terms (in D* two
large ones cancel: the text's weight above the evaluator's, and the record's maximum at nodes outside D^κ). The proved
letter-free parts raise W over the stub by +0.58, +0.80, +0.70 and +0.86 decades (upper bounds; the D* queries not
converged at six levels). At (1, D_A) first: The interim report's reading of the evaluator's factor qm_ was wrong and is
corrected: it is the leaf factor C_(E,0)(𝔶)/C_(E,0)(1,1), part of W, which the evaluator applies once at the end; the
text-against-record difference (+0.0499 decades) is unchanged. With PORT-B's proved letter-free parts in place of the
stub, the text's W at (1, D_A) rises to log10 W = 11.9285, +0.58 decades over the stub and +0.63 over the record, and
every first-order quantity rises at the 1,000 nodes (by 0.08 to 0.59 decades), none falls: the evaluator's figures are
point floats at its own per-node choices, PORT-B's are enclosures over cover cells, so neither is in error; the rise is
not yet decomposed beyond PORT-B's own cell-to-point ratios (at most 0.045 decades). What this does to the margins is
for WPH's aggregate. PHI-F (notes/reports/PHI-F.md, adopted from the fixed copy of R-PHI-F, notes/reviews/R-PHI-F.md:
CONFIRMED WITH THE FIXED COPY, no major finding; the adopted code is the reader's fixed copy, whose selftest now asserts
the fast path against the full one and rejects a scrambled Ball word, and whose values equal PHI-F's): the 𝒢^Φ inputs to
𝒞_f now cost about 290 CPU-h over both seeds' 30,528 cells, against 1,440 (target about 520), by words of length two or
more taken in Ball arithmetic, the eight q in one pass, one recomputation removed and the zero rows skipped in stage 2,
under two lemmas with proofs; the fast path loosens 𝒢^Φ by at most 1.31 %. ρ⁻¹ is now the per-cell minimum of the two
rigorous forms, never worse at the 54 cell and site pairs measured, and removes the t-width cliff (chart B, the 2⁻⁴ cell
from ×6.8 to ×1.12). The μ = 1 run is estimated at 37 to 70 CPU-h. Every change is behind a switch whose old setting
reproduces the adopted code. The remaining sites were measured in an addendum, appended to the report after its own
confirm read (notes/reviews/R-PHI-F-addendum.md: CONFIRMED WITH THE FIXED COPY): the minimum was never above the old
form over 288 more values, the fast path loosened the 2⁻⁴ cells by at most 0.28 and 0.46 %, and at today's load the μ =
1 run costs 36 to 39 CPU-h and the case-μ run at most about 181 at the default widths; but doubling the t half-width
costs a median ×1.13 at μ = 1 and up to ×1.81 at one site, so the default widths stand for both runs. The reader reran
every changed path and figure: the old settings reproduce the adopted code bit for bit (2,856 values), the ρ⁻¹ tables
and the t-cliff reproduce, and so do the fit and the 293 and 288 CPU-h; its two minor findings are a selftest that could
not catch a fault in the Ball words (fixed) and a claim of bitwise equality across batch sizes that holds only to one
ulp; and the μ = 1 range's factor of two is the day's load, not the kind of site, so the lower figure, about 37 CPU-h,
stands. WPH (notes/reports/WPH.md, adopted from the fixed copy of R-WPH, notes/reviews/R-WPH.md: CONFIRMED WITH THE
FIXED COPY, no major finding): H, the aggregate, the closing chain and the re-pin in exact interval arithmetic,
reproduces COMB27's rule rows, same-floor rows and pins exactly in all four cases and at both c_r, with 61 selftests
passing. Its finding that matters: in D_A the closing binds by only 0.011 decades, so a rise in W passes almost wholly
into the targets. With WPF's proved letter-free W (+0.6314 decades over the record) the (1, D_A) pins fall from (−20.47,
−20.62) to (−21.09, −21.24), A1 still holding (FLOAT: letters stub, other inputs the evaluator's); against the
pre-flight's margin of 0.78 decades on ϱ at the production's element (2,1) at the rule row (less up to 0.27 for an
allowance), little or nothing would remain. R-WPH measured it: the element targets move one for one with the ϱ pin, so
element (2,1)'s margin falls from 1.26 to 0.64 decades at the present pin (0.37 after the allowance), and at the rule
row's leaf, if the same fall applies there (W was not measured at that leaf), from 0.78 to 0.15 to 0.17 (−0.10 to −0.12
after the allowance); the floor set by p = 52 keeps about one decade. Since the rise appears already at the nodes, where
there is no cell width (0.08 to 0.59 decades per quantity), it comes chiefly from the proved code's choices against the
evaluator's per-node optima (𝔲₀, the face form, 𝔶₀^h, 𝔥, 𝔰₁), and so may be partly recoverable; W-DEC was launched to
decompose it, to check each choice's admissibility under the text, and to find the lowest proved W. Smaller findings:
the evaluator's float 𝔰₁ misses the 𝔵 condition by up to 1.3 × 10⁻¹⁶ on 18 recorded entries (no pin moves); the
pre-flight's rounding of a pin could round up by 10⁻¹¹ decades (none affected); the appendix does not state how the
closing's budget is split, so H takes it as an explicit policy. R-WPH's three minor findings: the cause of the 𝔰₁ excess
is the float 𝔰₁ itself on all 18 rows (the tolerance acts on 15); the claimed agreement "within 4 ulps" was not
established and is restated after a 60-digit comparison (largest residual 1.07 × 10⁻¹⁴; no row or pin moves); and the
selftests' list of what they do not cover was incomplete. WPP (notes/reports/WPP.md, adopted from the fixed copy of
R-WPP, notes/reviews/R-WPP.md: CONFIRMED WITH THE FIXED COPY): the products P1–P4 and the coefficients M4 (𝔞_o, 𝔞_i and
the four 𝔟's) in Ball arithmetic behind SLAB-G's provider interface; with the evaluator's own inputs all 119 quantities
contain the evaluator's value at every node in all four cases (worst relative difference 3.7 × 10⁻¹⁴), and every
difference left is the evaluator's choice, each on the safe side: its 𝔤₁ = 1.02 where the text has 1 + 2𝔰_♭ (the text's
lowers C_P⁰ by about 1.9 %), and 𝔵^ψ and 𝔵^ψ_q taken as maxima over the run rather than at the chosen point. Three of
its forms are readings rather than quotations (𝔨_B as max(𝔷, 𝔤₁), 𝔮_(jj′) by its bound 𝔮^Ξ, the P3 items as the
coefficient triples of the proof of thm:tl5-hfaleph4), which the evaluator shares, so the reader judges them against the
text. Decided by the coordinator (the author may overrule it): the proved evaluation uses the text's 𝔤₁ = 1 + 2𝔰_♭ in
every case. The proved S_F at K = 50 with WPP in the loop takes 210 to 400 CPU-s a case, projected to 0.3 to 0.7 CPU-h
at K = 200. The reader reran the selftest, the validation in all four cases and the end-to-end S_F at (2, D_A), every
figure equal, and found nothing FLOAT labelled PROVED. Its one major finding: the provider's per-request path cached
builds under the address of a cell set it did not keep, so a new set at a reused address could get the old set's values
(43 wrong answers in a test of 60 short-lived sets); no reported figure is affected, and the fix, adopted, gives none
and leaves the selftest unchanged. Its minor findings: the sign of the 𝔵^ψ difference is certain, not likely, since the
run's maximum includes the chosen point; the reading of 𝔨_B also needs 𝔨_B ≥ 𝔤₁, which holds at every node (𝔷 ≥ 2.83)
but wants one sentence in def:tl5-hfaleph-constants, and forming 𝔮 by 𝔮^Ξ wants a clause at the end of (a) of its lemma,
both noted for the text; and the cost projection, scaled by new cells rather than refinements, gives about 0.3 to 1.4
CPU-h at K = 800 against 1.1 to 3.6, with the store at 0.2 to 1.1 GB. WPE (notes/reports/WPE.md, adopted from the fixed
copy of R-WPE, notes/reviews/R-WPE.md: CONFIRMED WITH THE FIXED COPY): the rate test of def:tl5-hf-rates for (𝔅_N,
E_o^N, E_i^N), measured in float on the stub, and the proved per-cell test built. Every figure is FLOAT and none is a
bound. Read as the text reads the rates (at τ, with the tilt, on D^κ), the evaluator's own rates fail at the nodes in
three cases of four (λ_max 1.067, 1.110, 0.999, 1.112), because a_i is not monotone and the remark on nondecreasing
rates does not apply; re-solved as piecewise-linear functions of τ they pass at the nodes in all four, with almost no
slack (λ_max 0.99878, 0.99540, 0.99635, 0.99909). The finding that matters: the rates of that node program fail between
the nodes in every case (sup λ 1.049, 1.093, 1.146, 1.176), so rates taken from it and tested on cells, as SCOPE-R
planned, cannot pass at any refinement. The cause, as the reader corrected it, is the program's knots, not fitting at
nodes as such: it puts its knots at the v-nodes but constrains the rates at τ₂ = v_j + κ(u_i + 10), so it pushes knots
down that enter only through interpolation weights, and a_i becomes a sawtooth; the evaluator's rates in its own reading
pass between the nodes on the stub. The direction holds under four models of the data between the nodes, the size does
not. Fitting the rates on the cells of the cover instead passes the per-cell test on every cell by construction (0
failures over 3,233 to 22,656 cells, at depths 1 and 2, in all four cases), at a cost in φ of 12 to 15 % over the node
rates at depth 1 and 6 to 8 % at depth 2, roughly halving as the cell side halves. Through the evaluator, the depth-2
rates move f by −0.195, −0.165, +0.122 and −0.159 decades and ϱ by −0.320, −0.274, +0.122 and −0.159 (in D_A the rule
raises x one level), and a 1 % rate margin costs 0.031 to 0.086 decades more; depth 3 would recover about 0.08 to 0.29
decades of f (estimated). So the proved rate test turns on how small WP-D's cells are and how tight its enclosures are,
and at (1, D_A) its cost adds to the rise in W. WP-D must hand over, per cell and leaf piece, 43 upper ends (27 in the
reduced form) and 6 lower ends, the m = 0 ones tight, on a cover that reaches u* (the evaluator's grid stops 0.023 short
in D_A). Costs: 105 to 229 CPU-s an evaluator run (at most 1.85 GB), 1.3 ms a cell for the per-cell test, and about
40,000 cells per 2.5 GB job for the fit (estimated), so a uniform depth-3 cover needs several jobs or an adaptive one.
The reader re-derived the md5s, both node margins, the selftests, the four sup λ with its own code, the cell fits and
their costs, and the evaluator run at (1, D_A) with the depth-2 rates, all equal. Its one major finding: the per-cell
test took the rates' minima over binary64 roundings of each cell's exact τ-range, so in about a fifth of the cells they
exceeded the true minimum by up to 1.3 × 10⁻¹⁵ relative and were not proved lower bounds; the fix (adopted) takes them
exactly and changes no figure. Among its minor findings: κ = κ′ = 1/100 is the evaluator's choice, the text leaves κ, κ′
in (0, 1/4]; a remark of the text admits the evaluator's untilted reading for the linear proposition but not for the
rate hypothesis; and the fit on cells has no selftest yet. Since the failure is the knots', a node program with knots
where it constrains might cost less than the fit on cells; that was not measured. W-DEC (notes/reports/W-DEC.md, adopted
from the fixed copy of R-W-DEC, notes/reviews/R-W-DEC.md: CONFIRMED WITH THE FIXED COPY): the proved W's rise at (1,
D_A), +0.6314 decades over the record, splits exactly into five steps: the record's maximum node outside D^κ (−0.109)
and the text's φ in place of the evaluator's (+0.090), both WPF's findings about the record; PORT-B's choices and
letter-free parts at the nodes (+0.358); PORT-B's face tables (+0.047); and the query's cells (+0.245). All of the node
part is first order: PORT-B reuses its zeroth-order forms with ℓ_γ = 0 where the evaluator has its own forms with L per
face (+0.217), a coarse 𝔷′ and 𝔯_♯ table (+0.105), and one s_u for 𝔲₁ (+0.034); 𝔲₀, t, the zeroth-order forms, 𝔥 and 𝔤₁
move W by at most 10⁻⁴, since 𝔨_rec leads at the W node. Every evaluator choice is admissible under the text. New proved
choices, each behind a switch whose old setting reproduces WPF bit for bit and each selftested with a negative control
(order-2 enclosures per cover cell near u*, interpolant factors on 𝔲₀ and 𝔲₁, 𝔶₀^h = 10⁻⁶μ⁻², a refined cover), bring
the lowest proved W to 11.5914 at WPF's leaf (+0.294 over the record, −0.337 against WPF) and 11.5887 at the rule row's
leaf (+0.295 over its record), where it settles: refinement stops lowering it after four rounds, and what remains above
the node floor is the corner's 𝔨_rec, not cell width. With it, by WPH's relation and the evaluator's rates (FLOAT), the
(1, D_A) pins are (−20.76, −20.91), 0.29 decades below the printed ones; element (2,1)'s margin is 0.97 decades at the
present pin (0.70 after R-PHI-C's allowance, 0.65 with WPE's depth-2 rate cost, 0.38 with both), and 0.49 at the rule
row's leaf (0.22 after the allowance, and below zero if WPE's rate cost applied there in full; it was not measured
jointly). The largest lever left is a first-order family with L per face, worth 0.07 to 0.15 decades at the nodes and
not yet in the proved code. At (2, D_A) the same choices explain the rise (+0.86 over the record) with the same anatomy.
A leaf costs about 2,256 CPU-s from nothing and 673 more for a second, at most 1.04 GB. The reader reran the selftests,
the final stage of the lowest W (equal to the last bit) and the targets, and checked every choice against the text: all
admitted. Its two major findings: the ζ₁ bounds on 𝔲₁ were rounded to nearest rather than outward (fixed, adopted; W
unchanged to the last bit), and the report called the lowest W a proved bound with every factor enclosed, when the
letters, couplings, rates and leaf scalars in it are still FLOAT, so it is proved only in WPF's sense. Among its minor
findings: the split of the node part depends on the order of the switches (switched first order first, the zeroth-order
choices take 0.219 of the 0.358 and the first-order family only 0.009), so "all of the node part is first order" holds
in W-DEC's order only; and with every cost counted at the rule row's leaf (the lowest W, R-PHI-C's full allowance and
WPE's depth-2 rate cost, added as separate shifts) the margin there is −0.10 decades, +0.17 without the allowance (FLOAT
throughout). A joint run through H, with the lowest W and the rates together, is what would settle the sign. WPE-K
(notes/reports/WPE-K.md, adopted from the fixed copy of R-WPE-K, notes/reviews/R-WPE-K.md): rates for package E built by
a linear program in τ constrained at every vertex of the grid and knot lines, with knots where the node program's
binding constraints read. On their own adaptive cover (23,324 to 50,239 cells, down to depths 5 to 9) they pass the
per-cell test on every cell in all four cases, with Φ at or below the node program's and 6.5 to 8.0 % below the
cell-fitted rates at depth 2. Through the evaluator at (1, D_A) they gain 0.057 decades in f and ϱ against its own
rates, and with a 1 % margin 0.021, where the cell-fitted rates lost 0.195 and 0.320; the reader adds that the gain
includes the strip [u_N, u*], which the new rates carry and the evaluator's do not, so like for like it is about 0.09
(estimated). Under the two cubic data models they fail between the nodes at (2, D_A), (1, D*) and (2, D*) by 1.2 to 2.7
%, so unless WP-D's enclosures sit near the multilinear stub the rates are scaled up just enough to pass all four
models, and they still beat the cell-fitted rates in every case. The lemmas (§3) prove, on the stub, that a pass of the
cell test gives the text's condition at every point of the cell and survives refinement, and what WP-D's enclosures must
meet (a uniform 0.199 % widening of every upper end suffices); the floors are float optima. Φ falls as κ grows (−12 % at
1/10, −49 % at 1/4), but D^κ shrinks and about twenty quantities in the evaluator use κ, so that is not yet priced. The
reader rebuilt the (1, D_A) rates and reran the evaluator and the cell test on two covers, each byte-identical. Its one
major finding: the scale for (2, D*) was taken from a five-digit print and fails one model by 4.6 × 10⁻⁶ (fixed:
1.02721; f moves by about 5 × 10⁻⁵ decades). Among its minor ones: Lemma 3 holds for WP-D's enclosures only if they are
inclusion-isotone or each child is intersected with its parent. All FLOAT; not yet measured jointly with W-DEC's W,
which W-L2 does.

W-L2 (notes/reports/W-L2.md, adopted from R-W-L2's fixed copy) took the remaining levers on W at (1, D_A). Only the
first-order family with L chosen per face moves W much: about 0.173 decades lower at both leaves. ζ₁ from the order-2
enclosures raises W and was dropped; K_rec^r is already formed per query cell, so that lever gives nothing; the row's
own 𝔵^ψ, 𝔵^ψ_q in place of the list maxima lower W by about 0.01. With the query cells' own order-2 enclosures, the
lowest W on the evaluator's rates is 11.402181 at WPF's leaf and 11.402907 at the rule row's: about 0.19 below W-DEC's
lowest and 0.105 to 0.109 above the records, and only 0.0003 above its own setting's point floor taken at its own
query's top cells (FLOAT as a floor). On the same cover, query cells and first-order choices no choice of (t, 𝔲₀) gives
more than 0.0017, which is proved; a re-run with re-optimised (t, 𝔲₀), which would refine and split differently, was not
made. This W is PROVED in WPF's sense, on FLOAT inputs (the letters, couplings and ϖ′, the rates, the leaf scalars). The
other rate sets shift it almost uniformly: WPE's depth-2 rates +0.176, WPE-K's V0 −0.109, V0x −0.068. Run through H with
each case's proved W and every other input the record's, every element (2,1) margin at (1, D_A) is positive: on the
evaluator's rates the rule row keeps 0.68 decades (0.41 with R-PHI-C's 0.27 allowance), and the smallest, the rule row
on WPE's depth-2 rates with the allowance, is 0.21. The rates, every input of H other than W, the factor 2.187, B3 and
the allowance are still FLOAT, so (1, D_A) is not certified; the jets pass is the next step toward proving them. Not
started: (2, D_A), and the rule row under V0 and V0x.

R-W-L2 (notes/reviews/R-W-L2.md) confirmed W-L2 with a fixed copy. It reran the cheapest final (V0x at WPE's leaf) from
its selection up, and the finals at WPF's and RC7cr's leaves, and every stage came out bit for bit; the levers (a) and
(d) are constructions the text admits, the selftest's six tests pass with no blind control, and nothing FLOAT is
labelled proved. Its one major finding moves no bound: the point floors had been taken at cells away from W's, which in
every final sits at one cell on the edge x = 1 of D^κ, so the 0.043 decades the report read as the enclosures' width was
where the points were taken; at the query's own top cells the floor is 0.0003 below W. Its minor one: the 0.0017 bound
on (t, 𝔲₀) holds with the cover, the query cells and the first-order choices fixed, so the re-optimisation R-W-DEC asked
for is still not made.

WP-D (notes/reports/WP-D.md, adopted from R-WP-D's fixed copy) built the jets pass, its launcher and its costs. The pass
stores per-cell outward upper ends of the letters Λ_1..3, Λ^R_0..3 and H′_0..2 over an adaptive cover, each child cut to
its parent, so that K₃, k₃^ψ and k₃^ψ(ν) form at any (μ, θ, s_b) from the store alone, and the per-element 𝒢^ρ. The
cover refines a cell while its K₃ exceeds the case threshold the proof needs; the letters engine is RIG-LIE2's,
unchanged; 𝒢^ρ reproduces PHI-G's pilot bit for bit; and the selftest (26 checks) passes, as does a mock run of the
launcher with a stop, a resume and the packing. Its main finding: no code anywhere encloses the couplings (𝔅, √cΩ̂³,
ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m, Ē_o, Ē_i) or ℵ1 (ℳ^ℵ, a_C^ℵ) over a cell, nor the other per-cell quantities of WPF, so the pass
is narrower than SCOPE-R planned, and packages E and F and the ℵ1 row stay on float stubs until a builder of
operator-norm enclosures supplies them; the store takes them later without recomputing the letters. Λ_4 and Λ^R_4 (for
WPP) need words of order six, which the engine lacks, and 𝒞_f at the case μ is one more kind of the same 𝒢^Φ code. The
text's constants are those of each case's production ĝ, and only (1, D_A)'s exists, so the long run starts there, from
the assembled case of the production run; a run on the provisional table proves nothing for the text. Estimated (FLOAT,
within a factor of two): 47 to 105 core-hours for (1, D_A), one to two days on two cores. Near u* in D* the cover must
go two or three levels deeper than RIG-LIE2's cost model foresaw, so the cost of (1, D*) is the least certain figure.

R-WP-D (notes/reviews/R-WP-D.md) confirmed WP-D with a fixed copy and fixed code. It holds what the pass claims about
its numbers: the engine is RIG-LIE2's byte for byte; both covers tile their domains; the flag that a cell may meet the
domain errs toward flagging in both charts (proved from τ₁ and τ₂ increasing), so K₃ formed from the store is a proved
upper end; 𝒢^ρ is PHI-C's and reruns the pilot bit for bit; a small real run reproduced the cost row (212.4 against
210.9 CPU-s) and F4's 5,624.45 bit for bit; and a stop, a resume and the real container restart of 00:39 UTC were each
recovered as described. Its four major findings: the move to the checkpoint branch as written would have fetched about 3
GB of production's objects onto the disk (fixed: a clone without file contents, 3 MB); a move during a production
segment's finishing step would have made production stop (fixed: it refuses then); three selftest checks proved less
than their labels and the flag was untested (fixed: 34 checks, each new one failing against its mutant); and a threshold
printed as 30,730 is 30,728.58 (the code computes it rightly). Among its minor ones: the launcher held the run at about
a tenth of production's share (fixed by a setting); verify reported no problems while chunks were missing; and the
engine's checksums were never compared after the start (the fixed code refuses on a mismatch). The launcher is safe for
the long run with the fixed code, two workers, production's share and the default limits.

WP-CPL (notes/reports/WP-CPL.md, adopted from R-WP-CPL's fixed copy) built per-cell enclosures, as additions to the jets
pass's store, of the couplings ℳ_(m,ϰ), ℳ_m and ℋ_m for m ≤ 3, the ten entries of WPE's bulk matrix 𝔅 per case, the
lower ends of Ē_o and Ē_i, √cΩ̂³, |T|, λ_M and K_rec^r at 𝔥 = 0: each an outward end at every point of the cell by the
eight proofs it gives, and each held against independent point values (408 rows at V0x's four tightest cells, all
contained). WPE's budget of 0.199 % per input is met at half-width 2^-10 by 30 of 34 quantities and by all at 2^-11.4
(measured at x = −0.5), but not at the depth K₃'s rule reaches (2^-9). Refining every cover cell to that uniform budget
would cost 10^4 to 10^5 CPU-h (estimated), two to three orders of magnitude beyond this machine, so the next step is
refinement to each cell's own budget or a tighter bound on the three loose bulk blocks. Not built: ℱ_(m,ϰ), WPE's
tightest input, and the quantities of WPF and of the ℵ1 row (ℳ′, ℋ′, ℱ′, 𝒜^Ξ, ℳ^ℵ, a_C^ℵ, max|D̂Z|, max|D̂²Z|, 𝔯₀). The
m = 3 couplings of the production ĝ of (1, D_A) differ from the provisional table's by up to 0.34 %, more than the
budget, so only production enclosures can serve. Two questions for the author: whether the weight z̲ may depend on x
(the true divergence of 𝒵 then carries a term the remark assembling the bulk blocks omits, 1.5 × 10⁻⁶ relative in one
entry), and whether WPP has a per-cell budget. On the long run's level 0 the one-pass function costs about 10 CPU-h
(estimated).

R-WP-CPL (notes/reviews/R-WP-CPL.md) confirmed WP-CPL with a fixed copy and fixed code. With its fixes the eight proofs
hold and every enclosure contains every value it was held against. Its major findings: the Gram bound behind the
couplings' norms used an off-diagonal radius valid only on the diagonal, so P5 was not proved as coded (fixed; at eight
of the long run's cells the old values lay up to 0.38 % low, and every validation row still contains under the fix); the
budget claims measured the excess over the true value at x = −0.5 only, and at x = −0.75 the excess at 2^-10 is 0.36 %
after the fix, so that WPE's budget is met is unproved and only WPE's rate test run on the enclosures can show it; the
command lines as written would have registered an unproved module in the long run's configuration, where only a hand
edit could remove it (fixed: the module refuses before any write); and the weights. The text's weights z and z̲ are
functions of (u, v) (def:tl5-hf-current), for which the remark's divergence of 𝒵 is exact; the evaluator's z̲ is built
from R, which depends on x, so the bulk matrix was enclosed for a weight outside the text's family. The size is 7.4 ×
10⁻⁶ relative in one entry for case 1A, but 6.0 × 10⁻³ for 1S, three times the budget, and the same weights are WPE's,
so the ruling reaches WPE's rates. The author ruled on 2026-12-12 to keep the text: the weights are functions of (u, v)
(notes/DECISIONS.md), and WP-Z rebuilds the evaluation to match. Among its minor findings: refining every cover cell to
the uniform budget would take about 3.6 million sub-boxes, near 4 × 10⁵ CPU-h on the report's basis, while WPE and WPE-K
allow each cell its own budget, so the cheapest route is refinement driven by WPE's rate test on V0x's cells, which
cannot run on proved inputs until ℱ_(m,ϰ) is built. The fixed module is safe on the long run's store once its refinement
is done, its workers stopped and before `finish`, one pass at a time.

WP-L4 (notes/reports/WP-L4.md, the reader's fixed copy; CONFIRMED WITH THE FIXED COPY and fixed code by R-WP-L4,
notes/reviews/R-WP-L4.md) built the order-four letters Λ_4 and Λ^R_4 of def:tl5-hfg-graded and 𝒞_f's inputs as two new
claimable job kinds of the jets pass, delivered as a patch against R-WP-D's fixed code: one computes Λ_4 and Λ^R_4 from
order-six jets on level 0 only (2,880 cells for (1, D_A)), every finer cell taking its level-0 ancestor's record, which
is still an upper end; the other computes 𝒢^Φ_(k) for k ≤ 4 per element at the case μ rounded up to binary64, with
R-PHI-F's fast phic recommended. Only package P reads these, and multiplying the order-four letters by 10 moves its grq
by at most +0.55 % and the K family not at all (computed), so by default the new jobs run only after the letters, and K₃
never waits for them. A version-2 store would instead have added 147 to 412 CPU-h on K₃'s critical path. Λ_4 agrees word
by word with an independent reference to 8.9 × 10⁻¹¹ and lies inside every cell's upper end at 108 points; the selftest
passes 62 of 62, R-WP-D's 34 lines unchanged and each of the 28 new checks with a negative control. The two kinds would
cost 43–88 CPU-h and about 34 CPU-h (estimated), 39–61 h of wall time after the letters on p1A's two workers. Nothing
built reads the weights. The reader reran the order-five letters bit for bit against a stored production chunk and found
a run without the new fields identical to the unpatched code, but its one major finding was in the installation:
installed now, DONE.json would no longer mean the run is done, the workers would run on 39–61 h past it and close the
coupling pass's window, and verify ignored pending order-four records, so `finish` could pack a partial set while verify
printed 0 problems. Its fixed patch makes a pending record a problem, holds μ to the case's own, checks the letter
module's md5 and makes a 𝒞_f job refuse the environment switches (selftest 65 of 65). Among the minor findings:
R-PHI-F's fast phic is 1.4–4.1 % smaller than the adopted one on a production-width cell, not always larger (both are
bounds), and "level 0 is enough" rests on one pilot chunk. The patch is therefore installed not now but after p1A's
workers exit at DONE.json and after the coupling pass: the coupling addq under WP-GF's fixed wpd.py (15288c29, below)
with the confirmed module (cplmod 2d86d7dd), cplcheck and verify, optionally `finish` for the K₃ hand-off; then the
fixed patch in WP-GF's version (wpd.py 042da6c7, in place of c0bb1c5a), the selftest, `enable --l4 0 --cf --cf-phic
fast` and a resume on two workers; verify and `finish` when they exit again. addq, enable and retol are never run
concurrently.

WP-Z (notes/reports/WP-Z.md, the reader's fixed copy; CONFIRMED WITH THE FIXED COPY by R-WP-Z, notes/reviews/R-WP-Z.md,
with no code change) carried the author's ruling through every computation that builds or reads the weights, and found
that only the proved code had to change. The float evaluation already built z and z̲ on the seed radius R_s(u, v) of
lem:tl5-seed: G0's LP, which chose the six parameters, COMB27's evaluator, and every copy of it that WPE, WPE-K, WPF,
WPP, WPH, W-DEC and W-L2 ran (WPE's dumps equal the seed weights to 8.9 × 10⁻¹⁶). Only the proved code used the
approximant's R: the coupling module, its float check, PORT-B's four weight lines and their copies, and two of W-L2's
files. The WP-CPL paragraph above is therefore wrong to say that the module's weights are WPE's (they differed by up to
34 % in z̲ at (1, D*)), and the ruling does not reach WPE's rates; a correction is recorded beside R-WP-CPL's review
(notes/reviews/R-WP-CPL-correction.md). With the weights on R_s, enclosed by a verbatim copy of the seed enclosure
R-PHI-G reviewed, the module's div 𝒵 equals the remark's formula (PROVED on cells down to 2⁻²⁰; with the old weights the
difference is b̂ ∂_x z̲, at R-WP-CPL's sizes). The parameters, the rates, κ, V0, V0x, the records and WPH's pins stand.
𝔅, Ē_o and Ē_i change and now enclose the evaluator's values, where the old lower ends had sat above them by up to 51.5
% (1S). WPF's W moves by at most 1.05 × 10⁻⁶ decades, so at six decimals only (2, D_A) changes, from 10.711045 to
10.711046, and its W with PORT-B's factor from 10.711066 to 10.711067; no chapter, appendix or proof prints any of the
figures that change. W-L2's two finals that were rerun move by 1.02 × 10⁻⁸ decades with the same covers (its eight
others are estimated), and the joint run gives W-L2's pins, bindings and margins in all 33 entries. No report's
conclusion changes. The reader reran or recomputed every figure it checked and agrees; it found older copies of the
module and its float check that WP-Z's inventory left out (none may serve as the store's module), ran the module's other
side (x > 0), which WP-Z had not, and found the choices kept from the old weights still valid, since the text puts no
condition on the weights there. The coupling pass on p1A will use a frozen copy of the confirmed module (cplmod
2d86d7dd), kept in the scratchpad for the life of the store, with that md5 always given to cplcheck, which without one
accepts any module.

WP-CPF (notes/reports/WP-CPF.md, replaced by its reader's fixed copy; notes/reviews/R-WP-CPF.md: CONFIRMED WITH THE
FIXED COPY and fixed selftest code) enclosed the sixteen ℱ_(m,ϰ), m = 0 to 3, with ℱ^D_m and ℱ^Y_m, as per-cell upper
ends PROVED at every point of a WP-D cell, the axis included, by the top ε-coefficient of L̂[ĝ + H] in order-three
Taylor models and, for the operator norm, the smaller of a Gram bound and a new vertex bound, whose excess falls
quadratically in the cell width where the Gram bound's falls linearly. WPE should read ℱ_(m,ϰ) itself: the reduced form
is never smaller and up to 11.5 times larger. The point route agrees with the text's recursion to 6 × 10⁻¹⁴, and an
independent float is contained at 13,280 point checks on 128 cells near v = ½ and at WPE's four tightest cells; the
reader rebuilt that float and reproduced all 1,120 upper ends and 13,280 checks with no failure, and the route against
the recursion to 5.2 × 10⁻¹⁴. Against WPE's nodes (FLOAT) the 0.199 % budget binds only ℱ_(0,0), mostly for v < 0.8, and
2⁻⁶ suffices at the tightest cells. Near v = ½ the report had ℱ_(0,0) driven by σ alone; the reader found that false at
the store's own leaf shapes (M1, FLOAT): on a level-5 leaf two σ-halvings are needed, and on a leaf one level coarser in
t splitting σ does nothing (1.29 % against the 0.2 % allowed) until t is halved too. So the split inside the module must
be in σ and t. No number computed changes. The reader also found the two selftest controls that did not kill the faults
they stood for (fixed by two new members, which pass with their controls caught), that p1A needs MMAX = 3 since WPE
needs m = 0 to 3, that one MMAX = 3 chunk costs about 4,970 CPU-s so a pass needs a 12-hour timeout and must run
detached, and that level 0 is always computed at MMAX, where its m ≥ 1 values are 5 to 112 times the sampled maximum:
about 124 CPU-h (estimated) at p1A's level 0. In production a cell costs 3.5 CPU-s at m = 0, 23 at m ≤ 2 and 155 at m ≤
3, and the cost is Python overhead per operation, not floating-point work. The module is frozen for p1A with the fixed
selftest (S/cpfmod_p1A, cpfmod 58dc59e4; the quick selftest passes there). Its place on p1A, decided by the coordinator
on the reader's recommendation (the author may overrule it): after DONE.json, the coupling addq and WP-L4's install,
once WP-L4's workers have exited; then cpfcheck, verify and finish. Taking it before WP-L4 would delay Λ₄ and 𝒞_f by
five days or more. WP-CPF2, a builder, is to make the module faster, add the σ-and-t split and settle whether the coarse
levels' m ≥ 1 values are worth their cost; if its module is confirmed before the ℱ pass starts, it replaces the frozen
one. Left besides: σ = −1 itself, precision on production ĝ, and the store-wide run.

WP-AX (notes/reports/WP-AX.md, replaced by its reader's fixed copy; notes/reviews/R-WP-AX.md: CONFIRMED WITH THE FIXED
COPY and fixed code) encloses per cell the seven numbers WPF reads, ℳ^ℵ and the six 𝒜^Ξ_(ij′) with j′ < i. The per-word
primes change with the torus phase (by up to 1.45 times, FLOAT), so it starts from family norms that do not, already
enclosed by the coupling and ℱ modules, and proves ℳ′_m ≤ √7 ℳ_m, ℋ′_m ≤ ℋ_m, ℱ′_m ≤ (FD_m² + FY_m²)^½ and ℳ^ℵ ≤ ℳ_0,
with 𝒜^Ξ by eq:tl5-hfxi-recursion rounded upward and each child within its parent; 𝔯₀ ≤ √2 𝔯_♯ is proved (term by term,
as 8/3 ≤ 2√2), and for what WPF reads 𝔯₀ enters k₁ only, so it is not enclosed per cell; a_C^ℵ is not built. The reader
confirmed the quantities and every proof against the code, rebuilt the recursion and its rounding, found the float
independent, and reproduced a width row and a stub ratio to every printed digit. Its one major finding is in the
checker, not the module: the checker skipped every check on a cell with an infinite input, which covers every cell where
the coupling or ℱ module failed and every interior cell under WP-CPF2's module, and the fixed checker names two planted
faults the old one passed. WP-AX's main finding stands: WPF's float stubs are not upper bounds (the true ℳ^ℵ is 1.31
times the stub at the (2, A) W cell and 1.21 to 1.28 times at (1, S); near v = ½ two of the 𝒜^Ξ are 2.6 to 128 times the
stub at the nodes measured), and the stub's ℳ^ℵ = ℳ′₀/√7 is a lower reading, so W-L2's sixth decimal is not stable
(about 4 × 10⁻⁵ at (1, A), estimated). W hardly moves with the couplings, but the precision figures were taken at one or
two nodes: with the largest factors across x the level-0 enclosures move (1, A) by up to +0.106 dec, inside its smallest
margin of 0.2138 dec, and one level finer by +0.0008, half the nearest pin's step; WPF's W cell reads nodes in six
level-0 cells, so more cells than one decide W. At p1A's settings refining a level-0 cell by one level costs about 1,500
CPU-s with every addq (about 630 with WP-CPF2's module), all 2,880 about 1,200 CPU-h, and a targeted refinement needs a
small planner for named leaves, since the store's refinement cannot target cells. To read the enclosures WPF must take,
per chart cell, the largest value over the store leaves whose closed box meets it. The module costs a few CPU-s on the
whole store, is safe under every wpd.py named for p1A (WP-GF's two included), and in its fixed form also accepts
WP-CPF2's sidecar. It is frozen for p1A (S/axmod_p1A: both module versions, the old checker and the fixed one); its
place is the last of the post-passes, after the ℱ addq, its check and verify, before the finish.

WP-CPF2 (notes/reports/WP-CPF2.md, replaced by its reader's fixed copy; notes/reviews/R-WP-CPF2.md: CONFIRMED WITH THE
FIXED COPY and fixed code, no major finding) revises the ℱ module. Per word the frozen route spent 259 of its 284 CPU-s
per cell; the new one computes one word in each orbit of the two reflections z ↔ z̄ and φ₂ → −φ₂ (198 words instead of
780) and reads off the rest with exact signs and the same radii, a claim it proves from the background's metric form,
the field Z and the frame, and runs the derivative loops and frame contractions in batches. The reader rebuilt the
reflection argument and found no sign disagreement in about seven million coefficients at m ≤ 3, though the selftest
checked signs only on words of length 2 or less (a control on longer words added); the new upper ends are not always
equal to the old to rounding (2.3 × 10⁻⁹ looser at one axis cell), both being enclosures. A cell at m ≤ 3 costs about 40
to 45.5 CPU-s and 365 MB against 155.4 and 890, and p1A's level 0 about 36 CPU-h against 124 (estimated from the
provisional background; p1A's own cost is unmeasured). Near v = ½ it splits a leaf into sub-boxes with exact outward
ends and takes the largest sub-box value: at the level-5 shape the unsplit excess reaches 1.03 % against the 0.199 %
allowed, four parts in σ bring it to at most 0.072 %, and an axis leaf needs four parts in x (FLOAT comparisons, which
the reader reproduced to the printed digit, measured on the provisional background and not on p1A's leaves, so a FLOAT
check of p1A's final leaves with v < 0.6 follows the pass). The split is needed at m = 0 only, is set to apply where v <
0.6, and cannot rescue a level-0 or level-1 leaf there, so p1A must reach level 5 near v = ½. Interior cells carry +∞ at
m ≥ 1, safe because WPE's provider, still to be built, must read leaves only. The reader's one change that matters: the
builder's module refuses WP-GF's two versions of wpd.py at import (safely, writing nothing), so the fixed module, the
same values bit for bit, accepts all four and checks the running wpd.py whatever its name. Decided by the coordinator on
the reader's recommendation (the author may overrule it): the fixed module (cpfmod2 c097ac5a, NAME cpf2, frozen as
S/cpfmod2gf_p1A) replaces cpfmod 58dc59e4 on p1A in the same place, after WP-L4's workers exit, the old one kept as the
fallback; run earlier it would delay Λ₄ and 𝒞_f by one and a half to ten days. WP-AX's ax module reads this sidecar; its
reader's addendum (notes/reviews/R-WP-AX-addendum.md) adds the fixed module's md5 to the fixed ax module's accepted set
and nothing else, runs the ℱ, coupling and ax passes on a two-cell pilot under WP-GF's engine with every check clean,
and finds every refusal unchanged; that module, which accepts every ℱ module named for p1A, is the one frozen for p1A.

WP-GF (notes/reports/WP-GF.md, replaced by its reader's fixed copy; notes/reviews/R-WP-GF.md: CONFIRMED WITH THE FIXED
COPY and fixed code) finds one cause for the three refused 𝒢^Φ elements and all 96 failed letter cells, an overestimate
and never a true zero: the blend weight 1 − Φ is formed as Φ·(−1) + 1 in Taylor-model arithmetic, so where Φ is exactly
1 on a cell the weight is 0 ± 2.2 × 10⁻¹⁶, the neighbour is kept, and its Chebyshev polynomial, evaluated far outside
its own box, adds radius of 10¹² to 10²² to unchanged centres; every stored value stays a valid bound, only loose. It
proves R² nonzero on all 24 refused 𝒢^Φ cells. The fix drops the neighbour where the code's own outward test shows Φ
constant on the cell (proved from Φ's flatness outside (0, 1)), and adds a halving and an 8-way split of any cell that
still fails (never needed on a real batch); it enters through six hooks in wpd.py (1477e3e6 becomes 15288c29, and
WP-L4's version 042da6c7 in place of c0bb1c5a), the run's code tree unchanged. Where nothing failed it changes nothing,
bit for bit on an element batch and a whole chunk; the three refused batches complete (largest values 0.2196, 31.06 and
4.297); and under the fix the failed cells and their children are cold, where under the old code the children fail too.
The reader confirmed the cause on every failing element and on a failed letter cell, the fix's proof and the halving,
and found the patched wpd.py to be the hooks only; it completed the three refused batches to the report's values and
recomputed (2, 1)'s largest batch to its stored G^ρ, so keeping the finished batches gives exactly the G^ρ of
recomputing them, for about 7,500 to 8,300 CPU-s less. Under the fix a failed cell's letters come out bounded (k₃
1,060), and on one cell each Λ₄'s jets and 𝒞_f's cover, unbounded or refused before, are bounded, so WP-L4's patch needs
WP-GF's version. Its one major finding is in the plan: the engine file is shared with other agents' scripts, so the
install must first check that nothing anywhere runs it and replace it by an atomic rename. Among the minor ones: the
plan's record mover could lose a record if it crashed between its two renames (fixed: copy, check the sha256, write the
ledger row, then remove; tested with a forced crash); the move had no undo (a rollback script, tested twice); and 240
cold residue cells in eight more chunks would stand with loose letters, which leave K₃ (proved at least 3,791.25, above
every one of them) and k₃^ψ(μ) untouched but can make k₃^ψ(ν) up to 1.325 times too large. Decided by the coordinator on
the reader's recommendations (the author may overrule them): keep the finished batches, and supersede all 20 chunks that
carry residue cells, 8 more than the report's 12 (about 5,700 CPU-s more). Done between 18:27 and 18:30 UTC with nothing
running anywhere: WP-GF's selftest, 39 of 39 against the run; the fix installed (wpd.py 15288c29 by rename, the old file
kept beside it; selftest 34 of 34; the fix module at its pinned md5); chunks 24 to 43 backed up, then moved by the fixed
mover with a 20-row ledger, every copy's sha256 equal to its row and to the backup, leaving 24 of 96 level-0 chunks
written; the three elements seeded with their finished batches, only batches 7, 53 and 3 left to redo, their maxima so
far 0.34577, 62.3321 and 5.98532, the original checkpoints unchanged; and both workers resumed at 18:29 UTC. Element (2,
1)'s G^ρ is at least 62.33; it sets only that element's target radius, so it costs refinement, not W.

T-87 (proofs/T-87.md, the reader's fixed copy; reader R-T-87, notes/reviews/R-T-87.md: CONFIRMED WITH THE FIXED COPY, 0
M, 3 m, 7 n; merged at 20:16 UTC, above) went through the reports and reviews written since the final build for every
place they say chapter 87 or Appendix C should say something it does not: 50 items, of which 9 need a change, 18 are
already in the text (each quoted) and 23 need nothing (each with its reason). The nine are carried by six edits. In
chapter 87: a clause at the end of (a) of lem:tl5-hfxi-couplings that every constant formed with the 𝔮_(jj′) is
nondecreasing in them, so forming it with the bound 𝔮^Ξ bounds the text's, with its proof; and in
def:tl5-hfaleph-constants, 𝔨_B in 𝔎′ and 𝔎^ℵ read as max(𝔷, 𝔤₁), with why the kinds lemma still holds (no printed value
moves, since 𝔷 ≥ 2.83 at every node). In Appendix C: where the targets come from, with the split of the closing budget
stated; a new lemma proving from the targets that (a) and (c) of thm:tl5-hfaleph4 hold strictly (𝔰_*^ℵ ≤ (31/40) 𝔰₁
among them), (b) not being shown by the certificates; and the choice paragraph made precise (options and 𝔲_M constant on
finitely many intervals of t, the tie rule, both tilts 1/100 checked against the domain definition, μ for each case). No
edit changes a proved constant, a pinned target or a closing condition. One item recorded for the evaluation, not the
text: WPH's statement that every target and budget is monotone in each constant is not strictly true (a larger
coefficient of η₀ in 𝔯^ℵ lowers η₀^♯ and can raise ϱ^♯); R-T-87 found that the text does not rely on it:
lem:appc-closing takes any coefficients satisfying eq:appc-split and never compares targets formed from two sets of
them. Its note for the coordinator: H fed upper ends of its inputs is sound by lem:appc-closing, not by monotonicity,
provided one set of coefficients is used throughout. ϱ_t, f and the bounds the data are checked against (η₀ ≤ η₀^♯, δ_w
≤ ε^♯) must come from the same run of H, with one fixed 𝔰₁^Ξ; mixing runs is unsound in general, since a refinement of
the store that tightens R₀ + r_M0 or L_η can lower ϱ_t, so a certificate that passed one run's targets is held again
against a later run's, or the earlier run's whole set is kept. WPH §2.1's sentence (line 235) is corrected in the record
by this note: the targets are not monotone in R₀ + r_M0, L_η and 𝔰₁, and H is sound because it forms every budget from
one set of upper ends. WP-PROV has been sent the note.

WP-PROV (notes/reports/WP-PROV.md, the reader's fixed copy; reader R-WP-PROV, notes/reviews/R-WP-PROV.md: CONFIRMED WITH
THE FIXED COPY AND FIXED CODE, 3 M, 11 m, 6 n) built the provider between the jets pass's store and E, F, G and H. Its
inventory: once p1A and its four install steps are complete, every input the four read from the store is read at leaves
only and is proved about the production background, except 𝒞_f, whose records are proved but whose 𝒮₀ step is not built;
outside the store the rates, six row constants nobody yet forms (r_Mρ, r_M0, C_ρε, c_εM, s_ρ, s_η0), that 𝒮₀ step and
WP-I's B3 keep every final figure FLOAT; element (2,1)'s 𝒢^Φ record replaces the factors 2.187 and 0.27. The provider
refuses, naming the file, cell or element, on a digest or checksum that fails, a module outside the accepted set, a
sidecar bound to other bytes, a missing leaf, a hole of the cover or an interior record; it never upgrades FLOAT, and
its proof that each value encloses its input over the consumer's whole cell is in the report (selftest 61 checks, each
with a negative control). With the store switched off each consumer reproduces its adopted figures bit for bit, and on
pilot data and a copy of p1A's written chunks every traced value passes through unchanged and each kind of damage is
refused. Its answer on resolution, computed and confirmed by the reader's reruns: at level 0 the leaves are not tight
enough. E's λ is 4.45 to 4.95 against the 1 it must not exceed, decided by the couplings, whose precision WP-CPL placed
at levels 6 to 8, below p1A's maximum level 5 and on cells K₃ does not select; F's W rises 0.393 decades on element
(1,1)'s level-0 Λ₁, Λ₂, more than W-L2's smallest margin 0.2138; G's S_F rises 1.127 decades; K₃ over element (1,1)'s
level 0 is at least 1.386 × 10⁷ against the case's 2,749.6, and since p1A refines only while a leaf's K₃ exceeds
21,332.03, its final K₃ may be up to that and 𝔰₁ about 7.8 times smaller (corrected by the reader, below). ℳ^ℵ, 𝒜^Ξ and
Λ₄ suffice at level 0. So E, F and G need a further refinement of named leaves under the cells that decide them: a
planner that does it by wpd's own bisection and chunking is specified and dry-run, at about 1,500 CPU-s per refined leaf
per level with every post-pass (630 with the ℱ module alone), and on the live store it needs a new wpd.py subcommand;
how many levels and leaves it takes is not known until level-1 letters exist. Following R-T-87's note, every H output
set is bound to one store digest and one 𝔰₁^Ξ, and a certificate checked against another run's targets is refused
(selftest 23 checks). The report carries a run plan for when p1A is complete and thirteen items left. The reader reran
every figure it checked, to the last bit, and found three major faults, fixed in its code and copy. The planner deleted
its output directory without a guard, so a wrong argument could have deleted the live run (shown on a throwaway copy);
it now refuses an existing directory and any that is, is inside or holds the store. The per-element records (𝒢^ρ, 𝒞_f)
were checked only by checksum, background and NaN, so a record of another element, a record without its metadata, one
computed at lower order (𝒢^ρ 2.01 against 10.56, raising ρ_e fivefold) and values +∞ or −1 were all served as PROVED;
each record is now bound by background, kind, element, μ and order, and must be finite and nonnegative. And "𝔰₁ about
7.8 times smaller" was not a bound: wpd writes DONE.json at level 5 even with hot leaves left, and K₃ can then stay near
its level-0 value 1.39 × 10⁷, making 𝔰₁ about 5,040 times smaller; if the hot leaves clear the factor lies between about
0.93 and 7.76, so the run plan now stops unless DONE.json says complete and the last refinement left no hot leaf. Among
the minor findings: G's 15 per-cell inputs and two more constants are missing from the inventory and fell back to the
stub, so S_F stays FLOAT even when everything listed is built; the job wrapper always reported success; the evaluator,
W-L2 and SLAB-G have no way yet to run at a fixed 𝔰₁^Ξ (the plan's step 2c, not built); a refine-named subcommand inside
wpd.py would change the md5 the L4 install pins, so it should be a separate program that imports wpd; chunks 0 to 23
were written by the engine before WP-GF's fix, and the provider does not check the engine. The fixed code is frozen with
the provider as S/prov_p1A (storeprov 69 checks, hbind 23, both 0 failed, rerun there). The reader's estimate of the
refinement loop, at 630 CPU-s per refined leaf with the ℱ module and this machine's at most 96 CPU-h a day: E 10⁴ to 10⁶
CPU-h, central 10⁵, not affordable on wpd's isotropic store (1,955 of E's 3,233 cells have λ above 0.9 already at the
stub, 231 above 0.98), so only an anisotropic, cell-by-cell route like WP-CPL's is in reach; F 15 to 3,000 CPU-h,
central about 350, one or two levels under some 100 to 500 leaves of element (1,1); G 30 to 10⁵, central about 3,000,
depending on whether S_F is decided by few cells or many. The one measurement that narrows all three is how fast the
stored upper ends contract per level, child against parent and against the point value; most of it comes free when p1A's
own K₃ pass writes level 1 under its roughly 330 hot leaves, and one planner level on about 20 named leaves under the
cells that decide E, F and G (about 3.5 CPU-h) closes the rest.

**Running (2026-12-13, 03:49 UTC).** The author decided at 03:46 UTC (notes/DECISIONS.md, the entry of 2026-12-13): E's
enclosures run on this machine (about 1,100 to 1,400 CPU-h central, from about 17 December once WP-E2's driver is read
and the reference frees its cores); the D* reference reruns and pilots are not run, each D* production choosing p from
its own certificates at one further S5 run per candidate (C7); the continuation statement concludes about the background
and the vacuum family, ĝ being an instrument of the proof (C10 (b)); and the double-null form is not claimed now but
parked, identifiable and resumable from the repository by the warp session or by this one (notes/parked/DOUBLE-NULL.md,
a placeholder until the full document is confirmed). Two agents started at 03:48 UTC on those decisions: P-CONT, a
writer, drafts the continuation statement, its full proof and every site it changes, with the markers it rests on, to be
merged only when they close; S-DN, a scoping analyst, writes the double-null parking document (the statement it would
add, thm:tl5-dn's hypotheses per case and which are met, method and cost, the artefacts a resumption needs and where
they are kept, the steps). SCOPE-P, a scoping analyst started at 22:45 UTC, handed back at 00:54 UTC
(notes/reports/SCOPE-P.md, the reader's fixed copy; notes/reviews/R-SCOPE-P.md: CONFIRMED WITH THE FIXED COPY, 3 M, 6 m,
7 n, at 01:46 UTC). Its main finding: at level 0 the leaves on either side of the seam between elements (1, 1) and (1,
2), hot under K₃, set 𝔰₁, carry all of G's rise and, through the one global scale of 𝔲₁ that WPF chooses, all of F's; if
p1A's refinement does not clear them by level 5, no route certifies, and the smallest change is then a bound on K₃ or
another blend in the strip, not anything in E, F or G. Its routes: E on the rate test's own cells, refined
anisotropically, with a vertex bound for the couplings and a uniform margin on the rates that turns the test into a cost
in φ (250 to 2,500 CPU-h, central about 900, estimated); F with a continuous scale of 𝔲₁ in place of the global one,
which it reads as admissible under lem:tl5-hfpi-c1 (central about 1 CPU-h); G from p1A's own refinement of the seam once
G's per-cell inputs are built (central about 3 CPU-h); 260 to 2,600 CPU-h in all, central about 915, finishing about 30
December at the central figure; no change to the text. The reader confirms the routes, the measurements and the ranking
(the rate margin PROVED and admissible under def:tl5-hf-rates; the vertex bound P-F7b PROVED; W = 12.471568 reproduced;
a constant scale s_u = 2 already returns W to the stub's 11.928498 on the 46-chunk copy), but corrects the budget and
plan: element (2, 1)'s leaves that are not hot already reach k3 = 6,788.6 at level 0, and the run's rule never refines
below 21,332, so K₃ ends at least 2.47 times the value the pins assumed whatever the seam does, and the lever is
wpd.py's own refinement to tolerance (retol 0.08 against RIG-LIE2's proved floor), which no plan scheduled; S_F is the
sum of the two faces (a rise of 1.237 decades, not 1.60); E needs the rate test's cells cut into 16 to 32 pieces in x;
and S5 needs the cores the plan gave to the measurements. Corrected: E 390 to 4,100 CPU-h (central about 1,100 to
1,400), F 0.5 to 35 (central about 1), G 1 to 60 (central about 3), in all about 400 to 4,200 CPU-h, central 1,100 to
1,450, finishing about 1 to 5 January at the central figure; a decision on K₃ (retol or keep K₃ and re-choose x) at
DONE.json, before the post-passes; still no change to the text. Two builders from the reader's task list started at
01:51 UTC: K3-DEC reads K₃ from every complete level-0 chunk, all four elements, at each candidate row, and prices the
two options at DONE.json (retol 0.08, or intermediate tolerances, against keeping K₃ and re-choosing x), with the
procedure for either; WP-E2 proves and implements the vertex bound in the couplings and builds E's per-cell driver on
the rate test's cells, measures the cost per box, and prepares the enclosure run without starting it. WP-PROV2, a
builder started at 22:46 UTC, closes the gaps in R-WP-PROV's run plan that do not depend on the route: F, W-L2's final W
and G at one exact 𝔰₁^Ξ read from a file; H taking W and S_F from their output files, bound; the engine of each chunk
checked; W-L2's final W through the provider; a read-only tool that measures how the stored upper ends contract per
level, for when p1A writes level 1; and the refine-named program, separate from wpd.py, tested on a pilot copy only.
SCOPE-W, a scoping analyst started at 23:24 UTC at the author's request, re-evaluated all the outstanding work other
than SCOPE-P's question and handed back at 23:54 UTC (notes/reports/SCOPE-W.md, the reader's fixed copy;
notes/reviews/R-SCOPE-W.md: CONFIRMED WITH THE FIXED COPY, 4 M, 10 m, 5 n, at 00:36 UTC): the largest change it finds
comes from completed work, a choice of (1, D_A)'s re-pin row on PREFLIGHT's front of f against ϱ_t, which with S5 run
first, before the re-pin, could spare most of F's and G's refinement; it finds that the reference rerun provides nothing
on the proof path, and three obligations missing from the list (the data checks η₀ ≤ η₀^♯ and δ_w ≤ ε^♯, the statement
of the continuation result, thm:tl5-dn's hypotheses). The reader confirms the plan's structure, S5 before the re-pin,
the re-pin split by case, the early merge of Appendix C's text, and that the reference rerun is on no proof path, but
not the headline: the losses of S_F and W were measured on one element of four, pass into the targets through a sum and
not one for one, and depend on K₃ and so on 𝔰₁, which p1A has not finished; so the saving on F and G is a forecast
conditional on S5's margin, the full proved inputs and K₃, and on the record's partial figures the adopted rule row's
margin at element (2,1) turns negative once the proved inputs land, so the front row is needed. It adds two obligations:
the data check on N₀ needs a validated enclosure (the solution's transverse jets there differ from the seed's) and a
lemma, and the wave-gauge conditions (X) and (T) of cor:tl5-wg-data-first-stage must hold for each ĝ (by thm:tl5-xt
(c)), which no list held. Nothing in it was acted on before its reader confirmed it, except the disk: free disk stood at
4.5 GB against an end-of-run write of about 4 GB by the reference rerun, so at 23:58 UTC the coordinator removed the
production's local clone of the checkpoint branch (4.4 GB) after checking that GitHub's branch is at its head cbc0bcb
with a clean tree and that no running program used it, under the decision of 2026-12-11. A verification fetch of that
branch into the working repository had added a 2.97 GB pack, reachable only through the restored tracking reference; it
was removed after checking that every object a reference reaches is held elsewhere, and git fsck passes. Free disk is
now 8.9 GB. Decided by the coordinator on R-SCOPE-W's corrected list (the author may overrule it): S5 runs before the
re-pin, as soon as the reference rerun frees its cores, since the certificates do not depend on the targets (C1); the
re-pin is made case by case, (1, D_A) first, and its row is chosen on PREFLIGHT's front from S5's measured margin (C2,
C4); the reference rerun runs to its end but its post-processing and the v-strip check against ϱ_t are dropped (C6);
P-GRD21 stays unmerged (C11); Appendix C's text is merged before its numbers once it carries markers for the data checks
and for (X) and (T) (C5); the post-passes stay one at a time (C12 not proved). Whether to skip the D* references and
pilots (C7) and the form of the continuation statement (C10 (b), (c)) are put to the author. WP-I, a builder started at
00:38 UTC, builds and tests S5 on the production's case so that it can start the moment cores free; S-DATA, started at
00:38 UTC, specified, proved in draft and costed the data checks on N₀ and N₁ and (X) and (T) for each ĝ, and handed
back at 01:16 UTC (notes/reports/S-DATA.md and the draft lemmas notes/reports/S-DATA-LEMMAS.md, both the reader's fixed
copies; notes/reviews/R-S-DATA.md: both CONFIRMED WITH THE FIXED COPY, 6 M, 6 m, 7 n, at 02:05 UTC, with its exact
symbol check beside it). It finds that G^♯ − ĝ meets ĝ on N₀⁺ only to order 2, not 3 (lem:tl5-xt-order (c)), so η₀ at
level four is built from orders 3 and 4 there; that η₀ carries no weight in μ; that on N₀ the bound needs only
quadrature of a diagonal linear transport with a closed-form factor, since G^♯ solves the reduced equation to all orders
on N, and on N₁ a triangular transport bounded by a defect Gronwall; that (X) and (T) reduce on N₁ to 2ε₀ + 20.9 ε₁ <
1/100 with a large margin; about 6 to 30 CPU-h a case (estimated); and nine further obligations, the likeliest to bind
being δ_w's part on N₁, which needs the development's first transverse derivatives near 10⁻²¹. The reader confirms the
order-2 contact and adds that only the first-row sums 𝒢^R and 𝒢^s at v = 1/2 drive the order-3 term, so h vanishes to
order 3 if and only if both are zero, which the rule could impose by a linear constraint on the first-row integers (a
change to sec:appc-rule, the author's choice; not needed, since η₀'s order-3 term is of the size of the rule's errors in
those sums). Its corrections: D1's converse and evidence (the m component was cited; R and s are about 10⁻³¹ on the
pilot, FLOAT), D3 (c)'s corner value, D6's norms (the demand on ε₀ sharpens to about 5·10⁻²¹), D7's first Gronwall step
(circular; replaced by a continuity argument), and the main one: the cell certificates cannot certify η₀ on N₀, being
ten decades too coarse at order four, so a new lemma D3″ evaluates the sources on N₀ directly, as explicit linear
expressions in the rule's integers, which also supplies the order-5 inputs δ_w needs there. N₀ now costs about 1 CPU-h
or less; 6 to 30 CPU-h a case in all, mostly N₁; the comparisons wait for K₃ and for the producers of R₀, r_M0 (WP-G)
and s_η0 (WP-F). Appendix C's lem:appc-closing has no producer or marker for η₀ ≤ η₀^♯ and δ_w ≤ ε^♯; the proposed
lem:appc-data and its markers repair that at merge. Two builders started at 02:09 UTC on the reader's order: WP-DN0 on
N₀ (the seed coefficients in interval arithmetic, the sources by D3″, the corner, η₀ and δ_w's part there, and the pilot
cross-check) and WP-DN1 on N₁ (the development side, ε₀, ε₁, K̄₁ and (X), (T), and the transverse hierarchy by the
defect method), each on (1, D_A) and the pilot, the D* cases prepared. Two more started at 02:11 UTC for the row
constants nobody yet produces: WP-G1 builds G's per-cell adapter and the 𝔣 port with Ω̂ (the reader's task 5) and the
upper ends r_Mρ, r_M0, C_ρε, c_εM, R_ρ and R₀ from the store; WP-F1 chooses F's scale s_u by scanning W (task 6) and
builds s_ρ, s_η0 and F's C_∞ family; R₀, r_M0 and s_η0 fix η₀^♯, which the data checks compare against. Both write
modules that plug into WP-PROV2's patched provider at named points. The jets pass's long run on the assembled case of
(1, D_A) started at 04:41 UTC with R-WP-D's fixed code and two workers at the share production had (the author's
decision of 2026-12-05): 2,880 level-0 cells in 96 chunks, the case bound to the configuration by its parameter digest
e725aa99…, and the hand-over script returned the reference to two threads from column 19's checkpoint first. By 14:05
UTC 42 of the 96 chunks were written (1,272 cells at 31.0 CPU-s each; about 13.8 core-hours still owed at level 0), and
288 of the 1,272 (22.6 %) are hot under the run's threshold rule; at least one cell's level-0 upper end of k₃ is not
finite, which the run records as +inf and refines like any hot cell. Eight chunks have failed cells, 88 in all, from
09:40 UTC on: 26, 28, 30, 32, 38 and 40 each lost 8 of 32, chunk 35 all 8 of its 8, and chunk 34 all 32 of 32 at 178
CPU-s per cell; apart from 35 each is even-numbered. The code gives a failing single cell +inf, so it is hot and its
children are computed; WP-GF has all eight. The four 𝒢^Φ elements at μ = 1 (about 4.2 CPU-h each) share the workers: (1,
1) finished at 08:54 UTC with G^ρ ≤ 10.5557 over its 1,296 cells, but (1, 2), (2, 1) and (2, 2) failed on their 9th,
63rd and 5th batch of 162 (at 09:11, 11:34 and 12:03 UTC), each five times from its checkpoint with the same error, a
Taylor-model reciprocal of the chart's R² whose range contains 0 after an overflow in exp, and were given up with their
claims kept. The coordinator read only the status line's tail and missed the first of these until 12:19. Since a worker
exits only when the letters are done and every 𝒢^Φ element is complete, the run cannot finish, and the post-passes
cannot start, until the three are completed with fixed code. WP-GF's interim note (14:15 UTC) traces all 88 failed cells
and the three refusals to one cause, an overestimate and not a true zero of R²: a blend weight exactly 0 on the cell
keeps a Taylor-model residue of 2.2 × 10⁻¹⁶, which multiplies a neighbouring element's Chebyshev polynomial evaluated
far outside its own box, where it reaches 10¹⁴ to 10²²; the stored values stay sound but loose. From the residue map it
predicts that most chunks still to come fail in part (44, 46 and 47 next, and most of 50 to 95), each failing cell
costing 55 to 178 CPU-s and then refined as hot. So, decided by the coordinator (the author may overrule it), the run's
stop file was set at 14:17 UTC: the two chunks in flight finished, 43 with no failed cell and 42 with 8, at positions 16
to 23 as predicted (side B's 38, 40 and 42 lose positions 0–7, 8–15 and 16–23), and the workers exited by 14:30 UTC,
leaving 44 of the 96 level-0 chunks written and 96 failed cells in nine chunks; with WP-GF's fix read and installed,
both workers resumed at 18:29 UTC (above), worker 0 on element (1, 2) and worker 1 rewriting chunk 24. By 22:28 UTC
worker 1 had rewritten chunks 24 to 43 with no failed cell, at 21 to 24 CPU-s per cell (55 for chunk 35's eight), so
level 0 stands at 44 of 96 chunks written, where it stood before the fix, and worker 0 was at batch 134 of 162 of
element (1, 2), about 105 CPU-s per batch, with no refusal. Level 0 needs about 50,000 CPU-s more (some 14 hours on one
worker) and the three elements 52,500 to 65,700 (15 to 18 hours on the other), estimated, and the finer levels follow;
the run stops at level 5 and writes DONE.json then even if hot cells are left, in which case they need a further pass
before K₃ is read. At 23:23 UTC element (1, 2) was complete, G^ρ ≤ 5.59207 over its 1,296 cells (18,242 CPU-s, no
refusal), and worker 0 went on to (2, 1); level 0 then stood at 49 of 96 chunks, every one since the fix with no failed
cell. At 01:58 UTC element (2, 1) was complete, G^ρ ≤ 100.323 over its 1,296 cells (16,968 CPU-s, no refusal, PROVED
about p1A's background), so log₁₀(2𝒢^ρ_21) = 2.3024, 0.115 decade above the float that P-RES2's margins used, where (1,
1) and (1, 2) stand 0.80 and 0.72 decade above theirs: the element that binds S5's margin may now be (1, 1) or (1, 2);
WP-I and K3-DEC were told. Worker 0 went on to (2, 2), the last element; level 0 stood at 65 of 96 chunks at 01:57 UTC,
at 16 to 17 CPU-s per cell. WP-F1 handed back by 04:23 UTC (notes/reports/WP-F1.md, md5 b25e79c6): the W-minimising s_u
moves with the store (4 on the 46-chunk copy, 0.125 on the 70 complete chunks), so it is chosen per pass on the complete
store, provisionally 0.125; s_ρ = 2.918·10¹⁰ on the 70 chunks, FLOAT; s_η0 cannot be built, since nothing produces
C_(0,0), C_(0,0)^h or C_(1,0)(ν). Its reader R-WP-F1 started at 04:23 UTC. K3-DEC handed back by 04:25 UTC
(notes/reports/K3-DEC.md, md5 1fa137f7; its own write was refused, so the report was taken verbatim from its hand-back).
It recommends B: K₃ is kept under 'thr' (about 21,300, against 6,788.6 on level 0's non-hot cells), and the decision is
taken at DONE.json by a rule fixed in advance. B passes if the run is complete, and if the chosen front row keeps half a
decade over the binding element, (2, 2) included, with S_F 0.86 and the M2 term, that is if log₁₀(2𝒢^ρ) at (2, 2) is at
most 2.77. Otherwise the run is retoleranced at the loosest tolerance, priced at the strip contraction measured on level
1 (expected about 07:30 to 08:00 UTC). Under B the tail tolerance S5 needs is about −20.8. An incident at 02:21 UTC: one
of K3-DEC's model scripts ran without a memory cap and grew to 11.5 GB, and the kernel's out-of-memory killer stopped
p1A worker 1's chunk L0/67 (retried, complete at 02:31:20 UTC), worker 0's 𝒢^Φ at (2, 2) (resumed at batch 19 of 162 and
running), WP-PROV2's WL2 stub run (lost at level 18 of 21, to be repeated), a WP-I scan and a WP-E2 job (both rerun),
and K3-DEC's own processes. The reference run and both worker loops survived; p1A lost about 9 CPU-minutes. Every agent
job now carries a memory cap (ulimit -v), pure-Python models included, and the keep-alive also watches the worker logs
for killed children. P-CONT handed back by 04:29 UTC: the draft of the continuation statement (proofs/P-CONT.md, md5
606cabd5, the writer's draft rewrapped) adds thm:tl5-beyond after 87:3615 with a full proof, for the three cases on the
tilted domain of each region, in the wave gauge, with uniqueness, the D* result restricting to D_A at both seeds, and
gives old and new text for 12 sites in five files. It is merged only when its markers close, after Appendix C and
S-DATA's lem:appc-data; one gap is open, that the rate hypothesis of thm:tl5-hfaleph4 has no certificate for the D*
cases. Its reader R-P-CONT and K3-DEC's reader R-K3-DEC started at 04:30 UTC. S-DN handed back at 04:40 UTC: the parking
document for the double-null form (notes/reports/S-DN-DOUBLE-NULL.md, md5 49d366f9, with notes/reports/S-DN.md; its
code, results and G0's two interpolants copied to notes/parked/dn/). It would add a corollary after thm:tl5-beyond,
lists thirteen obligations per case, and measures (FLOAT) that as thm:tl5-dn and its conversion stand the closeness
needed is out of reach by about 13 decades for (1, D_A) and by more than 100 for D*, so a resumption starts with text.
Its reader R-S-DN started at 04:42 UTC; its fixed copy will replace notes/parked/DOUBLE-NULL.md. PRESERVE handed back at
05:01 UTC: the pipeline's code and small records, which lived only in the scratchpad, are now in pipeline/ (1,727 files,
19.6 MB, MD5SUMS md5 ed1e66e1, every file checked against its source): the jets pass in force (wpd.py 15288c29 with gf/,
worker and launcher), WP-L4's patch and its base, the frozen coupling, ℱ, per-cell input and provider modules, the
builders F, P, E, E-K and H with their readers' fixes, the production ĝ provider, and the production and reference
configurations; pipeline/README.md lists each component, the version in force and the report that fixed it. No run
store, .npz or file over 1 MB is in it; those stay on the checkpoint branch or in the scratchpad. The running agents'
directories, and the post-DONE install, are staged in a second pass after they hand back. R-P-CONT handed back at 05:06
UTC: CONFIRMED WITH THE FIXED COPY (notes/reviews/R-P-CONT.md; 2 M, 4 m, 9 n), adopted verbatim as proofs/P-CONT.md (md5
c59b09d2). The two major findings are closed in the text: hypothesis (b) of thm:tl5-hfaleph4 (the rates) had a
certificate for no case, so a new marker family computational-appc-rates-1a, -2d and -1d is added (with a site in
Appendix C); and the setting's condition on 𝔰₁ and the admissibility of a_o and a_i were not shown, now taken from
numbers k₃^Ξ and 𝔰_θ^Ξ entered with the targets. All 14 old texts match their files; the check of the assembled tree
with the copy applied finds one undefined label, S-DATA's lem:appc-data, which the merge condition already requires. The
copy also gives the text for merging the cases one at a time (variant A, (1, D_A) alone; B, the D* cases first; C, one
D* case). The merge condition: for each case stated, the markers parameters, spot, targets (closing with k₃^Ξ, 𝔰_θ^Ξ and
the split bounds), lem-appc-data, and the case's suffix in the four families (the elements, data, gauge and rates) all
close; Appendix C merged with the new site; S-DATA's lemma merged. Since only (1, D_A)'s rate test is scheduled (E),
only variant A can close until the author schedules the rate test for the D* cases. R-S-DN handed back by 05:15 UTC:
CONFIRMED WITH THE FIXED COPY (notes/reviews/R-S-DN.md; 0 M, 9 m, 13 n), adopted verbatim as notes/parked/DOUBLE-NULL.md
(md5 718e6331), replacing the placeholder. The corollary is true under its hypothesis, the measurement reproduces byte
for byte, and the shortfall is robust (about 13 decades for (1, D_A), more than 100 for D*). The copy corrects the
storage table to pipeline/ and notes/parked/dn/, names the collar and ε_* among the corollary's hypotheses, and says the
double-null module must run on a copy of the store, not on the main line's. WP-PROV2 handed back by 05:17 UTC
(notes/reports/WP-PROV2.md, md5 18e0a7e4; the new provider copy S/wpprov2/prov_p1A2, code.md5 50e9f35f over 240 files):
one exact 𝔰₁ in a file that F, W-L2 and G read (F and G reproduce their earlier figures bit for bit at the dump's 𝔰₁; G
refuses another 𝔰₁ until SLAB-G is changed), H bound to F's and G's outputs by digest, a precheck at DONE.json, an
engine check that accepts the first 24 chunks (written before WP-GF's fix, all on element (1,1) with no residue cells),
W-L2's final W through the provider (FLOAT, deep figure 11.688, 0.63 decade below F's W; its final query not reached), a
read-only tool for the strip contraction on level 1, and refine-named tested on a pilot up to writing level 1 (its
level-1 chunks, about 2,100 CPU-s, not computed). Its reader R-WP-PROV2 started at 05:18 UTC. WP-G1 handed back by 05:19
UTC (notes/reports/WP-G1.md, md5 0dc97a23, taken verbatim from its hand-back since its write was refused): G's m1
adapter and 𝔣 port are built and pass their selftests, and R_ρ and R₀ run end to end, but nothing is proved yet (F's two
constants, f0/f1 and the letters are stand-ins, so FLOAT). On the stub R₀ = 1.85·10¹⁵, 7.9 times the case file's; on the
level-0 store about 600 times the stub, all of it from the level-0 letter enclosures in two bands (v in [1.74, 1.87] and
[2.13, 2.26]), so whether refinement brings them down decides η₀^♯'s middle term. r_M0 is below 10⁻⁶ of R₀, so its label
does not matter; r_Mρ, r_M0, C_ρε and c_εM are not built (no producers of their point functions). The factored R₀ rests
on a condition measured but not proved. Its reader R-WP-G1 started at 05:20 UTC, and R-K3-DEC was asked whether the two
bands are the blend-strip cells 'thr' refines. WP-I handed back by 05:40 UTC (notes/reports/WP-I.md, md5 53053b79; code
S/wpi/code, code.md5 b5ed7893): S5, the certificates of Appendix C for (1, D_A), is built from B-SOLV's confirmed code
and tested, with every output bound to the case's digest and the run's row and p; the selftest passes 34 of 34 with its
negative controls refused. Measured on the production: about 7,700 CPU-s and 770 MB of disk per element's own part and
at most about 1 GB per job (B-SOLV's 11.6 GB came from holding every chunk in memory; S5 streams them); the full run
about 34,700 CPU-s, about 5 hours on two cores, prepared in S/wpi/run and not started. Per candidate p on a D*
production it costs 83,000–95,000 CPU-s for (2, D*) and 190,000–270,000 for (1, D*), the latter needing about 3 GB and a
change not built. It reports that p1A's records put 2𝒢^ρ for (1,1) and (1,2) below P-RES2's float factor, not above it
as the coordinator's message said; the reader is to settle which is right. Its reader R-WP-I started at 05:43 UTC.
WP-DN1 handed back by 05:44 UTC (notes/reports/WP-DN1.md, md5 d9fbee8d; code S/wpdn1/code, code.md5 74b147b1): the N₁
side of the data checks, B4 and B6 in full and B7 in part. On (1, D_A), at the grid points, ε₀ = 1.6·10⁻⁴⁷, ε₁ =
5.9·10⁻⁴⁵ and (9.1)'s left side 1.1·10⁻⁴³ against κ_m = 1/100, so (X) and (T) hold with room of about 40 decades; the
obligation u⁺ < −1 is proved. None of it is yet proved over N₁: 17 x-nodes cannot resolve ĝ, whose x-degree is 184, so a
proved enclosure needs a resolved cover (prepared, about 1.6 CPU-h, not started) and a tail bound. The hierarchy Ξ₁…Ξ₄
is not built (its operator needs about a day); estimated, it sits 13 to 21 decades below S-DATA's budget. It reports K̄₁
as the seed's own value, where R-S-DATA asked for ĝ's; the reader is to settle that. Its reader R-WP-DN1 started at
05:46 UTC. p1A wrote element (2,2)'s 𝒢^Φ record at 06:14 UTC (𝒢^ρ ≤ 48.6703, 15,305 CPU-s), so all four elements now
have their records: 10.5557 for (1,1), 5.59207 for (1,2), 100.323 for (2,1) and 48.6703 for (2,2). R-WP-I was told, and
is to include (2,2)'s ϱ_ij in its figures. Level 0 stood at 87 of 96 chunks. R-WP-G1 handed back by 06:21 UTC: CONFIRMED
WITH THE FIXED COPY AND FIXED CODE (2 M, 13 m, 8 n). The fixed copy replaces notes/reports/WP-G1.md (md5 d8a1c514) and
the review is notes/reviews/R-WP-G1.md (fd45317b); the fixed code is S/rwpg1/code_fix (code.md5 dfd341fe). Its figures
reproduce bit for bit and the 𝔣 port is a correct transcription, but the selftest never tested the port itself (M1,
fixed with an exact test), and h_conv drops G's row constants from hbind's bound set (M2, fixed for now on G's side;
R-WP-PROV2 was asked whether hbind should bind them). The hot letters sit on the blend-strip leaves 'thr' refines. After
refinement R₀ is estimated at 1.1·10¹⁵ to 7·10¹⁶ per cell, 4.7 to 280 times the record's, so η₀^♯'s middle term stays
0.7 to 2.5 decades below the record's. It recommends one G run on a copy at DONE.json and a check of η₀^♯ against H's
budget before keeping K3-DEC's option B; this was passed to R-K3-DEC. R-WP-DN1 handed back by 06:33 UTC: CONFIRMED WITH
THE FIXED COPY AND FIXED CODE (2 M, 6 m, 11 n). The fixed copy replaces notes/reports/WP-DN1.md and the review is
notes/reviews/R-WP-DN1.md; the fixed code is S/rwpdn1/code_fix (list md5 cef82706). Both M findings were claims of proof
that were not proofs as written (the symbolic check tested the chapter's lines rather than the forms integrated; the two
arb constants were checked at truncated points); the reader supplied both checks and both claims hold. K̄₁ is settled:
the reported 0.0731483 is the theorem's quantity evaluated with ĝ's fields, a grid maximum; once ε₀ and ε₁ are proved,
K̄₁ ≤ 0.11 follows from lem:tl5-xt-k1 at no extra cost. The cheapest proved route over N₁ encloses the field errors on
at least 185 Chebyshev x-nodes with an analytic tail from complex-x developments, Taylor models in v and a majorant for
the truncation: about a day to build and 2–2.5 CPU-h per seed. The hierarchy needs x-jets to order 7 and its demand at
(1, D_A) is 2.0·10⁻¹⁷ at k = 1 to 6.3·10⁻¹⁰ at k = 4, with the crude estimates 23–24 decades under. Two builders started
at 06:36 UTC from R-WP-DN1's specification: WP-DN2 builds the proved cover over N₁ (field errors on at least 185
Chebyshev nodes, the complex-x tail, Taylor models in v, the truncation majorant, the norms in a regular form) and
WP-DN3 the hierarchy Ξ₁…Ξ₄ by the defect method (the eight-function operator, its coefficients and sources, a
development with x-jets to order 7), with an interface between them so that WP-DN2's enclosures replace WP-DN3's grid
maxima. p1A finished level 0 at 06:48 UTC (96 of 96 chunks): under 'thr' 320 of the 2,880 leaves are hot, with K₃ ≤
2.60·10⁷ on level 0, and level 1 was written with 2,560 cells (80 chunks, about 7 hours on two workers at level 0's
rate). The strip contraction is measured on level 1 when its chunks are done. R-WP-F1 handed back at 06:49 UTC: WP-F1
CONFIRMED WITH THE FIXED COPY AND THE FIXED CODE (2 M, 10 m, 4 n; notes/reports/WP-F1.md md5 cba215db,
notes/reviews/R-WP-F1.md md5 3e10ab79; fixed code in S/rwpf1/code_fix/, with a new ksharp.py). M1: k₁ of C_((∞,ϱ),ν) was
built from K_rec^r where the text keeps 𝔨_♯K_rec, so s_ρ came out low by a factor of 1.26 to 1.45. With the text's k₁,
on cells refined by the corrected constant, s_ρ = 3.586·10¹⁰ (FLOAT), 8.7 times the stub, and the gap cannot be closed
soundly today; the cheapest sound narrowing is an upper end of R per cell in PORT-B (about 175 CPU-s). M2: the run
procedure did not run against WP-PROV2's drun.sh; the reader wrote one that does and tested it end to end (W at the
choice equal bit for bit). m1: Σ^Π failed closed on every store-served cell, because ϖ′'s lower end rounds to
−1.5·10⁻³²³; clamped at 0, which is valid since ϖ′ ≥ 0, it holds on every cover cell. s_η0 has no producer, and without
one η₀^♯ cannot be bounded: at the maxlev 𝔰₁ its third term binds once s_η0 exceeds 8.2 times the stub. The warp session
answered the scope question at about 07:00 UTC (its item 553; notes/reports/WARP-553.md, md5 04dd859f): its work depends
on no variant of thm:tl5-beyond, the region −10 ≤ u ≤ −2 at the first seed is enough, the double-null form is not
needed, and it sets no date. The author then decided (notes/DECISIONS.md, 2026-12-13): thm:tl5-beyond is certified for
(1, D_A) alone now, in P-CONT's variant A; the D* preparation stops; a second point, (2, D_A) or a heavier third seed on
D_A after a float pilot, is chosen once (1, D_A) is certified. Chapter 57's two seeds are unchanged. WP-DN0 handed back
at 07:09 UTC (notes/reports/WP-DN0.md, md5 ed190402; code S/wpdn0/code/, code.md5 ec32b717): on (1, D_A) η₀ ≤ 3.02·10⁻²⁷
and the D5 sum ≤ 6.5·10⁻⁷¹ + z·2.5·10⁻⁷¹ (computed, interval arithmetic, not yet PROVED), set by its Taylor models'
truncation rather than by the sources. Its first seed module cut every series at ten terms (a python-flint default),
fixed in fbed6588. Two findings against the lemmas: the pilot's 𝒢^R and 𝒢^s are about 1.6·10⁻²⁸ to 1.8·10⁻²⁸ on its
printed integers, not the 10⁻³¹ S-DATA and its reader carried; and D5's remark does not bound ∇̸Φ₄ at the poles without
the regular variables U2 and U3, which its code uses. R-WP-I handed back at about 07:20 UTC: WP-I (S5's build) CONFIRMED
WITH THE FIXED COPY AND THE FIXED CODE (0 M, 8 m, 10 n; notes/reports/WP-I.md replaced by the fixed copy,
notes/reviews/R-WP-I.md; fixed s5sum.py and s5selftest.py in S/rwpi/code_fix/, code.md5 08d118fc, no computing file
changed, selftest 41 of 41). Every enclosure followed holds and 256 bits suffice (region 4 at 320 bits gives identical
bounds). The fixes bind each 𝒢^Φ record on its meta (kind, element, μ, kmax, background, Grho) and require K = 4 with
all 35 α. The four records in force pass: ϱ_ij = 10^−21.79, 10^−21.52, 10^−22.77 and 10^−22.46 for (1,1), (1,2), (2,1)
and (2,2), and the records sit 0.80, 0.73 and 0.12 decade above their own elements' P-RES2 factors, as the coordinator's
message said. At (2,1), the deciding element, the overlaps add at most 2.4·10⁻²⁶, 2.85 decades below ϱ_21; on
PREFLIGHT's estimate of the own part the margin is about 1.15 decades, and it stays positive while the own part of order
≤ 3 is below 1.69·10⁻²³. The ρ₁ floor is check (ii)'s rectangle (Re R crosses 3/2 at ρ₁ = 2.653), which only a restated
(ii) would lift. The run procedure is safe beside p1A and s1C_r; S5 starts when s1C_r ends, with the fixed code adopted
and S5_MAX_TRIES = 40 while cores are shared. The D* checks were not made, by the author's decision.

The runs:
- The reference rerun s1C_r (layout B, M = 184): 20 of 30 columns done (the twentieth at 10:18 UTC on 2026-12-12, with
  its checkpoint, in 20,083 s on two threads beside the jets pass, worst last update 1.3 × 10⁻⁵⁴; at that pace the ten
  left need some 56 h. The nineteenth ended at 04:36 UTC with its checkpoint: 3.5 h on four threads, against 3.7 to 6.5
  h per column over the seven before it on two threads, with the load). A container restart at about 00:39 UTC on
  2026-12-12 stopped it about 3 h into column 19, which was lost; it resumed from column 18's checkpoint at 00:41. With
  production finished, it was restarted at 01:00 on four threads in place of two (about 2.7 cores against 1.8; the
  agents' jobs share the rest). The thread count cannot change a result: each of the solver's parallel loops writes its
  own outputs, and none sums across threads. At column 19's end the hand-over script stopped it, set it back to two
  threads and resumed it from that checkpoint at 04:41, so that the jets pass takes production's share by the decision
  of 2026-12-05.
- Production of (1, D_A). Segment 0 is done (480 cells in 33.8 h; element file 1.12 GB): the hand-off check and the
  element file's checksum pass, and the hand-off agrees with the quad-double reference to 7 × 10⁻⁴² (its accuracy). The
  cell criterion (every cell's defect before its last correction at most 10⁻⁵⁷) fails at three cells of column 15, at
  1.2 × 10⁻⁵⁶, 1.8 × 10⁻⁵⁷ and 2.7 × 10⁻⁵⁷, through a trend: the median gain per outer step falls from 9.0 decades in
  column 0 to 7.6 in column 15. Measured on column 16, rows 0 to 7, from segment 0's hand-off: about 7 decades per outer
  step at N_i = 25 and about 9.5 at N_i = 50, so the outer step is limited by the inner solve. Decided by the
  coordinator (2026-12-06; the author may overrule it; the record, check_00/ACCEPTED.md, goes to the checkpoint branch
  with the hand-off): segment 0 is accepted by deduction, since after its ninth correction every cell is below 10⁻⁵⁹
  even at the smallest gain seen anywhere, against the target 10⁻⁵⁵ of p = 52; segments 1 to 5 run at (N_o, N_i) = (9,
  50), about 28 % more per node, with a defect near 10⁻⁷² after eight steps at column 16. The new counts give the
  parameter digest e725aa99… in place of a26fc2a7…. Segment 0's integers depend only on its own counts and M, so its
  hand-off, its element file and the two cells the assembly reads are relabelled (the header digest only, every data
  byte kept); cells (0,0) and (0,1), recomputed under the new configuration, are byte-identical to the production's
  relabelled. Segment 0 is on the checkpoint branch (111d536: the hand-off, its checks, the acceptance with its
  evidence, the relabelling record, and the element file in 95 MB parts), and so is segment 1 (columns 16 to 23;
  a87b093: the hand-off, its checks, and the element file, 0.52 GB, in 95 MB parts). All three of its checks pass, the
  cell criterion among them: its worst cell is at 2.6 × 10⁻⁷⁰ against 10⁻⁵⁷, the gain per outer step between 3.1 and
  12.9 decades (median 9.4), so the counts (9, 50) cured column 15's shortfall. Segment 2 is done too (columns 24 to 27,
  120 cells in 6.9 h; ce86f26 and 067d0d8: the hand-off, its checks, and the element file, 0.15 GB). All three of its
  checks pass: its worst cell is at 8.4 × 10⁻⁶⁹ against 10⁻⁵⁷, the gain per outer step between 3.0 and 12.7 decades
  (median 9.3). So is segment 3 (columns 28 and 29, 60 cells in 3.3 h; 530925a and 78ec739, element file 0.10 GB): all
  three checks pass, its worst cell at 3.6 × 10⁻⁶⁸, the gain per outer step between 3.0 and 12.6 decades (median 9.2).
  So is segment 4 (column 30, 30 cells in 1.5 h; b1e9d6b and 17d857f, element file 0.07 GB): all three checks pass, its
  worst cell at 5.4 × 10⁻⁶⁹, the gain per outer step between 3.0 and 12.6 decades (median 9.3). So is segment 5 (column
  31, 30 cells in 1.6 h; b13fe4b and 27d25cc, element file 0.16 GB): all three checks pass, its worst cell at 2.8 ×
  10⁻⁶⁹, the gain per outer step between 3.0 and 12.5 decades (median 9.2). Production of (1, D_A) was complete at 00:29
  UTC on 2026-12-12. Its element files were then restored from the checkpoint branch, each checked against its sha256,
  and assembled (338 s): the case (case.txt, 135.9 MB, sha256 51bac7e8…; digests.txt) passes its own verification, all
  20 blocks agreeing with their digests, and is on the checkpoint branch (cbc0bcb, in 95 MB parts) as well as kept here
  for the jets pass; the restored element files were removed again. On the author's instruction (2026-12-11,
  notes/DECISIONS.md) the element files are moved to the checkpoint branch rather than deleted: once the branch on
  GitHub is checked to hold a segment's file, its local copies are removed (segments 0 and 1 by hand, free disk 3.6 →
  6.7 GB; segments 2 to 5 by the finishing step), and anything that needs them restores them from the branch, as the
  assembly did. A watcher checked and pushed each of segments 1 to 5 as it ended and started the next, and would have
  stopped at a failing check. Segment 1 slowed from about 9 cells an hour to about 4 once the agents' jobs ran, because
  it had been launched at their scheduling priority; since 13:55 UTC it runs at the reference run's (about 1.7 cores
  each, the agents' jobs sharing the rest), as the author's decision that the two share the cores intends, and later
  segments start the same way.

**Live preview (2026-12-13, 04:19 UTC).** At the author's request the paper is readable as it is written, without a PDF
build: https://claude.ai/artifact/JBYXPMtudo2pGG4ycnKr9d (private to the author). render/preview.py numbers and resolves
each chapter exactly as assemble.py does, converts only the chapters whose text changed with pandoc, links every
cross-reference and anchors every label, and marks each block changed since the last publish (renumbering alone is not a
change), keeping the previous text and removal markers for 14 days; render/preview.html is the page. First publish at
commit 1699697a: 62 parts and chapters, 5,511 labels, 0 unresolved, 13.7 MB. After every commit that touches chapters/:
run python3 render/preview.py S/preview/site S/preview/state (S the scratchpad; about a minute when one chapter
changed), then republish S/preview/site/index.html with root S/preview/site and files set to the list the builder prints
last (index.html itself excluded). The state is in the scratchpad; if it is lost the builder starts afresh and only the
change marks reset.

**Done since 13:35.** R-PREFLIGHT (notes/reviews/R-PREFLIGHT.md): confirmed with the fixed copy, adopted as
notes/reports/PREFLIGHT.md; three major findings, all on (1, D_A). PREFLIGHT's faces on τ-slabs missed the inner face's
corner and used φ(u, v); the text's faces lower f by 0.071 decades more (rule row −21.20 / −20.95). Its 𝒢^Φ were node
floats, so f can fall by up to 0.16 decades more and an element's factor by up to 0.27. The chart factor ×3.8 is already
in 2𝒢^ϱ_ij, so the margin of 0.06 is withdrawn. Against an estimated B₃ ≈ 1.2 × 10⁻²⁴, the production's element (2,1)
keeps 0.78 decades at the rule row (0.51 at the worst allowance), and every other option keeps 1.2 or more (the
same-floor row 1.47; the front moved by 0.05 or 0.10, 2.36 and 2.50). Decided by the coordinator (the author may
overrule it): the re-pin of (1, D_A) waits for the proved figures and takes the rule row, as decision D1 has it; since
the production keeps a positive margin under every option, nothing needs choosing now. R2-P-SLABTXT
(notes/reviews/R2-P-SLABTXT.md): the rewritten paragraph confirmed, with three small changes in its own copy (a pointer
where the faces are defined, the measurability of a_o′(τ₁) from the measure's continuous density, the intervals named);
merged into chapter 87 (above). R-PHI-G (notes/reviews/R-PHI-G.md): confirmed with the fixed copy, no major finding,
adopted as notes/reports/PHI-G.md. The reader derived ĝ independently and checked it with an evaluator of its own
sharing no code (0 outside in 1,520 values and 17,600 jets), and read segment 0's element file with a reader of its own.
Three code fixes go into the module the 𝒢^ϱ run will use: a NaN now gives no bound rather than being dropped by a
maximum; the bound is printed rounded up; and the case file is bound to the hand-off digests. Costs are about 1.3 times
the background-free rate, not 2; corner batches of 12 reach 1.97 GB, so D* runs in batches of 8. R-P-SLABTXT
(notes/reviews/R-P-SLABTXT.md): confirmed with the fixed copy, one major finding. The bounds at the point Λ, Λ_k, Λ^R_k
and λ_k carry, like the face numbers, no condition on how they vary, so the bulk integrands of the bootstraps need not
be measurable either, and the patch's paragraph, which claimed the whole text, did not cover them. The fixed paragraph
names them, reaches back to sec:tl5-hf, and splits the bulk into a measurable part, a part below measurable majorants of
the face suprema (by Tonelli) and the part the patch already split; the gap was inherited from the base text. Two
smaller fixes: the intervals on which 𝔲_M is constant must cover the values of τ₁, and the majorants may take the value
+∞. Still no statement, constant or pin changes. P-SLABTXT (notes/reports/P-SLABTXT.md; saved by the coordinator, the
writer's own write having been refused): both gaps closed as a patch to chapter 87 (40 lines added, 6 removed; lint 0
hits), held for its reader. The weight 𝔲_M may be a function of τ₁ alone, constant on finitely many intervals, since
every step that uses it takes it only on a face Σ₁(t, v*), where it is constant; and the integrals over t and over a
face are upper integrals, by one paragraph after lem:tl5-hft-face that proves the three properties the text uses and the
one measurable split route (𝔯) needs. No constant or pin changes, and the appendix needs no change. R-SLAB-G
(notes/reviews/R-SLAB-G.md): confirmed with the fixed copy, adopted. Every number the machinery returns is an upper
bound once three one-ulp roundings are made outward (fixed in the code copy); 𝔯, ε and ε_M, which SLAB-G had not
validated, read exactly against the evaluator at (1, D_A) and (1, D*), 𝔯 totalling 5.4 to 5.8 × 10⁻⁴ and ε_M negligible.
One major finding is against the evaluator's record, not the machinery: in D_A, where the closing binds, the record
understates the text's integrals of the same letters by up to 0.040 decades in log₁₀(S_F + S_M), so the f pins there are
1/8.8 to 1/9.6 of what the text needs rather than one tenth; they still close, and the proved run forms the targets from
the text's integrals. PREFLIGHT (notes/reports/PREFLIGHT.md): where the targets land once the proved route replaces the
floats, measured in float with COMB27's evaluator (64 runs). Every f pin moves down, by 0.43 to 0.61 decades, almost all
of it the numbers 𝒢^Φ in place of the program's conversion; K₃ floored at its proved lower bounds costs ϱ 0.10 and 0.15
decades in (1, D_A) and (1, D*); the faces on τ-slabs, one option per slab and a finer x grid move little. Provisional
rule rows (f/10 / ϱ_t): −21.13 / −21.09, −19.98 / −19.98, −28.31 / −28.05 and −24.98 / −25.00 for (1, D_A), (2, D_A),
(1, D*), (2, D*). The offset SCOPE-R could not trace is four constants the evaluator forms as maxima over its lists
where the text forms them per row; the records are conservative by 0.008 to 0.016 decades. The production keeps about
seven decades on f; on ϱ its worst element in (1, D_A), (2,1), keeps 1.26 decades at the present pin and 0.64 at the new
rule row (0.06 if a chart factor ×3.8 applies in full), 1.2 to 2.5 at the other rows; p = 52 is not what binds, the
element's own part at M = 184 is, and it is not yet certified. In D* the present targets would need p of 57–58 and
60–62, two more than sized. Which row to pin is left open. PHI-G (notes/reports/PHI-G.md): on each U_ij the approximant
is the seed plus (v − ½)⁴ times the element's Chebyshev sum, blended with its neighbour's on the transition strips; an
adapter encloses it in each element's own chart for the 𝒢^Φ code, tested on a small complete case of the rule (node
values to 0.09 of the rounding bound, 4,000 derivative checks, a negative control) and on segment 0's element file
(checksum, digest and all 30,414 records). Every element of every case needs targets at the program's tilt. 𝒢^ϱ_ij on
the production's approximant: 18 to 23 CPU-s per cell, 26 to 33 CPU-hours for (1, D_A), ready to run once the case file
exists. SLAB-G (notes/reports/SLAB-G.md): the face integrals S_F, S_M, 𝔯, ε and ε_M as sums over τ-slabs of per-cell
bounds, the incidence of cells and slabs exact, every float rounded outward, the options fixed per slab, and every
letter, coupling and rate entering through one interface, here a float stub; 51 selftests with negative controls.
Against the evaluator S_F and S_M were validated in all four cases: every slab sum lies above the text's integral of the
stub, by 0.002 to 0.050 decades. Where the text's integral exceeds the evaluator's record, at (1, D_A) on both and at
(2, D_A) on S_F, the slab sum is 0.024 to 0.077 decades above the record; in D* the record overstates the text's
integrals. S_F costs seconds; S_M at K = 200 takes 14 to 20 minutes for a slack of at most 0.015 decades, with slabs of
equal mass. 𝔯, ε and ε_M are built and selftested, not yet validated. PHI-C (notes/reports/PHI-C.md; the agent's write
was refused and the coordinator saved its report): code that encloses the numbers 𝒢^Φ per cell and per element domain,
with a selftest and two negative controls; on 15 cells every enclosure is at or above the float at the cell's nodes,
×1.05 to 1.45 at the case μ. Four findings: the numbers depend on the background, so the real run needs production's ĝ;
at μ = 1 the float code understates the text by up to ×5.8, because it takes p's supremum over its own x-nodes (at the
case μ the gap is about ×1.1); and cells must be at most 2⁻⁵ wide in t and 2⁻⁴ in σ and x. The per-element numbers
𝒢^ϱ_ij cost about 80 CPU-hours; the inputs to 𝒞_f about 1,440 as the code stands, so a faster path is needed before that
run. R-PHI-C (notes/reviews/R-PHI-C.md): confirmed with the fixed copy (0 major, 6 minor, 9 notes), adopted. The cliff
in t is mainly the way ρ⁻¹ was formed, as a reciprocal of R⁴; formed as √72 (R⁻¹)⁴, the same quantity enclosed, the loss
at t half-width 2⁻⁴ falls from ×155 to ×1.6 and from ×24,400 to ×4.6 at the two cells measured, so the 2⁻⁵ rule may go
once this is checked at the hottest cells (PHI-F). PHI-C's F2 is narrowed: the ×5.8 belongs to the validation cell's
three x-nodes; on P-RES2's own lattice the text stands ×1.10 above P-RES2's printed (1, D*) figure (+0.042 decades), and
no pin of the appendix rests on the float code. PORT-B (notes/reports/PORT-B.md; reader R-PORT-B,
notes/reviews/R-PORT-B.md: confirmed with the fixed copy, adopted; one major finding, a label: the values of item 2 are
formed through the float stub letters and are now marked so, the letter-free parts being proved; no value changed): the
letter-free ports from index Π to ℵ, enclosed per cell in Ball arithmetic, each with a selftest and a negative control,
and with no cell bound below the evaluator's float at its nodes. 𝔨_dir^Λ is 0.86 to 0.98 of 𝔨_dir; in C₁ it moves W by
at most 0.1 %. The counts by kind and 𝔎^ℵ are enclosed, containing the evaluator's round 27 block to 1.4 × 10⁻¹⁵. The
evaluator's minimum of ways is the text's minimum of three; the third way wins on every cover cell and lowers C_P⁰ by 13
to 24 %, but the recovery entry sets the first-order entry everywhere, so W barely moves. ϰ₀ is enclosed per cell
through a bound by |T| and |D̂T| that the text does not state. The transport pairs are enclosed per 𝔲; seed 1's order-2
table is built. Two places where the evaluator departs from the text (way 3's second derivative term, and a triangle
bound in the transport pairs) were followed by the text. SCOPE-R (notes/reports/SCOPE-R.md): what it takes to prove
Appendix C's targets after round 27. Of 40 rows of constants 8 are proved, 2 proved apart from float letters, 5 built
for round 24's index Π and needing a port, 16 float only and 8 not built. Two findings: the evaluator's K₃ is the growth
model's float, below RIG-LIE2's proved lower bounds in (1, D_A) and (1, D*) (×1.38 and ×1.24), and floored there it
costs ϱ about 0.09 and 0.15 decades; and f is still formed with 7^(j′/2) √15 ρ⁻¹ (as the appendix says), where the
numbers 𝒢^Φ raise 𝒞_f by 0.43 to 0.62 decades (P-RES2's figures). So the printed pins cannot be proved as they stand;
they move once, to the proved figures. The letters, the couplings and a proved 𝒢^Φ need the same order-five jets on the
same cells; the letter-free ports can be built now; only S5 needs the production. About 110 to 620 core-hours in all, 80
to 520 of them the jets pass. The certificates' known margin is large: in (1, D_A) B₃ = 1.13 × 10⁻²³ against ϱ_t = 3.4 ×
10⁻²¹, so the production is not expected to change. Adopted as the working plan (coordinator, 2026-12-06; the author may
overrule it): the targets are proved as they will be and re-pinned once from the proved figures by the same rule
(bound/10, rounded down), with a provisional re-pin from PREFLIGHT only if the certificates must start first; the K₃
cover becomes one jets pass for the letters, the couplings and 𝒢^Φ together; for D* a fallback through the Π bounds
exists (about 0.15 and 0.05 decades lost), none for D_A. COMB27 (notes/reports/COMB27.md): rounds 26 and 27 with the
proved inputs of DZ-FIX2 together, at level four in all four cases. Every pin of Appendix C holds, with room; the new
pairs ϱ/10 / f/10, rounded down, are −20.47 / −20.62 for (1, D_A), −24.70 / −24.70 for (2, D*), −27.53 / −27.70 for (1,
D*) and −19.41 / −19.53 for (2, D_A), looser than the pins by 0.19 to 0.73 decades. The two pieces of work add
(interaction at most 0.024 decade). After them D_A is bound by the closing, with 𝔰_* within 0.011 decade, and D* by 𝔰_*
through the recovery entry; at level six 𝔰_* binds through 𝔐^(2) in all four cases. The column-16 measurement and the
decision on the counts (above). DZ-FIX2 (notes/reports/DZ-FIX2.md): the text takes DZ1 and ZT at each point of D^κ, so
values per point are allowed; the evaluation's set is larger than D^κ. With the proved enclosures taken per point every
D* pin holds with more room: (1, D*) ϱ/10 −27.56 against −27.87 pinned, (2, D*) −24.67 against −24.88 (a maximum over
grid points of proved point values, not a proved supremum over the set). The Gram constant alone adds +0.003 / +0.046 in
D_A and nothing in D*; the port to round 27's program reproduces DZ-FIX's movements to every printed digit. P-GRD27
drafted, read and merged (notes/reports/P-GRD27.md, notes/reviews/R-P-GRD27.md): the products of level four counted by
kinds and the couplings of one level in the Euclidean norm; gains on round 26 with the present inputs, level four +0.100
/ +0.339 / +0.022 / +0.009 and level six +0.024 / +0.006 / +0.039 / +0.016 (s1 D_A / s2 D_A / s1 D* / s2 D*), above
SCOPE-L's model at level four D_A. DZ-FIX (notes/reports/DZ-FIX.md): with the proved DZ1, ZT, DZ2 and Gram 𝔷 every
pinned target of Appendix C holds, looser by +0.26, +0.13, +0.14 and +0.12 decades for (1, D_A), (2, D*), (1, D*), (2,
D_A); round 24's (2, D*) pair holds at its own choice of options. The margin is the proved DZ2, about half the old
estimate; the corrections alone would have broken six pins. SCOPE-L (notes/reports/SCOPE-L.md): at level four D_A, 97 %
of S_F is the word-by-word term, which pays 7², the Gram constant 𝔷 and the recovery entry on every monomial; counting
the products by kind takes most of it, and products over the words for every monomial (S1) would take more, at the
length of a lemma as long as the one it replaces. A bound of the coupling row with no Schur factor reaches every case.
No other construction of the recovery entry was found: the present one is at its floor for the seven fields, and
everywhere but level four D_A the figure is bound by it, 0.14 to 0.36 decade ahead of the next entry. The rule for 𝔫 has
nothing left. RIG-LIE2 (notes/reports/RIG-LIE2.md): proved lower bounds of K₃ in every case (3,791; 8,614; 6,945;
12,753); G0x's floats are wrong in all four, and (1, D*) is the tight case, at ×1.33 below its threshold. The K₃ cover
costs 26–130 core-hours per seed. By the author's decision of 2026-12-05 (notes/DECISIONS.md) the cores go, after
segment 0, to production segments 1 to 5 and then to the cover, s1C_r keeping its share.

**Next, in order (2026-12-13, 07:10 UTC).** p1A runs to DONE.json: level 1, where the strip contraction is measured, and
the K₃ decision by K3-DEC's rule once its reader has confirmed it. After DONE.json, one at a time: the couplings pass,
WP-GF's Λ_4 module installed with WP-L4, the ℱ pass with the faster module, the per-cell inputs pass, and the float
budget check; then the run's files go to the checkpoint branch. Beside it the hand-backs now running are read and
adopted: the builders WP-E2, WP-DN2, WP-DN3 and WP-F2, WP-DN0's reader, and the readers of WP-PROV2, WP-I and K3-DEC.
Before H: WP-F2's producer of s_η0 on N₀ (the S_a constants C_(0,0), C_(0,0)^h and C_(1,0)(ν)), with its reader, and the
ϖ′ clamp in the provider (coordinator's decision, 2026-12-13). When s1C_r ends (late on 14 December) it runs to its end
without its post-processing, and S5 takes its cores on the production of (1, D_A). E's enclosures run from about 15 to
17 December, after WP-E2's reader. Then F, G and H at (1, D_A), the re-pin of Appendix C for (1, D_A) with its text
merged before its numbers, and thm:tl5-beyond merged in P-CONT's variant A (the author's decision of 2026-12-13: (1,
D_A) alone; no D* work; the second point chosen after (1, D_A) is certified). Last come the 𝒮₀ step, the row constants,
B3 and B8, and the rebuild of PAPER.md and the PDF.

## Earlier record (superseded by the section above)

## Work in progress (2026-11-30, paused for the usage budget)

**Continuation constants, chapter 87 (rounds P-GRD19 to P-GRD22).** Each round: writer, independent reader, fixed copy
adopted verbatim, merged, then measured (notes/reports/G0u.md, G0v.md, G0w.md).
- Merged: sec:tl5-hfa (57.34, P-GRD19), sec:tl5-hfj (57.35, P-GRD20), sec:tl5-hfpsi (57.36, P-GRD22). Chapter 87 has
  9,468 lines; lint 0 hits (5,408 labels), assemble --check 0 problems.
- Held unmerged by decision: proofs/P-GRD21.md (sec:tl5-hfchi, forms over S³; proved, gain at most +0.025).
- Latest targets (G0w, cases s1 D_A / s2 D_A / s1 D* / s2 D*): level 6 −27.544 / −25.312 / −36.473 / −31.904, level 4
  −20.749 / −19.566 / −27.812 / −24.632.
- Next (P-GRD23): the thresholds. 1/(4 sup k₃) binds 𝔰₁^v in D_A and 𝔰_θ in D*; doubling 1/(2 sup k₃) prices +0.10 to
  +0.29 at level 6 (G0w §5). Some level-4 prices were not run.

**Appendix C, the approximant by rule (P-APPC2, confirmed, unmerged).** Amended and confirmed again on 2026-11-30
(A-APPC2, notes/reviews/R-A-APPC2.md: 0 M, 3 m, 8 n, fixed copy b9a9c802):
- the targets are thm:tl5-hfpsi4's (G0w): (1, D_A) 10^(−21.67) / 10^(−21.75), (2, D*) 10^(−25.34) / 10^(−25.63),
  (1, D*) 10^(−28.39) / 10^(−28.81). The targets marker stays open on one question for the author: whether a certificate
  may rest on constants evaluated as suprema over the evaluation's grid points;
- p = 52 for (1, D_A); the D* rows stay provisional;
- def:appc-layouts states the construction of the boxes (all 22 printed ends reproduced exactly; the boxes were
  already layout B's);
- (iv) says how h_ξ ⊙ h_v and h_v ⊙ h_v are formed in I_𝔻.
Layout B on the reference (B-SOLV §12.L): the v-strip next to (2,1) falls from Λ₃ = 1.65e-19 to 2.02e-22, at the
target 2.14e-22 with no margin; it is not the quantum (max dF 3.1e-41) but, deduced, the reference's x-truncation at
M = 124, which the rule's M = 184 removes. Still pending: the own part of (2,1)B and the overlaps of (1,1)B, (1,2)B on
the reference; then segment 0 of (1, D_A) on the checkpoint branch, whose own certificates decide the strip, and the
Zeno production.

**Resumed 2026-12-04.** Running: the reference rerun s1C_r (restarted from scratch at 07:28 UTC); round 23 (P-GRD23,
the thresholds); S-RIG (scoping the rigorous evaluation of the constants, by the author's decision of 2026-12-04);
APPC-PEND (Appendix C's six non-computational markers); PROD-PREP (the production of (1, D_A) and the D* pilots);
SCOPE-D (the direction-resolved first-order step, for round 24). Agent briefs: scratchpad briefs.txt (and on the
checkpoint branch).

**Paused at the weekly usage limit (2026-11-30 ~16:30 UTC). To resume:**
1. The layout B v-strip next to (2,1) was limited by the reference's x-resolution at M = 124 near u = −2 (B-SOLV
   §12.M). The seed 1 D_A reference is being rerun as scratchpad/bsolv/s1C_r: layout B, M = 184, n1tol 1e-62. Resume it
   with `cd scratchpad/bsolv/s1C_r && setsid nohup nice -n 5 ../solver_qd_fix s1C.cfg > run.out 2>&1 < /dev/null &`
   (checkpoint s1C.ckpt) and keep a tracked background wait running, since the container is reclaimed when the session
   is idle. If the scratchpad is gone, rebuild from the checkpoint branch ccr-af9edcf6-checkpoint: the binary from
   solver/ (README build line, -DUSE_QD), the constants with `solver/consts.py 28 30 184`, and s1C.cfg from
   scratch/bsolv/s1C_r/, then start from scratch (about 30 h on four cores, estimated).
2. After DONE: the post-processing of B-SOLV's HANDOFF.md (coefficients, layout B tables at p = 52, overlaps of all four
   elements, own parts), and the v-strip against ϱ_t = 2.14e-22.
3. Then segment 0 of (1, D_A) by the rule, round 23 (the thresholds), and the D* pilots.

**Solver.** 9d0b8ae8 ties the N₁ Raychaudhuri tolerance to the working precision (the old 1e-34 floored the σ-tails near
1e-48 and caused the interior overlap floor of about 2e-28). The references for (2, D*) and (1, D*) may need a rerun with
it (about 28 h on two cores).

**N_Ray (notes/reports/NRAY.md).** The rule's 40 sweeps on N₁ settle by sweep 20: a fixed point at M = 16, and at
M = 184 a 2-cycle in three integers of G_R at the 2⁻³²⁰ level (PROD-PREP). Recheck with N_Ray 40 and 41 on each
production grid.

**Saved state.** The session's working files (evaluator programs and records, B-SOLV's notes and certificates, the
reference line for segment 0, the agent briefs) are on the never-merged branch ccr-af9edcf6-checkpoint (5de4ed47).

A chapter is **confirmed** when a second independent reading finds no Major and no minor finding left; nits left at
that point go to the integration pass. "Depends on S4" marks chapters that use S4's tame estimates, which are being
repaired (INTEGRATION.md, S4 Major 1) and must be re-checked when the repair lands.

| file | first reading | fix round | second reading |
|---|---|---|---|
| 00-03 front, Ch 1-3 | NOT CONFIRMED 3M 8m 12n | done | CONFIRMED (fifth reading 0M 2m 3n, with chapter 60; both minors applied by the coordinator in the reviewer's words: r_♭ named in "Beyond the boundary", chapter 61 "fixes before them") |
| 04-05 Ch 4-5 | NOT CONFIRMED 4M 10m | done (W2) | third reading CONFIRMED (6 notation nits) |
| 06-07 Ch 6-7 | NOT CONFIRMED 0M 9m 15n | done | CONFIRMED; new text read (Step 8 correct, 7 nits); the cut's minor moves to Ch 3 (sentence in INTEGRATION) |
| 08-09 Ch 8-9 | NOT CONFIRMED 1M 8m 11n | done | CONFIRMED (third reading; 2 nits) |
| 10 Ch 10 | NOT CONFIRMED 0M 7m 13n | done | CONFIRMED (third reading; 1 nit) |
| 20 S1 | NOT CONFIRMED 1M 5m 3n | done | CONFIRMED (6 nits) |
| 21 S2 | NOT CONFIRMED 1M 6m 17n | done | CONFIRMED (4 optional nits) |
| 22 S3 | NOT CONFIRMED 0M 6m 11n | done | CONFIRMED (4 nits) |
| 23 S4 | NOT CONFIRMED 3M 8m 7n | done (d₀ fixed before k by the orders alone) | fourth fix done; fifth reading CONFIRMED 0M 0m 1n (n1 "of the same orders as A" applied by the coordinator); the (S15) entry of Appendix A in chapter 95 is left for the integration pass |
| 24 S5 | NOT CONFIRMED 1M 3m 6n | done | CONFIRMED (2 optional nits) |
| 25 S6 | NOT CONFIRMED 0M 5m 8n | done | fifth fix done; sixth reading R6-S06 CONFIRMED 0M 0m 3n (uniqueness at inf 𝗌 − 1, d_0 independent of k, every use in chapters 26, 28, 38, 71 holds; (S15) verbatim p. 75); eleven nits applied by N-S06, the three that touch statements (η_0 ≤ 1/2; "near r ≤ r_0" dropped; q_(z_0)) confirmed by R7-S06 — CONFIRMED |
| 26 S7 | NOT CONFIRMED 2M 4m 3n | done | fifth fix done; sixth reading R6-S06 CONFIRMED 0M 0m 3n (uniqueness at inf 𝗌 − 1, d_0 independent of k, every use in chapters 26, 28, 38, 71 holds; (S15) verbatim p. 75); eleven nits applied by N-S06, the three that touch statements (η_0 ≤ 1/2; "near r ≤ r_0" dropped; q_(z_0)) confirmed by R7-S06 — CONFIRMED |
| 27 S8 | NOT CONFIRMED 0M 5m 7n | done | CONFIRMED; citation resolved and confirmed |
| 28 S9 | NOT CONFIRMED 2M 4m 8n | done | fifth fix done; sixth reading CONFIRMED 0M 0m 3n (optional: Ω_2 and τ_1 renames in 28; narrow M° to Ω_* in the continuity statements of 38 near 1071, 1123, 1173; three older "=" line starts in 28) |
| 29 S10 | NOT CONFIRMED 0M 5m 7n | done | third reading CONFIRMED (3 optional nits) |
| 30 S11 | NOT CONFIRMED 0M 2m 6n | done (one parameter set def:s11-parameters) | CONFIRMED (fourth reading 0M 0m 2n; (E3) proved in full; both nits applied) |
| 31 S12 | NOT CONFIRMED 2M 7m 9n | done (with S11) | CONFIRMED (fourth reading, no finding; infimum 0.7881114 ≥ printed 0.788) |
| 32 S13 | NOT CONFIRMED 4M 8m 7n | done (ε_Υ) | CONFIRMED (third reading 0M 0m 2n; ℳ restricted to roots with Re ι at most 10 in modulus) |
| 33 S14 | NOT CONFIRMED 7M 15m 11n | done (r_♯ := r_♭; S formula; strip finiteness; δ_50 cited) | CONFIRMED (S11 (E3) now confirmed, so the contingency is discharged); proofs A and A3 merged (M-33: A3 at the end of sec:s14-model, A after sec:s14-simple, their tables to Appendix B as B.1, the numerator table B.2 computed); R-M33 0M 1m 7n, F-M33 done, R2-M33 CONFIRMED 0M 0m 0n — CONFIRMED |
| 34 S15 | NOT CONFIRMED 0M 2m 10n (edition sign correct; markers go) | done (sign by own computation; δ_50 cited; ε_Υ for S13's constant) | CONFIRMED (second reading 0M 0m 3n) |
| 35 S16 | NOT CONFIRMED 1M 6m 5n | done | CONFIRMED (5 optional nits; one pending page, AN00) |
| 36 S17 | NOT CONFIRMED 0M 4m 10n | done | CONFIRMED (third reading; 4 nits); P-36-c44: prop:iii-c-4-4 asks smallness at the order k it concludes at; checking its uses (and the analogues in 38 and 45); P-36-c44 repaired it (smallness in H^(3,…) with ε₀ independent of k, the order k by induction, smooth dependence on h stated; uses in 36 and 45 adjusted); R-P-36-c44 0M 2m 2n applied; R2-P-36-c44 CONFIRMED 0M 0m 0n — chapters 36, 38, 45 CONFIRMED |
| 37 S18 | NOT CONFIRMED 1M 3m 5n | done | CONFIRMED (4 optional nits) |
| 38 S19 | NOT CONFIRMED 1M 2m 5n | done | fifth fix done; sixth reading CONFIRMED 0M 0m 3n (optional: Ω_2 and τ_1 renames in 28; narrow M° to Ω_* in the continuity statements of 38 near 1071, 1123, 1173; three older "=" line starts in 28) |
| 39 S20 | NOT CONFIRMED 1M 4m 8n | done | CONFIRMED (3 nits); depends on S4 (d_T, k₀, k₁) |
| 40 S21 | NOT CONFIRMED 1M 5m 8n | done | CONFIRMED (third reading; 3 nits); (P6) re-keyed to lem:s25-p6; P-40-sem: a seminorm cycle in the proofs of prop:iii-i8-4-1 (i), (ii), thm:iii-i11-4-1 (41), prop:iii-i15-2-5 (44) and prop:iii-i15-2-12 (2) repaired by a second, larger seminorm (statements unchanged in substance); R-P-40-sem reading; R-P-40-sem 0M 3m 1n applied; R2-P-40-sem CONFIRMED 0M 0m 1n, its nit applied and confirmed by R2-P-36-c44 — chapters 40, 41, 44 CONFIRMED |
| 41 S22 | NOT CONFIRMED 1M 3m 6n | done | CONFIRMED (fifth reading, no finding) |
| 42 S23 | NOT CONFIRMED 0M 5m 12n | done | CONFIRMED (third reading 0M 1m 1n; both applied as specified) |
| 43 S24 | NOT CONFIRMED 0M 5m 8n | done | CONFIRMED (5 nits); depends on S4; F-43-q: lem:iii-j2-2-1 (a) states its orders (loss d, and d + 3 at the q-backgrounds; 71's 20,183 confirmed); R-43-q 0M 1m 5n, applied; R2-43-q CONFIRMED 0M 0m 0n |
| 44 S25 | NOT CONFIRMED 3M 8m 7n | step 1 done (38a created) | CONFIRMED (fifth reading: chapter text clean; its crosswalk minor fixed and checked by a label comparison, 21 rows in label order, 38a moved to its own crosswalk of 8 rows; nit with the review's wording) |
| 45 S26 | NOT CONFIRMED 3M 9m 7n | done (H^153 smallness, symmetric identity, Moser at integer s ≥ 0) | third fix done; fourth reading CONFIRMED 0M 0m 6n (nits for the integration pass: "almost every" in the limit clause of (b); the same decomposition for every m; the X_I-derivatives of ṽ; the second component off Ω_c; optional norm equivalence; ten older line starts); chapter 46 items sent to its fix round; chapter 48's two "κ̃ there" still open; the two 'κ̃ there' of chapter 48 deleted by F4-S27 (INTEG-1) — CONFIRMED |
| 46 S27 | NOT CONFIRMED 3M 8m 8n | done (translation S⁰, ΠU′, lem:s27-below, ε split) | fourth reading NOT CONFIRMED 0M 3m 3n; fourth fix done; diff reading of chapters 46, 48, 65 CONFIRMED 0M 0m 1n (A⁰ and B affine, not linear; applied by the coordinator) — CONFIRMED; D-INT-1 and F-DINT-a (k″, s_♭, ω_♭); P-46-R1 repaired the order of the data (Θ_j, eq:s27-theta, eq:s27-rinv, eq:s27-base; data small up to N_NM + d + 3 + k′; no loss moves); first reading of the repair R-46-R1 running; R-46-R1 0M 2m 3n (no loss moves; every downstream use stands); F2-46 applying; F2-46 done; R2-46-R1 0M 1m 3n: all five resolved, m + 5 implied by d ≥ d′_0; nits applied (R3-46-R1 confirming); its minor M1 is in chapter 71; R3-46-R1 CONFIRMED 0M 0m 0n — chapter 46 CONFIRMED (the order d′_0 that its d must reach is evaluated by P-U71-small for chapter 71) |
| 47 S28 | NOT CONFIRMED 3M 7m 11n (CD03 projection) | done (Option A, CD03 p. 11 literal; Prop 5.10 smallness) | CONFIRMED (second reading 0M 0m 7n; [CD03] quoted literally against page images) |
| 48 S29 | NOT CONFIRMED 1M 8m 8n (S27 translation follow-up) | done (translated background g_(p⃗) with ġ⁰_(S⁰′); Θ(k) → −Υ̇⁰(k); principal-part sign) | second fix done (edge gluing in lem:s29-g-on-n (i)-(ii); five nits); third fix to apply the S26 (drop "κ̃ there" at 128, 133) and S27 follow-ups after the S27 third reading, then a confirming reader; third fix done (F4-S27 deleted both 'κ̃ there'; INTEG-1 found nothing left); confirmed with chapters 46 and 65 (S27 diff reading) — CONFIRMED |
| 60 S30 | NOT CONFIRMED 1M 5m 7n (quantifier order) | done | CONFIRMED (4 nits); S27 translation follow-up pending (lines from F-S27); the S⁰ follow-up carried at its 11 sites with chapter 3's fifth fix, R5-00-03 CONFIRMED |
| 61 M Ch 11 | NOT CONFIRMED 1M 6m 9n (MP data are in the class) | done | CONFIRMED (second reading; 2 nits) |
| 62 M Ch 12 | NOT CONFIRMED 1M 7m 10n (inner radius; open B accepted) | done (open B written out; inner-radius clause) | CONFIRMED (fourth reading 0M 0m 4n; nits 1-4 applied by the coordinator: hypothesis order of prop:interior, g0 = g_(b₀) on its domain, U the maximal common globally hyperbolic development, stage index j); ch 1:144-145 inner-radius sentence fixed; rem:half-class-changes: d moved from 'the same' to 'may change', with a pointer to sec:own-half-class, which shows the logarithmic orders do not rise (coordinator; to the merge reader) |
| 63 M Ch 13 | NOT CONFIRMED 1M 6m 15n (issue-1: k_P = 2k1 + 14 needed and enough; issue-2: a real gap, as in the source, in the commuted energy near the cut-off band) | cut-off repair integrated (F-P-I: new lem:own-exterior, fixed-T exterior decay by graded weighted energies, r^(−7/2−j); lem:own-two-continuations; P-I-cutoff.md merged and deleted); fix round F2-63 running (R-63 minors and nits, issue-1 proof, P-G-far fixed and merged) | F2-63 done (issue-1 closed by an opening step on k_P; all 6 minors, 14 of 15 nits, n4 in part: the slice parameter σ kept; P-G-far Major repaired by lem:own-truncation (iii), r⁻⁴ and r⁻⁵ on the whole slice with T-independent constants; five markers proved; bootstrap on H at 1/50 with openness; g_T smooth on W_T; 123 crosswalk rows); confirming reading R2-63 NOT CONFIRMED 0M 1m 14n (issue-1 and issue-2 closed, bootstrap not circular, far window right; m1: lem:own-two-continuations needs the lateral cut-off of lem:own-exterior); F3-63 done (m1 by the lateral cut-off over bounded regions, two pointers; 14 nits; n14 closes an unstated condition on ε_P by T ≤ T_0; 4R ≥ 8 in Step 1); R3-63 CONFIRMED 0M 0m 1n (m1 re-derived, compact region, signs of every boundary term right, constants independent of σ; T ≤ T_0 holds at every use; the nit applied by the coordinator) — CONFIRMED |
| 64 M Ch 14 | NOT CONFIRMED 0M 6m 13n (mathematics right; set at r_♭, XΦ for rotations, density step) | done (set r > r_♭; int N proved; XΦ for T^a only; density step; renames) | CONFIRMED (confirming reading 0M 1m 5n; the minor, [HKW18] Lemma 11 and Theorems 12, 16, 18 with their hypotheses (111), Lemma 13 and Proposition 15, applied by the coordinator in the reviewer's words; nits to integration) |
| 65 M Ch 15 | NOT CONFIRMED 0M 8m 15n (mathematics right; S′ = S⁰′ = 0, Θ, ϰ_♯/λ, □, ℓ, α_I, heuristic paragraph, step 5) | done (Θ → −Υ̇⁰ at 64 sites; ġ_(p⃗′), S′ = S⁰′ = 0; rem:gd-r4-bounds; step 5 proved; ι, ϰ; K → K̄, ω → 𝔷, N → N_ν) | CONFIRMED 0M 0m 3n (nits applied: thm:iii-h-4-1 at 368; large weight 𝔪 at 1111, 1125; crosswalk clause) |
| 70 M Ch 17 | written; markers proved; proof B re-merged (2,666 lines, 122 crosswalk rows; T-B tables as sec:tb-morawetz; φ of modulus at most 1 in lem:morawetz-complex; master potentials ≥ 0 proved; summation in cor:morawetz-one-derivative written); reader A NOT CONFIRMED 2M 12m 12n (e^(−5.3536)/5.3536 < 8.837·10⁻⁴ false at 8.83721·10⁻⁴, bound F_Γ < 1.002659 survives; the off-shell identity behind 15/16 not stated in Appendix A; prop:iii-d-6-2 cited for the scalar □; unlabelled displays of chapters 21 and 34 cited); reader B NOT CONFIRMED 0M 2m 8n (every number of its share holds; "every multiplier is rational in r⁻²" too broad; "b < 0" false for small σ but b < aκ suffices) | done (both readings; lem:rb-interpolation on the reviewer's chain, 5.35367, 8.8365·10⁻⁴, F_Γ < 1.002659; new lem:rb-tensor-ricci proves D Ric(2r²HT) = −r²ℬ[H]T and the 15/16 without [KI03]; new lem:rb-scalar; lem:rb-schur and lem:rb-gluing restated; horizon exponents proved in 70; three labels added in chapter 21) | confirming reading NOT CONFIRMED 0M 3m 8n (all 26 R-70a and 10 R-70b findings fixed; interpolation chain and D Ric(2r²HT) = −r²ℬ[H]T checked; P̂′ entire not polynomial; density identity everywhere by the Kerr–Schild chart; W after lem:rb-gluing not the identity); F2-70 done (P̂′ entire, holomorphy by a Neumann series; the density identity on all of X̃° in the Kerr–Schild chart; W multiplication by sgn(σ)q, C_D ≤ C_D(σ) proved; nits, two in chapter 21); R3-70 CONFIRMED 0M 0m 2n (both nits applied by the coordinator as given: the symbols at ξdr, g̸ for the round metric) — CONFIRMED |
| 80 M Ch 19 | written (1,240 lines, 70 crosswalk rows, no markers); independent reader running; reading NOT CONFIRMED 1M 4m 11n (two-family O(λ) term in the gauge hierarchy; n = ±2; K and F clashes; lem:linear-wave region; cone reparametrisation) | done (gauge hierarchy (a) rewritten with the O(λ) inverse-metric terms; (L1)-(L7); lem:two-dust-reparametrisation; region 𝒪; nit 12 narrowed to R_v > 0) | CONFIRMED (confirming reading 0M 1m 6n, all applied with the review's text: R_v > 0 claim removed at 218, "on 𝒟" at 359, four "=" line starts rewrapped, cross contraction wording, the other family's term at 830, the weight renamed 𝔪_𝔨, crosswalk note; the wider "Vaidya off Q×" claim is false, narrowing kept) |
| 71 M Ch 18 | written; proof project done (issue-1 proved: ϑ_in ≥ 0 by lem:ec-theta-in, so d > 7.959×10¹⁵, N_NM > 1.671×10¹⁷; no explicit upper bound on d provable in the edition, the integer bound stays a Numerical observation; item (f) justification corrected; chapter 3 reworded to lower bounds); reading NOT CONFIRMED 1M 8m 10n (N_NM = 21d_NM + 6 with d_NM ≥ d_acc; ω_k not A; background loss max(2, d); ch 34:170) | done (d_NM the d of thm:iii-k-3-2, N_NM = 21d_NM + 6 with d_NM ≥ d_acc proved; prop:ec-delta-cap with ω_(2d), λ1 < δ, no numerical bound on δ; background max(2, d_BG) here and in 43; (d) a lower bound; (h) eq:ec-moment-loss; R-70a items 14, 23) | confirming reading deferred until the upper-bound results (assembly reading, closing project) are applied, so one reader reads both; the six d-bound proof texts (forward, assembly, close, IS, SP, cstar), each confirmed, merged by D-INT-2 (4,371 lines, 203 labels): thm:uc-integer, d_acc, d_NM < 1.57157·10⁵⁰, N_NM < 3.30029·10⁵¹, lower bounds 1.2497·10²⁴ and 2.624·10²⁵ for the index sets as constructed; R-DINT-b 0M 2m 6n (the bound stands), F-DINT-b done; confirming reading R2-DINT next; R2-DINT-b CONFIRMED 0M 0m 3n (no number moved, D_acc recomputed exactly; nits applied by the coordinator, with the four conjugates written with the star); R3-DINT-b confirming those edits; F-43-q checks the q-background charge (d_F + 3) against lem:iii-j2-2-1 (a); R3-DINT-b CONFIRMED 0M 0m 0n (the four kernels recomputed with matrix-valued symbols) — chapter 71 CONFIRMED, subject only to F-43-q's verdict on the q-background charge; F-43-q confirmed the charge; the 20,183 named in 71's four statements of the forward loss and in thm:loss-d (i) (R-43-q, R2-43-q CONFIRMED) — chapter 71 CONFIRMED; R2-46-R1's M1: the upper bound covers d_NM, not yet the smallness order d′_0 ≥ d_* + d_acc + d_Φ of lem:iii-k-2-3 (d_* never evaluated); proof project P-U71-small evaluating d_* and the d of thm:iii-k-3-2 (the headline upper bound is held until it reports); P-U71-small written (lem:cs-sharp d_acc, d_R < 2.6193·10⁴⁹; lem:uc-small-orders d_* < 2.14559·10³⁵; prop:uc-d-small the Nash–Moser d < 2.6193·10⁴⁹, or < 5.2386·10⁴⁹ under the larger seminorm reading; printed bounds stand); R-P-U71-small reading; P-40-sem checks a seminorm cycle in prop:iii-i8-4-1 (i); R-P-U71-small, F-P-U71-small, R2-P-U71-small CONFIRMED; merged by M-71-small (R-M-71-small 0M 1m 2n applied, R2-M-71-small CONFIRMED 0M 0m 1n) — chapter 71 CONFIRMED: 1.2497·10²⁴ < d < 1.57157·10⁵⁰ and N_NM < 3.30029·10⁵¹ for the d with which the Nash–Moser theorem is applied, smallness orders included |
| 82 M Ch 21 | written (912 lines, 62 labels; thm:vlasov; non-vacuity by a separable Tangherlini family with margins; 11 pending keys to chapters 80 and 81; (V3) symmetrizer for non-round slices open); reading NOT CONFIRMED 2M 12m 10n (non-radial labels need a λ-scaled linear evolution; radial dusts on a non-round background; packet hypothesis from R-81) | done (Major 1 proved: new sec:vlasov-scaled with lem:vlasov-structure, lem:vlasov-symmetrizer for every slice metric, lem:vlasov-scaled-evolution with λ-independent constants, prop:vlasov-scaled-correction; N = K + 10; Major 2 fallback: thm:vlasov for Ric = T_V only, the two-dust corollary removed, marker issue-82-radial; minors and nits closed; 79 crosswalk rows) | confirming reading NOT CONFIRMED 1M 5m 7n (R-82 Major 1 closed by proof; fallback consistent; new Major: each u_α is an eikonal only near its tube, used everywhere in prop:vlasov-uniform-n, the transports of sec:vlasov-n and the uniqueness in prop:vlasov-cauchy); F3-82 done (Major fixed by proof: new lem:vlasov-local-stability, the off-axes stability theorem with families eikonal only near their tubes, transports along −g⁻¹dτ away from them; prop:vlasov-uniform-n, the transports of sec:vlasov-n and the uniqueness of prop:vlasov-cauchy now on the tubes; (V1) asks a neighbourhood uniform in the label; uniqueness narrowed from ε1 to ε2; 5 minors and 7 nits done, m4 count proved in full; 81 crosswalk rows); R3-82 NOT CONFIRMED 1M 1m 3n (every R2-82 finding fixed; lem:vlasov-local-stability proved for a fixed number of families, cut-off errors absorbed with λ-independent constants, (V1) and ε2 consistent, m4 count right; chapter 82 cites neither thm:class-stability nor def:class-adapted, so W_0 does not arise; new Major, not caused by F3-82: prop:vlasov-uniform-n bootstraps the 2π/n-weighted family norm, which does not bound one family uniformly in n, so existence in prop:vlasov-cauchy for d(D) > 0 and prop:vlasov-nonempty fail as written, thm:vlasov (d = 0) unaffected; fix: add the max over families of the per-family norm, scale the family unknowns in Step 9); F4-82 done (M1 fixed by proof: each family norm and their maximum 𝒩^∞ close uniformly in n, Step 9 with unknowns scaled by (2π/n)^(1/2) and a cut-off on p_A, the Kato threshold independent of n, so prop:vlasov-cauchy for d(D) > 0 and prop:vlasov-nonempty hold; the cut-off field future directed and outward, causality not claimed; m1 by the largest invariant subset, so (V1) and lem:vlasov-open require invariant sections; prop:vlasov-uniform-n strengthened); R4-82 CONFIRMED 0M 0m 5n (M1 fixed by proof, each family and 𝒩^∞ uniform in A and n, the Kato threshold in scaled unknowns independent of n, causality of the cut-off field never needed; invariant sections consistent in (V1), lem:vlasov-open, sec:vlasov-proof, sec:vlasov-n and prop:vlasov-nonempty; every citation holds; lint 12, only issue-82-radial) — CONFIRMED; the five nits to be applied with the P-K82 merge; P-K82 merged (M-82, with R2-P-K82's findings and R4-82's five nits); R5-82 CONFIRMED 0M 0m 0n — CONFIRMED |
| 81 M Ch 20 | written (965 lines, 56 labels; thm:class-stability (N′), thm:class-kato-stability (K′); issue-1 linear symmetric hyperbolic existence with A⁰ ≠ I; N′1 inner-boundary claim made a hypothesis); reading NOT CONFIRMED 3M 14m 11n (A⁰ ≠ I needs lem:class-kato-linear; ∂_t u in the bootstrap; the ring not smooth at 0) | done (linear step proved in the chapter: lem:class-composition, lem:class-kato-linear with Friedrichs mollifiers, no dependence on [IT20]; ∂_t u in the bootstrap, linear Gronwall; rings exp(−(ρ²−ρ0²)²/ε²) with the quotient at most 1/ρ0; def:class-adapted, lem:class-volterra; cor:class-kato-sphere for chapter 83; no pending marker left) | fix round done (three Majors fixed: composition lemma, A⁰ ≠ I linear lemma, Theorems K and K′, rings); second reading NOT CONFIRMED 0M 7m 8n (sign remark, cor:class-kato-sphere smallness for chapter 83, uniformity in P, extension bound, axes, two-dust boundaries, K′(b) assumption); F2-81 done (all 7 minors and 8 nits; def:class-adapted rebuilt from a C^k-bounded shift of the boundary leaf with phases normalised, extension operator uniformly bounded on H^σ, σ ≤ k, proved; cor:class-kato-sphere for any r0 ≤ r̄ with exponent 1/(4s); K′(b) kept, unused); R3-81 NOT CONFIRMED 1M 1m 4n (R2 minors and nits fixed, Kato section and 1/(4s) hold; Major: the adapted domain uses the leaf where the cut-off is between 0 and 1, so it depends on the solution outside it; fix by extending from a disc where the cut-off is 1; minor: C^k bound by Sobolev in three variables); F3-81 done (Major fixed by proof: Ω_U depends only on U on its closure, the extension keeps its uniform bound, uniqueness by continuity; the minor by the three-variable Sobolev bound; nits 3-5 applied, 6 moot; found beyond R3: the first slice of the adapted domain leaves Σ_τ0 ∩ Ω, so data now live on W_0, with Σ_τ0 ∩ Ω enough when the phases fit, both cases proved; coordinator accepted W_0; 67 crosswalk rows); R4-81 NOT CONFIRMED 0M 2m 4n (every R3-81 finding resolved, the W_0 inclusion and the case T = id proved; minor 1: the support condition must read supp q_A ∩ Σ_τ0 ∩ Ω_U ⊂ T_(τ0,U)(S_A); minor 2: Step 6 needs ζ_(A′) = 0 on the 𝒰_(2δ_B) sets for A′ ≠ A(B); chapters 82 and 83 no mismatch); F4-81 done (support condition supp q_A ∩ Σ_τ0 ∩ Ω_U ⊂ T_(τ0,U)(S_A) in thm:class-stability and cor:class-two-dust, with a proof step for the tube; Step 6 by ζ_(A′) = 0 on 𝒰_(r_B), r_B ≤ δ_B, keeping Ω_U fixed; four nits; lint 12 hits, none in 81; 1,667 lines, 67 crosswalk rows); R5-81 CONFIRMED 0M 0m 3n (both R4-81 minors and all four nits fixed; chapter 83, 03:359 and P-K82 in the case T = id still hold; lint 12, none in 81; the three optional nits applied by the coordinator) — CONFIRMED |
| 66 M Ch 16 | written (1,118 lines, 53 labels, 28 proofs; thm:harmonic-rate; cor:hr-compact-rates and cor:gd-r5-3 for chapter 65; three issues: inclusion for ran Π_≥2, Killing-data step via thm:ix-2-2, p_0 with logarithms); reading NOT CONFIRMED 0M 8m 5n (K̄; p_0 claim; charge domain; DRic(k) = 0 reason; c vs c_∞; with R2-65 items; ch 3 and 65:1161) | done (p_0 = ∞ when ṁ = 0 proved, cor:gd-r7-7 (b); c = c_∞ proved via (ℒ_(W*)g)_(vr) = −7/24 r_h⁻³ at 2r_h; charge for K⁺-weight above 1; DRic(k) = 0 reason; K̄; weight 𝔪; chapter 3 and 65 sentences) | second reading NOT CONFIRMED 1M 0m 3n (Major: cor:gd-r7-7 (b) applied cor:gd-r7-4 outside its hypothesis, also in the source; repaired by the domain of influence inside the horizon); third reading CONFIRMED 0M 0m 3n, nits applied by the coordinator; CONFIRMED |
| 84 M Ch 23 | written (1,248 lines; thm:layer, cor:layer; cor:layer-interpolation-band for 85; λ_L ≤ 10^(−430) proved in place of the source's 2.71·10⁻¹²; L.12 for every K ≥ 6; L.14 and Remark E.6 dropped); independent reader running; reading NOT CONFIRMED 1M 6m 11n (env of either sign: absolute value of env, phase shift π; λ_L conditions and an explicit Λ_0; λ_L ≤ 10^(−430) confirmed; numerical observations kept as remarks) | done (E the supremum of the absolute value of env; envelopes of either sign; η1 fixed first, so λ_L is a number, λ_L ≤ 10^(−430) re-derived; m1-m6, 11 nits, three observation remarks, seven "=" line starts; two sentences for chapter 85 in the report) | confirming reading CONFIRMED 0M 0m 1n (M1 re-proved for envelopes of either sign; λ_L ≤ 10^(−430) re-derived exactly; lint run clean); nit applied by the coordinator; CONFIRMED; X1 for chapter 85 (lines 26, 1285-1286 describe chapter 84's old definitions) to chapter 85's fix round; P-LL (author's request): the source's λ_L < 2.71·10⁻¹² proved in corrected form with Chebyshev nodes and Duffin–Schaeffer (Λ_4 < 2.709·10⁻¹² at K = 6; two source inputs in the wrong direction); R-P-LL reading; R-P-LL CONFIRMED 0M 0m 3n; merged by M-LL (Chebyshev-point interpolation, rem:layer-threshold-size proves λ_L < 2.709·10⁻¹² for K = 6, < 2.3·10⁻¹² for K ≥ 7; the earlier bound 10^(−430) superseded; Duffin–Schaeffer in Appendix A); R-M-LL confirming; R-M-LL CONFIRMED 0M 0m 1n (the nit in the merger's report only) — the λ_L item closed |
| 85 M Ch 24 | written (1,748 lines, 111 crosswalk rows; proofs F and H merged; computations written as derivations; six numerical observations; 4 pending markers: L.18 descent restart, b̂4, C_L11 C_L4 λ_P formulas, λ_25 bound; decisions: (B_(c′)) assumed, x0 = 1/(96J²), λ^(N−2)ε_c term, L.19, L.20 and exp(−a/x^q) dropped); independent reader running; proof project on the 4 markers running | reading NOT CONFIRMED 3M 12m 5n (writer's decisions all upheld as forced or right: (B_(c′)), x0, the λ^(N−2)ε_c term, dropping L.19, L.20, R4.2 (b) and exp(−a/x^q); Majors: thm:very-edge Case 1 phase estimate ignores that c_N varies with v, survives with a weaker two-signs lemma; lem:edge-w-minus-e derivative count missing, holds via chapter 84's graded energies; lem:edge-localisation step (4) no bound on w near r = a on thin slices; markers: issue-1 and computational-1 real gaps, issue-2 none, computational-2 to delete; K_R, b̂4, 10^(−5004) check) | P-K85 done (all four markers proved: lem:edge-localisation rewritten with explicit constants, covering M3 and a further gap in case P; b̂4 at ρ* with δ_* > 0; C_L11, C_L4, λ_P written out; λ_25 ≤ 10^(−6282) proved, the chapter's 10^(−6613.6) false); F-85 done (3M 12m 5n and X1 fixed; P-K85 merged and deleted, 2,113 lines, 114 crosswalk rows; P-K85 block 4 sharpened to 79.2593² ≥ 6282.03, block 3 constants corrected); R2-85 NOT CONFIRMED 1M 1m 5n (every R-85 finding and X1 fixed; λ_25 ≤ 10^(−6282) re-derived in interval arithmetic; lem:edge-next-family re-derived, also at μ0 = 4; new Major A1: lem:edge-degree-two steps (2)-(4) use pointwise bounds on w over all of S(v), Sobolev gives them only where r ≥ q0, and on P no weighted decay; repair local, no statement changes; minor B1 levels threshold; nits C1-C5; chapter 3 m12 text confirmed true); F2-85 done (A1 fixed in the proof of lem:edge-degree-two: energies graded as ℰ_j with rotations commuted in both cases, steps (3)-(4) on S(v) ∩ {r ≥ q0}, the horizon {r = q0 = √μ0} null with nonnegative flux, a proved bound for Ω^β𝒜 on P, radial integration giving t^(3/2); B1 in the proof, λ_1E chosen below e^(−4π) and 2^(−(P1+1)/α); C1-C5 applied, C5 changes the statement of prop:edge-lambda-25 to say which threshold it bounds; m12 text in chapter 3; 2,150 lines, 114 crosswalk rows); R3-85 CONFIRMED 0M 0m 7n (A1 fixed correctly: graded energies with the stated powers of λ, horizon flux sign, past of X in r ≥ q0, the bound on Ω^β𝒜 over P, t^(3/2); B1 and C1-C5 resolved; λ_25 ≤ 10^(−6282) re-derived exactly; chapter 3 m12 sentence true; no citing chapter claims more) — CONFIRMED; the seven nits applied by N3-85 (bound renamed 𝔩 at 16 places, ε_(M*) in thm:very-edge, lem:layer-flat (e) covered by its proof for j ≤ 5, chapter 84 untouched; lint unchanged) |
| 83 M Ch 22 | written (2,612 lines, 145 labels; proof E merged; thm:charge-sign; 5 pending markers: chapter 81 key, issue-1 twice (seed continuity, 4D), two computational; charge sign only on [0.70, 1.861] or R ≥ R_*); independent reader and two proof projects running; reading NOT CONFIRMED 2M 10m 13n (M1 seed continuity: chapter 47 lem:s28-setting, lem:v-3-2, as proof K83a does; M2 invariant KIDs: as proof K83a lem:loc-kid-space does; every new derivation exact); fix round after the K83a reading and K83b | done (P-K83a merged with its fixes, both issue-1 markers gone; R-83 minors and nits fixed except m4; Kato key replaced by cor:class-kato-sphere with [Rac16, (4.21)]; unused Appendix A entries deleted; Σ_τ0 from 0.70 throughout; new marker class-domain-of-dependence; m4 dust cone development open) | M-83b done (P-K83b merged); P-K83c done (domain of dependence by a new lem:loc-lens-dependence with an energy proof, widening constant below 3.3·10⁻⁴; (c) restated without radial localisation inside the lens; m4 cone data with five-dimensional null dust cannot be closed, no published theorem, wording already the narrowest true, a sentence naming the loss added; [Rac16, (4.21)] read at p. 12); M-83c done (six blocks and the F2-81 sentence applied, proof file deleted, no pending marker, 177 crosswalk rows); F3-81 r0 text applied at the Kato step (r0 ∈ (0, r̄] with the states in 𝒩, ε0 ≤ r0) and the optional sentence on the domain of influence; R2-83 NOT CONFIRMED 0M 5m 6n (M1 and M2 resolved by lem:loc-continuity and lem:loc-kid-space; every merged identity re-derived, prop:bg-region-three-end table Γ/E² ≥ 10.4024; m1 Kato step needs u on S³ by a global frame; m2 angular extent of the domain of influence; m3 the W_0 and support clause of chapter 81 unaddressed, W_0 below R = 0.70; m4 ρ_1 ≥ 0; m5 notation; m4 cone wording the narrowest true); F3-83 done (m1 the frame on S³ with 𝔉; m2 a finite-speed clause in (b), c_* by compactness; m3 chapter 81 used in the case T = id on the first slice, the phases fitted, the support clause checked; 𝒫_G); R3-83 NOT CONFIRMED 0M 2m 4n (the summary after (c) claimed too much inside the lens; λ as an eigenvalue); F4-83 done; R4-83 CONFIRMED 0M 0m 0n — CONFIRMED |
| 86 M Ch 25 | written (confirmed proof C carried byte for byte; prop:lambda0 for thm:main: λ0 < 0.0024433 operator norm, 0.0019079 Frobenius, 0.0012228 largest entry; rem:m22-value numerical observation; 21 labels, 21 crosswalk rows); independent reader running; reading 0M 1m 3n (justified-numbers sentence excludes rem:m22-value; conditions on λ0; trivial hypotheses and not an equality point); minor and nits 2-3 applied with the reader's text, nit 4 optional and not taken (statement correct as written); CONFIRMED | - | R-86 CONFIRMED after the coordinator applied the reader's exact text; proof C file retired (XW-1) — CONFIRMED |
| 87, 90 | 87 written; reading NOT CONFIRMED 1M 4m 9n (M1: thm:ten-l5 (c) states the band confinement without the two generator-segment hypotheses that cor:tl5-mots (c) needs; minors: the ∂_vR hypothesis in the introduction, the λ0 wording, "v ≤ r_h/2" only for u* < u₀, the section definition; all new numbers re-derived, u₀ = −0.769775, 30 table rows and 112 Ricci entries recomputed, 2.42·10⁻³ confirmed against f_ll = −2.41418·10⁻³; markers: issue-1 no dependence, issue-2 needs (F1)-(F3) cited or assumed);  P-K87 done (issue-1 by rewording: the sentence asserted the source's Theorem 7.L, which nothing uses; issue-2: (F1)-(F3) made hypotheses of the continuation lemma, the published sources calling MGHD uniqueness open here); F-87 done (all 14 findings; P-K87 merged and deleted; both markers closed; (F1)-(F3) hypotheses of the continuation lemma, which no theorem uses); confirming reading R2-87 NOT CONFIRMED 0M 1m 6n (all 14 fixes and P-K87 verified; quotes checked at CP12 p. 16, CCTW16 p. 55; 116 jumps and four checkpoints hold; m1: lem:tl5-seed (c) Tangherlini on all of D_seed shown only for u < −1); F2-87 applied (m1 argument with ∂_uR = −2e^(2W) completed: the u-interval for each v, the axes by isometry; six nits); R3-87 CONFIRMED 0M 0m 0n: chapter 87 CONFIRMED; 90 last | - | -; 90 written (W-90), its markers filled after the merges; R-DINT-a 0M 2m 5n, F-DINT-a done; confirming reading R2-DINT next; R2-DINT-a CONFIRMED 0M 0m 6n (00, 01, 25, 90; nits applied by the coordinator; chapter 01's N6 reworded without the word the lint forbids); R3-DINT-a confirming those edits; R3-DINT-a CONFIRMED 0M 0m 3n (nits applied in 90 by the coordinator; they go to the last confirming reader with 43 and 46); R2-43-q CONFIRMED the 20,183 sentence and R3-DINT-a's three nits — chapter 90 CONFIRMED; V-87 (author's request): the residual verified three ways, the modulus of f^(1)_ll at the worst point is 2.414178…·10⁻³ and 2.42·10⁻³ holds on G; the sentence clarified; R-V87 CONFIRMED 0M 0m 2n, nits applied (to the next confirming reader); R2-V87 CONFIRMED 0M 0m 0n (the sentence names the point; recomputed in exact arithmetic) — the residual item closed |
| 95 Appendix A | (in R-04-05-95) | merged; citations resolved, new proofs added | CONFIRMED (5 nits); CD03 block and Sbierski entry to be read after their edits; PR-1 removed 6 uncited entries and 41 uncited bibliography entries (131 to 90); R2-DINT-b Part 2 CONFIRMED 0M 0m 0n; the [CD03] and Sbierski entries, (S15) and the missing statements handled in the I-1 and I-2 rounds (R-I2, R-CO CONFIRMED) — CONFIRMED |

## Proof files (merged into their chapters after an independent reading)

| file | written | reading |
|---|---|---|
| P-D1-cone + T-D1 (cone residual) | done: bounds 1.3e-8 / 6.3e-8, jumps 2.72e-8 / 7.29e-8; [Tre19] new | NOT CONFIRMED 2M 4m 9n; fixed; CONFIRMED (second reading, 4 nits) |
| P-F-edge (equality edge, for 85) | done: every K >= 6, both envelopes, on (v_s, v_s + 1/(96(N+4)^2)] | second reading 0M 1m 4n (a rename); fixed; CONFIRMED (diff read) |
| P-G-far (far part, for 63) | done: O1-O3 exponents, kappa, rho, window (l0 - 1, 3) by homogeneity | fixed and merged into chapter 63 by F2-63; proof file deleted; CONFIRMED with chapter 63 (R3-63) |
| P-B-morawetz (multipliers, for 70) | done but C256 point values and the band (with B2) | CONFIRMED (second reading 0M 0m 7n; all 2,643 Bernstein coefficients recomputed exactly); merged into chapter 70 with the nits |
| P-B2-band + T-B2 (band constant, for 70) | done: 11.477 proved (max 10.579); radial 283.06, 305.31; C256 point values from σ = 12 and the decay not proved | CONFIRMED (second reading 0M 1m 5n; 4.682 → 4.683 applied; markers resolved to chapter 70) |
| P-A-indicial + T-A (for 33, 71) | done at h = 10⁻⁶ | CONFIRMED (second reading 0M 1m 4n; N1 to N5 applied by the coordinator, N1 the reviewer's exact wording); P-A3 CONFIRMED (second reading 0M 1m 2n; the clause applied) |
| P-H-l24 (L.24 m0′, for 85) | done: 1.9 proved for every admissible envelope; 0.93 at R ≤ 1.1 false, 0.89 proved and sufficient | CONFIRMED (second reading 0M 1m 6n; the reader's slow-variation paragraph seated, checked) |
| P-E-margins + T-E-margins (example margins, for 83) | done: E3, C3, C1, C1d; C2 unproved (no theorem uses it) | CONFIRMED (third reading 0M 0m 5n; Rácz quotations checked word for word against arXiv v3; 8 pending markers are forward references to chapters 80 and 83) |
| P-E-background + T-E-background (true background, for 83) | done: T1-T3 proved, at least as strong as the source; T4 a remark | CONFIRMED (second reading 0M 1m 1n; order 9 and the "rest" wording applied by the coordinator in the reviewer's words; rows unaffected) |
| P-D234-residuals + T-D234 (residuals, for 86/87) | proofs written; D4a source 2.41e-3 false (2.414e-3), edition 2.42e-3; rounded tables (10⁻¹⁸) being written | CONFIRMED (confirming reading 0M 2m 2n, all applied with the review's fixes: three widths 85, 41, 46 → 84, 40, 45; lem:tl5-positive per kind used; ∏; sub-box indices (i, j, k); 𝔟); D4a constant 2.42·10⁻³ proved, the source's 2.41·10⁻³ false |
| P-C-lambda0 (λ0 constants, for 86; T-C and T-C261 dropped) | rewritten to the kept results (C261 chain, e_k and the energy constant dropped; no value changed) | CONFIRMED (third reading 0M 1m 1n, 87 exact checks hold; the minor (an unused clause about the threshold of thm:layer) and the nit (G named as the polarization) applied by the coordinator in the reviewer's words) |
| P-I-cutoff (ch 63 issue-2: commuted energy near the cut-off band) | being written | reading NOT CONFIRMED 1M 6m 8n (core confirmed; lem:own-exterior failed for the matched data); fixed by F-P-I (fixed-T exterior lemma proved in full) and merged into chapter 63; the file is deleted; read with chapter 63 |
| P-K83a (ch 83 issue-1: seed continuity in the four-dimensional band) | written (lem:loc-kid-space, lem:loc-continuity from chapter 47; no [CS06], no [CD03]; dust density ε²s(ε) times the γ_D-norm of J₁; dust data C², vacuum corrections smooth) | reading 0M 2m 7n (mathematics holds; "on U" in three places; edit E6 needed); being merged into chapter 83 with the reading's fixes |
| P-K83b (ch 83: charge sign on the sliver of bands up to 1.8614, computations) | written (438 lines: tensor charge identity proved via the KID equations, (2π)² confirmed; lem:loc-scalar-reduction replaced with every coefficient; prop:bg-region-three-end: region III ends at 1.8614372 ≤ R_u2 ≤ 1.8614410, Γ/E² ≥ 10.40 on [1.861, R_u2], so the charge sign holds on every vacuum band) | merged into chapter 83 by M-83b (3063 to 3433 lines, 174 labels; computational-1 and -2 markers closed; six clashing symbols renamed; momentum seeds on every vacuum band with one Σ_τ0; enclosure table in the background tables section); proof file deleted |
| P-U71-forward (ch 71: the forward loss d_FWD = D_0 + D_1 + d′ + d″ + 6, evaluated) | being written (user directive: evaluate and prove the upper bound on d) | complete: d_FWD = D_0 + 76 ≤ 20,180, D_0 ≤ 20,104 at T = 100, by a counted calculus (amplitude reduction, off-diagonal kernels, chart changes, products of up to six factors); steps (a)-(f) 10T+15, 34T+24, 18T+23, 34T+32, 95T+7, 158T+52, largest 15,852 below 20,098; site tables: orders in [−71, 71], N ≤ 63; chapter finding: prop:ii-e-4-3 and prop:ii-e-5-6 (a) uniqueness at order 𝗌 − j, fix 𝗌 − 1 (sent to R5-S06); independent reader running reading NOT CONFIRMED 3M 7m 6n (arithmetic confirmed in exact integers for T = 1..400; M1 eigenvalues of A+S, M2 lem:fwd-local step 1 on r₁, M3 lem:fwd-norms unproved; no fix changes a count); F-P-U71-forward done (all 16 findings; M1 spec(A + S) by lem:iii-c-4-2 swapped; M2 cut-off, support [−7/4, 7/4]ⁿ; M3 lem:fwd-norms proved; three figures corrected, totals unchanged; d_FWD = D_0 + 76 ≤ 20,180 stands); second reading NOT CONFIRMED 1M 3m 2n, no count moves (M1, M2 proved; M3 proved but for one step that read [Hin26d] Def. 1.1 (1), p. 2, too strongly: multiplicity is pointwise; the reviewer wrote a replacement for the compact-cube form); F2-P-U71-forward done (replacement proof of lem:fwd-norms from pointwise multiplicity, completed; minors and nits; no count moved); R3-P-U71-forward CONFIRMED 0M 0m 0n (pointwise multiplicity suffices; [Hin26d] pp. 2, 34, 36 checked at source; d_FWD = D_0 + 76 ≤ 20,180 and D_0 ≤ 20,104 recomputed exactly) — CONFIRMED; cor:fwd-near-b0 added (F-DB-b, every b ∈ ℬ̄_*); R2-DB-b CONFIRMED 0M 0m — CONFIRMED |
| P-U71-assembly (ch 71: an explicit upper bound on d, proved) | being written (user directive) | reading NOT CONFIRMED 1M 8m 4n; fixed (thm:loss-d rebuilt from chapter 71's non-circular text with d_BG and the ι⁺ charge; prop:ec-rounds and an unconditional prop:ec-delta-cap, log₁₀ δ < −1.351·10²¹; ϑ_in = 0 proved; ℓ_tf = max(1, s − 1); a rounding slip corrected, 1.29238·10²¹; F-71 repairs re-homed); confirming reading running second reading NOT CONFIRMED 0M 4m 3n (all 13 earlier findings fixed; every inequality and the 18 table rows recomputed exactly; (iii) misses the hypothesis Δβ > ½(α − 4); s is free; chapter-3 text bounds only d_acc); F2-P-U71-assembly done (all seven findings; F8 and F10 texts; every upper-bound sentence states what is proved and what it depends on; ε_K = 1.46·10⁻¹⁰ marked failing for the index sets as constructed; 121 references resolve); one confirming reading of the four d-bound texts after P-U71-IS and P-U71-SP report; evaluated with (IS), (SP) and the single-step bound (W-DB, P-U71-cstar): R-DB-2 1M/0M 2m 3n/1n; F-DB-a; R2-DB-a CONFIRMED 0M 0m — CONFIRMED |
| P-U71-close (ch 71: the integer upper bound on d) | written (proofs/P-U71-close.md, 355 lines): no upper bound for d follows from the paper's statements (thm:uc-reduction (iii), prop:uc-no-eps: the index sets ℰ_ind, ℰ^ι_ind, ℰ^C_I, ℰ_++ are fixed only by least real parts, and an added exponent 3 − λ_♯ + t keeps every statement true with d_acc > 2·10¹⁰/t); closed: ℓ_tf = 1, d_BG = 11, the Fourier step 1 + n_ι, the other two components ≤ 62N_Λ + 10; missing statement (IS): the explicit exponents of the index sets | reading NOT CONFIRMED 3M 7m 1n: the index sets are fixed by constructions with explicit roots, not by least real parts, so the non-reachability argument fails (enlarging an index set bounds nothing); an integer upper bound needs (IS) the exponents below Re 5, bookkeeping on explicit data, and (SP) the pole orders of the inverse ι⁺ model, new analysis; with ℰ_ind as built 𝔡₀ and 𝔡₁ are exponents and (G) forces ε_K below 1.6417·10⁻¹⁴; lem:iii-j2-2-4 and lem:iii-k-2-2 (d) use an unsupported lossless bound, loss 3 absorbed; F-P-U71-close done (F1-F10 applied; (IS) also carries the multiplicities of the indicial roots of L̂_b(0); cor:uc-two-offsets (b): 𝔡₀ and 𝔡₁ are exponents of ℰ_ind as built, (G) fails at 1.46·10⁻¹⁰; duplicate lemmas deleted; lem:iii-j2-2-4 and lem:iii-k-2-2 (d) take a fixed loss 3, both halves, every use absorbs it); one confirming reading of the d-bound texts after P-U71-IS and P-U71-SP; evaluated with (IS), (SP) and the single-step bound (W-DB, P-U71-cstar): R-DB-2 1M/0M 2m 3n/1n; F-DB-a; R2-DB-a CONFIRMED 0M 0m — CONFIRMED |
| P-U71-IS (ch. 71: exponents of ℰ_ind, ℰ^ι_ind, least ℰ^C_I, least ℰ_++ below Re 5; Λ, N_Λ, k̄_0, the largest ε_K for (G)) | written (586 lines: ℰ_ind has 81 exponents to Re 5, log orders at most 39; ℰ^ι_ind orders at most 50; least ℰ^C_I explicit, orders 0; roots of L̂_b(0) simple on Re in [−101, 5]; (G) exactly when ε_K below μ_G, 1.64160217197·10⁻¹⁴ < μ_G < 1.64160217198·10⁻¹⁴; N_Λ between 1.62066·10¹³ and 1.67472·10¹³; k̄_0 = 3; J_* = 15,000,015; 𝔡₀ equivalent to a coefficient c_b vanishing at rotating b) | R-P-U71-IS NOT CONFIRMED 2M 11m 11n (every number recomputed exactly: offsets, all 81 exponents and orders, max 39 only at (5,39), all 28 targets, μ_G, N_Λ bounds, k̄_0 = 3, J_* = 15,000,015; F1: prop:is-mult proves simplicity of P_l only for hκ ≤ 70, state simplicity where proved and multiplicity ≤ 3 otherwise; F2: def:iii-i10-1-1 bounds multiplicities on the half-plane Re ≤ 5, so the roots below −101 enter, and prop:iii-f1-2-3 (b) bounds every multiplicity by 7, so the (IS) part of l_* stays 50; F12: say that c_b and 𝔡₁ are not needed for an upper bound); F-P-U71-IS done (all 24 findings; no number moved; prop:is-mult rewritten: simple on Re in [−101, 5] except possibly a non-real root of modulus over 50 from P_l with hκ > 70, of multiplicity at most 3, existence left open; every later use needs only that; the hypotheses of prop:iii-f1-2-3 checked at h = 10⁻⁶, every multiplicity ≤ 7, (IS) part of l_* stays 50; c_b and 𝔡₁ stated not to enter the upper bound; p_(v) root at l = 2 reprinted as 3.00000499998…; μ_G < 10⁻¹³ < 1.94·10⁻⁸ < δ_50); R2-P-U71-IS NOT CONFIRMED 1M 1m 5n (all 24 first findings applied and every number recomputed and standing; F1 Major: for 134 ≤ l ≤ 172 the two roots of P_l near a(x) not shown distinct, repair re-derived exactly, sign changes at l = 134, 135, no real root at l ≥ 136; F2: the hκ > 70 roots simple by conjugation, the at-most-3 exception goes; L in [39, 50], M ≤ 7 on the half-plane and 1 on [−101, 5], l_* = 50, K_ι ≤ 52); fix round F2-P-U71-IS running; later fix rounds F2/F3 done; R3-IS-SP 0M 1m 2n each, F3-IS-SP done; R-DB-3 CONFIRMED 0M 0m (nits applied by the coordinator in the reviewer's words) — CONFIRMED |
| P-U71-SP (ch. 71: pole orders of N_ι⁺(L̄, ·)⁻¹ at Re ≤ 5, which points lie in spec_ι⁺(L̄); l_*, K_ι, the raises) | written (518 lines: thm:sp-reduction reduces each pole at Re ϰ₀ ≥ 2 to an explicit matrix polynomial in N_L and S̄, so the poles there are μ + j, μ an indicial root with Re μ > 1, j ≥ 1; at the computational point, for every b near b₀, every pole of N_ι⁺(L̄,·)⁻¹ at Re ≤ 5 is simple, two-root chains only at ϰ = 5 and still simple; no pole in 5/2 + spec S̄ + ℕ₀; l_* = max(1, L, M) with L, M from (IS); K_ι ≤ l_* + 2; each raise 0 or 1) | R-P-U71-SP NOT CONFIRMED 1M 5m 10n (every number re-derived stands: the moment identity and the reduction theorem, N and S for s0 and v1 with determinants matching prop:iii-f1-2-3, both ϰ = 5 identities for all parameters, no chain of length 2 at ϰ = 5, the valuation table, the pole list to Re 5, kernels 1, 11, 53; F1 Major: for 134 ≤ l ≤ 172 nothing proves the two roots of P_l near a(x) distinct, they are, fix with exact constants; same gap in prop:is-mult of P-U71-IS; F3: the hκ > 70 roots are simple by conjugation; with (IS) l_* = L in [39, 50], l_* = 50 admissible, K_ι ≤ 2 on Σ, raises 0 or 1, F4 citation of the 𝒮_(λ₀) raise); fix round F-P-U71-SP running; later fix rounds F2/F3 done; R3-IS-SP 0M 1m 2n each, F3-IS-SP done; R-DB-3 CONFIRMED 0M 0m (nits applied by the coordinator in the reviewer's words) — CONFIRMED |
| P-K82 (ch 82: the radial two-dust corollary) | written (proofs/P-K82.md: polarisation parallel along the generator, trace-free, norm² of P equal to 2; λ⁻¹ terms cancel for every radial correction; shear σ_i = ρ_i²·smooth; n-dust approximants uniform in n; vacuum weak limit on Ω₂′ inside the adapted domain, narrower than the source; rem:vlasov-radial-pair restored; blocks for chapters 82 and 03) | R-P-K82 NOT CONFIRMED 1M 11m 9n (all four pieces correct mathematics, R-82 Major 2 overcome; Major: the proof used the labels as eikonals on the whole domain, which F3-82 withdrew; fix: localise only the labels through lem:vlasov-local-stability, the radial pair stays an eikonal on the whole domain; minors align to the F3-82 text and close four gaps: radial mollifier kernel, slice width of Ω₂′, ι at the outer boundary of Ω₂^ι, the limit on varying domains); F-P-K82 done (741 lines: only the labels localised, through lem:vlasov-local-stability; the radial pair under (H1), (H2′) of thm:class-stability, eikonal on the whole adapted domain; four gaps proved: radial kernel, slice width over 1 + δ0/2, the outer boundary, varying domains by pull-back and Arzelà–Ascoli; corollary a weak limit on Ω₂′, no uniqueness, threshold ε_*; aligned to F3-81, F4-81, F4-82 and R3-82); confirming reading R2-P-K82 running; R2-P-K82 NOT CONFIRMED 0M 3m 9n; fixed and merged into chapters 82 and 03 (M-82), proof file deleted; R5-82 CONFIRMED |
| P-U71-cstar (the single-step loss c_*) | written (c_* < C_* = 6.4368·10³⁵; d_acc, d_NM ≤ D_acc < 1.57157·10⁵⁰) | R-DB-1 2M 8m 5n; F-DB-b; R2-DB-b 0M 1m 1n (an "=" for "<", applied by the coordinator with the nits) — the bound stands |
| P-U71-small (ch 71: the smallness orders and the loss with which the Nash–Moser theorem is applied) | written (lem:cs-sharp, lem:uc-small-orders d_* < 2.14559·10³⁵, rem:uc-small-reading, prop:uc-d-small d_NM < 2.6193·10⁴⁹, or < 5.2386·10⁴⁹ under the cumulative seminorm reading; printed bounds stand) | R-P-U71-small 0M 6m 7n (printed bounds stand under both readings); F-P-U71-small applying; F-P-U71-small done; R2-P-U71-small CONFIRMED 0M 0m 1n (headline bounds stand under both readings; nit applied) — CONFIRMED; M-71-small merging into chapter 71 |
| 96 Appendix B (tables) | opened by M-33 (B.1 tables of proof A, B.2 the numerator table computed exactly); the table sections of chapters 70, 87 (W-96) and 83 (W-96b) moved byte for byte (B.3-B.8) | R-M33, R2-M33, R-96, R-96b CONFIRMED |
