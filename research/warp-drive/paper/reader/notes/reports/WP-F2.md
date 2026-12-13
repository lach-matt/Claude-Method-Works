# WP-F2: a producer for s_η0, case (1, D_A) — PARTIAL

Written 2026-12-13, 07:36 UTC. Work directory S/wpf2/ (S = the session scratchpad). The coordinator stopped the work at
07:34 UTC: the author concluded the paper at its merged text, and the beyond-the-seed work, this producer included, is
closed as open work to be kept for a later resumption. The resume notes are S/wpf2/NOTES-RESUME.md.

State: the text is traced (§1), the producer and H's intake are written (§2), the producer's selftest passes with every
negative control detected (§3), and a smoke run on the real inputs passed. **No full run completed, so there is no value
of s_η0, no η₀^♯ third term, and no answer to whether it binds (§4, PARTIAL).** The production step is specified and was
never run (§5, PARTIAL). Labels follow the brief: PROVED means a rigorous enclosure by code that no one else has
reviewed yet.

## 1. What s_η0 depends on, from the text

Line numbers are of chapters/87-ten-l5.md (md5 102eaeba528380ac7603eeddbef2c08b, checked); P-APPC2 is proofs/P-APPC2.md
(md5 a0e957744ba5f030344d021d992104e3, checked).

**Definition.** s_η0 is the coefficient of η₀ in 𝔰_(*,q) := sup_(p∈D^κ)(2C_(∞,μ)^(0)μ⁻²e^(φ/2)A_q +
ν⁻²(C_((∞,ϱ),ν)^(0)ϱ + C_((∞,0),ν)^(0)η₀)) (eq:tl5-hfq-constants, 6314–6315), with ν := μ^θ, θ ∈ [0, 1] fixed (6302).
So s_η0 := sup_(p∈D^κ) ν⁻²C_((∞,0),ν)^(0)(p), the sup of the η₀ part taken on its own (an upper bound for the
coefficient). P-APPC2 1247 calls it c_𝔰^η in η₀^♯ := min(𝔰₁/2, r_ℵ/(2c_𝔯^η), 𝔰₁/(4c_𝔰^η)).

**C_((∞,0),ν).** The graded form is C_(∞,0)^(m) := 2 max(2C_(0,0), C_(1,0)^g, k₁^(m)(2𝔐^(m))^(1/2) max(C_(0,0),
C_(1,0)^g)) (5316), with (2𝔐^(0))^(1/2) = 4 at m = 0. The ν-form is the one "with the constants of eq:tl5-hfs-linfty for
μ and for ν" (6243). Later sharpenings change three things: the factor 2 in front becomes (1 − 𝔵^z)⁻¹ (6656–6694), and
then (1 − 𝔵^ψ_q)⁻¹ =: fx (9565–9567); 2C_(0,0) becomes C_(P,0)⁰ := max(𝔤₁C_(0,0)^h, C_(0,0)), and max(C_(0,0)^h, C_(0,0))
replaces C_(0,0) in the parts with η₀ (def:tl5-hff-constants, 7967–7972); 𝔤₁ := 1 + 2𝔰_♭ (5623). So:

    C_((∞,0),ν)(p) = fx · max(C_(P,0)⁰, C_(1,0)(ν), 4 k₁(p) max(C_(0,0)^h, C_(0,0), C_(1,0)(ν)))
    k₁(p) = k₁^(0,ν,p,ℵ) = 𝔨_♯K_rec(1 + ν^(1/2)𝔷′) + (1 − 𝔰₁)⁻¹ ν^(1/2) 𝔯_♯       (6865; α_𝔄^(0,ν,ℵ) = 0, 11898–11902)

**The constants on S_a.** S_a := {a} × {1/2} × S³ with a := τ₁(p), the leaf of N₀ where the face Σ₁(a, b) begins
(4343). The base forms are C_(S,0)(p)² := 6C_(S³)²𝔭₂𝔴(p)⁴ sup_(S_a)𝔳⁴ (4348), C_(0,0)² := 86π²C_(S,0)², and C_(1,0)² :=
516π²C_(S³)²𝔭₃𝔴(p)⁶ sup_(S_a)𝔳⁶(1 + 6Λ)² (4505–4506), with C_(S³)² = 1/12 (4300) and 𝔭_r := 1 + 12r² + 144r⁴ (4371), so
𝔭₂ = 2,353 and 𝔭₃ = 11,773. Λ ≥ 1 is "a bound at the point" for the norms listed at 4420. The forms then change four
times:
- intrinsic forms (lem:tl5-hft-face, 5994–6003): 6C_(E,r)², 𝔳₀ and 𝔴₀ in place of 6C_(S³)²𝔭_r, 𝔳 and 𝔴;
- index p (6884–6888): C_(1,0)^p and C_(0,0)^p are formed with C_(E,r)(𝔶)²𝔗(𝔶)² in place of 6C_(E,r)², and for the steps
  of lem:tl5-hfq-theta 𝔗(𝔶)² := (ν²𝔶₀ + 6ν𝔶₁ + 36)/43; lem:tl5-hfp-abs (c) (6928–6937) says why: 𝔢_k := ν^((2−k)/2)
  there and 𝔶₀𝔢₀² + 6𝔶₁𝔢₁² + 36 = 43𝔗(𝔶)²;
- index d (7404–7408): C_(E,0)(𝔶) in place of C_(E,r)(𝔶) for every rank r, C_(1,0)^p and C_(0,0)^p with their factors
  𝔗(𝔶)² among them;
- index f (lem:tl5-hff-zero, 7954–7964): C_(0,0)^h is formed on S_a with the weights 𝔶^h = (𝔶₀^h, 𝔶₁), 𝔶₀^h ∈ (0, μ⁻²]
  (7966), and C_(E,0)(𝔶^h).
In the C_(1,0) used at ℵ, Λ is Λ₂^ν := max(νΛ₁, ν^(3/2)Λ₂) (5646 for μ; "for ν", 6243), "evaluated at the points of
their suprema" (5724–5725). The forms at ℵ are therefore

    C_(0,0)²     = 86π² C_(E,0)(𝔶)²   𝔗(𝔶)²   𝔴₀(p)⁴ sup_(S_a) 𝔳₀⁴
    C_(0,0)^h²   = 86π² C_(E,0)(𝔶^h)² 𝔗(𝔶^h)² 𝔴₀(p)⁴ sup_(S_a) 𝔳₀⁴
    C_(1,0)(ν)²  = 86π² C_(E,0)(𝔶)²   𝔗(𝔶)²   𝔴₀(p)⁶ sup_(S_a) 𝔳₀⁶ (1 + 6Λ₂^ν)²
    C_(E,0)(𝔶)²  = (1/(2π²)) Σ_(n≥0) (n+1)²/(𝔶₀ + 𝔶₁n(n+2) + n²(n+2)²)        (lem:tl5-hfd-leaf)

(516 = 86 · 6, so the C_(1,0) coefficient becomes 86π² C_(E,0)(𝔶)²𝔗² like the other two.) One form h₀ is used per
inequality (lem:tl5-hfe-face, 7503–7540), and index j (9205–9214) forms the parts with η₀ of each step, C_(0,0)^h among
them, "with the 𝔳₀ and 𝔴₀ of the family of the step, on the face, on S_a and at p".

**The sets.** p runs over D^κ; for each p, the sup of 𝔳₀ runs over the whole leaf S_a, a = τ₁(p), with the form of the
face Σ₁(a, b) that p's step uses; 𝔴₀ is taken at p; Λ₂^ν on S_a; ν is one number, μ^θ.

**A discrepancy with the brief.** At ℵ neither 𝔭₂, 𝔭₃ nor C_(S³) appears: index d has replaced 6C_(S³)²𝔭_r by
C_(E,0)(𝔶)²𝔗(𝔶)² at every rank. The brief's dropped-𝔭 controls therefore test the base forms only (they are in the code
for that purpose); the control that bites on the forms actually used is a dropped 𝔗(𝔶)² (§3).

**Choices the text leaves (reported, not made).**
- "the merged constants" (6060) are never defined; the producer uses the forms of lem:tl5-hft-face.
- the forms h₀ per face (and, at index j, per family and step): taken from PORT-B (169 candidate forms, one SEL[k, j] per
  face piece for both orders);
- the weights 𝔶₀, 𝔶₁, 𝔶₀^h: taken from PORT-B, 𝔶₀ = μ⁻² = 10¹⁰, 𝔶₁ = μ⁻¹ = 10⁵, 𝔶₀^h = 0.01 μ⁻² = 10⁸ (CASES (1, A));
- Λ, "a bound at the point": the store's letters L1, L2 (storeprov upper ends);
- θ: 11/16 as F and cinf take it (and every θ row of H's case files in by_theta);
- 𝔵^ψ_q, hence fx: FLOAT, the dump's x_fx as F takes it; 𝔰_♭ = 3·10⁻⁴ (PORT-B).

## 2. The producer and H's intake

**code/seta0.py** (md5 bfae4cf0b76d392d5e507ec43007b779). `seta0.py run CELLS.npz CINF.npz STORE OUT [--theta 11/16]
[--s1-file F.json] [--nt 512] [--nx 8] [--thetas …|none]`, env WPF1_PROV = the provider. Every scalar step is in arb
(python-flint, at least 128 bits) and every double handed on is an upper end found by up(), which steps outward until
arb confirms the double is above the ball. Steps, and why each enclosure holds:
1. Bindings (refuse on any mismatch): cinf's cells_md5 and boxes are the cells'; the store digest (rundigest) equals the
   cells' meta and no file is incomplete; s1 of the cells equals cinf's; with --s1-file, its sha256, value and store
   digest. The store digest is taken again after the Λ reads and must not have moved.
2. EntryP0 is built exactly as wscan.py builds F's entry (cs3 installed as EntryPi3 does, face grid (64, 32, 8), rule C,
   Z0 6.7, nref 12). This fixes the cover, the forms, SEL, the 256 τ₁ slabs and the b grid. That the build is F's is
   checked by recomputing C_S^f and C_S^h on every cell of the cells file and comparing bit for bit. ce0_cache.json is
   checked to hold the needed keys first, because entry_p0 writes the provider's cache on a miss.
3. Query cover: the cells must tile D^κ. Checked by a recursive tree from the query loop's 8³ start grid with the loop's
   own split rule (CL.snap midpoints, children proved outside D^κ by dom.flags dropped): every start cell is a query
   cell or splits into children each covered the same way.
4. N₀ cells: σ = −1 (v = 1/2), an nt × nx grid over dom.t_range() (which covers u ∈ [−10, u*]) by x ∈ [−1, 1]; the cover
   of N₀ ∩ D̄ is checked exactly (sweep over the t breakpoints, x intervals chained to 1). PORT-B's cellbounds gives
   enclosures on each cell and cs.form_v0w0 the upper end of 𝔳₀² for each used form; NT4[c, k], NT6[c, k] are the maxima
   of (𝔳₀²)², (𝔳₀²)³ over the cells whose τ₁ range meets slab k. Every point of S_a lies in some cell, and that cell's τ₁
   range contains a, so for a in slab k, sup_(S_a)𝔳₀⁴ ≤ NT4[c, k]. A probe at 64 random points compares proved lower
   ends with the table; a ratio above 1 would refute the table.
5. Λ: per slab, storeprov's upper ends of let:L1, let:L2 over u ∈ slab ∩ [−10, u*], v = 1/2, x ∈ [−1, 1]; Λ₂^ν :=
   max(νΛ₁, ν^(3/2)Λ₂) in arb; sup over S_a of 𝔳₀⁶(1 + 6Λ₂^ν)² ≤ NT6 · (1 + 6Λ₂^ν)² per slab.
6. C_(E,0)(𝔶)²: an own arb sum to N = 2·10⁵ with a rigorous tail (the summand is shown decreasing beyond N − 1 and
   bounded between (1 − ε)f and f, f(x) = (m+1)/m², m = x(x+2), whose integral is closed form); relative width 1.3·10⁻⁸;
   it must meet PORT-B's cached enclosure. 𝔗(𝔶)² in arb.
7. Per query cell and per face piece (k, j) it meets, with c = SEL[k, j] and 𝔴₀² the upper end on the cell: C_(0,0),
   C_(0,0)^h, C_(1,0)(ν) by the forms of §1; the maximum over pieces. k₁ in arb from cinf's per-cell 𝔨_♯K_rec, 𝔷′, 𝔯_♯
   (all ν-free), compared with cinf's k1_0nu. C_((∞,0),ν) and ν⁻²C_((∞,0),ν) per cell; s_η0 is the maximum.
8. Output OUT.npz and OUT.json: s_η0, its hex, the label, every check, the η₀^♯ terms at 𝔰₁ = 1.16365·10⁻⁴ and at
   𝔰₁/5040 beside the 𝔯 term, by_theta, the sensitivities, the bindings (cells md5, cinf md5, store digest, s1 file
   sha256, su_spec sha256, text md5, code md5, provider file md5s, dump md5, SEL md5) and the cost. It refuses an
   existing output (exit 8) and exits 4 if the label is not PROVED.

Label of s_η0: "PROVED given s1 and fx (FLOAT inputs, from the cells file) and the choices named", given only if every
check passes; otherwise "NOT PROVED". Sensitivity: s_η0 is proportional to fx. s1 enters only through (1 − s1)⁻¹ in k₁,
so s_η0 is increasing in s1 and moves by at most the factor 1/(1 − s1) ≈ 1 + 1.2·10⁻⁴; the value at the model s1 bounds
the value at every smaller s1 on the same cells (the maxlev s1 among them). 𝔤₁ = 1.0006 is a choice.

**code/seta0_intake.py** (md5 5aef7569273f99da7a0cb6931f4d9bff). h_conv.py has no flag for s_η0, and h.py rows accept no
unknown keys. The intake runs between h_conv.py and h.py: `seta0_intake.py CONV.json OUT.json --seta0 F2.digests.json
--s1 S1`. It refuses unless drun's digests say rc 0 and not moved and the output still hashes to its sha256; seta0's
label is PROVED and every check holds; seta0's store digest equals the digests' and the case file's provider block;
--s1 equals seta0's s1 exactly (the s1 file holds a binary64, so this is exact) and every row's s1. It sets s_eta0 on
the rows whose θ has a by_theta value, as h.py's dict(value = exact decimal, label), and writes a consumers block 'F2'
(digests and output sha256, s1, the full label). h.py knows only STUB < FLOAT < MIXED < PROVED (h.py line 22), so the
label written is MIXED while fx is FLOAT, and PROVED only if fx is not; H's output can then never be PROVED through
s_η0 while fx is FLOAT. hbind.py's input loop is generic over names (hbind.py 111–127, 143–149), so `--input
F2=$O/F2.digests.json --s1-used F2=S1` binds it. **PARTIAL: its selftest (13 cases, including h.py's load_case on the
output) was written and never run.**

## 3. Selftests

`seta0.py --selftest`, run as a job: **PASS** (logs/selftest3.log, code md5 bfae4cf0, 1.2 CPU-s, 75 MB). Each test runs
intact (must pass) and with its break (must fail); the selftest exits 1 on any failure.

| test | what it checks | negative control | result |
|---|---|---|---|
| T1 | up() of products, quotients, roots ≥ the exact rationals (400 draws) | outward rounding off (midpoint) | detected |
| T2a | base C_(0,0)² (4348, 4505) against exact rationals, π in a 36-digit bracket | 𝔭₂ dropped | detected |
| T2b | base C_(1,0)² (4505) the same way | 𝔭₃ dropped | detected |
| T3a | own C_(E,0)(𝔶)² meets PORT-B's cache: [1.45288646, 1.45288648]·10⁻⁴ | (test only) | ok |
| T3b | C_(0,0)^h's constant against an independent float with 𝔶₀^h = 10⁸ | 𝔶₀^h halved | detected |
| T3c | 𝔗(𝔶)² factor (36.945 at θ = 11/16) in C_(0,0) and C_(1,0) | 𝔗 dropped | detected |
| T4 | the assembly of C_((∞,0),ν) against a float (200 draws) | factor 4 → 2 | detected |
| T5a | N₀ cover, exact sweep | one cell removed | detected |
| T5b | query cover tree (15 cells, start grid 2³) | one cell removed | detected |
| T6 | the sup 𝔳₀⁴ table against proved lower ends at random points of N₀ | sup replaced by its value at one node | detected |
| T7 | bindings | wrong store digest; cinf of other cells; s1 mismatch | each refused |

History: selftest1 failed T2a/T2b intact (π bracketed by adjacent doubles, too wide for the check; fixed with a
36-digit rational bracket), selftest2 passed on md5 2aed3c09, selftest3 on the current md5 after the by_theta and
output-directory changes. The brief's controls are all present; the dropped 𝔭 controls bite on the base forms only (§1).

Smoke on the real inputs (tmp/smoke.py, logs/smoke1.log, 4.5 CPU-s, 109 MB): bind passes on the real files (store
digest 58ae48a0…, s1 = 0.00011636501258745998, fx = 1.0116993859736405); Λ served on all 256 slabs (Λ₁ 0.48–3.81, Λ₂
3.85–39.0, Λ₂^ν 1.75·10⁻⁴ to 1.39·10⁻³, so (1 + 6Λ₂^ν)² ≤ 1.017); N₀ tables on 4,096 cells in 2.2 CPU-s, no empty
slab, cover true; probe 0.99929 (≤ 1: an upper bound, tight to 0.07 %); k₁ (arb) over cinf's k1_0nu = 1 − 1.3·10⁻¹⁵.

## 4. The run on the store copy — PARTIAL (no value)

Inputs: R-WP-F1's Job C on the 70-chunk copy (cells 40bd756f…, 2,636 cells; cinf 4877bbbd…), store S/wpf2/store/p70
(rundigest 58ae48a0…, 75 files, none incomplete; it holds every N₀ leaf, so no copy from p1A was needed or made). Two
runs were started; I stopped the first (07:24 UTC, in the build) to add by_theta and the output directory, and stopped
the second at the coordinator's instruction (07:35 UTC, refinement level 4 of 12, 74.1 CPU-s, VmHWM 390 MB). Neither
wrote output. **s_η0, its comparison with the stub 3.328·10⁸, and η₀^♯'s third term are not available.** What stands:
the third term 𝔰₁/(4s_η0) binds against the 𝔯 term 2.126·10⁻¹⁸ (FLOAT) if s_η0 > 1.37·10¹³ at the model 𝔰₁ and if
s_η0 > 2.71·10⁹ at the maxlev 𝔰₁; and the value at the model 𝔰₁ bounds the value at the maxlev 𝔰₁ on the same cells.

## 5. The production step F2 — PARTIAL (specified, never run)

After F1-c of R-WP-F1's run procedure, names as there (RUN, P, O = $P/out/pass_k, s1 file $O/s1.json); C2 = a frozen copy
of S/wpf2/code checked with its code.md5. drun.sh does not make the output directory; seta0 does.

    md5sum $P/cons/wpf/pb/ce0_cache.json                         # record; seta0 refuses before entry_p0 could write it
    mkdir $O/F2st
    $P/job.sh pass_k_F2_selftest.log 600 env WPF1_PROV=$P SETA0_TMP=$O/F2st python3 $C2/seta0.py --selftest
    $P/job.sh pass_k_F2_intake_selftest.log 300 env SETA0_TMP=$O/F2st python3 $C2/seta0_intake.py --selftest
    cd $C2
    $P/drun.sh $RUN pass_k/F2 $O/F2/seta0_k.json pass_k_F2.log 5400 env WPF1_PROV=$P WPPROV_PATH=$P/prov \
      python3 $C2/seta0.py run $O/F1c/wscan_cells_k_choice_cells.npz $O/F1c/cinf_k.npz $RUN $O/F2/seta0_k \
      --s1-file $O/s1.json

H takes s_η0 at WP-PROV2's step 7: after `h_conv.py … $O/h.json …`, run `python3 $C2/seta0_intake.py $O/h.json
$O/h_f2.json --seta0 $O/F2.digests.json --s1 <s1 p/q>`, then `h.py run $O/h_f2.json $O/h_res.json`, and at step 8 add
`--input F2=$O/F2.digests.json --s1-used F2=<s1>` to hbind.py bind on $O/h_f2.json.

Checks: both selftests PASS; drun rc 0, `moved: false`, before = D_k; seta0's label begins with PROVED and every check in
its JSON holds (query_cover, same_build_as_F, n0_cover, n0_slabs_empty 0, n0_probe_max ≤ 1, lambda_refused empty,
ce0_meets_provider, all_finite); its bindings name cinf_k.npz's md5, the cells' md5, D_k and $O/s1.json's sha256;
ce0_cache.json's md5 unchanged. Undo: `rm -r $O/F2 $O/F2st $O/h_f2.json`, `rm $O/F2.*.json`, `rm
$P/logs/pass_k_F2.log $P/logs/pass_k_F2_selftest.log $P/logs/pass_k_F2_intake_selftest.log`. Cost: not measured
(estimate in §6).

## 6. Cost — PARTIAL

Spent about 110 CPU-s: three selftests 3.6 CPU-s (75 MB), smoke 4.5 CPU-s (109 MB), first run about 25 CPU-s (stopped),
second run 74.1 CPU-s (VmHWM 390 MB, stopped). Estimate for one full run: 150 to 300 CPU-s and about 450 MB, nearly all
of it the EntryP0 build (R-WP-F1's Job C: 206 CPU-s for the whole EntryAleph build); the rest is under 10 CPU-s plus
about 2 CPU-s per extra θ.

## 7. What is proved and what is not

Nothing about the value of s_η0 is established: no run completed. The enclosures are designed so that, if every check
passes, the value is an upper bound PROVED given s1 and fx (FLOAT) and the choices of §1. Verified so far: the selftest
with every control, and on the real inputs the bindings, the Λ reads, the N₀ tables and their cover and probe, and k₁.
Not verified: the full run, the by_theta path, the intake's selftest, the intake with hbind end to end.

## 8. Left open

- The full run on the copy, then on the complete store (§5); the value, its label, and whether the third term binds.
- The intake selftest; hbind with an F2 input end to end.
- fx stays FLOAT (𝔵^ψ_q is not proved); 𝔯's R₀ and r_M0 are not built, so the 𝔯 term 2.126·10⁻¹⁸ stays FLOAT.
- "merged constants" (6060) undefined; the forms and weights are PORT-B's choices; one family SEL for both orders.
- R-WP-F1's F1-d says H takes s_ρ from cinf, but h_conv.py has no flag for it either; the intake here covers s_η0 only.
- The query cells are F1-c's (refined for s_ρ, not for s_η0); a refinement aimed at s_η0 could lower it.
- The copy's cells come from a hybrid F1-c run (PURE cannot run on a partial store); production uses the complete store.

## 9. Files

Directory S/wpf2/; `cd S/wpf2 && md5sum -c code.md5` checks code, inputs, logs and the store copy; code/code.md5 the
code alone. Resume notes: S/wpf2/NOTES-RESUME.md; working log: S/wpf2/NOTES.md.

| file | md5 |
|---|---|
| code/seta0.py | bfae4cf0b76d392d5e507ec43007b779 |
| code/seta0_intake.py | 5aef7569273f99da7a0cb6931f4d9bff |
| code/job.sh | 53f693e7a1ff2a5aa5b394b1637d4dfa |
| code/jobrun.py | 6133b02ae91b8944e37f3933b71f5e09 |
| in/wscan_cells_1_choice_cells.npz | 40bd756f9e5dbd6f902225693018abde |
| in/cinf_jobC_ksharp.npz | 4877bbbd3eeff57dc4b794286e920e16 |
| prov/code.md5 | 50e9f35fe28499eefe4fb4110c11c690 |
