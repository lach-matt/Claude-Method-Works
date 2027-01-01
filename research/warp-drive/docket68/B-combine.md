# DOCKET 68 · B-combine: the seven hypotheses in combination
*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named). Elsewhere the word means light's pace. «Beats light» here means sooner than a signal at light's pace.
(`LIGHTKINDS-1033.md`)]*

**Status: a docket work item, wave 7 = DOCKET 68 wave 2 (2026-10-04, W2-combine).** M ruled the order "1 then 2 then 3
then 4" (M-RULINGS item 10); this is step 2, "push the open pathways". Three wave-2 instruments pushed them —
`settle.py` (W2A-limits: the Weinberg-family limits READ at source), `vacuum.py` (W2B-vacuum: the vacuum's entanglement
as a pair supply) and `seat.py` (W2C-seat: the S5 seat route at Proxima) — and this stage carries their results into
the screen. Wave 6 (F-combine) is kept below as history: its status lines, its "The answer, first" and its section 0.
**Nothing here is seated** (seating is a later step; `ledger.py`, `index3.py`, `LEDGER.md` and `paper/` are untouched).
The instrument is `combine.py`, beside this file.

**D66-RULINGS (R-apply, 2026-10-04):** M ruled DOCKET 66 item 28, "Re-grade D68 (Recommended)": O-MAKE-TOPO now reads OPEN via N_WNCC in D68's board-context variants (section 0 (D66-RULINGS)); D68 wave 2's encoding is kept as the history mutation `d68w2-topo`. The selftest runs **131 counted checks and passes all 131** (480 s, rc 0; 28 controls; 14 STRUCTURAL not counted). The W2-fix status line below is kept as history. *D66-RULINGS verifier (2026-10-05): drift rule Z8 carries load and now has a CONTROL; the selftest runs **134 counted checks and passes all 134** (809 s, rc 0; 30 controls; 14 STRUCTURAL not counted). See the Z8 row of section 0 (D66-RULINGS).*

**W2-fix (2026-10-04):** after the two re-verifications of wave 2 (section 0 (W2-fix)) the selftest runs **124 counted
checks and passes all 124** in 2,480 s (rc 0, with the report run sharing the machine), **26 controls**, **14 STRUCTURAL**
not counted: one GROUND is new (the vacuum route's window-free floor, 1.50 / 2.00 L/c) and three GROUND names are
restated (the N_VAC split and the compact window scoped to their window families; the D25 binder check now asserts P
unmeasured and N measured in α Cen A). The report run (`--json`, `--table`) regenerated B-table.md **byte-identical**;
the only changed report figures are the 4.2465 ly window factors in their sixth digit (phase1's distance now imported:
2,782.15× against 2,782.18×). *Wave 7 first said, as follows:*

`PYTHONDONTWRITEBYTECODE=1 python3 combine.py --selftest` runs **123 counted checks and passes all 123** in 1,552 s,
with the report run (`--json`, `--table`) sharing the machine (z3, numpy, scipy, sympy, mpmath; four worker processes).
26 of the checks are controls. **14 items cannot fail and are printed STRUCTURAL, not counted:** wave 6's twelve
(listed in wave 6's status lines below), and two new ones — O-MAKE-DIST OPEN via the untied pathway N_VACNP in the
board-alone variant, and the named reading H-VAC-LEFTIF giving LEFT. *Wave 6 first said:* "102 counted checks and passes
all 102 in 1,298 s ... 23 of the checks are controls. 12 items cannot fail".

`combine.py` imports what it uses and copies nothing. New this stage: `vacuum.py` (`GRADES`, `build_cases`,
`state_for`, the X-state formulas, `sym_ext_margin`, `werner`, `hashing_threshold`, `timeline`, `w2_signal`,
`compact_boundary`) and `seat.py` (`grade_o_seat`, `board_state`, `binders`, `proxima_measured`); from `settle.py`,
`BOUNDS_WEINBERG`, `W_W2R`, `WINDOW_READ_L` and `window_read` (wave 6 used the unread record through `window_given`, kept
as a HISTORY comparison). Everything wave 6 imported is still imported. It writes nothing outside `docket68/` except
output paths the caller names. It compares itself with the A-reports' JSON grades and, new this stage, with the wave-2
instruments' own grades (`vacuum.GRADES`, `seat.grade_o_seat`), read from the instruments and never retyped.

M's standing instruction, verbatim from the charter: *"Remember that some of the hypothesies lined up for docket 68
may turn out, after initial testing, to work better in combination."* M's hypotheses are carried as hypotheses. Each
grade says what a combination does, not whether it is true.

## 0 (D66-RULINGS). M's DOCKET 66 ruling item 28, applied here (R-apply, 2026-10-04)

**M's words, verbatim** (M-RULINGS-2026-10-03.md item 28): *"Re-grading D68 on the singular-throat ruling. Asked whether
to apply M-S1A-P3 ('a singular throat is not disqualified'; throat creation stays OPEN) in D68's combine.py too, M:
"Re-grade D68 (Recommended)". O-MAKE-TOPO reads OPEN via N_WNCC in D68's board-context variants as in D66's; history
kept."* Applied as worded, as a board ruling, by the encoding DOCKET 66's `combine66.py` used for its reading
`singok-board`:

| item | D68 wave 2 | now | ground / check |
|---|---|---|---|
| DEF-TOPO | O-MAKE-TOPO removed iff not a classical topology change and making it free | **+ THROAT ∧ N_WNCC**: a geometric throat's creation removable only if specthm's W-create-ncc is shown nonempty -- an OPEN pathway (OPEN_NAMED), never assumed in a removal | ledger M-S1A-P3 ("a singular throat is not disqualified", "the throat-creation classes stay OPEN"), M-RULINGS item 28 and specthm's own z3 verdict (W-create-ncc OPEN) asked at run time (new GROUND) |
| O-MAKE-TOPO, every consistent variant (`topo_route_census`: each row asked under the adopted encoding and RE-ASKED under wave 2's) | LEFT in 3,840 of 5,760 at 1 ly (board alone included) and 960 of 1,152 at 1 AU; NOT-BOUND-IF with removal OPEN via N_ILFREE in 1,920 / 192 | **OPEN via N_WNCC in the 3,840 / 960; the NOT-BOUND-IF rows' removal OPEN via N_ILFREE, N_WNCC**; 0 rows unmoved, 0 rows beside a removal, 0 moves other than N_WNCC joining | RESULT check; no support, NOT-BOUND-IF, clash, account, headline or survivor moves (an OPEN pathway enters no support) |
| combine66's board-context variants | combine66 found 174 moved, 20 context-only (singok-board) | **the same 20** of its 32 contexts move LEFT -> OPEN via N_WNCC here: the board alone, RQ, ITJ, SHAPE and W2 x F1, alone and combined, and ITB with RQ; ITE and ITB without RQ move only their via lists | RESULT check (computed against the census, not copied) |
| {ITJ} | O-MAKE-TOPO LEFT (Geroch binds) | **OPEN via exactly [N_WNCC]** -- Geroch binds the Lorentzian topology change and M's ruling leaves the throat's creation OPEN | RESULT check (its D68 wave 2 wording kept in the check name) |
| history | -- | wave 2's encoding kept as the mutation **`d68w2-topo`**: board alone and ITJ LEFT even with N_WNCC true (HISTORY check); under the drift guard it disagrees with the A-reports on exactly [] rows -- they grade O-MAKE "LEAVES", written before M ruled, which both encodings satisfy | VACUITY / READING checks |
| controls | -- | **N_WNCC tied to a geometric throat** (removable with N_WNCC alone on the board, not under ITB with N_QTOPO; refused with every OPEN pathway false) and **`wncc-asserted`** (a throat's creation removed by assertion) refused by the adopted screen | CONTROL checks |
| drift rule **Z8** | -- | O-MAKE-TOPO OPEN via N_WNCC only -- the board's route, no member's -- reads {N, OPEN}, as Z6 reads the board's S5 route; the five-way O-MAKE (Z4) is taken under each reading and the classes united. Drift: **174 of 175 agree**, the one A2 F2b vocabulary row explained, as before; every mutation still caught. *"As before" is first wording, kept (D66-RULINGS verifier, 2026-10-05): the figure is the same but **now depends on Z8 for 24 rows** -- with Z8 dropped 150 of 175 agree. They are A1's eight, A2's five and A3's five five-way O-MAKE "LEAVES" rows and A4's six O-MAKE-TOPO "LEAVES" rows on variants reading OPEN via [N_WNCC]; the reports were written before M ruled and cannot tell the two encodings apart. **CONTROL (`z8_control`): Z8 can fail** -- each of the 23 such rows outside the whitelist, its report text mutated to read REMOVED-IF (R) and then NOT-BOUND-IF (NB), is caught as an unexplained disagreement; the 24th, A2's F2b D-CTC row, shares the whitelisted key (A2-frame, F2b, O-MAKE) -- the whitelist is keyed on report, variant and obstruction, not on the grade, so it would hide any class there; excluded and named, not hidden* | DRIFT checks; CONTROL x2 and RESULT (Z8's load, measured with and without it) |

**Selftest:** `PYTHONDONTWRITEBYTECODE=1 python3 combine.py --selftest` runs **131 counted checks and passes all 131** in
480 s (rc 0), **28 controls**, **14 STRUCTURAL** not counted. New: three VACUITY (the N_WNCC tie CONTROL, the
`wncc-asserted` CONTROL, the `d68w2-topo` HISTORY), two RESULT (the census over every variant; combine66's 20 contexts),
one GROUND (N_WNCC's grounds), one READING (`d68w2-topo` under the guard); the {ITJ} RESULT check restated. *W2-fix first
said:* 124 checks, 26 controls. *D66-RULINGS verifier (2026-10-05): 134 checks, all pass, 30 controls, 14 STRUCTURAL,
809 s, rc 0 -- new: two Z8 CONTROLs (a report reading R, then NB, on each N_WNCC-only row is caught) and one RESULT (the
24 rows the drift figure rests on Z8 for, 174/175 with it against 150/175 without, are exactly those rows).* The report run (`--json`, `--table`, scratchpad `d66r/`) regenerated section 6: 64 rows
change in the TOPO code only (L -> OPEN). **No headline, clash, premise clash, support, account or survivor figure of
this file moved**; what moved is O-MAKE-TOPO's OPEN status. The A-reports A1-A4 and the wave-2 instruments are not
edited (their owners'); `ledger.py`, which asks combine.py and prints the singok-board finding as "where combine.py gives
LEFT", now fails four of its own checks against this screen and needs its owner's re-seat (recorded in the R-apply
report, not repaired here).

## The answer, first (section 3 has the detail)

**Member-attributed removals (what the hypotheses themselves remove) number at most ONE in any consistent variant,
counted inside one consistent premise set (an "account"). It is always O-BITS:** 2,592 variants at 1 ly, N = 7, and
864 of the 1,152 consistent W2 variants at 1 AU, N = 7. **Wave 2 moved none of these figures**: no headline count, no
clash count (5,759 consistent, 2,432 inconsistent), no premise-clash count and no row of the 127-combination table
(section 6 regenerated byte-identical). What it moved is what those removals and survivors **rest on**. There are two
ways the one removal happens.

**1. By H-SETTLE W2 × H-FRAME** (clause 1, or clause 2b's cosmic clock). A JOINT result: neither member removes O-BITS
alone. It has **two supports**:

- **Support 1: REMOVED-IF {W2, F1; N_EPS}.** R_W2 = {ε > ε_any(L, N), H-C2 with its no-branch rule, H-FRAME3b ⇐ F1,
  H-COHERE, H-NLCONTROL-FORM, H-BORN-AT-BOB, H-BLOCK}, every pair count a **floor**, and every pair count assumes
  near-maximal (Bell) pairs (**H-NEARMAX**, named by vacuum.py). **Its window is now computed on READ values.** All four
  Weinberg-family limits are READ (abstract) at the publisher's public abstract pages (W2A-limits; Bollinger's and
  Chupp-Hoare's frequencies DERIVED-FROM-READ under H-BEFRAC). The tightest, Majumder's 3.8 µHz, is printed in Hz and is
  the same number wave 6 used unread, so every window figure is reproduced; only its standing changed. The window
  premises are **W_W2R = {H-MAP, H-TRANSFER, H-SPIN, H-DILUTION}**, named hypotheses only:
  - at **1 ly** (every N), **4.2465 ly** (every N) and **1 AU, N = 10⁶** the window is open: support 1 is
    **ADMISSIBLE given W_W2R — not excluded, not found** (each limit is an upper bound measured consistent with zero).
    A bound 655× (A) / 328× (B) tighter would close 1 ly, N = 7; 2,782× / 1,391× at 4.2465 ly, N = 7; 7.16× / 3.58× at
    1 AU, N = 10⁶ (context);
  - at **1 AU, N = 7** the window is empty: support 1 is **EXCLUDED given W_W2R** (it would open at a bound 96.5× /
    193× looser); at **1 AU, N = 10³** it is **EXCLUDED given W_W2R + H-SAME-EPS** (4.43× / 8.86× looser), because
    reading A's window there opens on Chupp-Hoare's ²¹Ne limit alone — if the four experiments do not bound one common
    parameter (H-SAME-EPS refused), support 1 reads REMOVED-IF under reading A and LEFT under B. With H-12 (N_H12W)
    support 1 is REMOVED-IF at both. *Wave 6 said* "admissible given W_W2 (flagged, not settled)" where open and "OPEN
    via N_WREAD, not LEFT" where empty: an unread value made the cell OPEN. The value is now read, so **N_WREAD is
    retired** (kept as history and as the runnable mutation `wave6-WREAD`).
- **Support 2: REMOVED-IF {W2, F1; N_W2ANC}**, the computed zero-error ancilla member: 2/(log₂d − 1) pairs per
  teleported qubit (1, 2/3, 1/2 at d = 8, 16, 32), no positive floor in the computed range. **Unchanged by wave 2.** Its
  window is still **unevaluated**: reading the Weinberg values did not establish H-MAP for its field (the full texts,
  behind a login wall and not read, may carry each paper's ε convention; *wave 7 first said* "the mapping lives in the
  full texts"), so "not excluded" is still not evidence. This support is why the 1 AU
  headline did not move when support 1 became EXCLUDED there.

**2. By H-FRAME clause 2b alone**, through a CTC at Bob: O-BITS **REMOVED-IF {F2b; N_DCTC}**, at every distance, with
**O-LOOP reintroduced**. Unchanged. A CTC is not shown to exist.

**NOT-BOUND-IF (not removals)** under H-IT as an information layer, at most 2 five-way; **removed with no member**:
corridor O-LOOP by exact FRW {N_CORR, N_FRW}, signal O-LOOP by N_SIGKEY. Unchanged.

**The two survivors, and what wave 2 did to each.** Both are removed or not-bound in **no** consistent variant, in
either screened cell, and no member removes either.

| survivor | wave 6 | wave 7 (D68 wave 2) | every consistent variant, 1 ly, N = 7 / 1 AU, N = 7 |
|---|---|---|---|
| **O-MAKE-DIST** (the pairs must be distributed at ≤ c) | OPEN via N_VAC only (M's "it already exists everywhere", not computed) | **N_VAC computed and split** (vacuum.py). (i) the vacuum's entanglement reaches probes that cannot communicate: **TRUE-IF {H-UDW, H-PERTURB, H-MINK-VAC, H-SPACELIKE}**; (ii) it is usable as the channel's pairs with nothing crossing at ≤ c first: **FALSE-IF {H-LOCC, H-NEARMAX, H-PROBE-OPERATED}** — the probes cross (D23), the harvested pair is symmetric extendible on both sides (no zero-way or one-way distillation), the computed floor at 1 ly arrives at 2.50 L/c (midpoint probes) or 3.00 L/c (one end) for the Gaussian at β = 7 (2.41-3.00 L/c over the two window families computed), and **≥ 1.50 / 2.00 L/c with no window assumption** (W2-fix: R2 harvests with cT ≪ L, so T_window → 0 is admissible, at a negativity R2 guarantees only down to e^(−(L/cT)³)) — every floor after the light time. The distribution is **relocated, not removed**: **LEFT-IF** the nine hypotheses of `vacuum.GRADES`, **OPEN outside them** via **N_NLDIST** (a W2-type non-linear local operation; encoded with W2), **N_W2WEAK** (W2 drawing a signal from many weak pairs; encoded with a drift signal, W2 × frame) and **N_VACNP** (harvesting outside H-UDW / H-PERTURB; the board's) — none computed | OPEN via N_VACNP: 4,607 / —; via N_NLDIST, N_VACNP: 288 / 288; via N_NLDIST, N_W2WEAK, N_VACNP: 864 / 864. **LEFT in 5,759 / 1,152 given H-VAC-LEFTIF** (the nine hypotheses) |
| **O-SEAT** (supply at the seat) | OPEN via N_S5 (H-SEAT-S5); LEFT given H-SEAT-ROUTES | **No grade moved** (seat.py). O-SEAT stays OPEN via S5/D25: no part of the pathway became shown and none newly refused. What the pathway would need is now concrete at Proxima: the gate's binder at a CI-like body is **P** (10.70 kg/kg; runner-up N), measured in no star of the Proxima system and in no body in the sources read, so the composition conjunct cannot be evaluated at its binder; Proxima b's minimum mass m sin i is READ (1.07 M⊕, Faria 2022; the board carried 1.3, second-hand), so its mass is ≥ 8.53e21 × the CI threshold, a floor, but its accessible mass is unmeasured and the aperture is NOT EVALUABLE; N, unlike P, is measured in α Cen A ("solar", Porto de Mello et al. 2008, READ); Brugger 2016 models water only and leaves the primitive conjunct unconstrained (W2-fix; *wave 7 first said* "measured in no star of the Proxima system" for both P and N, and "Proxima b's mass is READ (1.07 M⊕)"); E_fab is computed nowhere and m_set specified nowhere; k* is only an identity. `seat.grade_o_seat` = OPEN, and it agrees with z3 in three board states | OPEN via N_S5: 5,759 / 1,152; LEFT given H-SEAT-ROUTES: 5,759 / 1,152 (unchanged) |

**What wave 2 moved, in one list:** support 1's window premises (W_W2 → W_W2R; N_WREAD retired; H-SAME-EPS named at
1 AU, N = 10³); support 1's standing at the empty cells (OPEN → EXCLUDED given W_W2R) and at the open cells ("given
W_W2, flagged" → "ADMISSIBLE given W_W2R, not excluded, not found"); O-MAKE-DIST's OPEN pathways (N_VAC → N_NLDIST,
N_W2WEAK, N_VACNP, now tied to the members that could open them) and its named LEFT-IF set; N_VAC's window (0.91 L/c
DERIVED-FROM-READ → T > 0.9097 L/c COMPUTED over every gap in [2, 40], **for Reznik's cos²(πt) window only**; with no
window assumption the floor is 1.50 / 2.00 L/c — W2-fix); the content of N_S5. **What it did not move:**
any count of member-attributed removals, not-bindings, clashes or premise clashes; support 2 (its window unevaluated);
the D-CTC route; O-SEAT's grade; O-BITS itself — no wave-2 result touches the two classical bits, and every vacuum-route
floor arrives after the light time.

**Clash (d) under M's ruling, M's rulings 2, 3 and 6, and the calibration:** unchanged from wave 6 (kept verbatim in
wave 6's "The answer, first", below). H-INFO-SHAPE is consistent with B-RECV in every variant and removes nothing;
H-INFO-S is kept as the alternative reading, its clash standing in all 2,048 of its variants. No wave-2 result names a
weighting, a branch or a calibration, so none moves a screen grade.

## 0 (W2-fix). The two re-verifications of wave 2, every item resolved

The verifiers W2V-0 (AGAINST M) and W2V-1 (FOR M), `wave2/WAVE2-RESULT.json` key `result.verify`, found six and five
problems; none moves a grade, and **none moves a count, a clash or a table row** (B-table.md regenerated; see the status
lines). Each item is applied or answered with a computed or READ reason. Wave 7's sentences are kept, marked *wave 7
first said*. Outside reads this pass, all via alphaXiv (open arXiv copies; no paywall or login wall met): BDSW
quant-ph/9604024v2 p.29 and Table 1 p.24; Porto de Mello, Lyra & Keller 0804.3712v2 p.12, Table 4, Fig. 8; Hinkel &
Kane 1304.0450v1 p.2, Table 1; Brugger 1609.09757v3 pp.1-5; Faria 2202.05188v1 Table 1 p.2, Table C.1 p.17, p.9.

| verifier item | where | resolution |
|---|---|---|
| W2V-0 #1, W2V-1 #1: T > 0.9097 L/c and the 2.41-3.00 L/c floor stated for any window / protocol | W2B-vacuum.md, vacuum.py GRADES, combine.py N_VAC history, B-LOCC, ground names; here | **Applied, and computed.** Scoped to Reznik's cos²(πt) (ΩT in [2, 40]) and the Gaussian at β = 7 everywhere. `vacuum.window_free_floor` (new, imported in the grounds) computes the floor with no window assumption from D23: **1.50 L/c (midpoint), 2.00 L/c (one end)**; R2's guarantee e^(−(L/cT)³) (e^−8 at cT = L/2) is the price. New GROUND check here; vacuum.py I3-I5 (I4 now STRUCTURAL, not counted: it holds by construction -- *W2-fix first said* "I4 a control"; the W2 reproduction). Every floor stays after the light time and the midpoint source: O-MAKE-DIST's LEFT-IF and O-BITS unchanged |
| W2V-0 #2, W2V-1 #4: 1.07 M⊕ called "mass" / "total mass" | W2C report, W2C-seat.md, N_S5 text | **Applied.** Minimum mass m sin i (Faria Table C.1 p.17, p.9); the ratio is ≥ 8.53e21, a floor; seat.py's key renamed. H-BODY-ACCESS unchanged |
| W2V-0 #3: 1 AU, N = 10³ EXCLUDED given W_W2R alone | the W2A report's summary line | **Applied there** (scratchpad `W2A-limits.json`, first form kept). This file, combine.py's header and A1 already said "given W_W2R + H-SAME-EPS" (reading A; B needs no H-SAME-EPS) |
| W2V-0 #4: Macchiavello's rotation "not established" | W2B-vacuum.md, vacuum.py | **Applied, READ and computed.** BDSW p.29 names B_x; Table 1 p.24 gives it as 00 ↔ 01 in eq.(40) labels, and σ_y-conjugated (item 5) as 10 ↔ 11, the instrument's map; both reproduce 0.0045700549 (vacuum.py G6-G8, G8 a control) |
| W2V-0 #5: Brugger read as admitting both kinds of body | W2C-seat.md, seat.py, N_S5 text | **Applied, re-READ.** Brugger models a Fe/FeS core, silicate mantles, ice and water only (no C, N, P), at 1.10-1.46 M⊕, sin i = 1: the primitive conjunct is unconstrained by it |
| W2V-0 #6: "the answer is in the full texts" | W2A report, A1, combine.py support-2 docstring, sections 8 and 12 here | **Applied:** "may carry each paper's ε convention" |
| W2V-1 #2: "P and N measured in no star of the system" | seat.py, W2C-seat.md, combine.py header, N_S5 text, ground check, here | **Applied, re-READ.** N is measured in α Cen A in the literature ("C, N and O ... solar", Porto de Mello 2008 p.12; Laird 1985 per Hinkel & Kane 2013 p.2, offset −0.65 dex); a qualitative, summarised measurement. P stays unmeasured in every source read; the binder and O-SEAT's OPEN are unchanged. The D25 ground check now asserts P unmeasured and N measured in α Cen A |
| W2V-1 #3: Proxima's distance NAMED-NOT-READ; 4.2465 ly | settle.py, A1, W2C-seat.md, seat.py, here | **Applied; the verifier's suggested label is not used.** The board's distance is READ (`phase1.L_PROXIMA`, Gaia DR3 768.066539 mas, via restatement, DOCKET 67) and is now imported by settle and seat; Faria's 768.50 ± 0.20 mas is recorded beside it: 4.2441 ly from Faria's parallax (4.2439 from its rounded printed pc); 0.056 %, 2.17 σ on Faria's error alone (*W2-fix first said* "4.2439 ly" beside "0.056 %"; the W2 reproduction: 4.2439 is the printed pc, and against it the gap is 0.059 %); no window moves (settle G40-G42). The cell label "4.2465 ly" is phase1's value to four decimals |
| W2V-1 #5: the verifier's process note | — | Recorded; nothing to change |

**The W2 reproduction** (`wave2/FIX-SEAT-RESULT.json`, keys `result.v.problems` and `result.v.unresolved`) found eight
residuals after the seat; none moves a grade, a count, a clash or a table row, and each is applied:

| residual | where | resolution |
|---|---|---|
| "two-way messages" with no family scope | vacuum.py GRADES (O-MAKE-DIST, N_VAC), W2B-vacuum.md, LEDGER D23 note and O9, combine.py B-LOCC | **Applied:** at least one classical message (any state, R7 Prop.3 / R8 Thm 1); two-way (R9) in the two computed families; for R2's windows only ≥ 1 message is shown. The 1.50 / 2.00 L/c floor does not move |
| Faria's parallax called "a Gaia DR1-era value, not DR3" | settle.PROXIMA_DISTANCES_READ | **Applied:** cited to the Gaia DR1 summary paper; the figures agree with DR2's published parallax (secondary, NAMED-NOT-READ); which release: OPEN. No window moves |
| O9 cut N's status off | ledger.py O9 | **Applied:** O9 prints seat.proxima_measured's whole text, as D25's note does: a qualitative literature summary, the source's "suggests", primaries NAMED-NOT-READ, and Laird 1985's conflicting −0.65 dex as Hinkel & Kane report and exclude it |
| 4.2439 ly paired with 0.056 % | A1-settle.md, W2C-seat.md, the W2V-1 #3 row above, settle.py, seat.py, scratchpad W2A-limits.json | **Applied:** 4.2441 ly from Faria's parallax (4.2439 from its rounded printed pc); 0.056 % (0.059 % against the printed pc) |
| N_S5 and the WAVE 7 header contradict themselves | combine.py | **Applied:** the superseded wave-7 clauses are marked in-line *wave 7 first said* |
| "every wave-2 reading" while the census omits W2-fix's own reads | ledger.py M-D68-16, d68_w2_routes | **Applied:** the census now asks settle.PROXIMA_DISTANCES_READ's wave-2 row and vacuum.BDSW_TABLE1_ROUTE; the cell says every reading an owner records with a route |
| vacuum.py I4 labelled a control | vacuum.py, W2B-vacuum.md | **Applied:** STRUCTURAL, not counted (56/56 counted, 11 controls, 10 STRUCTURAL) |
| scratchpad W2A-limits.json open[6] still says combine.py imports window_given | scratchpad | **Applied:** marked SUPERSEDED, first form kept |

## 0. Wave-7 work (D68 wave 2): the three wave-2 results carried into the screen

The task (W2-combine): carry the eps windows on READ limits (N_EPS / N_WREAD premises updated: a cell computed from READ
values is no longer "given W_W2"), N_VAC re-encoded from `vacuum.py` (O-MAKE-DIST's grade), N_S5 / O-SEAT from
`seat.py`; keep every guard; re-run the screen and selftest; restate the answer, member-attributed first, with what wave
2 moved and what it did not. Every item and where it went:

### W2A-limits (`settle.py`, A1-settle.md)

| item from the report | resolution here |
|---|---|
| All four Weinberg-family limits READ (abstract); Majumder 3.8 µHz and Walsworth 8.9 µHz printed in Hz; Bollinger 6.25 µHz and Chupp-Hoare 30.8 µHz DERIVED-FROM-READ under H-BEFRAC | `eps_window` now takes ε_max from the **tightest** READ limit by settle's own table (`_tightest(settle)`, imported) and computes the window on **each** of the four, in exact rationals; `NAMED["N_EPS"]` names W_W2R and H-SAME-EPS |
| The window re-run on READ values given W_W2R: 14 of 18 (cell, reading) windows OPEN, 4 EMPTY; one depends on which limit applies (1 AU, N = 10³, reading A; H-SAME-EPS) | **Reproduced independently.** GROUND: `settle.window_read` (float) agrees with combine's z3 window (exact rationals) in all 18 rows — tightest window, every per-limit window, the robustness flag, the tightening / loosening factor and the verdict word; 14 OPEN, 4 EMPTY; the single non-robust row is (1 AU, 10³, A), opened by Chupp-Hoare alone. CONTROL (settle's G37 re-derived): every limit 1e7× tighter opens 0 of 18, 1e3× looser opens 18 of 18. The nine cells are tabled (`cells_read_table`) with the screened board each equals |
| 1 AU, N = 7 and 10³: OPEN (N_WREAD) → EXCLUDED given W_W2R; O-BITS there LEFT-IF W_W2R (and, for 10³ reading A, given H-SAME-EPS) | **Applied.** N_WREAD leaves `OPEN_NAMED` for `HISTORY_OPEN`; B-EPSWIN holds N_EPS to the computed window. z3's support-1 route at 1 AU, N = 7 reads **LEFT** (settle: EXCLUDED). At 1 AU, N = 10³, H-SAME-EPS joins the window premises; refusing it, support 1 reads REMOVED-IF under reading A and LEFT under B (RESULT check). HISTORY CONTROL: the mutation `wave6-WREAD` restores wave 6's OPEN via N_WREAD, so the LEFT is carried by the READ and not by the engine. CONTROL: a 1e3× looser limit opens the cell in settle **and** makes z3's support 1 REMOVED-IF |
| 1 AU, N = 10⁶ and every 1 ly and 4.2465 ly cell: ADMISSIBLE GIVEN W_W2 (flagged) → ADMISSIBLE given W_W2R (not excluded; not evidence of a drift) | **Applied.** The support flag is `WINDOW_READ_FLAG`; wave 5-6's flag is kept as `WINDOW_GIVEN_FLAG_WAVE6` and used only by the history mutation. No verdict moves on a flag |
| combine still called `settle.window_given()` (the wave-4 record) | **Moved** to `settle.window_read()`. The old comparison is kept as a HISTORY ground: `window_given` (two unread, two OPEN) gives the same tightening factors as the READ values, because the tightest value did not change (settle's G38) |
| 4.2465 ly is the task's distance, Proxima's not READ here; the 4.24 ly rows are history (*W2-fix: wrong -- the distance is phase1.L_PROXIMA, READ, now imported by settle; Faria 2022's 4.2439 ly recorded beside it*) | `eps_window` uses `settle.WINDOW_READ_L` (1 AU, 1 ly, 4.2465 ly). The 4.2465 ly cells screen as 1 ly, N = 7 (the board takes a cell only through its window: STRUCTURAL); the 4.24 ly row of section 4's wave-6 table is kept as history |
| H-MAP, H-TRANSFER, H-SPIN, H-DILUTION unchanged; H-SAME-EPS, H-ERRATUM, H-BEFRAC new | Carried by name (section 8). H-ERRATUM and H-BEFRAC touch only Bollinger's and Chupp-Hoare's limits, which decide nothing except through H-SAME-EPS at (1 AU, 10³, A) |
| Support 2 still has no window: UNEVALUATED | Unchanged; `support2_field_rows` now labels ε_max "READ (abstract)" and still reports H-MAP-W2 as adopted nowhere |

### W2B-vacuum (`vacuum.py`, W2B-vacuum.md)

| item from the report | resolution here |
|---|---|
| N_VAC splits: (i) TRUE-IF {H-UDW, H-PERTURB, H-MINK-VAC, H-SPACELIKE}; (ii) FALSE-IF {H-LOCC, H-NEARMAX, H-PROBE-OPERATED} | **Applied.** N_VAC leaves `OPEN_NAMED` for `HISTORY_OPEN` (mutation `wave6-NVAC` restores it). B-LOCC: distribution is forced unless **N_NLDIST ∧ W2**, **N_W2WEAK ∧ SIG** or **N_VACNP**; its ground text carries the split |
| Suggested: replace N_VAC in combine's OPEN list with N_NLDIST, N_W2WEAK and N_VACNP | **Applied, with each pathway tied as vacuum.py states it** (encoding choice **E-NLDIST**: N_NLDIST is "W2-type", so it is encoded with W2; N_W2WEAK is a drift signal from weak pairs, so with SIG = W2 × frame; N_VACNP is the board's). CONTROL: N_NLDIST opens O-MAKE-DIST with W2 and not with W1 or alone; N_W2WEAK with {W2, F1} and not with {W2} alone; N_VACNP in the board-alone variant; with every pathway false the screen refuses the removal. The wider reading of N_NLDIST ("any state-dependent reading": W2, W1, KR or the D-CTC), adopted nowhere, is censused: it would add N_NLDIST in **3,648** consistent variants at 1 ly (smallest {F2b}, {KR}, {W1}), **0** at 1 AU — over-representation avoided both ways is reported, not chosen silently |
| O-MAKE-DIST: OPEN via N_VAC only → LEFT-IF the nine, OPEN outside via N_NLDIST, N_W2WEAK, N_VACNP | **Computed in every consistent variant** (`dist_route_census`, RESULT check): OPEN via N_VACNP in all; + N_NLDIST exactly with W2; + N_W2WEAK exactly with W2 and a frame. **H-VAC-LEFTIF** (named reading, mutate `vac-left-if`) gives LEFT in 5,759 / 1,152. Drift rule **Z2′**: O-MAKE-DIST OPEN via the vacuum pathways only reads {N, OPEN}, as Z6 reads the seat route |
| combine's window "0.91 L/c < T < L/c DERIVED-FROM-READ" is COMPUTED (T > 0.9097 L/c over every gap in [2, 40]; *W2-fix: for Reznik's cos²(πt) window only*) | GROUND: `vacuum.compact_boundary` re-run here (44 s): T/(L/c) = 0.90970 at the boundary, within 0.1% of the READ 1/1.1. `first_transit` keeps wave 1-6's (1/1.1, 1) labelled HISTORY |
| Harvested state: N = f − 1/2; symmetric extension on both sides; teleportation 2/3 + 2N/3; timeline floors 2.50 / 3.00 L/c (*W2-fix: the Gaussian β = 7 family's; with no window assumption 1.50 / 2.00 L/c*) | GROUND (cheap pieces re-run, imported): at β = 7, λ = 0.1, N = 4.00e-17 = f − 1/2; margins 1.99e-15 on both sides with ρ_ee at its floor and at 10×; floors 2.50 / 3.00 L/c at 1 ly against the midpoint source's 0.50; hashing threshold 0.81071. CONTROL: a Bell state and a Werner state at F = 0.80 give negative margins, F = 0.70 positive |
| W2 on a harvested pair: 2 ε T ρ⊥² = 5.76e-30 at ε = 0.1, T = 3; a Bell pair reproduces 0.537050; "W2 × F1's pair counts assume Bell pairs" | **New test T-L** (`TEST_BEARS`: W2, F1 on O-BITS and O-MAKE-DIST): at three (ε, T) the Bell pair gives settle's tanh(2εT) and the harvested pair gives exactly 2εTρ⊥² (ratio 1.0000), below 1e-20. H-NEARMAX is named in N_EPS |
| `vacuum.GRADES` is an instrument grade | **Compared by the drift guard** like an A-report (row "W2B-vacuum", the board-alone variant): agrees. A GROUND checks that the encoding's three pathways and nine-hypothesis set equal those parsed from `vacuum.GRADES` |
| Whether to edit combine.py's N_VAC entry is left to seating and M | Done in the screen as the task asked; the ledger and `index3.py` are untouched (seating step) |

### W2C-seat (`seat.py`, W2C-seat.md)

| item from the report | resolution here |
|---|---|
| O-SEAT stays OPEN via S5/D25; no grade moved | **Confirmed.** `seat.grade_o_seat(board_state())` = OPEN; the drift guard compares it (row "W2C-seat"): agrees with z3's OPEN via N_S5 under Z6 |
| The grade's predicate can move (S5 refused, a conjunct False → LEFT; all True → REMOVABLE) | GROUND: seat's grade agrees with z3 in three board states — today OPEN / z3 OPEN via N_S5; S5 refused / z3 `S5-refused` LEFT; S5 shown and every conjunct True / z3 removable with N_S5. CONTROL: one conjunct False gives LEFT |
| Binder P (10.70 kg/kg), runner-up N; neither measured in any Proxima-system star or body (*W2-fix: wrong for N, measured in α Cen A, "solar"; P unmeasured in the sources read*) | GROUND: `seat.binders` P then N at CI chondrite; 70 kg × P's factor = 749.08 kg, agreeing with `measure.seat_route_s5`'s 749.1 kg (a different payload definition, stockgate's 59 elements) to 0.03 kg; P and N among none of Morel 2018's 21 α Cen species and measured in no body. N_S5's text carries it |
| Proxima b 1.07 M⊕ READ (*W2-fix: the minimum mass m sin i*); accessible mass unmeasured; formation NOT EVALUABLE; E_fab nowhere; m_set nowhere; k* an identity | Carried in N_S5's text and in "The answer, first"; no screen atom names them (O-SEAT's pathway is the board's, opened by no member) |
| H-SEAT-ROUTES | The named reading now disagrees with **two** graded rows, exactly: (A3, H-INFO-SHAPE, O-SEAT) and (W2C-seat, board, O-SEAT) — both grade O-SEAT under H-SEAT-S5 (CONTENT check). *Wave 6 first said* one row |

### Guards, kept and extended

**Drift: 174 of 175 comparisons agree** (wave 6: 172 of 173); the two new rows are the wave-2 instruments' own grades,
and the one disagreement is A2's vocabulary row, explained as before (its text now notes Z2′). **Mutations caught: five**
— `KR-unconditional` (172/175), `wave1-THROAT` (170/175), `wave2-SLICE-INTRINSIC` (171/175), `seat-S5-asserted`
(172/175; now caught on two rows), and new **`vac-asserted`** (173/175: M's "it already exists everywhere" read as a
removal by assertion, caught on the W2B-vacuum row). **Readings under the guard, each disagreeing on exactly its stated
rows:** H-SEAT-ROUTES (two rows), **H-VAC-LEFTIF** (the W2B-vacuum row) and the HISTORY encoding `wave6-NVAC` (the
W2B-vacuum row: wave 6's encoding is told apart from the wave-2 grade). The drift ground rows now compare z3 with
`settle.window_read`; A1's wave-4 field ("LEFT-IF W_W2 -> OPEN") is printed as HISTORY, superseded by W2A-limits.

**Counted checks, 102 → 123** (= 102 − 8 + 29, from a line-by-line diff of the two selftest outputs). **Eight lines
left or were restated:** "CONTENT at 1 AU N_EPS admissible only through N_WREAD"; "CONTROL wave 3's settled window gives
LEFT"; "RESULT 1 AU support 1 OPEN via N_WREAD"; "RESULT M's rule both ways" (the GIVEN-W_W2 flag); "RESULT O-MAKE-DIST
OPEN via N_VAC"; "GROUND support-1 window both ways (window_given)"; "CONTENT H-SEAT-ROUTES exactly one row"; and the
DRIFT line (172/173 → 174/175). **Twenty-nine lines are new or restated:** CONTENT N_EPS inadmissible at 1 AU without
H12 on the READ value; HISTORY wave 6's N_WREAD encoding (vacuity) and HISTORY CONTROL (ground row); CONTROL READ limit
1e3× looser; RESULT 1 AU, N = 7 EXCLUDED given W_W2R; RESULT 1 AU, N = 10³ rests on H-SAME-EPS; RESULT the READ window
flag; RESULT O-MAKE-DIST in every consistent variant; CONTROL vacuum pathways tied; CONTROL vac-asserted (vacuity);
CONTROL mutation `vac-asserted` caught; CONTENT H-SEAT-ROUTES (two rows); CONTENT H-VAC-LEFTIF; HISTORY wave 6's N_VAC
encoding; DRIFT the wave-2 grades loaded and agreeing; DRIFT 174/175; nine GROUNDs (window_read agreement over 18
rows; the nine cells; HISTORY window_given; N_VAC split; W2 on a harvested pair; the vacuum pathways equal
`vacuum.GRADES`; the compact-window boundary; seat's grade in three states; the D25 binder) and three GROUND CONTROLs
(the READ-window scale control; the symmetric-extension control; seat's grade moving); TEST T-L. Lines whose name begins
"CONTROL": 23 → 26 (the three GROUND CONTROLs are counted under GROUND). STRUCTURAL 12 → 14.

**Recorded, not repaired (cosmetic):** one check prints "HISTORY HISTORY wave 6's N_VAC encoding ..." — the label of the
reading already begins with HISTORY and the loop prefixes it again. The check's content is unaffected.

**Sources.** No outside source was read at this stage; every outside reading is the wave-2 instruments', with its route
recorded there (section 9 lists them as this file uses them). No host refused a request.

## 0 (wave 6). Wave-6 work: V4-0 and V4-1 applied, H-SEAT-S5 encoded — kept as history

Wave 6 (F-combine) is kept verbatim below: its status lines, its "The answer, first" and its section 0. Where wave 7 (D68 wave 2) moved a line, section 0 above says which and why; the text here is history, not a current grade.

### Wave 6's status lines, kept verbatim

**Status: a docket work item, wave 6 (2026-10-03, F-combine).** This stage resolves every item of the third pair of
re-verifications, V4-0 (AGAINST M) and V4-1 (FOR M), in `wave1/MRULINGS-RESULT.json` key `result.verify`, whose site is
`combine.py` or this file, and carries into the screen what F-alone graded in `measure.py` and A3: the named hypothesis
**H-SEAT-ROUTES** and the board's supply-from-the-seat route **S5/D25** (H-SEAT-S5). Wave 5 (M-combine) applied M's
rulings (`M-RULINGS-2026-10-03.md`, verbatim in CHARTER.md); its answer and section 0 are kept below as history.
**Nothing here is seated.** The instrument is `combine.py`, beside this file.

`PYTHONDONTWRITEBYTECODE=1 python3 combine.py --selftest` runs **102 counted checks and passes all 102** in
1,298 s, with the report run sharing the machine (z3, numpy, sympy; four worker processes; wave 5: about 350 s alone). 23 of the checks are controls. **12 items cannot
fail and are printed STRUCTURAL, not counted:**

- the engine's premise-consistency of supports;
- three ground values: the D-CTC under C1, a state-independent unitary in `w2_ancilla_flow`, and the Bob-first row of
  `drift_ordering`;
- the INDEPENDENT classes, which carry no test by definition;
- the COVERAGE partition identity (7,903 + 288 = 8,191);
- O-SEAT's survival in every consistent variant (now: removed or not-bound in none, OPEN via N_S5 in every one), and
  the O-SEAT encodings: **H-SEAT-S5** (OPEN via N_S5) and **H-SEAT-ROUTES** (LEFT) in the board-alone variant and under
  SHAPE, the H-SEAT-S12 alternative, and wave 4's DEF-MATTER under the O-SEAT atom. These cannot fail: B-S10 and B-S13
  are bare refusals, B-S5 admits S5 only through the OPEN pathway N_S5, and no commitment names a supply;
- **new in wave 6 (V4-0 #2)**, clash (d) under M's ruling (SHAPE ∧ B-RECV SAT, INFOS ∧ B-RECV UNSAT). Wave 5 counted
  it as CONTENT, but it is the conjunction of two queries already counted (the SHAPE vacuity check and INFOS's clash).

*Wave 5 first said:* "97 counted checks and passes all 97 in about 350 s ... Twenty of the checks are controls. Ten
items cannot fail". *Wave 4:* 90; *wave 3:* 85; *wave 2:* 65; *wave 1:* 80.

`combine.py` imports what it uses and copies nothing: `settle.py`, `frame.py`, `measure.py`, `geometry.py` (the four
work items, as repaired by R3-alone, M-apply and F-alone); `../massform.py` and `../stockgate.py` through
`measure.seat_supply` / `measure.seat_route_s5`; `nlcontrol.py`, `corridors.py`, `nosig.py` through them;
`../transit.py`, `../emtension.py`, and `../LEDGER.md` (rows S5, S10, S12, S13, D23 and D25 read, never written). It
writes nothing outside `docket68/` except output paths the caller names. It compares itself with the A-reports' JSON
grades. A3's H-INFO-SHAPE grade is not in A3's JSON, so it is read from `measure.GRADES`, tagged with that source.

M's standing instruction, verbatim from the charter: *"Remember that some of the hypothesies lined up for docket 68
may turn out, after initial testing, to work better in combination."* M's hypotheses are carried as hypotheses. Each
grade says what a combination does, not whether it is true.


### Wave 6's "The answer, first", kept verbatim


**Member-attributed removals (what the hypotheses themselves remove) number at most ONE in any consistent variant,
counted inside one consistent premise set (an "account"). It is always O-BITS:** 2,592 variants at 1 ly, N = 7,
and 864 of the 1,152 consistent W2 variants at 1 AU, N = 7. Wave 6 moved none of these figures: S5 enters
the screen as an OPEN pathway, and OPEN pathways are held false whenever supports and accounts are computed. There are
two ways it happens.

**1. By H-SETTLE W2 × H-FRAME** (clause 1, or clause 2b's cosmic clock). This is a JOINT result: neither member
removes O-BITS alone. It has **two supports**:

- **Support 1: REMOVED-IF {W2, F1; N_EPS}.** R_W2 = {ε > ε_any(L, N), H-C2 with its no-branch rule, H-FRAME3b ⇐ F1,
  H-COHERE, H-NLCONTROL-FORM, H-BORN-AT-BOB, H-BLOCK}: nlcontrol's form, every pair count a **floor**, reliable
  transfer block-coded. Its window W_W2 is computed from the NAMED-NOT-READ Weinberg-family value. At **1 ly, N = 7**
  and **1 AU, N = 10⁶** it is open, so support 1 is **admissible given W_W2 (flagged, not settled)**; a bound 655× (A)
  / 328× (B) tighter would close it at 1 ly, 7.16× / 3.58× at 1 AU, N = 10⁶ (context). At **1 AU, N = 7 and 10³** the
  computed window is empty, so support 1 is **OPEN via N_WREAD**, not LEFT; with H-12 (N_H12W) it is REMOVED-IF.
- **Support 2: REMOVED-IF {W2, F1; N_W2ANC}**, the computed **zero-error** ancilla member (no H-BLOCK, no
  H-NLCONTROL-FORM): χ = log₂d − 1 bits per pair, so **2/(log₂d − 1) pairs per teleported qubit: 1, 2/3, 1/2** at
  d = 8, 16, 32, with no positive floor in the computed range. Its window is **unevaluated** (no READ bound maps onto
  its field), and "not excluded" is not evidence. The field it needs is ‖H‖ ≥ max‖H‖T · c/L, max‖H‖T 1.43–1.56 across
  the members (2.87e-3 to 3.12e-3 s⁻¹ at 1 AU); IF H-MAP-W2 held (adopted nowhere) that is 120–131× ε_max (A) and
  240–261× (B) at 1 AU.

**2. By H-FRAME clause 2b alone**, through a CTC at Bob: O-BITS **REMOVED-IF {F2b; N_DCTC}**, at every distance, with
**O-LOOP reintroduced**; 1 pair per teleported qubit for the four-axis construction, the route ≤ 1 with its minimum
OPEN (BHW 0811.1209v2 p.4). A CTC is not shown to exist.

**NOT-BOUND-IF (not removals).** Under H-IT as an information layer (ITB + N_QTOPO, or ITB + R-INDEX + N_MEASPHYS),
the theorems behind O-MAKE-TOPO, O-HOLD's geometric form and the corridor form of O-LOOP do not bind; what such a
corridor costs is OPEN (N_ILFREE). Five-way, at most 2. **Removed with no member:** corridor O-LOOP by exact FRW
{N_CORR, N_FRW} (only in accounts without N_QTOPO); signal O-LOOP by N_SIGKEY.

**O-SEAT, "supply at the seat"** (O-MATTER relocated by M's ruling, item 5: *"Yes, from the seat"*), **graded under
each seat-route reading**, every consistent variant checked in both screened cells (`seat_route_census`):

| seat-route reading | the routes that could supply the seat | O-SEAT | variants (1 ly, N = 7 / 1 AU, N = 7) |
|---|---|---|---|
| **H-SEAT-S5** — the board's supply-from-the-seat route, the fair reading of *"Yes, from the seat"*; **the grade adopted** (F-alone, A3, `measure.GRADES`) | S10, S13 and **S5**, reconstruction from destination stock (LEDGER S5 OPEN; `massform.RECONSTRUCTION_SURVIVES` True = NOT REFUSED by M's mechanism), shown only if the **D25** stock gate holds (LEDGER D25 OPEN, unchecked at every destination) | **OPEN via N_S5** — removed only if S5's supply is shown and the D25 gate holds; neither is | **5,759 of 5,759 / 1,152 of 1,152** |
| **H-SEAT-ROUTES** — named: supply restricted to M's two named tests (the record's carrying, not M's words) | S10 (REFUSED as a supply, six readings) and S13 (forms no baryons, C3 under H-C3) | **LEFT** | **5,759 of 5,759 / 1,152 of 1,152** |
| H-SEAT-S12 — adopted nowhere | the pair route S12 (OPEN; floor 1.2567e19 J for 70 kg, its energy itself at the seat) | OPEN via N_S12 | board-alone variant (STRUCTURAL) |

Under **every** reading O-SEAT is removed or not-bound in **no** consistent variant and no member opens or removes it:
it stays an obstruction until the seat's supply is shown, and nothing removes it by assertion. Wave 5 first said
"O-SEAT ... is **LEFT**" in every variant, with the {S10, S13} restriction unnamed (V4-0 #4, V4-1 #1). What S5 would
cost, every figure imported (`measure.seat_route_s5`): the 70 kg payload needs **749.1 kg of CI chondrite or 1.338e5 kg
of stellar photosphere** in the arrival aperture (P binding, `stockgate.feedstock_kg`); S5's price per reconstruction is
**not re-derivable** (LEDGER S5; DOCKET 56's instrument owed); D23 binds S5's **channel** (O-BITS: fabricator, survey and
receiver reach the destination at ≤ c first), not its substance. S13 is not a supply because it **forms no baryons**
(C3, under H-C3: exact), so every baryon must already be at the seat; the mass share already there is **about 0.998 at
first order** (1 − 3.010e-6 − 1.716e-3, H-LINEAR) — an estimate, not a bound; as a bound it is OPEN. *Wave 5 first
said* "≥ 0.998 of the payload must already be at the seat" (V4-0 #3).

**The other survivor:** O-MAKE in its distribution form, OPEN via N_VAC only.

**Clash (d) under M's ruling.** M ruled on 2026-10-03, items 1 and 5: *"Teleportation carries no physical substance,
but does carry information (non physical properties/bounds that give shape to the geometry at the seat)"*. Read as
H-INFO-SHAPE and encoded as C-SHAPE (SHAPE ⇒ RECV, measure.py's H-SHAPE-ENCODING), it is consistent with B-RECV in every
variant and enters no clash core. **The dissolution is M's ruling, encoded; z3 shows only that the encoding is
consistent** (RECV is already forced by the board), so that check is STRUCTURAL (V4-0 #2). The substance question is
relocated to O-SEAT, graded above. H-INFO-SHAPE removes nothing (difference census: inert; the OPEN on O-SEAT is the
board's S5 pathway, not SHAPE's). **H-INFO-S is kept as the alternative reading**; its clash with B-RECV stands in all
2,048 of its variants and is history.

**M's rulings 2, 3 and 6, and the calibration, are sited in signed.py, measure.py, Q1s and A3, not in the screen**
(F-alone resolved V4-0 #5–#8 and V4-1 #2–#4 there; section 0 lists each). As this file carries them: the default
calibration MASS/BINDING centres an element on **one nuclide** (**H-NUCLIDE-GROUND**, AME2020: "nuclide Fe-56"); the
periodic table's reading, the **isotope-averaged standard atomic weight**, is carried as the alternative **PT-AVERAGE**
(H-PT-WEIGHT; CIAAW 2024 as DOCKET 67's raw audit read it, D67-RAW-READ; the standard atomic weights are
**NAMED-NOT-READ at source** — ciaaw.org and iupac.qmul.ac.uk answered 403), and no verdict moves on the choice. The
printed **B** is the **H-MASS-CELLS shortfall** (nuclear + electronic, PDG m_n; DERIVED-FROM-READ), 492260.3223 keV for
Fe-56, with **AME's own convention, 492259.9506 keV**, beside it (+371.8 eV = Z·I(H) + 30 × 0.6074 eV, an identity).
The u derived from AME differs from CODATA 2018 by **+0.875 eV against a rounding budget of 0.5055 eV**; the 0.37 eV
that rounding does not explain is now an **edition difference, computed** (CODATA 2022 READ, arXiv:2409.03787v1: −0.427
eV, inside the budget). The two weightings are **separated conditionally: if BFL convex linearity on FinProb binds The
Method (H-BFL-BINDS), only signed w survives**; whether it binds is M's, and **both stay carried, as M ruled**.
**POPULATE-AXES** as a calibration is **not implemented: OPEN** (no rule turns an axis into a ground p0). H+ is labelled
"state Shannon, ground signed". **None of this moves a screen grade, and the reason is computed:** every bit count the
screen uses is taken over non-negative probabilities, where Re H = H by definition (nlcontrol's capacity, the Holevo χ of
the ancilla member and of the D-CTC, log₂ 976), and no board holding or commitment names a weighting, a branch or a
calibration.

*Wave 5's form of this section is kept verbatim as history at the head of wave 5's section 0, below.*


### Wave 6's section 0, kept verbatim

#### 0. Wave-6 work: every item of V4-0 and V4-1, applied or answered

The third pair of re-verifications (`wave1/MRULINGS-RESULT.json`, key `result.verify`; reports V4-0.json and V4-1.json
in the scratchpad) found **no grade moved by the screen**, but one fair reading not taken (S5/D25, V4-1 #1, which moves
O-SEAT's grade), several labels stronger or weaker than the computation, and one double count here. F-alone resolved
the items sited in `signed.py`, `measure.py`, A3 and Q1s and named the combine halves for this stage. Every item of both
reports is listed below with what was done. Items are cited **1-based** ("problem n" is the n-th entry). Wave 5's section
0 follows unchanged as history; wave 5's forms elsewhere are marked *wave 5 first said*.

##### V4-0 (AGAINST M, overstatement) — unresolved items

| # | item | resolution |
|---|---|---|
| 1 | Whether S5 counts as the seat's supply under H-INFO-SHAPE was not computed; by the S12 analogy O-SEAT would read OPEN via N_S5 | **Computed.** S5SUP enters DEF-SEAT; B-S5 admits it only through the OPEN pathway N_S5 (D25 gate holds and S5's supply is shown). O-SEAT reads **OPEN via N_S5 in 5,759 of 5,759 consistent variants at 1 ly and 1,152 of 1,152 at 1 AU**; given **H-SEAT-ROUTES** (named) it is LEFT in the same counts. CONTROLS: refusing S5 (`RECONSTRUCTION_SURVIVES` read False) closes the pathway (LEFT); the D25 gate failing leaves no route. |
| 2 | The 0.37 eV of u against CODATA 2018 that rounding does not explain is OPEN; a later CODATA edition is a candidate, not READ | **Answered (F-alone, signed.py / Q1s):** CODATA 2022 READ at source (arXiv:2409.03787v1, Table XXXIII); the budget is computed (0.5055 eV); against CODATA 2022 the difference is −0.427 eV (inside), so the 0.37 eV is an edition difference, computed. Not sited in the screen; no grade depends on it. |
| 3 | S13's finite nucleon response is OPEN, so the ~0.998 share already at the seat is not bounded | **Applied here** (B-S13 text, "The answer, first", findings 5) and by F-alone in measure.py and A3: the counted fact is exact — **S13 forms no baryons** (C3, under H-C3), so every baryon must already be at the seat; **~0.998 is a first-order estimate (H-LINEAR), not a bound; as a bound it is OPEN.** A new GROUND recomputes 1 − 3.010e-6 − 1.716e-3 = 0.99828 and labels it an estimate. |
| 4 | Whether BFL convex linearity binds The Method (separating the weightings) is M's | **Answered:** stays M's. Carried as **H-BFL-BINDS** (F-alone, signed.py § (8), Q1s § 9): separated conditionally if it binds; **both weightings stay carried, as M ruled.** No screen commitment names a weighting. |
| 5 | V4-0 read no external source; nothing committed | **This stage:** no external source read, no 403 met (F-alone met 403s at ciaaw.org, iupac.qmul.ac.uk and physics.nist.gov and READ CODATA 2022). LEDGER rows S5, D23 and D25 READ here through `board_flags` / `measure.ledger_row`. Nothing committed, pushed, stashed, reset or checked out. |

##### V4-0 (AGAINST M) — problems

| # | site | resolution |
|---|---|---|
| 1 | measure.py (viii) z3 checks counted though fixed by the encoding | **F-alone (measure.py):** printed STRUCTURAL; dissolution credited to M's ruling under H-SHAPE-ENCODING. Here the same content was already STRUCTURAL (O-SEAT's survival); see #2 for combine's one counted instance. |
| 2 | combine.py:1285-1286 and :2635, "CONTENT clash (d) under M's ruling", counted: a double count of the SHAPE vacuity query and INFOS's clash, a vacuity query labelled content | **Applied.** Removed from the count and printed **STRUCTURAL** ("clash (d) under M's ruling ... wave 5 counted it as CONTENT"), with the statement that the dissolution is M's ruling under C-SHAPE, RECV already forced by the board (`board_alone_forces_recv`); the informative half is the INFOS-without-B-RECV CONTROL, still counted. Counted checks 97 → 96 on this item alone. |
| 3 | "at least 0.998 of the payload must already be at the seat" is a bound drawn from an estimate (combine.py:549 B-S13 text among the sites) | **Applied** (B-S13 ground text; "The answer, first"; section 3; findings 5): exact — S13 forms no baryons; ~0.998 at first order (H-LINEAR), an estimate; as a bound OPEN. No counted check here treated it as a bound (measure.py's did; F-alone removed it). |
| 4 | combine.py DEF-SEAT (O-SEAT removed iff S10SUP or S13SUP) rests on an unnamed restriction; S5 printed uncredited; "LEFT in every variant" depends on it | **Applied.** **H-SEAT-ROUTES** named (DEF-SEAT under mutate `seat-routes`); **H-SEAT-S5** computed in the screen itself (S5SUP, B-S5, N_S5) as F-alone graded it. The adopted grade is **OPEN** (F-alone, A3); **LEFT given H-SEAT-ROUTES**, computed over every consistent variant. B's survivor sentence restated (section 3, findings 5). |
| 5 | Calibration granted by assertion; AME2020 nuclide masses are not the periodic table; H-NUCLIDE unnamed; two sign sources unnamed | **F-alone (signed.py, Q1s § 10):** H-NUCLIDE-GROUND named; "nuclide Fe-56"; the two sign sources (S-1 signed ground, S-2 signed deviation) named and checked; the periodic table's isotope mean carried as PT-AVERAGE. Carried in "The answer, first". Not sited in the screen. |
| 6 | "+0.875 eV, within PDG's 1 eV rounding" with a 2 eV tolerance | **F-alone (signed.py):** +0.875 eV against a computed 0.5055 eV budget, 0.370 eV outside; tolerance replaced; CODATA 2022 READ, the remainder an edition difference. Carried in "The answer, first". |
| 7 | signed.py: Fe-56 B-vs-AME identity and the proton's zero binding counted | **F-alone:** both printed STRUCTURAL. Not sited here. |
| 8 | "nothing computed here separates them" understates; the weightings are separated conditionally | **F-alone:** "separated conditionally under H-BFL-BINDS"; both stay carried. B's wave-5 text did not claim either way; "The answer, first" now states the conditional separation. |

##### V4-1 (FOR M, understatement) — unresolved items

| # | item | resolution |
|---|---|---|
| 1 | GROUND-CONFIG Fe+1 rests on H-ISOELECTRONIC; the NIST Fe II ground 3d⁶4s would give 1.149e-2 (~4.2×) | **F-alone (signed.py):** sensitivity computed, 1.1495e-2 (×4.17); NIST NAMED-NOT-READ (403); not adopted. Not sited in the screen (no commitment names a calibration). |
| 2 | O-SEAT under S5/D25 computed only as a cell assignment; combine's z3 screen not re-run with an S5 atom, so the variant counts under that reading are OPEN | **Computed.** The screen was re-run with S5SUP and N_S5: **5,759 / 5,759** (1 ly) and **1,152 / 1,152** (1 AU) read OPEN via N_S5, and H-SEAT-ROUTES gives LEFT in **5,759** and **1,152**, each variant checked (RESULT check "O-SEAT under each seat-route reading"). The drift guard tells the two readings apart: under H-SEAT-ROUTES its one unexplained row is exactly (A3, H-INFO-SHAPE, O-SEAT) (CONTENT check). |
| 3 | "H+ (the Shannon case)" is loose: the reference is signed | **F-alone:** relabelled "state Shannon, ground signed"; first label kept as history. Not sited here. |
| 4 | No source READ; nothing committed | As V4-0 unresolved 5. |

##### V4-1 (FOR M) — problems

| # | site | resolution |
|---|---|---|
| 1 | O-SEAT tested only against S10 and S13; S5/D25 excluded; B-combine E-SEAT reads "S5 ... needs the stock already at the seat (D23), so it is not a supply", inverting "Yes, from the seat" and citing D23 for D25; A3's "exactly as M's ruling states" (**moves the grade**) | **Applied.** The fair reading is taken: O-SEAT **OPEN**, REMOVED-IF {S5 reconstruction from destination stock shown, D25 stock gate holding}, S5's price not re-derivable, D25 OPEN — never LEFT by an unnamed choice. The S10/S13-only test is the **named** hypothesis H-SEAT-ROUTES, computed (LEFT). **E-SEAT corrected** (section 8): the restriction is "excluded by choice (H-SEAT-ROUTES)", the stock condition is **D25**, and D23 binds S5's channel (O-BITS), not its substance; wave 5's text kept as history. B-RECV's ground text corrected the same way. The attribution to M's words is withdrawn here as F-alone withdrew it in A3. |
| 2 | One nuclide stands for the element (H-NUCLIDE-GROUND unnamed); the periodic table's standard atomic weight (stock.ATOMIC_MASS Fe 55.845) is used elsewhere | **F-alone:** H-NUCLIDE-GROUND named; PT-AVERAGE carried (A-bar 55.90993, computed A_r 55.84514 against CIAAW 2024 55.845(2), D67-RAW-READ); stock.ATOMIC_MASS's status given (uncited, NAMED-NOT-READ). No verdict moves. Carried in "The answer, first". |
| 3 | The printed B is not AME2020's binding energy | **F-alone:** labelled the H-MASS-CELLS shortfall (DERIVED-FROM-READ), AME's convention 492259.9506 keV beside it (+371.8 eV). Carried in "The answer, first". |
| 4 | POPULATE-AXES not carried and in no open list | **F-alone:** listed OPEN with its reason; `signed.calibrate` refuses it; the charter line completed by an appended note. Listed in section 12 here. |

##### The task's own items (F-combine)

| item | where |
|---|---|
| encode H-SEAT-ROUTES and the S5/D25 route as F-alone graded it | `combine.py`: OPEN_NAMED **N_S5**, PHYS **S5SUP**, board **B-S5**, **DEF-SEAT** with S5SUP (mutate `seat-routes` = H-SEAT-ROUTES), mutations `S5-refused` and `seat-S5-asserted`; `seat_route_census`; drift rule **Z6**; GROUND "S5/D25 as encoded"; `board_flags` reads D23 and D25 |
| the counted checks the verifiers named STRUCTURAL become STRUCTURAL | V4-0 #2: clash (d) → STRUCTURAL. (V4-0 #1 and #7 are measure.py's and signed.py's, done by F-alone.) |
| re-run the screen and selftest | `--selftest` 102/102 (23 controls, 12 STRUCTURAL); `--json`, `--table` re-run; section 6 regenerated; B-combine.json regenerated from the run |
| restate the answer, member-attributed first, with O-SEAT's grade under each seat-route reading | "The answer, first" |

**Counted checks, 97 → 102.** One left the count: "CONTENT clash (d) under M's ruling" (V4-0 #2, now STRUCTURAL).
Six are new:

- two CONTROLS: S5 refused (`RECONSTRUCTION_SURVIVES` read False) gives LEFT, so the OPEN is carried by B-S5's pathway;
  the D25 gate failing (N_S5 false) leaves O-SEAT unremovable under SHAPE;
- one CONTROL: the mutated encoding `seat-S5-asserted` (SHAPE supplies S5 with no pathway: removal by assertion) is
  caught by the drift guard against A3's OPEN;
- one CONTENT: the named alternative H-SEAT-ROUTES disagrees with the A-reports on exactly one row, (A3, H-INFO-SHAPE,
  O-SEAT);
- one RESULT: O-SEAT under each seat-route reading over every consistent variant, both cells;
- one GROUND: S5/D25 as encoded (LEDGER S5 and D25 OPEN; RECONSTRUCTION_SURVIVES reduces to CARRIES_SUBSTANCE False;
  D25 feedstock = 70 × kg per kg; measure's H-SEAT-S5 screen; the 0.99828 first-order share, labelled an estimate).

The two refusal CONTROLS (B-S10 dropped, B-S13 dropped) now hold the OPEN pathways false, and also check that the base
screen refuses the same query; without that, N_S5 alone would have made them pass. Controls 20 → 23;
STRUCTURAL items 10 → 12.

**Drift rule Z6 (new).** O-SEAT OPEN via N_S5 only — the board's own route, open with no member present — reads
{N, OPEN}: an A-report that grades O-MATTER "LEAVES" (P10) says the graded hypothesis does not remove it, and A3's
H-INFO-SHAPE row grades O-SEAT's own status (OPEN). Both describe the same z3 state. A report reading R or NB still
disagrees, the H-SEAT-ROUTES LEFT ({N}) disagrees with A3's OPEN (the CONTENT check above), and the removal-by-assertion
mutation is caught. Z2 (OPEN via N_VAC only → N) is unchanged. **Drift: 172 of 173 agree, and the one disagreement is
A2's vocabulary row, explained as before.** F-alone's probe needed an in-memory EXPLAINED entry for (A3, SHAPE, O-SEAT);
with the S5 route encoded none is needed, and `EXPLAINED` is unchanged.


## 0 (wave 5). Wave-5 work: M's rulings applied in the screen, and the three V3 residuals — kept as history

Wave 5 (M-combine) is kept verbatim below. Its O-SEAT grade ("LEFT" in every variant, the {S10, S13} restriction unnamed), its E-SEAT reason ("S5 ... needs the stock already at the seat (D23), so it is not a supply"), its "≥ 0.998 must already be at the seat" and its counted "CONTENT clash (d)" check are superseded by wave 6 (section 0 above); they are history, not current grades.

### Wave 5's status lines, kept verbatim

`PYTHONDONTWRITEBYTECODE=1 python3 combine.py --selftest` runs **97 counted checks and passes all 97** in about 350 s
(z3, numpy, sympy; four worker processes). Twenty of the checks are controls. **Ten items cannot fail and are printed
STRUCTURAL, not counted:**

- the engine's premise-consistency of supports;
- three ground values: the D-CTC under C1, a state-independent unitary in `w2_ancilla_flow`, and the Bob-first row of
  `drift_ordering`;
- the INDEPENDENT classes, which carry no test by definition;
- the COVERAGE partition identity (7,903 + 288 = 8,191);
- **new in wave 5**, O-SEAT's survival in every consistent variant, and the two O-SEAT encoding comparisons (the
  H-SEAT-S12 alternative, and wave 4's DEF-MATTER under the O-SEAT atom). These cannot fail because B-S10 and B-S13 are
  bare refusals and no commitment names a supply. *Wave 4 counted the analogous O-MATTER survivor check*, which the bare
  B-RECV made equally unfailable; it is now STRUCTURAL.

*Wave 4 first said:* "90 counted checks and passes all 90 ... Eighteen of the checks are controls. Six items cannot
fail". *Wave 3:* 85; *wave 2:* 65; *wave 1:* 80.

### Wave 5's "The answer, first", kept verbatim

**Member-attributed removals (what the hypotheses themselves remove) number at most ONE in any consistent variant,
counted inside one consistent premise set (an "account"). It is always O-BITS:** 2,592 variants at 1 ly, N = 7, and 864
of the 1,152 consistent W2 variants at 1 AU, N = 7 (the re-screen with H-INFO-SHAPE; *wave 4 first said* 1,728, and
576 of 768, over 6,143 variants). There are two ways it happens.

**1. By H-SETTLE W2 × H-FRAME** (clause 1, or clause 2b's cosmic clock). This is a JOINT result: neither member
removes O-BITS alone. It has **two supports**:

- **Support 1: REMOVED-IF {W2, F1; N_EPS}.** R_W2 = {ε > ε_any(L, N), H-C2 with its no-branch rule, H-FRAME3b ⇐ F1,
  H-COHERE, H-NLCONTROL-FORM, H-BORN-AT-BOB, H-BLOCK}. This is nlcontrol's form: every pair count is a **floor**, and
  reliable transfer is block-coded. Its window W_W2 is computed from the NAMED-NOT-READ Weinberg-family value:
  - at **1 ly, N = 7** and **1 AU, N = 10⁶** the window is open, so support 1 is **admissible given W_W2 (flagged, not
    settled)**. Majumder and Walsworth are unread; Bollinger 1989 and Chupp-Hoare 1990 are OPEN and were never
    checked. A bound 655× (reading A) / 328× (B) tighter than the unread figure would close it at 1 ly, and 7.16× /
    3.58× tighter at 1 AU, N = 10⁶ (context, not evidence; V3 problem 3, against M);
  - at **1 AU, N = 7 and N = 10³** the window computed from that value is empty, so support 1 is **OPEN via N_WREAD**,
    not LEFT;
  - with H-12 (N_H12W, no READ source), support 1 is REMOVED-IF.
- **Support 2: REMOVED-IF {W2, F1; N_W2ANC}.** R_W2′ = {H-C2, H-FRAME3b ⇐ F1, H-COHERE, H-BORN-AT-BOB, H-EXTEND,
  H-FIELD-W2}. This is the computed **zero-error** ancilla member, with neither H-BLOCK nor H-NLCONTROL-FORM. It carries
  χ = log₂d − 1 bits per pair, so it needs **2/(log₂d − 1) pairs per teleported qubit: 1, 2/3 and 1/2** at d = 8, 16,
  32. The class has no positive floor in the computed range. Its window is **unevaluated**: no READ bound maps onto its
  field. It holds in both cells only because nothing bounds the field, and "not excluded" is not evidence. The other
  direction, per member (V3 problem 1): the field it needs is ‖H‖ ≥ max‖H‖T · c/L, where max‖H‖T is 1.465 for the
  four-axis member (4.64e-8 s⁻¹ at 1 ly, **2.94e-3 s⁻¹ at 1 AU**) and spans 1.43–1.56 across the computed members
  (2.87e-3 to 3.12e-3 s⁻¹ at 1 AU). IF the unread precession bound were read onto this field (H-MAP-W2, adopted
  nowhere), that would sit **120–131× above ε_max under reading A and 240–261× under reading B** at 1 AU (123× / 246×
  for the four-axis member). No verdict moves.

**2. By H-FRAME clause 2b alone**, through a CTC at Bob: O-BITS **REMOVED-IF {F2b; N_DCTC}**, at every distance, with
**O-LOOP reintroduced**. The D-CTC carries 2.000000 bits per pair over four axes, zero-error, so it needs 1 pair per
teleported qubit **for that construction only**. The route needs ≤ 1, and its minimum is OPEN (BHW 0811.1209v2 p.4).
A CTC is not shown to exist.

**NOT-BOUND-IF (not removals).** Under H-IT as an information layer (ITB + N_QTOPO, or ITB + R-INDEX + N_MEASPHYS),
the theorems behind O-MAKE-TOPO, O-HOLD's geometric form and the corridor form of O-LOOP do not bind a non-geometric
corridor. What such a corridor costs is OPEN (N_ILFREE). In five-way terms that is at most 2.

**Removed with no member** (by the geometry, the board or a premise):

- corridor O-LOOP, by exact FRW {N_CORR, N_FRW}, only in accounts without N_QTOPO;
- signal O-LOOP, by N_SIGKEY.

**Survivors of every consistent variant:**

- **O-SEAT, "supply at the seat"**, which replaces O-MATTER by M's ruling (item 5: *"Yes, from the seat"*). It is
  **LEFT**. S10 is REFUSED as a supply on all six readings. S13 is OPEN and priced, but it forms no baryons: it
  restores 3.010e-6 (electrons) + ~1.716e-3 (nucleons, first order) of the payload to templates already there, so
  ≥ 0.998 of the payload must already be at the seat. Both refusals rest on H-C3.
- **O-MAKE in its distribution form**, OPEN via N_VAC only.

**Clash (d) under M's ruling.** M ruled on 2026-10-03, items 1 and 5: *"Teleportation carries no physical substance,
but does carry information (non physical properties/bounds that give shape to the geometry at the seat)"*. Read as
H-INFO-SHAPE, this is **consistent with B-RECV in every variant**, and it enters no clash core. The clash is
**dissolved by relocation, not removed by assertion**: the substance question moves to O-SEAT, which stays an
obstruction until the seat's supply is shown. H-INFO-SHAPE removes nothing (A3: LEAVES-ALL; difference census: inert).
H-INFO-S is **kept as the alternative reading**. Its clash with B-RECV stands in all 2,048 of its variants and is
recorded as history (*wave 4 first said* "clash (d), M's to rule").

**Q-1s (signed / complex entropy) moves no grade here, and the reason is computed, not declared.** Every bit count the
screen uses is taken over non-negative probabilities, where Re H = H by definition: nlcontrol's capacity, the Holevo χ
of the ancilla member and of the D-CTC, and log₂ 976. No board holding or commitment names the measure's functional
form. H-INFO's necessity reading is inert (difference census: 0 of 2,048 variants change). M's rulings 2, 3 and 6 (the
weightings, the inverses and reflections, the ground-state calibration) are applied in signed.py and measure.py by
M-apply. The screen encodes no obstruction that turns on them.

*Wave 4's form of this section is kept verbatim as history at the head of wave 4's section 0, below.*

### Wave 5's section 0, kept verbatim

M answered the open questions on 2026-10-03 (`M-RULINGS-2026-10-03.md`, carried verbatim into CHARTER.md by M-apply).
These are **rulings**, and they are applied as M worded them. M-apply graded H-INFO-SHAPE and O-SEAT in A3 and
`measure.py`. This stage re-screened every combination under them and resolved the three V3 residuals
(`wave1/REPAIR3-RESULT.json`, key `result.v`) whose sites are in `combine.py` and this file. Wave 4's section 0 follows
unchanged as history; wave 4's forms elsewhere are marked *wave 4 first said*.

**Numbering (V3 problem 2).** In this file, outside the history tables, V2-0, V2-1 and V3 items are cited **1-based**:
"problem n" is the n-th entry, which is JSON index n − 1. M-apply stated the same convention in A1, A2, A3 and Q1s, and
`combine.py`'s comments were already 1-based. **Wave 4's section-0 tables print the JSON index** (0-based) in their "#"
column and in their U labels. Each of those rows also carries its site text, and that text is the reference to use. To
convert, add 1: wave 4's "1:" under *V2-1 — problems* is V2-1 problem 2, the two supports.

#### M's rulings, as screened

| ruling (verbatim in CHARTER.md) | what this stage did | computed result |
|---|---|---|
| **1 and 5.** Clash (d), H-INFO-S against B-RECV. M: *"Teleportation carries no physical substance, but does carry information (non physical properties/bounds that give shape to the geometry at the seat)"*; asked whether the substance is supplied by the seat itself, *"Yes, from the seat"* | **H-INFO-SHAPE added as a fourth H-INFO option (`SHAPE`)**, screened in every combination beside INFO and INFOS. Its one commitment is C-SHAPE (SHAPE ⇒ RECV, measure.py's H-SHAPE-ENCODING). **INFOS is kept as the alternative reading.** Its clash with B-RECV is recorded as history: "M ruled 2026-10-03". | SHAPE ∧ B-RECV is **SAT**, and INFOS ∧ B-RECV stays **UNSAT**. CONTROL: drop B-RECV and INFOS becomes consistent. SHAPE enters **no** clash core. The difference census finds SHAPE **inert**: its commitment is already the board's. Variants: (4·4·4·4·2·2·2 − 1)·4 + 3 = **8,191** (wave 4: 6,143). The clash is **dissolved by relocation, not removed by assertion**. |
| **5.** The matter obstruction becomes **supply at the seat** | **O-MATTER is replaced by O-SEAT** in every variant (H-SEAT-GLOBAL: M's ruling concerns the obstruction itself, not one reading). DEF-SEAT: O-SEAT is removed iff the seat's supply of the substance is shown, by S10 or S13. **B-S10**: S10 REFUSED as a supply (`massform.MECHANISM_VERDICT`, all six readings; LEDGER S10 READ). **B-S13**: S13 is OPEN and priced, but *"It forms no baryons (C3: the elements were already there)"* (LEDGER S13, READ; `massform.HELD_SEAT_ROUTE['forms baryons']` False). Both refusals rest on **H-C3**, which is named. Drift rule **P10**: an A-report's "O-MATTER" text is compared with O-SEAT. | O-SEAT is **LEFT in every consistent variant**. That cannot fail, because both refusals are bare, so it is printed **STRUCTURAL** and not counted. *Wave 4 counted the same check on O-MATTER, which was equally unfailable.* The content sits in two **CONTROLS**: dropping B-S10 frees O-SEAT, and so does dropping B-S13. **ALTERNATIVE H-SEAT-S12** (adopted nowhere): read the pair route S12 (OPEN, priced) as a supply and O-SEAT reads OPEN via N_S12. The energy that route needs, ≥ 1.2567e19 J for 70 kg, would itself have to be at the seat (D23). M-apply places S12 beside O-SEAT and does not credit it. No obstruction is removed by assertion. |
| 2, 3, 4, 6 (weightings, inverses and reflections, D67's held rows, the calibration of the origin) | Not sited in the screen. M-apply applied them in signed.py, measure.py, Q1s and A3. | No board holding or commitment of the screen names a weighting, a branch or a calibration. The Q-1s note in "The answer, first" still holds, so no grade moves. |

#### V3 residuals sited here (`REPAIR3-RESULT.json` `result.v.problems`, 1-based)

| V3 item (site) | resolution |
|---|---|
| **problem 1**: B-combine.md:48, :598, :880 and R3-combine.json printed "1.465 c/L, i.e. 4.5e-8 s⁻¹ at 1 ly, 2.9e-3 s⁻¹ at 1 AU, 120× ε_max". Those figures came from `w2_ancilla_flow_k(4, 2)` (max‖H‖T = 1.4306), not from 1.465 | **Applied.** `support2_members()` collects every computed support-2 member with its own max‖H‖T, and `support2_field_rows` gives one row per member, naming its construction, under **both** H-MAP-W2 readings. A new GROUND check recomputes needed ‖H‖ = max‖H‖T · c/L from independent constants. The computed members span max‖H‖T 1.43–1.56. The per-member figures are in the table after this one, and **no verdict moves**. |
| **problem 2**: one item-numbering convention | **Applied** (the note above). Current text is 1-based, wave 4's tables are marked 0-based, and every row cites its site. |
| **problem 3**: M's rule was applied in one direction only. A support-1 removal at a cell whose window is OPEN from the unread value was listed as settled | **Applied, as a flag and not a premise.** Every support naming N_EPS at an open-window cell now carries **"ADMISSIBLE GIVEN W_W2 (flagged, not settled)"**. Majumder and Walsworth are NAMED-NOT-READ; Bollinger 1989 and Chupp-Hoare 1990 are OPEN and were never checked. Support 2 carries "UNEVALUATED". The verdicts are unchanged: {W2, F1} is still **REMOVED-IF {W2, F1; N_EPS} [admissible given W_W2] \| {W2, F1; N_W2ANC} [unevaluated]** at 1 ly, N = 7 and at 1 AU, N = 10⁶ (checked). `settle.window_given` (imported) agrees with combine's z3 window (exact rationals) in all 12 (cell, reading) rows. Tightening that would close the window (context, not evidence): **655× (A) / 328× (B)** at 1 ly, N = 7; **7.16× / 3.58×** at 1 AU, N = 10⁶. AGAINST M, and it moves no grade. |

**Support 2's field figure per member (V3 problem 1).** Each member's figure uses that member's own max‖H‖T, and IF
H-MAP-W2 held (adopted nowhere) the figure is shown against both readings:

| member (construction) | max‖H‖T | needed ‖H‖ at 1 ly (s⁻¹) | needed ‖H‖ at 1 AU (s⁻¹) | IF H-MAP-W2: × ε_max at 1 AU, reading A / B |
|---|---|---|---|---|
| `w2_ancilla_flow` (four-axis member, d = 8) | 1.4654 | 4.643e-8 | 2.937e-3 | 123.0 / 246.0 |
| `w2_ancilla_flow_k(4, 2)` (k = 4, d = 8) | 1.4306 | 4.533e-8 | 2.867e-3 | 120.1 / 240.1 |
| `w2_ancilla_flow_k(8, 3)` (k = 8, d = 16) | 1.4843 | 4.703e-8 | 2.974e-3 | 124.6 / 249.2 |
| `w2_ancilla_flow_k(16, 4)` (k = 16, d = 32) | 1.5556 | 4.929e-8 | 3.118e-3 | 130.6 / 261.1 |

At 1 ly every member needs 0.0019–0.0021× ε_max (A) and 0.0038–0.0041× (B). The window is unevaluated and H-MAP-W2 is
adopted nowhere. *Wave 4 first said* "1.465 c/L, i.e. 4.5e-8 s⁻¹ at 1 ly, 2.9e-3 s⁻¹ at 1 AU, 120×". That paired the
four-axis member's 1.465 with k = 4's figures and gave one reading only.

#### V3's unresolved list, as it bears here

- **H-CORES-AS-SCREENED.** The clash cores are still not re-derived from the board holdings, which is unchanged. The
  re-screen re-enumerates them under SHAPE: the cores are C-ITE + C-W2 linearity, C-ITE + B-GISIN + C-F1/F2b, and
  C-INFOS + B-RECV. No new core appears.
- **No source was re-read this stage, and no 403 was met.** Every new figure is imported: LEDGER S10, S12 and S13 rows
  (READ through `measure.ledger_row` and `board_flags`), massform and `settle.window_given`.
- **The OPEN items stand** as both R3 reports carry them (section 12). The one change is clash (d), which M has ruled.

#### The task's own items (M-combine)

| item | where |
|---|---|
| re-screen with H-INFO-SHAPE; carry it as a reading | `SHAPE` in SUBREADINGS / LIT_NAMES, C-SHAPE; 8,191 variants; drift row for A3's H-INFO-SHAPE grade (P10); checks "CONTENT clash (d) under M's ruling", "RESULT clash census under SHAPE", "RESULT INFO, SHAPE, ZERO and NULL are UNTESTED-BY-SCREEN" |
| replace O-MATTER by O-SEAT, encoded from S13 / S10 as M-apply graded them; no obstruction removed by assertion | OBST / FIVE, DEF-SEAT, B-S10, B-S13 (H-C3 named); CONTROLS dropping each refusal; GROUND "O-SEAT as encoded"; H-SEAT-S12 alternative and wave 4's DEF-MATTER printed STRUCTURAL |
| keep INFO-S as the alternative, its clash recorded as history ("M ruled 2026-10-03") | SUBREADINGS["H-INFO"]["INFOS"], C-INFOS, B-RECV text, rule 2, the clash table, findings 5, section 12 |
| V3 residuals 1-3 | the table above: `support2_members` / `support2_field_rows` per member; the numbering note; the support flag `_window_flag` with the GROUND against `settle.window_given` |
| re-run the screen and selftest; restate the answer, member-attributed first | `--selftest` 97/97 (20 controls, 10 STRUCTURAL); `--json`, `--table` re-run (section 6 regenerated); "The answer, first" |

**Counted checks, 90 → 97.** Two of wave 4's checks left the count:

- "CONTROL without B-RECV, O-MATTER becomes removable" went with DEF-MATTER;
- "RESULT O-MATTER removed or not-bound in no consistent variant", whose O-SEAT form cannot fail, is now STRUCTURAL.

Nine checks are new:

- CONTENT: clash (d) under M's ruling;
- three CONTROLS: B-RECV dropped, so INFOS is consistent; B-S10 dropped, so O-SEAT is removable; B-S13 dropped, so
  O-SEAT is removable;
- two RESULTS: the clash census under SHAPE (8,191 = 5,759 + 2,432; INFOS 2,048; W2+ITE 512; SHAPE in no core), and
  the support-1 flag at 1 ly, N = 7 and 1 AU, N = 10⁶;
- three GROUNDS: O-SEAT as encoded, the support-2 field figure per member, and the window both ways.

The INFO/ZERO/NULL inertness check now includes SHAPE. Controls go 18 → 20 and STRUCTURAL items 6 → 10.

## 0 (wave 4). Wave-4 repair: every item in both re-verifications of REPAIR2, and what was done — kept as history

**Numbering in this wave-4 section (V3 problem 2):** the "#" column and the U labels print the **JSON index (0-based)**.
Everywhere else in this file the items are cited 1-based, so add 1 to convert (row "1:" under *V2-1 — problems* is V2-1
problem 2). Each row's site text is the unambiguous reference.

### Wave 4's "The answer, first", kept verbatim

*(wave 4)* The answer, first

**Member-attributed removals — what the hypotheses themselves remove — number at most ONE in any consistent variant,
counted inside one consistent premise set (an "account"), and it is always O-BITS** (1,728 variants at 1 ly, N = 7;
576 of the 768 consistent W2 variants at 1 AU, N = 7):

- **by H-SETTLE W2 × H-FRAME** (clause 1, or clause 2b's cosmic clock), a JOINT result (neither member removes it
  alone), with **two supports** (wave 4, V2-1 problem 2; A1 wave 4):
  1. **REMOVED-IF {W2, F1; N_EPS}** — R_W2 = {ε > ε_any(L, N), H-C2 with its no-branch rule, H-FRAME3b ⇐ F1, H-COHERE,
     H-NLCONTROL-FORM, H-BORN-AT-BOB, H-BLOCK}: nlcontrol's form, every pair count a **floor**, reliable transfer
     block-coded. Its window W_W2 = {H-MAP, H-TRANSFER, H-SPIN, H-DILUTION, the NAMED-NOT-READ values} is computed open
     at **1 ly, N = 7** and **1 AU, N = 10⁶**. At **1 AU, N = 7 and N = 10³** the window computed from the unread value
     is empty, so the exclusion is LEFT-IF W_W2 and, by M's rule, **OPEN via N_WREAD pending a READ of the
     Weinberg-family values (E-WIN), not LEFT**; with H-12 (N_H12W, no READ source) support 1 is REMOVED-IF there —
     H-12 replaces H-TRANSFER in an exclusion that rests on an unread value;
  2. **REMOVED-IF {W2, F1; N_W2ANC}** — R_W2′ = {H-C2, H-FRAME3b ⇐ F1, H-COHERE, H-BORN-AT-BOB, H-EXTEND, H-FIELD-W2}:
     the computed **zero-error** ancilla member, with neither H-BLOCK nor H-NLCONTROL-FORM. χ = log₂d − 1 bits per pair
     (2, 3, 4 at d = 8, 16, 32: T-K), so **2/(log₂d − 1) pairs per teleported qubit — 1, 2/3, 1/2 — and the class has
     no positive floor** in the computed range (V2-1 problem 1). Its window is **unevaluated**: no READ bound maps onto
     its field (H-MAP not established), so the screen never excludes it and it holds in both cells — **distance-free
     only because nothing bounds the field**; "not excluded" is not evidence. Shown the other way: it needs
     ‖H‖ ≥ 1.465 c/L, i.e. 4.5e-8 s⁻¹ at 1 ly but **2.9e-3 s⁻¹ at 1 AU**, which IF the unread precession bound were read
     onto this field (H-MAP-W2, adopted nowhere) would sit 120× above ε_max = 2.39e-5 s⁻¹;
- **or by H-FRAME clause 2b alone**, through a CTC at Bob: O-BITS **REMOVED-IF {F2b; N_DCTC}** (the D-CTC: 2.000000
  bits per pair over four axes, zero-error, so 1 pair per teleported qubit **for that construction only**; the route is
  ≤ 1 pair per qubit and its minimum is OPEN, since BHW 0811.1209v2 p.4 makes the rate unbounded if CTC qubits are
  free — V2-0 problem 7, which understates for M as well), at **every distance**, with **O-LOOP reintroduced** (the
  channel is a CTC; M-S1A-P3: disqualifying at the seat only). A CTC is not shown to exist.

**NOT-BOUND-IF (not removals):** under H-IT as an information layer (ITB + N_QTOPO, or ITB + R-INDEX + N_MEASPHYS),
O-MAKE-TOPO, O-HOLD's geometric form **and the corridor form of O-LOOP** — their theorems do not bind a non-geometric
corridor; what that corridor costs is OPEN (N_ILFREE). In five-way terms at most 2 (O-HOLD, O-LOOP). The A-reports now
grade this symmetrically too (A3's R-INDEX grade was repaired by R3-alone, so the drift guard agrees on it: 167 of 168).

**Removed with no member (the geometry's, the board's or a premise's):** corridor O-LOOP by exact FRW {N_CORR, N_FRW}
— only in accounts without N_QTOPO, since the two corridor accounts clash (B-QCORR) — and signal O-LOOP by N_SIGKEY.

**Survivors of every consistent variant:** O-MATTER (LEFT; H-INFO's sufficiency reading clashes with B-RECV — clash
(d), M's to rule) and O-MAKE in its distribution form (OPEN via N_VAC only).

**Q-1s (signed / complex entropy) moves no grade here, and the reason is computed, not declared.** Every bit count the
screen uses — nlcontrol's capacity, the Holevo χ of the ancilla member and the D-CTC, log₂ 976 — is taken over
non-negative probabilities, where Re H = H by definition (STRUCTURAL: R3-alone's measure.py labels the same identity),
and no board holding or commitment names the measure's functional form; H-INFO's necessity reading is inert (difference
census: 0 of 2,048 variants change). Where Q-1s does bear — H-INFO clause (a) for signed weights, now SUPPORTED-IF
{H-SEPARABLE, BFL codomain dropped, product additivity} and impossible with the codomain kept (R3-alone, signed.py
§4b) — the screen encodes no obstruction that turns on it.

*Wave 3 first said:* "by H-SETTLE W2 × H-FRAME ... O-BITS REMOVED-IF {W2, F1; N_EPS} ... at 1 AU, N = 7 and N = 10³ only
with H-12 supplying an unbounded carrier" and "computed 2.000000 bits per pair over four axes, zero-error, so 1 pair per
teleported qubit" — one support (reading as if block coding were necessary), the 1 AU exclusion as settled though it
rests on an unread value, and the four-axis figures as the classes' (V2-1 problems 1-3; V2-0 problem 7).
*Wave 2 first said:* "The most is **three of five** ... Every one of them contains {H-SETTLE W2, H-IT ITB}" — that count
mixed a REMOVED-IF, a NOT-BOUND-IF and the geometry's removal across two clashing corridor accounts; recomputed per
account it is still 3 (32 variants, smallest {W2, F1, ITB}), reported below as history, not as the answer.


### Wave 4's repair items

Two re-verifications (V2-0, AGAINST M; V2-1, FOR M) left items in repaired wave 1 and in Q-1s. R3-alone repaired the
A-reports, the four instruments, Q1s-signed.md and the charter note; this stage repaired `combine.py` and this file and
re-ran the screen. Every item is listed, including those sited elsewhere, with what this stage checked. Wave 3's forms are
kept below, marked *wave 3 first said*; wave 3's section 0 follows unchanged as history.

### V2-0 (AGAINST M) — unresolved items

| item | resolution |
|---|---|
| U0: A1-settle.md:373, "H-SETTLE-KR × H-12, with G as the carrier ... O-HOLD OPEN via G" duplicates KR alone and does not say H-12 adds nothing | **Applied in A1 by R3-alone** (row now "adds nothing to H-SETTLE-KR alone"). **Checked here:** the load-bearing guard reads A1's wave-4 row, which says "adds nothing", so rule L1 requires the z3 load-bearing set to be a proper subset of {KR, H12}: it is empty (KR's O-HOLD is OPEN via N_EPSG, no removal or non-binding), and the row agrees. 13 rows checked, all agree. The wave-3 open item ("A1's KR × H-12 row ... H12 not load-bearing") is closed. |
| U1: RV-1 #2's symmetric corridor rule not carried to A3's R-INDEX O-LOOP; one of the two live `combine.EXPLAINED` entries | **Applied in A3 by R3-alone** (O-LOOP-C NOT-BOUND-IF {H-IT, H-MEASURE-PHYSICAL} for a physical corridor; SILENT within the measure). **Applied here:** the entry ('A3-measure', 'ITB+RI', 'O-LOOP') is **deleted** from `EXPLAINED` (its wave-3 text kept in `EXPLAINED_HISTORY`, never consulted), and the drift guard now agrees on that row: **167 of 168** comparisons agree (*wave 3:* 166 of 168). R3-alone's read-only run had shown the stale entry failing the "no stale whitelist" check (84/85); that check now passes. |
| U2: N_QTOPO, N_MEASPHYS, N_H12W, N_ILFREE have no READ source; the Weinberg-family values stay NAMED-NOT-READ; H-EXTEND derived; W2 capacity without H-BORN-AT-BOB OPEN | **Answered: OPEN by design, each verdict naming its premise** (section 8). One more READ for the Weinberg-family values this pass: arXiv:2411.09611v1 pp.1-8 (alphaXiv) carries none of the 1989-90 numbers; its \|ε\| ≲ 1.15e-12 (90% CL) bounds the Kaplan-Rajendran causal electromagnetic nonlinearity, dimensionless, so no H-MAP carries it onto ε_max. **What changed is how the unread values enter:** they are now the OPEN pathway **N_WREAD**, so the 1 AU, N ≤ 10³ cells are OPEN, not LEFT (FOR problem 2 below). H-EXTEND sits in N_W2ANC as derived, not computed. |
| U3 (outside its lens, for the FOR side): 2511.15935v1 p.4 — KR fails Tomonaga-Schwinger integrability (foliation dependence); A1 READ pp.1-3, 5 only | **READ by R3-alone (p.4) and named H-KR-TS in A1.** **Here:** C-KR's ground now records it; no signal is shown from the foliation dependence, so the commitment (KR: no signal at Bob, KR §2.3, DERIVED-FROM-READ) stands and no verdict moves. Whether the dependence is operational is OPEN (section 12). |
| U4: every other RV-0 / RV-1 item found applied | No action; recorded. |

### V2-0 (AGAINST M) — problems

| # (site) | resolution |
|---|---|
| 0: Q1s s.6 / s.4 (d)-(e) / OPEN 1: uniqueness of Re H reported OPEN; Kontsevich (math/0008089v1 p.43) claims it under signed recursivity | **Applied by R3-alone** (Kontsevich READ pp.1-2, 10-11, 42-44; OPEN 1 restated CLAIMED-IN-LITERATURE / DERIVED (separable) / OPEN (non-separable); positioning list extended). **Bearing here:** none on a grade — the Q-1s paragraph in "The answer, first" gives the computed reason. |
| 1: A1:373 KR × H-12 credits O-HOLD OPEN via G to the pair | As U0. |
| 2: Q1s s.4 "Extending Shannon to signed measures forces dropping non-negativity" unqualified | **Applied by R3-alone** ("Inside H-DICTIONARY, and inside H-SEPARABLE, ..."; general case OPEN). Not sited here. |
| 3: Q1s s.4 (c) "M is the product-additive member" (uniqueness) | **Applied by R3-alone** (qualified; g₃ counterexample recomputed). Not sited here. |
| 4: measure.py / signed.py checks that cannot fail counted as evidence | **Applied by R3-alone** (measure 73 counted, 13 STRUCTURAL; signed 77 counted, 9 STRUCTURAL). combine imports none of those checks; it uses no Q-1s figure as evidence (above). |
| 5: combine.py:2334 "COVERAGE untested + joint = all variants" counted in 85/85 | **Applied.** Printed STRUCTURAL and not counted (the identity is shown in the header). The JOINT content-bearing check (TEST_BEARS) can fail and stays counted. Counted checks: 84 of wave 3's 85 survive as counted; six new counted checks are listed below. |
| 6: A2:32 "the D-CTC route is zero-error, so its counts are exact"; B's T-E rows "1, zero-error" for the W2 ancilla member and the four-axis D-CTC | **Applied** (A2 by R3-alone). **Here:** T-E's pairs table, the count table, `N_DCTC`'s text, `first_transit`'s labels and T-J now read "four-axis construction: 1, zero-error; the route ≤ 1 pair per teleported qubit, minimum OPEN (BHW 0811.1209v2 p.4)"; the W2 row reads "four-axis instance 1; the class 2/(log₂d − 1), no positive floor". Recorded both ways: the class figures are lower (better for M) than "1". |
| 7: Q1s s.6 (iv) per-entry branch accounting listed as not found | **Applied by R3-alone** (marked elementary; basis of D1). Not sited here. |

### V2-1 (FOR M) — unresolved items

| item | resolution |
|---|---|
| U0: RV-1 #2 not carried to A3's R-INDEX grade (`combine.py:1332`, EXPLAINED) | As V2-0 U1: repaired in A3, entry deleted here, agreement computed. |
| U1: RV-0 #4 not followed through (A1:374 KR × H-12) | As V2-0 U0. |
| U2: RV-1 #3's window premises named (E-WIN) but not screened; B-combine.md:32 states the 1 AU result categorically | **Applied.** The NAMED-NOT-READ values now enter the screen as the OPEN pathway **N_WREAD** in B-EPSWIN (N_EPS ⇒ window open ∨ (H12 ∧ N_H12W) ∨ N_WREAD). OPEN pathways are held false whenever premise sets, supports and accounts are computed (they are never assumed in a removal), so N_EPS stays **inadmissible** at 1 AU without H-12 (the premise clash {N_EPS}, 384 variants, unchanged) while the support-1 route reads **OPEN via N_WREAD** (computed: `support1-only` screen of {W2, F1}). CONTROL: wave 3's encoding (no N_WREAD) gives LEFT. The rest of E-WIN — refusing H-TRANSFER without H-12 — is still not screened, and is named. |
| U3: RV-0 unresolved #4 stands in part | As V2-0 U2. |

### V2-1 (FOR M) — problems

| # (site) | resolution |
|---|---|
| 0: "1 pair per teleported qubit" presented as the W2 class's figure without H-QUBIT-DRIFT (A1 s.1b, A2:258, B:426, B:36-37) | **Applied and computed here.** `settle.w2_ancilla_flow_k` (R3-alone's generalisation, imported) is re-run in combine's grounds and in the new test **T-K**: k = 4, 8, 16 axes with d = 8, 16, 32 give χ = 2.000000, 3.000000, 4.000000 = log₂d − 1, Bob's error 0, curves disjoint (0.391, 0.337, 0.180 rad against grid steps 0.0072-0.0078) → **1, 2/3, 1/2 pairs per teleported qubit**. CONTROLS fail as built to: a state-independent unitary gives χ = 0 (k = 16); antipodal axes give χ < log₂k with colliding curves (k = 8). The class has no positive floor in the computed range; H-EXTEND is still derived, and none of this is evidence such a drift exists. T-E's tables relabelled (section 4). |
| 1: W2 × F1's removal given a single support R_W2, reading as if H-BLOCK and H-NLCONTROL-FORM were necessary | **Applied in the encoding**, not only in prose: the named premise **N_W2ANC** (R_W2′) enters B-CAP (CAP ⇔ SIG ∧ (N_EPS ∨ N_W2ANC)). z3 now gives {W2, F1}: O-BITS **REMOVED-IF {W2, F1; N_EPS} \| {W2, F1; N_W2ANC}** (checked). The grade word does not change; the support set gains an alternative with fewer premises. The named census reports N_W2ANC **STRUCTURAL: never inadmissible, assuming it cannot fail**, exactly as N_H12W — no bound reaches its field. |
| 2: at 1 AU with N ≤ 10³, O-BITS without H-12 carried as LEFT | **Applied**, as U2: support 1 there is **OPEN via N_WREAD**, pending a READ of the Weinberg-family values; the N = 10³ cell has the same computed window as N = 7 (empty under both H-MAP readings), so it screens identically (board equality STRUCTURAL; the window is the content). Support 2 has no window at all and gives **REMOVED-IF {W2, F1; N_W2ANC}** in both cells; so the full 1 AU verdict on {W2, F1} is REMOVED-IF through support 2 alone (96 variants rest only on it), and the support-1 OPEN is reported per support (drift ground row, T-G). "The H-12 synergy at 1 AU" now reads: H-12 replaces H-TRANSFER in support 1's exclusion, which rests on an unread value; it changes no verdict once support 2 is counted (difference census: H-12 changes only the premise clash {N_EPS}, 384 variants) and stays in an alternative support (288 variants). |
| 3: A3's R-INDEX grade gives O-MAKE and O-HOLD NOT-BOUND-IF for a physical corridor but not O-LOOP | As V2-0 U1. z3's encoding already gave O-LOOP-C NOT-BOUND-IF {ITB; N_QTOPO} \| {ITB, RI; N_MEASPHYS} beside the geometry's REMOVED-IF in the other account (premise clash {N_CORR, N_MEASPHYS}); the A-report now agrees. |
| 4: Q1s s.4 / A3 (vii): uniqueness confined to H-DICTIONARY where a short proof reaches every continuous separable functional | **Applied by R3-alone** (signed.py §4b: X = c Re H + b N; z3 obligations with vacuity and encoding guards). Bearing here: as the Q-1s paragraph — one H-INFO clause status moves, no obstruction grade, and the screen encodes none that turns on it. |

### The task's own items (R3-combine)

| item | where |
|---|---|
| the COVERAGE partition identity STRUCTURAL | header; selftest prints it, does not count it |
| the 1 AU, N ≤ 10³ cell OPEN pending a READ of the Weinberg-family values (E-WIN), not LEFT | N_WREAD (B-EPSWIN); drift ground row; T-G; checks "RESULT 1 AU ... OPEN via N_WREAD", "CONTROL wave 3's settled window ... LEFT", "CONTENT ... only through N_WREAD"; N = 10³ window computed |
| W2 × F1's two supports | N_W2ANC in B-CAP; check "RESULT {W2, F1} ... TWO supports"; T-K; the answer above |
| align with every repaired A-report; no EXPLAINED entry left if its cause is repaired | A3 entry deleted (167/168); the A2 entry kept because its cause is vocabulary, not a fault (re-read in A2's wave-4 JSON: unchanged), so no repair exists to make; the KR × H-12 row agrees under rule L1 |
| Q-1s where it bears; it moves no grade, with the reason | "The answer, first"; selftest STRUCTURAL note; section 10 |
| re-run the screen and selftest; restate the answer, member-attributed removals first | `--selftest` 90/90 (6 STRUCTURAL); `--json`, `--table` re-run (section 6 regenerated); "The answer, first" |

**Counted checks, 85 → 90:** the COVERAGE identity leaves the count (84); wave 3's "{W2, F1}: one support" check is
rewritten as "two supports"; six are new — RESULT support 1 at 1 AU OPEN via N_WREAD; CONTROL settled window gives LEFT;
CONTENT N_EPS admissible at 1 AU only through N_WREAD; GROUND w2_ancilla_flow_k χ = log₂d − 1; GROUND its two CONTROLS
(linear, antipodal); TEST T-K. Controls 17 → 18. The vacuity guard gains the N_WREAD content line; the
"W2 at 1 AU without H12 under N_EPS" contradiction is now checked with OPEN pathways held false.

### Wave 3's section 0, kept as history

The wave-3 repair table follows unchanged; its figures are wave 3's (85 checks, 166/168, one support, the 1 AU cells
LEFT). Where wave 4 changed one, the tables above say so.

#### 0 (wave 3). Wave-3 repair: every item in both re-verifications, and what was done

**The principle, applied symmetrically, stated once.** *A theorem that does not bind a non-geometric corridor makes
the obstruction NOT-BOUND-IF (its premise named), never REMOVED.* Wave 3 applies it to the third theorem family it
had missed: the exact-FRW keying lemma and latticectc's loop theorem are theorems about Lorentzian quotients, so under
ITB + N_QTOPO they do not bind the corridor either. **O-LOOP is split** into a corridor form (O-LOOP-C, which can be
NOT-BOUND-IF) and a signal/CTC form (O-LOOP-S, unchanged). The two corridor accounts are a **premise clash**
{N_QTOPO, N_CORR} (constraint B-QCORR), and **every headline figure is counted inside one account**. O-LOOP's FRW
removal is credited to the geometry and to no hypothesis, uniformly (in combine and in the repaired A1-A4).

#### RV-0 (AGAINST M) — unresolved items

| item | resolution |
|---|---|
| U0: FOR #2 applied twice, A1 credits O-LOOP to H-SETTLE-W alone; B whitelists it | **Applied.** A1 now grades O-LOOP "LEAVES (member); corridors: geometry column" (R2-alone). combine reports the corridor removal as `Rg` (no member) in every account where it holds. The EXPLAINED entries for A1 {W2} and {W2, H12} O-LOOP are **deleted, not kept**; the drift guard now agrees on them. |
| U1: FOR #3 half applied in A4 (H-ZERO + H-IT, H-IT + H-NULL not split by reading) | **Applied.** A4 splits both rows by ITE / ITB / ITJ (R2-alone). combine carries the new reading **ITJ** and compares all six split rows by parse rule P7 (the clause for the variant's reading). The A4 {ITE, ZERO} EXPLAINED entry is deleted; agreement is computed. |
| U2: AGAINST #4, the 7 disagreements pass through a hand-typed EXPLAINED dict | **Applied.** Five wave-2 causes are gone because their A-side was repaired, not whitelisted. **Two disagreements remain of 168 comparisons**, each with a computed or READ reason (section 2). A new check fails if any EXPLAINED key is not a live disagreement (no stale whitelist). |
| U3: AGAINST #13, N_FRAME3b never adds F1 back, so {W2} alone is credited O-BITS | **Applied.** N_FRAME3b is **withdrawn** (it presupposes F1: A1 wave 3, corroborated READ 2511.15935v1 p.2). {W2} alone: O-BITS **LEFT**. The removal is W2 × F1's (or W2 × F2b's). H-SLICE-INTRINSIC (a slicing the drift picks without a preferred frame) is named, not credited; a third mutated encoding, `wave2-SLICE-INTRINSIC`, re-credits it and **is caught** (163/168, unexplained on A1 {W2}, {W2, H12} and A3 {W2, INFO}). |
| U4: four-basis D-CTC figure cited, not computed; N_H12W, N_MEASPHYS, N_QTOPO, N_ILFREE no READ source; Weinberg bounds NAMED-NOT-READ | **Computed:** `frame.four_basis_c2_table` is re-run in combine's grounds and in T-J: 2.000000 bits per pair under C2, map reproduced with P = 1, BHW condition-2 minimum 0.1738; `bb84_c2_table` 1.000000. **Unchanged and stated:** N_H12W, N_MEASPHYS, N_QTOPO and N_ILFREE still have no READ source, and every verdict resting on them names it. The Weinberg-family values stay NAMED-NOT-READ (R2-alone's two further READs, 2509.04320v1 and 2511.15935v1, carry no numbers): **OPEN**. |

#### RV-0 (AGAINST M) — problems

| # (site) | resolution |
|---|---|
| 0: ε > ε_any and N ≥ 7 presented as sufficient; "upper figure" | **Applied.** Every pair count from N·C ≥ 2 is a **floor**. Ground check (content-bearing): `settle.zero_error_table` gives one codeword at block lengths 1-3 for the Z-channel (every D) and the BSC at D < 1; control: the BSC at D = 1 gives 2, 4, 8. Reliable transfer is block-coded (**H-BLOCK**, in N_EPS's removal set). T-E's columns now read "floor, coded alone", "floor, block-coded", and the drift time T is labelled a floor. One removal set R_W2 everywhere. *Wave 2 first said* "nlcontrol pairs, N = 7 (upper figure, one Hamiltonian)". |
| 1: N_EQUIL encoded as needing H-ZERO or H-NULL | **Applied.** N_EQUIL belongs to H-IT read as Jacobson emergent gravity (**ITJ**, new reading). H-ZERO and H-NULL have no obstruction content: **UNTESTED-BY-SCREEN** (difference census: 0 of 3,072 variants changed by either), retirement neither established nor refuted. H-ZERO's own computed result (the zero is free under emergent gravity) touches no obstruction. |
| 2: N_FRAME3b presupposes F1 | **Applied**, as U3. Best member-attributed variants contain F1 (or F2b). |
| 3: A1 credits H-SETTLE-W alone with O-LOOP | **Applied** (A1 by R2-alone; combine uniform, as U0). |
| 4: A1's W2 × H12 row credits "OPEN via G in KR form" | **Applied** in A1 (re-sited to H-SETTLE-KR × H-12). combine now compares A1's KR × H12 row (agrees: O-HOLD OPEN via N_EPSG). **Recorded:** in the screen that OPEN is KR's alone; H12 is not load-bearing there. |
| 5: A4's H-ZERO + H-IT grades not split by reading | **Applied**, as U1. |
| 6: A3's H-SETTLE × H-INFO "complementary", H-INFO adds nothing | **Applied** in A3 (now "LEAVES-ALL, adds nothing"). combine adds a **load-bearing guard**: a combination row whose grade credits a removal or a non-binding must have every graded literal in a member-attributed support, unless the row says a member adds nothing. 12 rows checked, all agree. Parse rule P1 is generalised (every parenthetical dropped), so "LEFT by this pair (... REMOVED-IF ...)" no longer reads as R. |
| 7: A2 grades clause 2b × O-MAKE OPEN | **Applied** in A2 (NOT-BOUND-IF {2b's CTC; Geroch-compact only}, Tipler binds). combine keeps O-MAKE-TOPO **bound** under a CTC (B-TOPO: Tipler's non-compact case still binds). The one remaining difference is vocabulary, explained (section 2). |
| 8: headline "three of five" mixes REMOVED-IF, NOT-BOUND-IF and the geometry | **Applied.** The headline is computed per account by `headline()`, led by member-attributed removals, with NOT-BOUND-IF and no-member removals in separate columns (top of this file; section 3; section 6 table). |
| 9: coverage by fallback cannot fail | **Applied.** The fallback is deleted. A test covers a class only if its declared members are among the class's contributors and it bears on the class's synergy (`TEST_BEARS`, fixed before the screen runs). Classes are split: **JOINT** (a synergy) must have a test (a check that can fail); **INDEPENDENT** (only single-member results) are listed and **not tested as pairs** — reported STRUCTURAL. F1 × ITE, F2b × ITB and their supersets are INDEPENDENT. T-D covers nothing. |
| 10: settle's G7/G8/G6a/G12b cannot fail | **Applied** in settle (R2-alone). In combine the same identity — the ratio ε(T = L/2c)/ε_any = 2.000000 — is removed from T-E's pass condition and printed STRUCTURAL. |
| 11: drift_ordering's Bob-first "control" cannot be nonzero | **Applied.** It is excluded from T-A's pass and from the ground check, and reported STRUCTURAL; the content is the closed-form agreement at t_A < T. B-C2-SLICE's ground says the frame-dependence is derived *given* H-C2's no-branch-before-t_A rule. |
| 12: A2 item 1 "Clause 1 removes O-LOOP" | Sited in A2, applied there by R2-alone. combine's F1 reading already says keying is N_KEYING; F1's route {F1; N_CORR, N_KEYING} is reported as an **alternative** support beside the geometry's. |
| 13: A3 "measured 6.4920"; prediction 1 unconditional | Sited in A3, applied there by R2-alone. combine uses no "measured" for an integrated value (checked by grep). |

#### RV-1 (FOR M) — unresolved items

| item | resolution |
|---|---|
| U0: four-basis figure answered by restricting to H-BORN-AT-BOB on the qubit alone | **Applied.** The figure is computed (U4 above). T-E names the qubit-only subclass (H-BORN-AT-BOB + **H-QUBIT-DRIFT**) and adds the computed W2 member without H-QUBIT-DRIFT (`settle.w2_ancilla_flow`: 2.000000 bits per pair, zero-error, P(b′\|b) = identity, curves separated by 0.395 rad against a 0.0037 rad grid; smooth extension H-EXTEND derived, not computed): **1 pair per teleported qubit**. Not evidence such a drift exists. |
| U1: T-D still assigned as a covering test | **Applied.** T-D is a record and covers nothing (RV-0 #9). |

#### RV-1 (FOR M) — problems

| # (site) | resolution |
|---|---|
| 0: the W2 class floor rests on unnamed H-QUBIT-DRIFT | **Applied**, as U0. B-CAP's ground and T-E's table relabelled. |
| 1: clause 2b's D-CTC route absent from combine | **Applied.** B-DCTC: (F2b ∧ N_DCTC) ⇒ CTC ∧ CAPD ∧ ¬LIN; CAPD ⇒ F2b ∧ N_DCTC; CTC ⇒ O-LOOP-S not removed. DEF-BITS: O-BITS removed iff CAP ∨ CAPD. **{F2b}: O-BITS REMOVED-IF {F2b; N_DCTC}** (no N_EPS, distance-free), with premise clashes {N_DCTC, N_FRW} (a global time function admits no CTC, derived from `frw_time_function_lemma`) and {N_DCTC} with ITE (MS linearity against the D-CTC's nonlinearity). The F2b variants at 1 AU therefore keep O-BITS (480 of the 1,536 W2 variants re-screened there are member-removed). |
| 2: {N_QTOPO, N_CORR} never named; O-LOOP REMOVED-IF beside NOT-BOUND-IF | **Applied**, as stated in the principle above. Premise clash {N_CORR, N_QTOPO} with ITB in 512 variants (128 alone), {N_CORR, N_MEASPHYS} with ITB + RI in 256. In the N_QTOPO account corridor O-LOOP is **NBm**; signal loops stay `Rg`. In ITB variants the removed-only maximum per account is unchanged at 2 only in the N_CORR account (O-BITS and the geometry's O-LOOP); in the N_QTOPO account it is 1. |
| 3: H-MAP, H-TRANSFER, H-SPIN listed as removal premises | **Applied.** N_EPS's text separates the **removal set R_W2** from the **window set W_W2** = {H-MAP, H-TRANSFER, H-SPIN, H-DILUTION, the NAMED-NOT-READ values}. The window premises are held fixed by B-EPSWIN and named as encoding choice **E-WIN**: refusing H-TRANSFER widens the window (A1 §4b) and is not screened; N_H12W replaces H-TRANSFER. |
| 4: A4 rows not split by reading | **Applied**, as RV-0 U1. RV-1's "OPEN via N_EQUIL / N_ILFREE under ITB" is not applied, for A4's computed reason (EGJ acts on a metric; under N_QTOPO there is none). combine agrees: under ITB, O-HOLD is NOT-BOUND-IF with removal OPEN via N_ILFREE only. |
| 5: R-QUANTUM "in scope" | **Applied.** B-HELD's ground reads "LEFT only IF {H_flat, H-PATH, H-MIN-SCALAR}"; a new OPEN pathway **N_QEIC** (curved-space QEIs NAMED-NOT-READ) carries the outside of that IF. {RQ}: O-HOLD OPEN via N_XI and N_QEIC. *Wave 2 first said* "(minimal scalar, in scope)". |
| 6: B-RECV's conditions named nowhere beside clash (d) | **Applied.** B-RECV stays bare (a premise would let INFOS remove O-MATTER by assertion). Its conditions are in its ground and beside clash (d) in section 2. **Clash (d) stays a CLASH for M to rule.** |
| 7: coverage check cannot fail; F1 × ITB has no test | **Applied**, as RV-0 #9. F1 × ITB is not even complementary now (F1's loop route and ITB's non-binding are alternatives in different accounts); F1 × ITE and F2b × ITB are INDEPENDENT, untested as pairs. |
| 8: 1 AU statements without N | **Applied.** Every 1 AU statement carries N. A third cell, **1 AU, N = 10⁶**, has its window computed (open under both H-MAP readings: ε_any = 3.34e-6 s⁻¹ against 2.39e-5 and 1.19e-5), so it screens as 1 ly does (the board takes the cell only through that boolean: STRUCTURAL): there W2 × F1 removes O-BITS **without** H-12. The H-12 synergy is specific to 1 AU with N ≤ 10³. |
| 9: A1 rows treat O-LOOP unevenly; "OPEN via G" mis-sited | **Applied** in A1 (R2-alone); combine uniform, as RV-0 U0 and #4. |

#### The task's own items

| item | where |
|---|---|
| NOT-BOUND-IF, never REMOVED, applied symmetrically (incl. FRW lemma and loop theorem; {N_QTOPO, N_CORR} named) | principle above; B-NONGEO, B-QCORR, DEF-NB-LOOP-C |
| O-LOOP's FRW removal credited to the geometry uniformly | `Rg` in every account; column "removed with no member" |
| Shannon pair counts are floors; zero-error 0 at D < 1; block-coded | N_EPS, B-CAP, T-E, ground check |
| D-CTC: REMOVED-IF {CTC at Bob, H-DCTC, C2, select}, O-LOOP reintroduced; four-basis figure computed | N_DCTC, B-DCTC, T-J, ground check |
| removal vs window premises separated | N_EPS; E-WIN |
| R-QUANTUM LEFT-IF {H_flat, H-PATH, H-MIN-SCALAR} | B-HELD, N_QEIC, parse rule P9 |
| combination rows load-bearing or "adds nothing" | load-bearing guard; section 6 column |
| headline leads with member-attributed removals; NB and geometry separate | top of file, section 3, section 6 |
| coverage by fallback STRUCTURAL | section 4 |
| 1 AU statements carry N | cells 1 AU N = 7 (re-screened) and N = 10⁶ (window) |
| B-RECV's conditions beside clash (d), which stays a CLASH | section 2 |

#### Wave 2's section 0, kept as history

The wave-2 repair table follows unchanged. Its figures are wave 2's (4,607 variants, 127/134 agreement, "three of
five"); where wave 3 changed one, the table above says so.

| verifier problem (site) | resolution |
|---|---|
| AGAINST #0 (B-THROAT made H-IT sufficient; O-HOLD "REMOVED" on ITB+RI) | **Applied.** B-THROAT is re-encoded: the throat fails to be geometric only under ITB+N_QTOPO or ITB+RI+N_MEASPHYS, and DEF-HOLD no longer counts "no throat" as removal. O-HOLD is **never REMOVED** in any consistent variant. Under ITB+RI it is NOT-BOUND-IF with two supports, {ITB, N_QTOPO} and {ITB, RI, N_MEASPHYS}. The wave-1 encoding is kept as a mutated-encoding control (`wave1-THROAT`), and the drift guard catches it disagreeing with A3 and A4 (123/134 agree under the mutation). |
| FOR #1 (asymmetric B-THROAT vs B-TOPO) | **Applied, symmetrically.** ITB alone: O-MAKE-TOPO and O-HOLD are both NOT-BOUND-IF {N_QTOPO}, with the removal OPEN via N_ILFREE. R-INDEX adds an alternative support. It is not needed. The 192-variant "synergy" of wave 1 is gone. FOR #1's caution holds: ITB+RQ is a **premise clash** on N_QTOPO (512 variants), not a removal. |
| AGAINST #11 (O-MAKE-TOPO removal rests on an out-of-scope argument) | **Applied.** It is NOT-BOUND-IF {N_QTOPO} under ITB (no READ source) and NOT-BOUND-IF {N_MS17} under ITE. N_MS17 is MS p.17, READ, and covers a non-traversable bridge only. The verdict is never REMOVED. |
| AGAINST #2 (T-D cannot fail; "the holding reappears as a holder" not computed) | **Applied.** T-D is renamed a **record** of the holder floors, which belong to O-MATTER. It states that it does not test O-HOLD. Its one check now has content: measure's floor against an independent ħc ln2·bits/(2πR) with CODATA constants. |
| AGAINST #3 (the premise-satisfiability guard cannot fail; N_EPS is a free boolean, true at 1 AU) | **Applied.** N_EPS is tied to the distance cell by B-EPSWIN. That constraint is computed by `eps_window` in z3 over the reals, from `settle.eps_any_advantage` and the NAMED-NOT-READ limit. At 1 AU, N = 7, N_EPS is inconsistent unless H-12 supplies an unbounded carrier. In the new engine the guard holds by construction, so it is **reported STRUCTURAL**. Its content is shown by a control: the wave-1 engine at 1 AU reports **3 of 3** vacuous REMOVED-IF on O-BITS. A census of named premises says which ones can fail at all: N_EPS (at 1 AU), N_KEYING, N_FRW, N_2BVIA, N_QTOPO, N_MEASPHYS. N_FRAME3b, N_SIGKEY, N_CORR, N_MS17 and N_H12W are never constrained, so **assuming them cannot fail**, and that is stated beside every support that uses them. |
| AGAINST #4 (drift guard never compared z3 with the reports; 12 of 17 agree) | **Applied.** The guard now compares z3's per-obstruction verdict with **the A-reports' own wave-2 grade text**, parsed from their JSON by stated rules. Result: **127 of 134** (variant, obstruction) comparisons agree. The 7 that disagree come from 5 causes, each listed with its reason (section 2). Two mutated encodings must each produce an *unexplained* disagreement, and both do. ITB now has its own grade (A4 wave 2). It is no longer tied to the ITE grade. |
| AGAINST #5 (D-CTC numbers cited as the ground of W2×F1) | **Applied.** The D-CTC C2 ground (0.0817 bits; 1/2 vs 2/3) is withdrawn from B-C2-SLICE and from T-A. The ground is now `frame.drift_ordering`, which computes the drift's own ordering dependence: tanh(2ε(T − t_A)) = 0.537 / 0.291 / 0 as Alice measures before, during or after Bob's window. T-A checks it against the closed form. |
| AGAINST #6 (the antitelephone's cosmic 0 was typed) | **Applied** (frame.py, R-alone). T-A and the ground check now use `frame.reply_arrival`. It is compared with the independent Lorentz formula t_A = −uL, including u = 1/2, L = 2 → −1. |
| AGAINST #9 (floors read as costs) | **Applied.** "The cost is small in energy: 33-379 J" is withdrawn. These are **floors** on the holder's energy. They are not prices. No instrument computes a holder near the floor. The one READ-backed holder is the body, Mc² = 6.29e18 J. |
| AGAINST #10 ("removes O-BITS, O-HOLD and O-LOOP" drops the conditions) | **Applied.** Every verdict now carries its supports, and section 3 states them all. |
| AGAINST #12 (ITB commits to nothing, so ITB+W2 is consistent by construction) | **Applied, stated.** ITB has no unconditional commitment. Its content comes only through N_QTOPO / N_MEASPHYS. Its consistency with W2 holds by construction and is not evidence. The READ realisations of H-IT (MS ER=EPR) assume linearity and clash with W2, which is clash (c). |
| AGAINST #13 (W2 ⇒ SLICE builds a preferred frame into H-SETTLE; N_EPS omits H-FRAME3b) | **Applied.** The slicing is now a named premise. W2 signals only with a preferred frame (`B-GISIN`: W2 ∧ FRAME ⇒ SIG; `B-C2-SLICE`: SIG ⇒ FRAME). The frame comes from H-FRAME (F1 or F2b) or from **N_FRAME3b** (H-FRAME3b). "H-SETTLE alone" therefore reads O-BITS REMOVED-IF {W2, N_EPS, N_FRAME3b}. |
| FOR #0 (H-12, H-INFO, H-ZERO, H-NULL inert; retirement "measured") | **Applied.** Each was given the content the A-reports supply. **H-12**: an unbounded carrier frees N_EPS from the transferred bound at 1 AU (N_H12W). **H-INFO-S**: no holder needed, which clashes with B-RECV. **H-ZERO, H-NULL**: with H-IT they open O-HOLD via N_EQUIL (EGJ). Whether each literal does anything is then **measured** by a difference census (section 5). INFO (necessity) and W1 change nothing anywhere, so both are **UNTESTED-BY-SCREEN**, and no retirement is claimed for them. *Wave 1 first said* the four "meet the retirement criterion", and called that "a measured statement". |
| FOR #2 (the FRW keying lemma; O-LOOP attributed to H-FRAME) | **Applied.** B-FRW: N_FRW (H-FRW-EXACT + H-NOT-DE-SITTER) forces keying, from `frame.frw_time_function_lemma`. Result: O-LOOP is REMOVED-IF {N_FRW, N_CORR} in **every** consistent variant without clause 2b, with no member in the support. N_SIGKEY is added when W2 signals. This goes further than FOR #2 itself, which put the removal on H-SETTLE alone. The removal belongs to the geometry, and W2 only adds the need for N_SIGKEY. H-FRAME clause 1's own route is {F1, N_KEYING, N_CORR}. |
| FOR #3 (H-EQUIL not carried; O-HOLD LEFT instead of OPEN) | **Applied.** N_EQUIL is an OPEN pathway (B-HELD) for H-IT with H-ZERO or H-NULL, from `geometry.egj_fR_throat`. Under ITB+ZERO, O-HOLD's removal status is OPEN via N_EQUIL and N_ILFREE. Under ITE+ZERO, MS fn.1 closes the route, and the drift guard records that as a disagreement with A4. |
| FOR #4 (H-12 load-bearing where H-TRANSFER excludes N_EPS) | **Applied and computed.** At 1 AU, N = 7: {W2} gives O-BITS **LEFT**, and {W2, H12} gives **REMOVED-IF** {W2, H12, N_EPS, N_FRAME3b, N_H12W}. That is the screen's one synergy, in 256 W2 variants. It ties to `settle.h12_carrier_case` (2 of 9 cells flip). "Not excluded" is not evidence of a drift. |
| FOR #5 (H-INFO-S never screened) | **Applied.** H-INFO is screened in two readings. INFOS (sufficiency) is inconsistent with B-RECV in all 1,536 of its variants. So O-MATTER's survival is a **board-versus-M clash**. *Wave 1 first said* it survived "by a board holding none of the seven touches". |
| FOR #6 ("M's sentence contradicts itself") | **Applied.** F1 now commits only to "a preferred frame exists" (M's words). Keying is the named premise N_KEYING (the docket's H-KEYING). F1+F2b is **consistent as commitments**. It is excluded only by the premise clashes {N_KEYING, N_2BVIA} and {N_FRW, N_2BVIA}, the latter for F2b alone. *Wave 1 first said* "M's H-FRAME sentence contradicts itself when both clauses are taken strong (clash a, 640 variants)". |
| FOR #7 (6.21, N ≥ 7 and Holevo are nlcontrol's, not W2's) | **Applied.** B-CAP and N_EPS name H-NLCONTROL-FORM. T-E reports the pairs per qubit separately for nlcontrol (7, or 6.21 block-coded) and for the W2 class under H-BORN-AT-BOB (> 2 on average, ≥ 3 per qubit, the 1 bit/pair ceiling not attained at finite T: A1). Without H-BORN-AT-BOB the class capacity is **OPEN**. The drift-pair totals are labelled upper figures for one Hamiltonian. |
| FOR #8 (T = L/2c is a choice) | **Applied.** The drift time T = atanh(D_N)/(2ε) does not depend on distance (`settle.drift_time_needed`). At the unread limit, reading A, N = 7, it is 13.38 h, and the read is 0.99847 L/c early at 1 ly. The ε for any advantage is `eps_any_advantage`, exactly half of wave 1's figure (ratio 2.000000), and no window entry flips (computed: 0 of 18). |
| FOR #9 (first transit assumed one-end distribution) | **Applied.** `settle.first_transit_times` is used for the **midpoint source** (LEDGER D23 as corrected in DOCKET 67). The first read comes L/2c + T = 0.50153 yr after the source fires at 1 ly, and it beats light launched from Alice at that moment. One-end distribution never does. Control: at 1 AU, T > L/2c, and it fails. |
| FOR #10 (ITE×W2 graded REFUTED) | **Applied.** It is now **INCONSISTENT-AS-ENCODED**, clash (c). It is a test of ER=EPR as MS state it, and it does not refute W2. |
| REPRODUCE #0 (no convention named on the best row) | **Applied.** W2 *is* convention C2 (H-C2), stated in its reading and on every signal. Under C1 (W1) there is no signal (2.2e-16). |
| REPRODUCE #1 (clash counts were z3's returned core) | **Applied.** Every minimal core of every inconsistent variant is enumerated (`all_mus`), and the counts are by inclusion-exclusion. The wave-1 census is recomputed for the record: (a) present in **768** (640 alone), (b) 256, (c) 256, union 1,152 = 768 + 256 + 256 − 64 − 64. |
| REPRODUCE #4 (Reznik window) | **Applied.** It is now 0.91 L/c < T < L/c. p.10 gives T < L/c (READ). p.12 Fig. 2 gives L/T < 1.1 for that window and gap (READ). The window itself is labelled DERIVED-FROM-READ. |
| AGAINST #1, #14; R-alone's grades | Not sited here. combine.py now reads the repaired grades: R-INDEX alone LEAVES-ALL, H-SETTLE×H-INFO REMOVED-IF. |

## 1. What was built: every combination, in every reading

- **127 non-empty combinations** of the seven hypotheses.
- **Readings** (every one screened):
  - **H-SETTLE**: W2 is the drift on Bob's per-branch pure state (convention C2 = H-C2, with its no-branch rule). It
    signals only with a preferred slicing, which is H-FRAME's (H-FRAME3b ⇐ F1). W1 is the same drift on the reduced
    state (C1). KR is the causal Kaplan-Rajendran form.
  - **H-FRAME**: F1 is clause 1, "a preferred frame exists" (keying corridors to it is N_KEYING). F2b is clause 2b,
    "messages reach the past of the cosmic clock"; with N_DCTC it carries the D-CTC channel. F1+F2b is both together.
  - **H-IT**: ITB, the information-layer reading (no READ realisation); ITE, ER=EPR with MS's own assumptions; **ITJ**
    (new in wave 3), Jacobson / thermodynamic emergent gravity, whose one pathway is N_EQUIL on O-HOLD.
  - **H-INFO**: INFO is necessity; INFOS is sufficiency (A3's H-INFO-S), now kept as the alternative reading; and,
    **new in wave 5, SHAPE**: H-INFO-SHAPE, M's ruled reading (*"Teleportation carries no physical substance, but does
    carry information (non physical properties/bounds that give shape to the geometry at the seat)"*; the substance
    comes *"from the seat"*).
- **Reading slots** none / R-INDEX / R-QUANTUM / both: (4·4·4·4·2·2·2 − 1)·4 + 3 = **8,191 variants**, none skipped.
  *Wave 4:* 6,143 (no SHAPE). *Wave 2:* 4,607 (no ITJ). *Wave 1:* 3,071.
- **Distance cells.** **1 ly, N = 7** (window non-empty under both H-MAP readings), all variants. **1 AU, N = 7**
  (window empty under both), the **2,048 W2 variants** re-screened (*wave 4:* 1,536); complete, because N_EPS occurs only in B-CAP and
  B-EPSWIN and the board admits no CAP without W2 (z3), and neither the D-CTC route nor support 2 (N_W2ANC) depends on
  distance. **1 AU, N = 10³** (wave 4: window computed, empty under both readings) screens as 1 AU, N = 7, and **1 AU,
  N = 10⁶** (window computed open) as 1 ly — board equalities, STRUCTURAL; the windows are the content. Every window is
  computed on the READ (abstract) Weinberg-family limits under W_W2R (**wave 7**, D68 wave 2): an empty one EXCLUDES
  support 1 given W_W2R (at 1 AU, N = 10³ also given H-SAME-EPS); an open one makes support 1 ADMISSIBLE given W_W2R —
  not excluded, not found. The 4.2465 ly cells (every N) are computed open and screen as 1 ly. *Wave 4-6 said:* "Every
  window is computed from the NAMED-NOT-READ value. An empty one makes support 1 OPEN via N_WREAD, not LEFT. An open one
  makes support 1 admissible **given** W_W2, flagged and not settled (wave 5, V3 problem 3)." N is always a floor.
- **Seven obstruction forms.** O-MAKE splits into O-MAKE-TOPO and O-MAKE-DIST; O-LOOP into O-LOOP-C (corridor loops)
  and O-LOOP-S (signal and CTC loops). In five-way terms a split obstruction counts only if both forms do. **Wave 5:**
  O-MATTER is replaced by **O-SEAT**, "supply at the seat", by M's ruling item 5. It is removed iff the seat's supply of
  the substance is shown, by S10 (REFUSED as a supply) or S13 (forms no baryons); both refusals rest on H-C3.
  **Wave 6:** or by **S5**, reconstruction from destination stock, possible only through the OPEN pathway **N_S5**
  (the D25 stock gate holds and S5's supply is shown) — **H-SEAT-S5**, F-alone's grade. Restricting the routes to S10
  and S13 is the named hypothesis **H-SEAT-ROUTES** (mutate `seat-routes`), computed beside it.

**Verdicts per obstruction:**

| verdict | meaning |
|---|---|
| **REMOVED** | forced by the variant's commitments, with no named premise |
| **REMOVED-IF** | forced once the named premises of a **support** are assumed; **every** minimal support is listed, drawn from a premise set consistent with the variant; absences are fixed (closed world); a member a premise presupposes is added back |
| **NOT-BOUND-IF** | the obstruction's theorem is forced not to bind because its geometric premise fails. **Not a removal.** For O-MAKE-TOPO, O-HOLD and O-LOOP-C it is computed even beside a REMOVED-IF (field `nb`), because the two can rest on clashing premises |
| **OPEN** | possible only through an OPEN pathway the sources leave undecided |
| **SILENT** | not forced either way, without any OPEN pathway |
| **LEFT** | the obstruction stands in every model |

**Per account** (one maximal consistent premise set), each form is **Rm** (removed, and the removal fails when the
present members are freed: member-attributed), **Rg** (removed with no member needed: geometry, board or premise),
**NBm** (not-bound, member-attributed), or not lifted. Headline counts are taken inside one account.

## 2. The screen (z3), and its guards

**What it is.** Bookkeeping over findings that other instruments own. Every board holding (`_board`) and commitment
(`_commitments`) is a tracked constraint with its ground (a computation or a READ page). z3 adds which commitments
contradict one another, which members and premises each verdict rests on (all supports), and exhaustive coverage. It
is not new physics, and its results are only as good as the encoding.

**Guards (the screen refuses to report if any fails).**

- **Vacuity.** The board alone is SAT; each single reading is SAT except INFOS (a clash); the named premises are
  jointly SAT at 1 ly and jointly **UNSAT** at 1 AU, N = 7 with OPEN pathways held false (content); named and OPEN
  together SAT; the board admits a loop and no loop; **wave 4:** at 1 AU, N_EPS with {W2, F1} is SAT with N_WREAD and
  UNSAT without it (the OPEN pathway carries the cell). **Wave 7:** on the READ value N_EPS with {W2, F1} is UNSAT at
  1 AU without H12 and SAT with H12 + N_H12W; wave 6's encoding (`wave6-WREAD`) reproduces the wave-4 line, as HISTORY.
  Two new CONTROLS on the vacuum route: each of N_NLDIST, N_W2WEAK, N_VACNP opens O-MAKE-DIST only where encoded, and
  `vac-asserted` (no distribution by assertion) makes the removal possible where the screen refuses it. **Wave 5:** SHAPE alone is SAT, so clash (d) is dissolved under
  M's reading, while INFOS stays UNSAT. Three CONTROLS: with B-RECV deleted, INFOS becomes consistent; with B-S10
  deleted, O-SEAT becomes removable; with B-S13 deleted, O-SEAT becomes removable (wave 6: both with the OPEN
  pathways held false, and the base screen refusing the same query). *Wave 4's* control ("with B-RECV deleted, O-MATTER
  becomes removable") went with DEF-MATTER. **Wave 6:** "SHAPE ∧ B-RECV SAT, INFOS ∧ B-RECV UNSAT" is printed
  STRUCTURAL (V4-0 #2: it repeats the SHAPE vacuity query and INFOS's clash, both counted). Two new CONTROLS: S5 refused
  (`RECONSTRUCTION_SURVIVES` read False) gives O-SEAT LEFT, so the OPEN is the S5/D25 pathway's; with the D25 gate
  failing (N_S5 false) and S10, S13 refused, O-SEAT is not removable under SHAPE.
- **Contradictions that must be caught** (twelve, every one caught): ITE & W2; INFOS; a planted signal in linear QM;
  F1 & F2b under {N_KEYING, N_2BVIA}; F2b under {N_FRW, N_2BVIA}; ITB & RQ under {N_QTOPO}; W2 at 1 AU, N = 7 without
  H12 under {N_EPS} (wave 4: with OPEN pathways held false); and, new in wave 3: **W2 alone signals nothing**; **ITB under {N_QTOPO, N_CORR}**; **F2b under
  {N_FRW, N_DCTC}**; **ITE & F2b under {N_DCTC}**; **a planted D-CTC channel without clause 2b**.
- **Results that used to be clashes:** F1 & F2b, and ITB & RI & RQ, are consistent as commitments.
- **STRUCTURAL, not counted.** Supports are drawn only from premise sets consistent with the variant (engine
  construction); its content is the control that the wave-1 engine at 1 AU, N = 7 reports **3 of 3** vacuous REMOVED-IF.
- **Named-premise census** (can a premise fail at all?):

  | named premise | inadmissible in (1 ly) | in a support (1 ly) | at 1 AU, N = 7 (W2 variants) |
  |---|---|---|---|
  | N_EPS | 0 — **STRUCTURAL at 1 ly**; every such support flagged **admissible given W_W2** (wave 5) | 864 | **inadmissible in 576** (empty window, no H12) |
  | N_DCTC | 2,880 ({N_FRW}: 2,304; ITE: 576) | 2,304 | 576 |
  | N_FRW | 2,880 | 2,879 | 576 |
  | N_2BVIA | 2,880 | 0 | 576 |
  | N_QTOPO | 1,536 (RQ; N_CORR) | 768 | 384 |
  | N_KEYING | 1,440 | 1,440 | 288 |
  | N_CORR | 768 (N_QTOPO / N_MEASPHYS) | 2,879 | 192 |
  | N_MEASPHYS | 768 | 384 | 192 |
  | N_SIGKEY, N_MS17, N_H12W | 0 — **STRUCTURAL: assuming them cannot fail** | 288 / 1,152 / 0 | N_H12W in a support in 432, never inadmissible |
  | **N_W2ANC** (wave 4) | 0 — **STRUCTURAL: assuming it cannot fail** (no READ bound reaches its field) | 864 | in a support in 864, never inadmissible |

  At 1 AU, N = 7, N_EPS is in a support in 432 variants (all with H12 + N_H12W). Without H12 it is inadmissible (576
  variants) and support 1 reads OPEN via N_WREAD (*wave 7:* EXCLUDED given W_W2R, z3 LEFT). Every count is wave 4's × 3/2 (*wave 4 first said* 576, 384, 1,920
  ...), because SHAPE adds a third consistent H-INFO option and changes no verdict.

  *Wave 2 first said* N_FRAME3b, N_SIGKEY, N_CORR, N_MS17 and N_H12W were never constrained; N_FRAME3b is withdrawn
  and N_CORR is now constrained by B-QCORR.
- **Encoding drift: z3 against the A-reports' own wave-4 grades.** 32 (variant, cell, grade) rows, parsed by stated
  rules (`parse_report_class`: P1 every parenthetical dropped; P2 aliases; P4 corridor clause; **P7** the clause for
  the variant's H-IT reading; **P8** the first clause outside braces; **P9** LEFT-IF reads OPEN; P3 precedence;
  `z3_class`: Z1 a removal or non-binding counts for a hypothesis only if a support contains it; Z2 OPEN via N_VAC is
  not carried; Z3 an NB returns its removal's OPEN; Z4 the five-way O-MAKE is the weaker form; **Z5** the five-way
  O-LOOP counts only if both forms are removed or not-bound; **P10**, wave 5: an A-report's "O-MATTER" text is compared
  with z3's O-SEAT; **Z6**, wave 6: O-SEAT OPEN via N_S5 only — the board's route, open with no member present — reads
  {N, OPEN}, "LEAVES" (the hypothesis does not remove it) and "OPEN" (its own status) both describing it). There are
  **33 rows**, including A3's H-INFO-SHAPE grade, read from `measure.GRADES` because A3's JSON has no such row.
  **172 of 173 comparisons agree** (*wave 7:* **174 of 175**, the two new rows being `vacuum.GRADES` and
  `seat.grade_o_seat`, both agreeing; rule **Z2′** reads O-MAKE-DIST OPEN via the vacuum pathways as {N, OPEN}; section 0). All five SHAPE comparisons agree: A3 now reads "RELOCATED to O-SEAT,
  OPEN there" (F-alone) and z3 gives OPEN via N_S5. *Wave 5 first said* "O-SEAT reads 'RELOCATED to O-SEAT, LEFT there'
  → N, and z3 gives LEFT"; F-alone's grade change left exactly that row unexplained against wave 5's encoding until the
  S5 route was encoded here. *Wave 4 first said* 167 of 168; *wave 3* 166 of 168. The one that does not:

  | report, variant, obstruction | why z3 differs |
  |---|---|
  | A2, {F2b}, O-MAKE | **Vocabulary.** A2: "NOT-BOUND-IF {2b's CTC; Geroch-compact case only}; Tipler's non-compact case still binds". The screen's NOT-BOUND needs every theorem of the obstruction unbound, so with Tipler binding O-MAKE-TOPO stays bound (and five-way O-MAKE also needs O-MAKE-DIST, OPEN via N_VAC only). A2's own D-CTC row grades the same world's O-MAKE LEAVES. Both say O-MAKE is not lifted. |

  The A2 entry stays because its cause is a difference of vocabulary, not a fault on either side: there is nothing to
  repair, and a parse rule that read A2's partial non-binding as "not lifted" would only rename the difference.
  *Wave 3 first said* a second row: "A3, {ITB, RI}, O-LOOP | **A3 omission, open for A3's stage** ..." — repaired by
  R3-alone (A3 wave 4); the entry is deleted from `EXPLAINED` and kept in `EXPLAINED_HISTORY`, and the guard agrees.

  **CONTROLS:** four mutated encodings, each caught as an unexplained disagreement: `KR-unconditional` (170/173), `wave1-THROAT` (168/173), `wave2-SLICE-INTRINSIC` (169/173), `seat-S5-asserted` (171/173) (*wave 5:* three, 170, 168, 169 of 173; *wave 4:* 165, 163, 164 of 168). The fourth, new in wave 6, removes O-SEAT
  by assertion (SHAPE supplies S5 with no pathway). **The named alternative H-SEAT-ROUTES** run through the same guard
  (a reading, not a mutation) gives 171/173, its one unexplained row exactly (A3, H-INFO-SHAPE, O-SEAT): A3 grades under H-SEAT-S5. **Ground rows (wave 4, per support):**
  `settle.h12_carrier_case` at 1 AU, N = 7 says EXCLUDED under H-TRANSFER — the computation *given* W_W2, as A1 wave 4
  states — and NOT EXCLUDED under H-12-CARRIER; z3's support-1 route (`support1-only`) gives {W2, F1} **OPEN via
  N_WREAD** and {W2, F1, H12} REMOVED-IF; A1's wave-4 field for those cells reads "LEFT-IF W_W2 -> OPEN". They agree.
  (*Wave 7:* settle.window_read says EXCLUDED given W_W2R and z3's support-1 route reads **LEFT**; the wave-6 row is
  reproduced by the history mutation `wave6-WREAD`; a 1e3× looser limit opens both. Section 0.)
  With both supports z3 gives {W2, F1} REMOVED-IF {W2, F1; N_W2ANC} at 1 AU. CONTROL: wave 3's settled window gives
  LEFT. *Wave 3 first said* "z3 gives {W2, F1} LEFT ... They agree."
- **Load-bearing guard** (RV-0 #6): 13 combination rows checked (*wave 3:* 12); every row crediting a removal or
  non-binding has every graded literal load-bearing, or says a member adds nothing (A1 W2 × H12 under H-TRANSFER;
  **A1 KR × H12, wave 4**; A3 H-SETTLE × H-INFO; A4's six H-ZERO / H-NULL × H-IT rows, whose ZERO / NULL add nothing).
  All agree.
- **Grounds re-run, each against an independent computation or with content:** tanh(2εT); C1 2.2e-16; the drift
  ordering against tanh(2ε(T − t_A)) at t_A < T; the antitelephone against −uL; cosmic keying, 0 failures at ranks 2
  and 3; the FRW lemma (unsat; vacuity sat; control a ≥ 0 sat); nlcontrol N < 7 impossible, CMAX = log₂1.25; H-12
  carrier flips, 2; LOCC 8.9e-16; QEI fraction 2.08e-68 (under {H_flat, H-PATH, H-MIN-SCALAR}); zero shift `unsat`;
  EGJ β_crit = −r0²/2 = 1.91e69 l_P² at 1 m, r⁴T_kk → −2r0², β = 0 reproduces R_kk; INFOS support; and, new:
  **D-CTC** four axes 2.000000 bits per pair (C2), BB84 1.000000; **zero-error** 1 codeword at D < 1, control 2/4/8;
  **W2 member without H-QUBIT-DRIFT** χ = 2.000000, P(b′\|b) = identity; **wave 4:** `w2_ancilla_flow_k` χ = 2, 3, 4
  at d = 8, 16, 32 with zero error (controls: linear 0, antipodal collides); **windows** 1 ly N = 7 open, 1 AU N = 7 and
  N = 10³ empty, 1 AU N = 10⁶ open; the board flags and LEDGER S5/S10/S13; and, **new in wave 5**, three more:
  - **O-SEAT as encoded**: `massform.MECHANISM_VERDICT` is REFUSED on six readings; S13 forms no baryons;
    HIGGS_COUPLING_CARRIES_B_OR_L is False; `measure.info_shape_screen` reproduces clash (d) for INFOS and dissolves it
    for SHAPE; LEDGER S12 OPEN; the S13 price figures are imported;
  - **new in wave 6, S5/D25 as encoded**: LEDGER S5, D23 and D25 OPEN (READ); `RECONSTRUCTION_SURVIVES` True and
    reducing to CARRIES_SUBSTANCE False (stockgate.GATE is condition text); the D25 feedstock for 70 kg equals
    70 × the binder's kg per kg (749.1 kg CI chondrite, 1.338e5 kg photosphere, P binding); `measure.info_shape_screen`'s
    H-SEAT-S5 rows (removal with the gate failing UNSAT; refusing reconstruction closes it); the first-order share
    0.99828, labelled an estimate (H-LINEAR);
  - **the support-2 field figure per member**, against independent constants;
  - **`settle.window_given` against combine's z3 window** in all 12 (cell, reading) rows (*wave 7:* replaced by
    `settle.window_read` against the z3 window on every READ limit, 18 rows, `window_given` kept as a HISTORY ground);
  - **new in wave 7**, the vacuum route (`vacuum.py`: the harvested pair's N, symmetric extension both sides with a
    control, the timeline floors, W2 on a harvested pair, the compact-window boundary, the pathways and LEFT-IF set
    against `vacuum.GRADES`) and the seat route (`seat.py`: its grade against z3 in three states with a control; the
    D25 binder at Proxima). Section 0 lists each.

### Contradictory combinations: every core, counted by inclusion-exclusion

Of the 8,191 variants, **5,759 are consistent and 2,432 are not** (*wave 4:* 3,839 and 2,304 of 6,143). Every one of
the 127 combinations has a consistent variant. 416 inconsistent variants have more than one core. **SHAPE enters no
core.**

| clash | cores (variants) | present in | alone in | what collides | label |
|---|---|---|---|---|---|
| **(c) W2 + ITE** | C-ITE + C-W2, linearity (512); C-ITE + B-GISIN + C-F1 (256); C-ITE + B-GISIN + C-F2b (256) | 512 | 384 | ER=EPR as MS state it (fn.1 p.2; §3.1 p.16; §5.4 pp.36-37, READ) against a per-branch drift; T-B: the drift signals 0.537 at β = 0 in Van Raamsdonk's state | **INCONSISTENT-AS-ENCODED**: a test of ER=EPR, not a refutation of W2. *Wave 1 first said* REFUTED. |
| **(d) INFOS** | C-INFOS + B-RECV (2,048) | 2,048 | 1,920 | H-INFO-S against B-RECV | **CLASH, board versus M. M ruled 2026-10-03 for H-INFO-SHAPE** (items 1 and 5). INFOS is kept as the alternative reading, and its clash stands under it as history. SHAPE ∧ B-RECV is SAT: dissolved by relocation. Not a retirement. *Wave 4 first said* "M's to rule". |

Intersection 128; union 512 + 2,048 − 128 = **2,432**, the inconsistent count. (*Wave 4:* 384 + 2,048 − 128 = 2,304;
*wave 2:* 1,792 over 4,607.)

**B-RECV's conditions, listed beside clash (d).** M ruled for H-INFO-SHAPE, under which B-RECV holds. These are what
the alternative reading H-INFO-S would still have to overturn (A3 wave 3;
`LEDGER.md` lines 50, 67, 70, 181, READ this pass):

- **S10 rests on C3**: it holds for renormalisable couplings, dimension ≤ 4; LEDGER: "a higher-dimension operator
  carrying B or L would reverse it";
- **P-UNIFORM**: the vev takes one value wherever nothing sources it (a named premise, M-D65-4);
- **H-UNSOURCED-SEAT**: nothing holds a source at the seat before arrival; where it fails, what remains is the
  held-seat release route S13 (OPEN, priced, forming no baryons);
- **Bekenstein's scope**: "complete, weakly self-gravitating, isolated objects" (quant-ph/0404042v1 p.2), with E the
  gravitating energy;
- **φ(1) = 0** needs 2^I distinguishable states at the destination, not that they be matter already there: the
  condition is "the holder's states are material";
- **transit.CARRIES_SUBSTANCE False**: a receiver must be there.

**Premise clashes** (consistent variants that cannot carry a named premise), at 1 ly, N = 7:

| premise clash | present in | alone in | reading |
|---|---|---|---|
| {N_2BVIA, N_FRW} with F2b | 2,880 | 0 | exact FRW excludes clause 2b if corridors are the route to the cosmic past |
| {N_DCTC, N_FRW} with F2b | 2,304 | 0 | **new:** a global time function admits no CTC, so exact FRW excludes the D-CTC channel |
| {N_2BVIA, N_KEYING} with F1 + F2b | 1,440 | 0 | the docket's keying excludes clause 2b (wave 1's clash a; not in M's sentence) |
| {N_CORR, N_QTOPO} with ITB | 768 | 192 | **new (RV-1 #2):** one corridor, two accounts |
| {N_QTOPO} with ITB + RQ | 768 | 192 | ITB's no-geometric-throat premise against R-QUANTUM's throat |
| {N_DCTC} with F2b + ITE | 576 | 0 | **new:** MS linearity against the D-CTC's nonlinearity |
| {N_CORR, N_MEASPHYS} with ITB + RI | 384 | 0 | **new:** the same, through R-INDEX |
| {N_MEASPHYS} with ITB + RI + RQ | 384 | 0 | the same, through R-INDEX |

Union by inclusion-exclusion 3,648 (*wave 4:* 2,432). At 1 AU, N = 7 (W2 variants), **{N_EPS} with "not H12"** is
added: 576 variants (192 alone), the empty window; union 960 (*wave 4:* 384, 128, 640).

**Wave 1's clash census, recomputed** over wave 1's 3,071 variants: (a) F1+F2b present 768 (alone 640), (b) ITB+RI+RQ
256 (192), (c) ITE+W2 256 (192); union 768 + 256 + 256 − 64 − 64 = 1,152. *Wave 1 first said* "(a) 640, (b) 256,
(c) 256", the core z3 happened to return.

## 3. The answer, in detail

Computed by `headline()` over every consistent variant and every account at 1 ly, N = 7 (wave-5 re-run with SHAPE).
Every maximum and every smallest variant is unchanged from wave 4; every variant count is wave 4's × 3/2, because SHAPE
is a third consistent H-INFO option that changes no verdict. `headline_au` at 1 AU, N = 7: member-attributed removals
max 1 (always O-BITS), in 864 variants, smallest {W2, F1}, through support 2 or, with H12, support 1. The D-CTC is the
other route. *Wave 4 first said* 576 there; *wave 3* 480.

| figure (per account, never across two) | maximum | variants attaining it | smallest |
|---|---|---|---|
| **member-attributed removals** (five-way) | **1** (always O-BITS) | 2,592 (*wave 4:* 1,728) | {F2b} (D-CTC); {W2, F1} for the drift |
| NOT-BOUND-IF (five-way) | 2 (O-HOLD, O-LOOP) | 384 (256) | {ITB} |
| removed with no member (five-way) | 1 (O-LOOP) | 2,879 (1,919) | {F1} |
| removed only, member or not | 2 (O-BITS + the geometry's O-LOOP) | 288 (192) | {W2, F1} |
| removed or not-bound (wave 2's figure, now per account) | 3 | 48 (32) | {W2, F1, ITB} |

**The variant with the most member-attributed results, {W2, F1, ITB}, at 1 ly, N = 7, in its two accounts:**

| form | account A (N_CORR dropped; N_QTOPO assumed) | account B (N_QTOPO dropped; N_CORR assumed) | supports (all accounts) |
|---|---|---|---|
| O-BITS | **Rm** | **Rm** | {W2, F1; N_EPS} [ADMISSIBLE given W_W2R; *wave 5-6:* admissible given W_W2] \| {W2, F1; N_W2ANC} [unevaluated] (wave 4: two supports; wave 5: flags) |
| O-MAKE-TOPO | **NBm** | — (OPEN via N_WNCC; *D68 wave 2 printed* LEFT) | NOT-BOUND-IF {ITB; N_QTOPO}; removal OPEN via N_ILFREE, N_WNCC (M-RULINGS item 28: a geometric throat's creation is OPEN under M-S1A-P3; *wave 2:* via N_ILFREE) |
| O-MAKE-DIST | — | — | OPEN via N_NLDIST, N_W2WEAK, N_VACNP (wave 7, vacuum.py); LEFT given H-VAC-LEFTIF. *Wave 6:* OPEN via N_VAC only |
| O-HOLD | **NBm** | — (LEFT) | NOT-BOUND-IF {ITB; N_QTOPO}; removal OPEN via N_ILFREE |
| O-SEAT (wave 4: O-MATTER) | — | — | OPEN via N_S5 (S5 from destination stock, D25 unchecked; S10 refused, S13 forms no baryons); LEFT given H-SEAT-ROUTES (*wave 5 first said* LEFT) |
| O-LOOP-C | **NBm** | **Rg** | NOT-BOUND-IF {ITB; N_QTOPO}; REMOVED-IF {N_CORR, N_FRW} \| {F1; N_CORR, N_KEYING} |
| O-LOOP-S | **Rg** | **Rg** | REMOVED-IF {N_SIGKEY} |

So the same three hypotheses give **either** one member removal plus two non-bindings (account A) **or** one member
removal plus the geometry's loop removal (account B), never both. F1's keying route is an *alternative* to the
geometry's, and in every account that admits N_FRW the removal holds without F1 (`Rg`).

**What is never removed by a member:** O-MAKE (both forms), O-HOLD, O-SEAT and both forms of O-LOOP. O-MAKE-TOPO and
O-HOLD are at most NOT-BOUND-IF. **Survivors of every consistent variant (both screened cells):**

- **O-SEAT**, removed or not-bound in none of the 5,759 consistent variants and none of the 1,152 consistent W2 variants at 1 AU, N = 7: **OPEN via N_S5 in 5,759 / 1,152** (H-SEAT-S5, the adopted grade) and **LEFT in 5,759 / 1,152 given H-SEAT-ROUTES**, each variant checked. That nothing removes it is STRUCTURAL (bare refusals; S5 only
  through N_S5); the controls carry the content. *Wave 5 first said* "LEFT in all 5,759 consistent variants and all
  1,152 ...", the restriction unnamed.
- **O-MAKE-DIST**: **wave 7**, removed or not-bound in none of 5,759 / 1,152; OPEN via N_VACNP in all, + N_NLDIST
  exactly with W2 (288 + 864 at 1 ly; all 1,152 at 1 AU), + N_W2WEAK exactly with W2 and a frame (864 / 864); LEFT in
  every one given H-VAC-LEFTIF. *Wave 6 said:* "OPEN via N_VAC only".

*Wave 4 first said* "O-MATTER (LEFT in all 3,839 consistent variants and all 768 ...)".

**Synergy (JOINT) and interference.**

- **Synergy: W2 × F1 on O-BITS.** At 1 ly: 240 variants ({W2, F1}), plus 24 + 24 with ITB (and RI). At 1 AU, N = 7:
  120 ({W2, F1}, through support 2) + 12 + 12, and 120 ({W2, F1, H12}, through either support) + 12 + 12. *Wave 4
  first said* 160 / 16 / 16 and 80 / 8 / 8, over 6,143 variants. *Wave 3 first said*
  "at 1 AU, N = 7 it needs H12: 80 variants" — support 2 was not encoded and support 1's exclusion was taken as settled.
  *Wave 2 first said* "Synergy: one, and it is H-12's ... At 1 ly there is no synergy". That rested on N_FRAME3b.
- **Interference** (a member's result undone in combination), at 1 ly:
  - clause 2b undoes the corridor O-LOOP removal (768 variants): a message into the cosmic past spoils the time
    function;
  - R-QUANTUM undoes ITB's non-binding (384 + 192);
  - **ITE undoes clause 2b's D-CTC O-BITS** (288, and 288 with F2b's own loop interference): MS linearity excludes
    the D-CTC.

  At 1 AU, N = 7 the same kinds appear (192, 96, 48, 48). *Wave 4:* 512; 256 + 128; 192; and 128, 64, 32, 32.

*Wave 1 first said:* the most is four entries of the six-way split, {W2, F1, ITB, R-INDEX}, with O-HOLD REMOVED.

## 4. JOINT and INDEPENDENT combinations, and the instrument tests

A consistent variant is **complementary** when more than one member contributes a member-attributed result and no
single member's result covers it. Wave 3 splits these (RV-0 #9, RV-1 #7): **JOINT** if some member-attributed result
belongs to no single member (a synergy); **INDEPENDENT** otherwise (every contribution is a single member's own).

- **JOINT: 288 variants at 1 ly in 3 classes, and 288 at 1 AU, N = 7 in 6 classes**, all W2 × F1 (× H12 at 1 AU) on
  O-BITS. Each has a content-bearing test (T-A, T-B, T-E, T-K; T-G for the H12 classes). This check can fail and is
  counted. *Wave 4 first said* 192 and 192; *wave 3* 96 at 1 AU in 3 classes.
- **INDEPENDENT: 672 variants at 1 ly, 96 at 1 AU** (*wave 4:* 448, 64) — F1 × ITE (O-MAKE-TOPO non-binding beside F1's loop route), F2b ×
  ITB (the D-CTC's O-BITS beside ITB's non-bindings) and their supersets. **Not instrument-tested as pairs**: each part
  is graded in its member's report; no instrument computes the pair. Reported STRUCTURAL.
- Tests are assigned by a table fixed before the screen runs (`TEST_BEARS`, wave 4 adding T-K); there is no fallback. **T-D, T-F, T-H and
  T-I are records**, cover nothing, and say so.

**T-A: W2 × F1.** `frame.drift_ordering`: 0.5371 / 0.4219 / 0.2913 / 0.1489 as Alice measures at 0, ¼, ½, ¾ of Bob's
window, against tanh(2ε(T − t_A)) to 1.2e-5 (the Bob-first 0 is STRUCTURAL). Reply keyed to the sender's frame −3/5,
to the cosmic frame 0. Cosmic keying 0 failures at ranks 2, 3. H-IT's model adds no signal: 1.55e-15. **PASS.**

**T-B: W2 inside H-IT's own READ model** (`tfd_drift`; ε = 0.1, T = 3 illustrative; the slicing is F1's):

| β | S (bits) | C2 signal (exact) | linear | C1 |
|---|---|---|---|---|
| 0 | 1.000 | 0.53705 (= tanh 0.6) | 0 | 0 |
| 0.5 | 0.956 | 0.50796 | 0 | 0 |
| 1 | 0.840 | 0.43186 | 0 | 0 |
| 2 | 0.527 | 0.24001 | 0 | 0 |
| 4 | 0.130 | 0.04204 | 0 | 0 |
| 8 | 0.0044 | 0.00080 | 0 | 0 |
| 30 | 0.000 | 0.00000 | 0 | 0 |

The channel runs on the bridge and does not replace it. **PASS.**

**T-C: the drift cannot make its own pairs.** Product states 2.9e-15 against the Bell control's 0.53706; local
unitaries change entropy by 8.9e-16, the nonlocal control by 1.965 bits. **PASS.**

**T-D (record): the holder floors.** 33.2 / 144 / 379 / 99.1 J at R = 1 m (measure's four counts of a 70 kg body),
matching the CODATA cross-check exactly. Floors, not prices; the one READ-backed holder is the body, Mc² = 6.29e18 J.
*Wave 2 still assigned it as a covering test.*

**T-E: W2 × F1 end to end.**

- **The ε window, wave 7** (z3 over the reals, exact rationals; ε_max from the tightest READ (abstract) limit,
  Majumder 3.8 µHz — 2.39e-5 s⁻¹ reading A, 1.19e-5 s⁻¹ reading B — and the window also computed on each of the four
  READ limits; agrees with `settle.window_read` in all 18 rows):

  | distance | N (floor) | window (both readings) | support 1 | factor to close / open (A / B, context) |
  |---|---|---|---|---|
  | 1 AU | 7 | EMPTY | **EXCLUDED given W_W2R** | 96.5× / 193× looser |
  | 1 AU | 1,000 | EMPTY (reading A opens on Chupp-Hoare alone) | **EXCLUDED given W_W2R + H-SAME-EPS** | 4.43× / 8.86× looser |
  | 1 AU | 10⁶ | OPEN | ADMISSIBLE given W_W2R | 7.16× / 3.58× tighter |
  | 1 ly | 7 / 10³ / 10⁶ | OPEN | ADMISSIBLE given W_W2R | 655× / 328×; 1.43e4× / 7.14e3×; 4.53e5× / 2.26e5× tighter |
  | 4.2465 ly | 7 / 10³ / 10⁶ | OPEN | ADMISSIBLE given W_W2R | 2,782× / 1,391×; 6.06e4× / 3.03e4×; 1.92e6× / 9.61e5× tighter |

  "ADMISSIBLE" is not excluded, not found: each limit is an upper bound measured consistent with zero.

- **The ε window, wave 6's table, kept as history** (ε_max from the then NAMED-NOT-READ Majumder figure, the same
  number; both readings agree in every row):

  | distance | N (floor) | ε_any (s⁻¹) | consistent? | wave 1's ε at T = L/2c |
  |---|---|---|---|---|
  | 1 ly | 7 | 3.64e-8 | yes → **admissible given W_W2** (wave 5; would close at a bound 655× (A) / 328× (B) tighter) | 7.29e-8 |
  | 4.24 ly | 7 | 8.59e-9 | yes → admissible given W_W2 | 1.72e-8 |
  | 1 AU | 7 | 2.30e-3 | **no** → support 1 OPEN via N_WREAD (wave 4) | 4.61e-3 |
  | 1 AU | 1,000 | 1.06e-4 | **no** → support 1 OPEN via N_WREAD (wave 4) | 2.11e-4 |
  | 1 AU | 10⁶ | 3.34e-6 | **yes** → **admissible given W_W2** (wave 5; 7.16× / 3.58×) | 6.67e-6 |

  None of the 18 entries flips between the two ε. The ratio 2.000000 is an identity of T = atanh(D_N)/(2ε)
  (**STRUCTURAL**, not counted; *wave 2 counted it*). Every "consistent?" is computed against the NAMED-NOT-READ value:
  a "no" is LEFT-IF W_W2, hence OPEN pending a READ (wave 4; *wave 3 first said* the 1 AU rows settled the cells), and
  a "yes" is admissible GIVEN W_W2, flagged and not settled (wave 5, V3 problem 3: M's rule both ways; *wave 4 first
  said* "computed open" with no flag). The flag is carried on each z3 support and checked against
  `settle.window_given` in all 12 rows. This
  window is support 1's only; support 2 has none (T-K).
- **Timing.** The drift time does not depend on distance and is a **floor** (D_N is the least D with N·C(D) ≥ 2).
  At the unread limit (*wave 7:* the READ limit, the same 3.8 µHz), reading A, N = 7: T = **13.38 h**; once pairs and holder are in place the read is 0.99847 L/c
  early at 1 ly. Not a measured time; an upper limit consistent with zero is not evidence of a drift.
- **First transit** (`settle.first_transit_times`): midpoint source (LEDGER D23 as corrected in DOCKET 67), read at
  L/2c + T = **0.50153 yr** after the source fires, beating light launched from Alice at that moment (1 yr) —
  conditional on N_EPS, H-C2, F1 (H-FRAME3b ⇐ F1) and H-BLOCK. One-end distribution never beats light. Control: at
  1 AU, T = 13.38 h > L/2c = 250 s, and the midpoint case fails.
- **Pairs per teleported qubit:**

  | hypothesis | pairs per qubit |
  |---|---|
  | nlcontrol (H-NLCONTROL-FORM), coded alone | ≥ 7 (floor; never zero-error) |
  | nlcontrol, block-coded (H-BLOCK) | ≥ 6.21 on average (floor) |
  | qubit-only subclass (H-BORN-AT-BOB + H-QUBIT-DRIFT) | > 2 on average; ≥ 3 at finite T |
  | W2 member without H-QUBIT-DRIFT, four-axis instance (`w2_ancilla_flow`, H-EXTEND) | 1, zero-error |
  | W2 class without H-QUBIT-DRIFT (`w2_ancilla_flow_k`, k = 8, 16; T-K) | 2/3, 1/2, zero-error: 2/(log₂d − 1), **no positive floor** in the computed range |
  | clause 2b's D-CTC, four-axis construction (N_DCTC) | 1, zero-error — **that construction only**; the route ≤ 1, minimum OPEN (BHW 0811.1209v2 p.4: unbounded if CTC qubits are free) |

  | count (A3's H-FAITHFUL) | teleportation ebits | nlcontrol, N = 7 (floor) | block-coded (floor) | qubit-only subclass (strictly above) | four-axis W2 member / D-CTC (zero-error; the classes go lower) | holder FLOOR at R = 1 m |
  |---|---|---|---|---|---|---|
  | species sequence | 9.51e27 | 6.66e28 | 5.91e28 | 1.90e28 | 9.51e27 | 33.2 J |
  | grid 1 Å | 4.14e28 | 2.90e29 | 2.57e29 | 8.28e28 | 4.14e28 | 144 J |
  | grid 0.1 Å | 1.09e29 | 7.61e29 | 6.76e29 | 2.18e29 | 1.09e29 | 379 J |
  | thermal entropy | 2.84e28 | 1.99e29 | 1.76e29 | 5.68e28 | 2.84e28 | 99.1 J |

  The four-axis column is one construction's figure: the W2 class at k = 16 needs half of it (species sequence
  4.75e27), and the D-CTC route's minimum is OPEN. *Wave 3 first said* "W2 member without H-QUBIT-DRIFT ... | 1,
  zero-error" and "clause 2b's D-CTC, four axes | 1, zero-error", read as the classes' figures (V2-1 problem 1, V2-0
  problem 7). *Wave 2 first said:* "nlcontrol pairs, N = 7 (upper figure, one Hamiltonian)" and "W2 class floor,
  H-BORN-AT-BOB".
- **PASS.**

**T-F (record): RQ × KR.** Two OPENs on O-HOLD. The QEI fraction 2.08e-68 holds under {H_flat, H-PATH,
H-MIN-SCALAR}; ξ > 0, curved-space QEIs (NAMED-NOT-READ) and ε_G are OPEN. *Wave 2 first said* "in-scope fraction".

**T-G: W2 × F1 × H12 at 1 AU, N = 7 — per support (wave 4).** `settle.h12_carrier_case` flips 2 of 9 cells (1 AU at
N = 7 and N = 10³; "EXCLUDED" there is the computation given W_W2). z3: support 1 alone gives {W2, F1} **OPEN via
N_WREAD** at 1 AU, N = 7; with both supports {W2, F1} is REMOVED-IF {W2, F1; N_W2ANC} and {W2, F1, H12} is REMOVED-IF
{W2, F1; N_W2ANC} \| {W2, F1, H12; N_EPS, N_H12W}; at 1 ly {W2, F1} is REMOVED-IF {W2, F1; N_EPS} \| {W2, F1; N_W2ANC}.
**PASS.** No READ source gives a model of a Weinberg-form drift in G or v (N_H12W). At 1 AU, N = 10⁶ H-12 adds nothing.
*Wave 3 first said* "z3 gives {W2, F1} LEFT ... at 1 AU, N = 7". **Wave 7:** support 1 alone at 1 AU, N = 7 is
**LEFT** again, now on the READ value (EXCLUDED given W_W2R): wave 3 reached the same verdict on an unread value; the
verdict is the same, its ground is not.

**T-H (record): ITJ.** `geometry.egj_fR_throat`: T_kk(r0) = 2(−2β − r0²)/r0⁴, ≥ 0 iff β ≤ −r0²/2 (1.91e69 l_P² at
1 m, against EGJ's β ~ l_P²); r⁴T_kk → −2r0² for every β: for the computed shape and f the deficit is moved, not
removed. The pathway (N_EQUIL) is H-IT's in the Jacobson reading. *Wave 2 first called it "(ZERO | NULL) × IT".*

**T-I (record): INFOS vs B-RECV.** φ(1) = 0 bits, Bekenstein 0 bits at E = 0, CARRIES_SUBSTANCE False. **Wave 5:**
`measure.info_shape_screen` (H-SHAPE-ENCODING, M-apply's) is recorded beside it. INFOS ∧ RECV is unsat (clash (d)
reproduced) and SHAPE ∧ RECV is sat (dissolved). Under SHAPE, O-SEAT removed and O-SEAT left are both sat in that
seven-atom screen, because its S13 atom is free. Combine encodes LEDGER S13's "forms no baryons", so in combine O-SEAT
is LEFT, which is M-apply's grade. The two screens differ in how much of the board they encode, not in the verdict.
**Wave 6:** F-alone added H-SEAT-S5 to that screen (S5 → GATE ∧ RECON, GATE free because D25 is OPEN): removal without
S13 is SAT (OPEN via S5), with the gate failing UNSAT, and refusing reconstruction closes it. Combine now encodes the
same route (B-S5, N_S5) and reads O-SEAT OPEN via N_S5 — F-alone's grade; under H-SEAT-ROUTES both screens give LEFT.
The two now agree in verdict under each reading.

**T-J: clause 2b's D-CTC.** `frame.four_basis_c2_table` (BHW 0811.1209v2 pp.3-4 construction, READ by A2):
2.000000 bits per pair under C2, map reproduced with P = 1, condition-2 minimum 0.1738; `bb84_c2_table` 1.000000. C1
gives 0 (STRUCTURAL: the same input for every choice). z3 {F2b}: O-BITS REMOVED-IF {F2b; N_DCTC}. O-LOOP reintroduced.
Pairs per teleported qubit: four axes 1, BB84 2 — those constructions'; the route ≤ 1 with its minimum OPEN (BHW p.4).
A k-axis D-CTC table is not computed (R3-alone: the Cesàro fixed point at CTC dimension 16 is too slow). **PASS.**

**T-K (wave 4): W2 × F1, support 2.** `settle.w2_ancilla_flow_k` (imported; same construction as `w2_ancilla_flow`,
k axes on one hemisphere, an m-qubit ancilla, the field read from each branch's own state):

| k axes | d | χ (bits per pair) | Bob's error | pairs per teleported qubit | min curve separation (rad) | grid step (rad) | max‖H‖T |
|---|---|---|---|---|---|---|---|
| 4 | 8 | 2.000000 | 0 | 1 | 0.391 | 0.0072 | 1.431 |
| 8 | 16 | 3.000000 | 0 | 0.667 | 0.337 | 0.0074 | 1.484 |
| 16 | 32 | 4.000000 | 0 | 0.5 | 0.180 | 0.0078 | 1.556 |

CONTROLS: one state-independent unitary gives χ = 0 (k = 16); antipodal axes give χ below log₂k with colliding curves
(k = 8). z3 {W2, F1} lists {W2, F1; N_W2ANC} as a support. **Field figure, both ways, per member (wave 5, V3
problem 1):** support 2 needs ‖H‖ ≥ max‖H‖T · c/L, and each member's figure uses that member's own max‖H‖T:

| member (construction) | max‖H‖T | needed ‖H‖ at 1 ly (s⁻¹) | needed ‖H‖ at 1 AU (s⁻¹) | IF H-MAP-W2: × ε_max at 1 AU, reading A / B |
|---|---|---|---|---|
| `w2_ancilla_flow` (four-axis member, d = 8) | 1.4654 | 4.643e-8 | 2.937e-3 | 123.0 / 246.0 |
| `w2_ancilla_flow_k(4, 2)` (k = 4, d = 8) | 1.4306 | 4.533e-8 | 2.867e-3 | 120.1 / 240.1 |
| `w2_ancilla_flow_k(8, 3)` (k = 8, d = 16) | 1.4843 | 4.703e-8 | 2.974e-3 | 124.6 / 249.2 |
| `w2_ancilla_flow_k(16, 4)` (k = 16, d = 32) | 1.5556 | 4.929e-8 | 3.118e-3 | 130.6 / 261.1 |

No READ bound maps onto that field, so the screen leaves the window unevaluated. IF H-MAP-W2 held (the unread
Majumder precession figure read as a bound on ‖H‖, which is adopted nowhere), the 1 AU cell would be excluded for
every member under both readings (ε_max 2.39e-5 / 1.19e-5 s⁻¹) and the 1 ly cell would not. *Wave 4 first said*
"4.53e-8 s⁻¹ at 1 ly and 2.87e-3 s⁻¹ at 1 AU (four-axis max‖H‖T = 1.465 from `w2_ancilla_flow`)". Those two figures
are k = 4's (1.4306); 1.465 gives 4.64e-8 and 2.94e-3. The separation shrinks with k, so H-EXTEND asks for ever
finer field variation; nothing here is evidence such a drift exists. **PASS.** (*Wave 7:* the ε_max beside these
figures is now READ (abstract), the same number; reading it did not establish H-MAP-W2, which stays adopted nowhere.)

**T-L (wave 7): W2 × F1 on a harvested vacuum pair** (`vacuum.w2_signal` over `settle.bloch_exact`, both imported).
At β = 7, λ = 0.1 (N = 4.00e-17), Bob's branch length ρ⊥ = 3.10e-15 and the drift signal is exactly 2εTρ⊥²
(5.76e-30 at ε = 0.1, T = 3; 1.73e-29 at 0.3, 3; 5.76e-28 at 1, 30; ratio 1.0000 in each); CONTROL a Bell pair gives
tanh(2εT) (0.537050 at ε = 0.1, T = 3). The vacuum route does not supply W2's pairs at this order; every pair count of
W2 × F1 assumes Bell pairs (H-NEARMAX). The many-pair case is N_W2WEAK, OPEN. **PASS.**

## 5. Each hypothesis across every combination (rule 2)

Charter rule 2: *"A failure alone does not retire a hypothesis. It is retired only if it also fails in every
combination tested."* Retirement is established only for an **exercised** literal; the difference census measures it.

| literal | exercised? (changed / with it) | what it contributes | rule 2 |
|---|---|---|---|
| W2 (H-SETTLE, C2) | yes: 800 / 2,048 (*wave 7:* 1,664 — O-MAKE-DIST's OPEN pathways now change with W2 in 1,152) | O-BITS REMOVED-IF {W2, F1; N_EPS} \| {W2, F1; N_W2ANC} (or F2b for F1), JOINT; clash (c) with ITE | **kept** (load-bearing in W2 × F1, both supports). Alone: LEAVES-ALL |
| W1 (H-SETTLE, C1) | **no** (0) | its one commitment, no signal, is the board's | **UNTESTED-BY-SCREEN**; its grade (LEAVES-ALL, 2.2e-16) stands |
| KR (H-SETTLE) | yes: 1,152 | O-HOLD OPEN via N_EPSG; removes nothing | kept: OPEN pathway |
| F1 (clause 1) | yes: 1,984 / 4,096 | supplies W2's slicing (O-BITS, JOINT); O-LOOP-C REMOVED-IF {F1; N_CORR, N_KEYING}, an alternative to the geometry's | **kept** |
| F2b (clause 2b) | yes: 3,136 | O-BITS REMOVED-IF {F2b; N_DCTC} (D-CTC), O-LOOP reintroduced; supplies W2's slicing; undoes the corridor loop removal | **kept** |
| ITB (H-IT) | yes: 1,536 / 2,048 | O-MAKE-TOPO, O-HOLD, O-LOOP-C **NOT-BOUND-IF** {N_QTOPO}; removal OPEN via N_ILFREE | kept: NOT-BOUND-IF, no removal |
| ITE (H-IT) | yes: 1,664 | O-MAKE-TOPO NOT-BOUND-IF {N_MS17}; clash (c) with W2; excludes the D-CTC | kept: NOT-BOUND-IF |
| ITJ (H-IT, new) | yes: 1,536 | O-HOLD OPEN via N_EQUIL; removes nothing (moved, not removed, for the computed shape) | kept: OPEN pathway |
| H12 | yes, **at 1 AU, N = 7 only** (576 changed — only the premise clash {N_EPS} changes; in a support 432; *wave 4:* 384, 288) | support 1's window: O-BITS REMOVED-IF {W2, F1, H12; N_EPS, N_H12W}, an **alternative** to support 2's {W2, F1; N_W2ANC}; without H12, support 1 is OPEN via N_WREAD (*wave 7:* EXCLUDED given W_W2R) | **kept** (on support 1's window only; it changes no verdict once support 2 is counted). Not retired. *Wave 3 first said* it flipped O-BITS LEFT → REMOVED-IF |
| INFO (necessity) | **no** (0) | none | **UNTESTED-BY-SCREEN**; retirement neither established nor refuted |
| INFOS (sufficiency; the alternative reading) | yes: all 2,048 inconsistent | clash (d) | **CLASH, board versus M; M ruled 2026-10-03 for H-INFO-SHAPE.** INFOS is kept as the alternative, and its clash stands as history. *Wave 4 first said* "M's to rule" |
| **SHAPE (H-INFO-SHAPE, M's ruling; wave 5)** | **no** (0 / 2,048) | none: its one commitment (the substance is at the seat ⇒ RECV) is the board's B-RECV; it enters no clash core | **UNTESTED-BY-SCREEN** (inert). It is consistent with B-RECV (clash (d) dissolved by relocation: M's ruling, encoded) and removes nothing. O-MATTER is relocated to O-SEAT, which is OPEN via the board's S5/D25 route (H-SEAT-S5; A3 OPEN) and LEFT given H-SEAT-ROUTES — an obstruction until the seat's supply is shown. The OPEN is the board's pathway, not SHAPE's. *Wave 5 first said* "(A3: LEAVES-ALL) ... stays LEFT" |
| ZERO (H-ZERO) | **no** (0 / 4,096) | none on any obstruction (its result, the zero is free, touches none) | **UNTESTED-BY-SCREEN**. *Wave 2 first said* "kept: OPEN pathway" via N_EQUIL |
| NULL (H-NULL) | **no** (0 / 4,096) | none (EGJ has no null-information term) | **UNTESTED-BY-SCREEN**. *Wave 2 first said* "kept: OPEN pathway" |
| RI (R-INDEX) | yes: 768 | with ITB an alternative NOT-BOUND-IF support {ITB, RI; N_MEASPHYS} | kept (never needed) |
| RQ (R-QUANTUM) | yes: 2,304 | O-HOLD OPEN via N_XI, N_QEIC; undoes ITB's non-binding | kept: OPEN pathway |

**Load-bearing** (in some support): W2, F1, F2b, ITB, ITE and RI at 1 ly; plus H12 at 1 AU, N = 7. **Named premises
ever used:** N_CORR, N_DCTC, N_EPS, N_FRW, N_KEYING, N_MEASPHYS, N_MS17, N_QTOPO, N_SIGKEY, **N_W2ANC** (wave 4); plus
N_H12W at 1 AU. OPEN pathways: N_WREAD (wave 4) appears at 1 AU only, in support 1's route; **N_S5** (wave 6) is
O-SEAT's in every consistent variant, the board's and no member's. **Wave 7:** N_WREAD and N_VAC are retired;
O-MAKE-DIST's pathways are N_VACNP (every variant, the board's), N_NLDIST (with W2) and N_W2WEAK (with W2 and a frame).

## 6. Every combination (127, plus readings only)

Generated by `python3 combine.py --table PATH` from the 1 ly, N = 7 screen. **Wave 7: regenerated, and byte-identical to wave 6's** (`diff` of the two `--table` outputs is empty): wave 2 moved no code in any row; the vacuum route's pathways show only as OPEN in the DIST column, as before. For each combination the best consistent
variant and **one account** (premises dropped named) are shown: first by member-attributed removals, then by
not-bound, then by removed-or-not-bound. Codes per form: **Rm** removed by a member; **Rg** removed with no member
(geometry / board / premise); **NBm** not-bound, member-attributed; OPEN; **S** silent; **L** left (S and L are read
off the union of accounts; in the D-CTC account the CTC is itself a loop). **"Adds nothing"** names members of the
best variant that are in no support of a member-attributed result — the row then adds nothing for them. The last
column is the 1 AU, N = 7 re-screen of the combination's W2 variants (wave 4: both supports counted, so W2 × F1
variants without H12 now count there through support 2; only this column changed from wave 3, which said e.g. "8/12"
for SET+FR and "16/36" for IT+SET+FR, now 12/12 and 24/36). **Wave 5:** regenerated from the re-screen with SHAPE. H-INFO now has three readings,
so every combination containing H-INFO has 4/3 as many variants; the obstruction column reads SEAT where it read MATTER
(O-SEAT, LEFT in every row); and no best variant, account or code changed. **Wave 6:** regenerated from the
re-screen with S5/D25 encoded; the SEAT code reads **OPEN** in every row (OPEN via N_S5, the board's route; LEFT given
H-SEAT-ROUTES), where wave 5 printed L. No other code, best variant, account or count changed.
**D66-RULINGS (M-RULINGS item 28, 2026-10-04):** regenerated from the re-screen with N_WNCC encoded; **64 of the 128 rows change, each in one code only: TOPO reads OPEN where D68 wave 2 printed L** (rows 2-7, 14-28, 44-63, 84-98, 114-119, 126 and 128 -- every row whose best variant holds a geometric throat and no non-geometric premise). No other code, best variant, account, count, clash or load-bearing entry changed (checked cell by cell against the wave-2 table, scratchpad `d68/B-table.md`, kept). The wave-2 table is reproduced by the history encoding `d68w2-topo`.

| # | combination | variants | consistent | clash (literals in core) | premise clashes | best variant (one account) | BITS/TOPO/DIST/HOLD/SEAT/LOOP-C/LOOP-S | member-attributed removals | NOT-BOUND-IF | removed with no member (geometry / board / premise) | load-bearing members; adds nothing | joint / independent variants | 1 AU, N = 7: W2 variants with O-BITS member-removed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | IT | 12 | 12 | - | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB | 0 / 0 | - |
| 2 | SET | 12 | 12 | - | - | W2 | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2 | 0 / 0 | 0/4 |
| 3 | FR | 12 | 12 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b | 0 / 0 | - |
| 4 | 12 | 4 | 4 | - | - | H12 | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: H12 | 0 / 0 | - |
| 5 | INF | 12 | 8 | INFOS | - | INFO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: INFO | 0 / 0 | - |
| 6 | ZER | 4 | 4 | - | - | ZERO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: ZERO | 0 / 0 | - |
| 7 | NUL | 4 | 4 | - | - | NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: NULL | 0 / 0 | - |
| 8 | IT+SET | 36 | 32 | W2+ITE | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2 | 0 / 0 | 0/12 |
| 9 | IT+FR | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB | 0 / 8 | - |
| 10 | IT+12 | 12 | 12 | - | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,H12 (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: H12 | 0 / 0 | - |
| 11 | IT+INF | 36 | 24 | INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,INFO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: INFO | 0 / 0 | - |
| 12 | IT+ZER | 12 | 12 | - | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,ZERO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: ZERO | 0 / 0 | - |
| 13 | IT+NUL | 12 | 12 | - | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: NULL | 0 / 0 | - |
| 14 | SET+FR | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1 | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1 | 4 / 0 | 12/12 |
| 15 | SET+12 | 12 | 12 | - | - | W2,H12 | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,H12 | 0 / 0 | 0/4 |
| 16 | SET+INF | 36 | 24 | INFOS | - | W2,INFO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,INFO | 0 / 0 | 0/12 |
| 17 | SET+ZER | 12 | 12 | - | - | W2,ZERO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,ZERO | 0 / 0 | 0/4 |
| 18 | SET+NUL | 12 | 12 | - | - | W2,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,NULL | 0 / 0 | 0/4 |
| 19 | FR+12 | 12 | 12 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,H12 (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: H12 | 0 / 0 | - |
| 20 | FR+INF | 36 | 24 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,INFO (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: INFO | 0 / 0 | - |
| 21 | FR+ZER | 12 | 12 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,ZERO (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: ZERO | 0 / 0 | - |
| 22 | FR+NUL | 12 | 12 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,NULL (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: NULL | 0 / 0 | - |
| 23 | 12+INF | 12 | 8 | INFOS | - | H12,INFO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: H12,INFO | 0 / 0 | - |
| 24 | 12+ZER | 4 | 4 | - | - | H12,ZERO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: H12,ZERO | 0 / 0 | - |
| 25 | 12+NUL | 4 | 4 | - | - | H12,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: H12,NULL | 0 / 0 | - |
| 26 | INF+ZER | 12 | 8 | INFOS | - | INFO,ZERO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: INFO,ZERO | 0 / 0 | - |
| 27 | INF+NUL | 12 | 8 | INFOS | - | INFO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: INFO,NULL | 0 / 0 | - |
| 28 | ZER+NUL | 4 | 4 | - | - | ZERO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: ZERO,NULL | 0 / 0 | - |
| 29 | IT+SET+FR | 108 | 96 | W2+F1+F2b+ITE; W2+F1+ITE; W2+F2b+ITE | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB | 8 / 20 | 24/36 |
| 30 | IT+SET+12 | 36 | 32 | W2+ITE | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,H12 (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,H12 | 0 / 0 | 0/12 |
| 31 | IT+SET+INF | 108 | 64 | INFOS; W2+ITE; W2+ITE+INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,INFO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,INFO | 0 / 0 | 0/36 |
| 32 | IT+SET+ZER | 36 | 32 | W2+ITE | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,ZERO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,ZERO | 0 / 0 | 0/12 |
| 33 | IT+SET+NUL | 36 | 32 | W2+ITE | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,NULL | 0 / 0 | 0/12 |
| 34 | IT+FR+12 | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,H12 (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: H12 | 0 / 8 | - |
| 35 | IT+FR+INF | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,INFO (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: INFO | 0 / 16 | - |
| 36 | IT+FR+ZER | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,ZERO (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: ZERO | 0 / 8 | - |
| 37 | IT+FR+NUL | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,NULL (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: NULL | 0 / 8 | - |
| 38 | IT+12+INF | 36 | 24 | INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,H12,INFO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: H12,INFO | 0 / 0 | - |
| 39 | IT+12+ZER | 12 | 12 | - | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,H12,ZERO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: H12,ZERO | 0 / 0 | - |
| 40 | IT+12+NUL | 12 | 12 | - | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,H12,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: H12,NULL | 0 / 0 | - |
| 41 | IT+INF+ZER | 36 | 24 | INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,INFO,ZERO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: INFO,ZERO | 0 / 0 | - |
| 42 | IT+INF+NUL | 36 | 24 | INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,INFO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: INFO,NULL | 0 / 0 | - |
| 43 | IT+ZER+NUL | 12 | 12 | - | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,ZERO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: ZERO,NULL | 0 / 0 | - |
| 44 | SET+FR+12 | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,H12 | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: H12 | 4 / 0 | 12/12 |
| 45 | SET+FR+INF | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,INFO | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: INFO | 8 / 0 | 24/36 |
| 46 | SET+FR+ZER | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,ZERO | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: ZERO | 4 / 0 | 12/12 |
| 47 | SET+FR+NUL | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,NULL | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: NULL | 4 / 0 | 12/12 |
| 48 | SET+12+INF | 36 | 24 | INFOS | - | W2,H12,INFO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,H12,INFO | 0 / 0 | 0/12 |
| 49 | SET+12+ZER | 12 | 12 | - | - | W2,H12,ZERO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,H12,ZERO | 0 / 0 | 0/4 |
| 50 | SET+12+NUL | 12 | 12 | - | - | W2,H12,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,H12,NULL | 0 / 0 | 0/4 |
| 51 | SET+INF+ZER | 36 | 24 | INFOS | - | W2,INFO,ZERO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,INFO,ZERO | 0 / 0 | 0/12 |
| 52 | SET+INF+NUL | 36 | 24 | INFOS | - | W2,INFO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,INFO,NULL | 0 / 0 | 0/12 |
| 53 | SET+ZER+NUL | 12 | 12 | - | - | W2,ZERO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,ZERO,NULL | 0 / 0 | 0/4 |
| 54 | FR+12+INF | 36 | 24 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,H12,INFO (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: H12,INFO | 0 / 0 | - |
| 55 | FR+12+ZER | 12 | 12 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,H12,ZERO (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: H12,ZERO | 0 / 0 | - |
| 56 | FR+12+NUL | 12 | 12 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,H12,NULL (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: H12,NULL | 0 / 0 | - |
| 57 | FR+INF+ZER | 36 | 24 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,INFO,ZERO (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: INFO,ZERO | 0 / 0 | - |
| 58 | FR+INF+NUL | 36 | 24 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,INFO,NULL (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: INFO,NULL | 0 / 0 | - |
| 59 | FR+ZER+NUL | 12 | 12 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,ZERO,NULL (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: ZERO,NULL | 0 / 0 | - |
| 60 | 12+INF+ZER | 12 | 8 | INFOS | - | H12,INFO,ZERO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: H12,INFO,ZERO | 0 / 0 | - |
| 61 | 12+INF+NUL | 12 | 8 | INFOS | - | H12,INFO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: H12,INFO,NULL | 0 / 0 | - |
| 62 | 12+ZER+NUL | 4 | 4 | - | - | H12,ZERO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: H12,ZERO,NULL | 0 / 0 | - |
| 63 | INF+ZER+NUL | 12 | 8 | INFOS | - | INFO,ZERO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: INFO,ZERO,NULL | 0 / 0 | - |
| 64 | IT+SET+FR+12 | 108 | 96 | W2+F1+F2b+ITE; W2+F1+ITE; W2+F2b+ITE | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,H12 (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: H12 | 8 / 20 | 24/36 |
| 65 | IT+SET+FR+INF | 324 | 192 | INFOS; W2+F1+F2b+ITE; W2+F1+F2b+ITE+INFOS; W2+F1+ITE; W2+F1+ITE+INFOS; W2+F2b+ITE; W2+F2b+ITE+INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,INFO (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: INFO | 16 / 40 | 48/108 |
| 66 | IT+SET+FR+ZER | 108 | 96 | W2+F1+F2b+ITE; W2+F1+ITE; W2+F2b+ITE | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,ZERO (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: ZERO | 8 / 20 | 24/36 |
| 67 | IT+SET+FR+NUL | 108 | 96 | W2+F1+F2b+ITE; W2+F1+ITE; W2+F2b+ITE | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,NULL (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: NULL | 8 / 20 | 24/36 |
| 68 | IT+SET+12+INF | 108 | 64 | INFOS; W2+ITE; W2+ITE+INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,H12,INFO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,H12,INFO | 0 / 0 | 0/36 |
| 69 | IT+SET+12+ZER | 36 | 32 | W2+ITE | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,H12,ZERO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,H12,ZERO | 0 / 0 | 0/12 |
| 70 | IT+SET+12+NUL | 36 | 32 | W2+ITE | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,H12,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,H12,NULL | 0 / 0 | 0/12 |
| 71 | IT+SET+INF+ZER | 108 | 64 | INFOS; W2+ITE; W2+ITE+INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,INFO,ZERO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,INFO,ZERO | 0 / 0 | 0/36 |
| 72 | IT+SET+INF+NUL | 108 | 64 | INFOS; W2+ITE; W2+ITE+INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,INFO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,INFO,NULL | 0 / 0 | 0/36 |
| 73 | IT+SET+ZER+NUL | 36 | 32 | W2+ITE | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,ZERO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,ZERO,NULL | 0 / 0 | 0/12 |
| 74 | IT+FR+12+INF | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,H12,INFO (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: H12,INFO | 0 / 16 | - |
| 75 | IT+FR+12+ZER | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,H12,ZERO (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: H12,ZERO | 0 / 8 | - |
| 76 | IT+FR+12+NUL | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,H12,NULL (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: H12,NULL | 0 / 8 | - |
| 77 | IT+FR+INF+ZER | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,INFO,ZERO (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: INFO,ZERO | 0 / 16 | - |
| 78 | IT+FR+INF+NUL | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,INFO,NULL (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: INFO,NULL | 0 / 16 | - |
| 79 | IT+FR+ZER+NUL | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,ZERO,NULL (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: ZERO,NULL | 0 / 8 | - |
| 80 | IT+12+INF+ZER | 36 | 24 | INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,H12,INFO,ZERO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: H12,INFO,ZERO | 0 / 0 | - |
| 81 | IT+12+INF+NUL | 36 | 24 | INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,H12,INFO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: H12,INFO,NULL | 0 / 0 | - |
| 82 | IT+12+ZER+NUL | 12 | 12 | - | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,H12,ZERO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: H12,ZERO,NULL | 0 / 0 | - |
| 83 | IT+INF+ZER+NUL | 36 | 24 | INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,INFO,ZERO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: INFO,ZERO,NULL | 0 / 0 | - |
| 84 | SET+FR+12+INF | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,H12,INFO | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: H12,INFO | 8 / 0 | 24/36 |
| 85 | SET+FR+12+ZER | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,H12,ZERO | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: H12,ZERO | 4 / 0 | 12/12 |
| 86 | SET+FR+12+NUL | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,H12,NULL | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: H12,NULL | 4 / 0 | 12/12 |
| 87 | SET+FR+INF+ZER | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,INFO,ZERO | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: INFO,ZERO | 8 / 0 | 24/36 |
| 88 | SET+FR+INF+NUL | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,INFO,NULL | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: INFO,NULL | 8 / 0 | 24/36 |
| 89 | SET+FR+ZER+NUL | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,ZERO,NULL | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: ZERO,NULL | 4 / 0 | 12/12 |
| 90 | SET+12+INF+ZER | 36 | 24 | INFOS | - | W2,H12,INFO,ZERO | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,H12,INFO,ZERO | 0 / 0 | 0/12 |
| 91 | SET+12+INF+NUL | 36 | 24 | INFOS | - | W2,H12,INFO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,H12,INFO,NULL | 0 / 0 | 0/12 |
| 92 | SET+12+ZER+NUL | 12 | 12 | - | - | W2,H12,ZERO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,H12,ZERO,NULL | 0 / 0 | 0/4 |
| 93 | SET+INF+ZER+NUL | 36 | 24 | INFOS | - | W2,INFO,ZERO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,INFO,ZERO,NULL | 0 / 0 | 0/12 |
| 94 | FR+12+INF+ZER | 36 | 24 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,H12,INFO,ZERO (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: H12,INFO,ZERO | 0 / 0 | - |
| 95 | FR+12+INF+NUL | 36 | 24 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,H12,INFO,NULL (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: H12,INFO,NULL | 0 / 0 | - |
| 96 | FR+12+ZER+NUL | 12 | 12 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,H12,ZERO,NULL (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: H12,ZERO,NULL | 0 / 0 | - |
| 97 | FR+INF+ZER+NUL | 36 | 24 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,INFO,ZERO,NULL (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: INFO,ZERO,NULL | 0 / 0 | - |
| 98 | 12+INF+ZER+NUL | 12 | 8 | INFOS | - | H12,INFO,ZERO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: H12,INFO,ZERO,NULL | 0 / 0 | - |
| 99 | IT+SET+FR+12+INF | 324 | 192 | INFOS; W2+F1+F2b+ITE; W2+F1+F2b+ITE+INFOS; W2+F1+ITE; W2+F1+ITE+INFOS; W2+F2b+ITE; W2+F2b+ITE+INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,H12,INFO (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: H12,INFO | 16 / 40 | 48/108 |
| 100 | IT+SET+FR+12+ZER | 108 | 96 | W2+F1+F2b+ITE; W2+F1+ITE; W2+F2b+ITE | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,H12,ZERO (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: H12,ZERO | 8 / 20 | 24/36 |
| 101 | IT+SET+FR+12+NUL | 108 | 96 | W2+F1+F2b+ITE; W2+F1+ITE; W2+F2b+ITE | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,H12,NULL (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: H12,NULL | 8 / 20 | 24/36 |
| 102 | IT+SET+FR+INF+ZER | 324 | 192 | INFOS; W2+F1+F2b+ITE; W2+F1+F2b+ITE+INFOS; W2+F1+ITE; W2+F1+ITE+INFOS; W2+F2b+ITE; W2+F2b+ITE+INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,INFO,ZERO (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: INFO,ZERO | 16 / 40 | 48/108 |
| 103 | IT+SET+FR+INF+NUL | 324 | 192 | INFOS; W2+F1+F2b+ITE; W2+F1+F2b+ITE+INFOS; W2+F1+ITE; W2+F1+ITE+INFOS; W2+F2b+ITE; W2+F2b+ITE+INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,INFO,NULL (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: INFO,NULL | 16 / 40 | 48/108 |
| 104 | IT+SET+FR+ZER+NUL | 108 | 96 | W2+F1+F2b+ITE; W2+F1+ITE; W2+F2b+ITE | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,ZERO,NULL (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: ZERO,NULL | 8 / 20 | 24/36 |
| 105 | IT+SET+12+INF+ZER | 108 | 64 | INFOS; W2+ITE; W2+ITE+INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,H12,INFO,ZERO (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,H12,INFO,ZERO | 0 / 0 | 0/36 |
| 106 | IT+SET+12+INF+NUL | 108 | 64 | INFOS; W2+ITE; W2+ITE+INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,H12,INFO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,H12,INFO,NULL | 0 / 0 | 0/36 |
| 107 | IT+SET+12+ZER+NUL | 36 | 32 | W2+ITE | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,H12,ZERO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,H12,ZERO,NULL | 0 / 0 | 0/12 |
| 108 | IT+SET+INF+ZER+NUL | 108 | 64 | INFOS; W2+ITE; W2+ITE+INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,INFO,ZERO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,INFO,ZERO,NULL | 0 / 0 | 0/36 |
| 109 | IT+FR+12+INF+ZER | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,H12,INFO,ZERO (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: H12,INFO,ZERO | 0 / 16 | - |
| 110 | IT+FR+12+INF+NUL | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,H12,INFO,NULL (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: H12,INFO,NULL | 0 / 16 | - |
| 111 | IT+FR+12+ZER+NUL | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,H12,ZERO,NULL (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: H12,ZERO,NULL | 0 / 8 | - |
| 112 | IT+FR+INF+ZER+NUL | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,INFO,ZERO,NULL (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: INFO,ZERO,NULL | 0 / 16 | - |
| 113 | IT+12+INF+ZER+NUL | 36 | 24 | INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | ITB,H12,INFO,ZERO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: H12,INFO,ZERO,NULL | 0 / 0 | - |
| 114 | SET+FR+12+INF+ZER | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,H12,INFO,ZERO | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: H12,INFO,ZERO | 8 / 0 | 24/36 |
| 115 | SET+FR+12+INF+NUL | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,H12,INFO,NULL | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: H12,INFO,NULL | 8 / 0 | 24/36 |
| 116 | SET+FR+12+ZER+NUL | 36 | 36 | - | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,H12,ZERO,NULL | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: H12,ZERO,NULL | 4 / 0 | 12/12 |
| 117 | SET+FR+INF+ZER+NUL | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,INFO,ZERO,NULL | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: INFO,ZERO,NULL | 8 / 0 | 24/36 |
| 118 | SET+12+INF+ZER+NUL | 36 | 24 | INFOS | - | W2,H12,INFO,ZERO,NULL | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: W2,H12,INFO,ZERO,NULL | 0 / 0 | 0/12 |
| 119 | FR+12+INF+ZER+NUL | 36 | 24 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | F2b,H12,INFO,ZERO,NULL (dropped N_FRW) | Rm/OPEN/OPEN/L/OPEN/S/S | BITS | - | - | F2b; adds nothing: H12,INFO,ZERO,NULL | 0 / 0 | - |
| 120 | IT+SET+FR+12+INF+ZER | 324 | 192 | INFOS; W2+F1+F2b+ITE; W2+F1+F2b+ITE+INFOS; W2+F1+ITE; W2+F1+ITE+INFOS; W2+F2b+ITE; W2+F2b+ITE+INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,H12,INFO,ZERO (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: H12,INFO,ZERO | 16 / 40 | 48/108 |
| 121 | IT+SET+FR+12+INF+NUL | 324 | 192 | INFOS; W2+F1+F2b+ITE; W2+F1+F2b+ITE+INFOS; W2+F1+ITE; W2+F1+ITE+INFOS; W2+F2b+ITE; W2+F2b+ITE+INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,H12,INFO,NULL (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: H12,INFO,NULL | 16 / 40 | 48/108 |
| 122 | IT+SET+FR+12+ZER+NUL | 108 | 96 | W2+F1+F2b+ITE; W2+F1+ITE; W2+F2b+ITE | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,H12,ZERO,NULL (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: H12,ZERO,NULL | 8 / 20 | 24/36 |
| 123 | IT+SET+FR+INF+ZER+NUL | 324 | 192 | INFOS; W2+F1+F2b+ITE; W2+F1+F2b+ITE+INFOS; W2+F1+ITE; W2+F1+ITE+INFOS; W2+F2b+ITE; W2+F2b+ITE+INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,INFO,ZERO,NULL (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: INFO,ZERO,NULL | 16 / 40 | 48/108 |
| 124 | IT+SET+12+INF+ZER+NUL | 108 | 64 | INFOS; W2+ITE; W2+ITE+INFOS | {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_MEASPHYS}; {N_QTOPO} | W2,ITB,H12,INFO,ZERO,NULL (dropped N_CORR) | L/NBm/OPEN/NBm/OPEN/NBm/Rg | none | HOLD,LOOP | - | ITB; adds nothing: W2,H12,INFO,ZERO,NULL | 0 / 0 | 0/36 |
| 125 | IT+FR+12+INF+ZER+NUL | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | F2b,ITB,H12,INFO,ZERO,NULL (dropped N_CORR, N_FRW) | Rm/NBm/OPEN/NBm/OPEN/NBm/S | BITS | HOLD | - | F2b,ITB; adds nothing: H12,INFO,ZERO,NULL | 0 / 16 | - |
| 126 | SET+FR+12+INF+ZER+NUL | 108 | 72 | INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_DCTC,N_FRW} | W2,F1,H12,INFO,ZERO,NULL | Rm/OPEN/OPEN/L/OPEN/Rg/Rg | BITS | - | LOOP | W2,F1; adds nothing: H12,INFO,ZERO,NULL | 8 / 0 | 24/36 |
| 127 | IT+SET+FR+12+INF+ZER+NUL | 324 | 192 | INFOS; W2+F1+F2b+ITE; W2+F1+F2b+ITE+INFOS; W2+F1+ITE; W2+F1+ITE+INFOS; W2+F2b+ITE; W2+F2b+ITE+INFOS | {N_2BVIA,N_FRW}; {N_2BVIA,N_KEYING}; {N_CORR,N_MEASPHYS}; {N_CORR,N_QTOPO}; {N_DCTC,N_FRW}; {N_DCTC}; {N_MEASPHYS}; {N_QTOPO} | W2,F1,ITB,H12,INFO,ZERO,NULL (dropped N_CORR) | Rm/NBm/OPEN/NBm/OPEN/NBm/Rg | BITS | HOLD,LOOP | - | W2,F1,ITB; adds nothing: H12,INFO,ZERO,NULL | 16 / 40 | 48/108 |
| 128 | (readings only) | 3 | 3 | - | - | RI | L/OPEN/OPEN/L/OPEN/Rg/Rg | none | - | LOOP | none; adds nothing: RI | 0 / 0 | - |

## 7. Not tested by instrument, with the reason (no silent caps)

Every variant is screened. At 1 ly, N = 7, the **288 JOINT variants** are covered by T-A, T-B, T-E and T-K. The other
7,903 are not tested by instrument. That 7,903 + 288 = 8,191 is a partition identity, STRUCTURAL (*wave 4:* 5,951 +
192 = 6,143):

| reason (1 ly, N = 7) | variants |
|---|---|
| INCONSISTENT: clash (c) or (d); nothing to test | 2,432 |
| SINGLE CONTRIBUTOR: one member's result covers the variant's; graded in that member's report | 3,840 |
| NO MEMBER CONTRIBUTION: anything removed is the geometry's, the board's or a premise's | 959 |
| INDEPENDENT: two or more single-member results, none joint; each graded in its member's report | 672 |

At 1 AU, N = 7 (2,048 W2 variants): 288 JOINT (T-A, T-B, T-E, T-K; T-G for the H12 classes), 896 inconsistent, 528
single contributor, 240 no member contribution, 96 independent. *Wave 4 first said* 1,536 W2 variants: 192, 768, 352,
160, 64 (*wave 3 first said* 96 JOINT and 448 single
contributor: the 96 {W2, F1}-type variants without H12 are now JOINT through support 2). The variant-by-variant list comes from `python3 combine.py --json PATH`.

## 8. Named hypotheses

**Conditional named premises** (assumed only inside a support; every support listed):

- **N_EPS** — support 1 of W2 × F1: removal premise ε > ε_any(L, N) for nlcontrol's Hamiltonian, carrying R_W2's
  H-COHERE, H-NLCONTROL-FORM, H-BORN-AT-BOB and H-BLOCK; tied to the cell by B-EPSWIN under the window set W_W2 (E-WIN).
  Wave 4: where the window computed from the unread value is empty, N_EPS stays possible through the OPEN pathway
  N_WREAD. **Wave 7:** the window set is **W_W2R** = {H-MAP, H-TRANSFER, H-SPIN, H-DILUTION} (`settle.W_W2R`), the
  values READ; at 1 AU, N = 10³ also H-SAME-EPS; N_WREAD retired. Every pair count assumes Bell pairs (H-NEARMAX).
- **N_W2ANC** (wave 4) — support 2 of W2 × F1, R_W2′: H-COHERE, H-BORN-AT-BOB, H-EXTEND (derived, not computed) and
  H-FIELD-W2 (max‖H‖T ≈ 1.43-1.56 within the drift time). Zero-error; no H-BLOCK, no H-NLCONTROL-FORM. Window
  **unevaluated**: no READ bound maps onto its field (H-MAP not established), so the screen never makes it
  inadmissible — **assuming it cannot fail (STRUCTURAL in the named census)**, as for N_H12W. Not evidence a drift
  exists.
- **N_DCTC** — a CTC at Bob, H-DCTC, H-DCTC-CONVENTION C2, H-DCTC-SELECT. A CTC is not shown to exist. Its four-axis
  figure, 1 pair per teleported qubit, is that construction's; the route is ≤ 1 with its minimum OPEN (BHW 0811.1209v2
  p.4: unbounded if CTC qubits are free).
- **N_SIGKEY** (H-SIG-COR); **N_CORR** (H-CORRIDOR-MODEL, a Lorentzian quotient); **N_KEYING** (H-KEYING, the
  docket's); **N_FRW** (H-FRW-EXACT + H-NOT-DE-SITTER; also excludes CTCs); **N_2BVIA** (H-2B-VIA-CORRIDOR).
- **N_QTOPO** — ITB's corridor is not a classical Lorentzian object. **No READ source.**
- **N_MS17** — MS p.17, READ; a non-traversable bridge only.
- **N_MEASPHYS** (H-MEASURE-PHYSICAL) — no source. **N_H12W** (H-12-CARRIER + H-12-W) — no READ model.
- *Withdrawn:* **N_FRAME3b** (presupposes F1); H-SLICE-INTRINSIC named, not credited.

**Wave 5 (M's rulings; named, each carried as a hypothesis, none seated):**

- **H-INFO-SHAPE** (literal `SHAPE`), M's ruling, verbatim: *"Teleportation carries no physical substance, but does
  carry information (non physical properties/bounds that give shape to the geometry at the seat)"*; the substance
  comes *"from the seat"*. Commitment C-SHAPE: SHAPE ⇒ RECV.
- **H-SHAPE-ENCODING** (measure.py's, carried here): H-INFO-SHAPE is encoded as "a holder / the substance is at the
  seat". An encoding is a choice, and it is named so the verdict says what it rests on.
- **H-INFO-S** (literal `INFOS`): kept as the **alternative reading**. Its clash with B-RECV stands and is history
  (M ruled 2026-10-03).
- **H-SEAT-GLOBAL**: the relocation O-MATTER → O-SEAT is applied in every variant, because M's ruling concerns the
  obstruction itself. It is not credited to the SHAPE literal.
- **H-C3**: renormalisable couplings carry no net B or L (`massform.HIGGS_COUPLING_CARRIES_B_OR_L` False). S10's
  refusal as a supply and S13's "forms no baryons" both rest on it. LEDGER: a higher-dimension operator carrying B or L
  would reverse it. S10's other conditions are C1/P-UNIFORM, C4 (D29's bridge), C5 and H-UNSOURCED-SEAT.
- **H-SEAT-S12** (ALTERNATIVE, adopted nowhere): the pair route S12 read as a supply at the seat, through the OPEN
  pathway N_S12 used only in that alternative. M-apply places S12 beside O-SEAT and does not credit it; its energy
  would itself have to be at the seat (D23).
- **E-SEAT** (encoding choice), corrected in wave 6 (V4-1 #1): O-SEAT's removal is tested against S10, S13 and S5.
  *Wave 5 first said* "O-SEAT's removal is tested only against S10 and S13, the two routes M-apply grades it against. S5
  (reconstruction from stock) needs the stock already at the seat (D23), so it is not a supply." That reason inverted
  M's *"Yes, from the seat"*, and the stock condition is **D25**, not D23: D23 binds S5's **channel** (O-BITS), not its
  substance.

**Wave 6 (F-combine; named, each carried as a hypothesis, none seated):**

- **H-SEAT-ROUTES** (named alternative): the seat's supply is restricted to M's two named tests, S10 and S13. M named
  two tests, not the only routes, so the restriction is a choice; it is the record's carrying, not M's words. Under it
  O-SEAT is LEFT (mutate `seat-routes`; 5,759 / 1,152 variants).
- **H-SEAT-S5** (the adopted grade, F-alone's): the board's supply-from-the-seat route S5, reconstruction from
  destination stock (LEDGER S5 OPEN; `massform.RECONSTRUCTION_SURVIVES` True: NOT REFUSED by M's mechanism, the flag
  reducing to transit.CARRIES_SUBSTANCE False), shown only if the D25 stock gate holds (LEDGER D25 OPEN, unchecked at
  every destination) — the OPEN pathway **N_S5**. O-SEAT: OPEN via N_S5 (5,759 / 1,152 variants). S5's price per reconstruction is not re-derivable (DOCKET 56's instrument owed).
- **H-LINEAR** (carried from measure.py): S13's nucleon figure 1.716e-3 is first order; the ~0.998 share already at
  the seat is an estimate, not a bound (as a bound OPEN). The exact fact is H-C3's: S13 forms no baryons.
- **Z6** (drift rule): O-SEAT OPEN via N_S5 only reads {N, OPEN} (section 2).

**OPEN pathways** (never assumed in a removal; wave 4: held **false** whenever premise sets, supports and accounts are
computed, and set one at a time only by the OPEN test): **N_WREAD** (wave 4: a READ of the Weinberg-family values could
open support 1's window where the unread value closes it); **N_XI** (ξ > 0); **N_QEIC** (new: outside {H_flat, H-PATH,
H-MIN-SCALAR}; curved-space QEIs NAMED-NOT-READ); **N_EPSG** (KR pp.13-14); **N_VAC** (Reznik READ; the window
0.91 L/c < T < L/c DERIVED-FROM-READ); **N_EQUIL** (EGJ out of equilibrium, ITJ's); **N_ILFREE** (no source);
**N_S5** (wave 6: the D25 stock gate holds at the destination and S5's reconstruction from that stock is shown; the
board's route, open in every variant, assumed in no removal).

**Wave 7 (D68 wave 2; named, each carried as a hypothesis, none seated):**

- **W_W2R** (`settle.W_W2R`): support 1's window premises once the values are READ — H-MAP (how each paper's ε maps onto
  nlcontrol's; the full texts, behind a login wall and not read, may carry each paper's convention: OPEN), H-TRANSFER,
  H-SPIN, H-DILUTION.
- **H-SAME-EPS** (W2A-limits): the four experiments bound one common parameter. It decides only (1 AU, 10³, reading A).
- **H-BEFRAC** (W2A-limits): a binding-energy-fraction limit converts to a frequency through B/A (AME2020 values, not
  the papers' own tables; checked on Majumder's own pair). **H-ERRATUM**: Chupp & Hoare's erratum (PRL 66, 120) is
  NAMED-NOT-READ. Both touch only Bollinger's and Chupp-Hoare's limits.
- **vacuum.py's nine** (the LEFT-IF set of O-MAKE-DIST): H-UDW, H-PERTURB, H-O4-FLOOR, H-MINK-VAC, H-SPACELIKE, H-LOCC,
  H-IID, H-NEARMAX, H-PROBE-OPERATED; assumed together they are the named reading **H-VAC-LEFTIF** (mutate
  `vac-left-if`, LEFT in every variant). **H-NEARMAX** also qualifies every W2 × F1 pair count.
- **E-NLDIST** (encoding choice): N_NLDIST is encoded with W2 ("W2-type", vacuum.py); the wider reading (W2, W1, KR or
  the D-CTC), adopted nowhere, is censused (3,648 more variants at 1 ly, 0 at 1 AU). N_W2WEAK is encoded with SIG.
- **Z2′** (drift rule): O-MAKE-DIST OPEN via the vacuum pathways only reads {N, OPEN}.
- **seat.py's hypotheses**, carried into N_S5's text and not into any screen atom: H-PAYLOAD, H-STOCK-PROXY,
  H-ACEN-RATIO / H-CONATAL, H-BODY-ACCESS, H-DEVOL-PROXY, H-KINETIC, H-EM-CARRIER, H-ONE-POL, H-FEW-MODES,
  H-CHECK-AT-ORIGIN.

**OPEN pathways, wave 7:** **N_WREAD** and **N_VAC** are **retired** (`HISTORY_OPEN`; each restored only by its history
mutation, `wave6-WREAD` / `wave6-NVAC`). New: **N_NLDIST** (with W2), **N_W2WEAK** (with SIG), **N_VACNP** (the
board's) — vacuum.py's, none computed. The rest of the list above stands.

**Encoding choices, named:** W2 is C2; without a preferred slicing C2 defines no channel. The window premises are held
fixed (**E-WIN**), except that their NAMED-NOT-READ values enter as the OPEN pathway N_WREAD (wave 4); refusing
H-TRANSFER without H-12 is still not screened. Support 2's window is unevaluated and not screened at all (**E-WIN2**,
wave 4): `support2_field_rows` reports what it would need (‖H‖ ≥ max‖H‖T · c/L) beside the unread bound only as if
H-MAP-W2 held, which is adopted nowhere. O-MAKE and O-LOOP are each split in two. A CTC releases only Geroch's compact case (O-MAKE-TOPO stays
bound). Under ITE, MS fn.1 commits the bridge non-traversable; under ITJ the throat is geometric. R-INDEX releases
nothing without H-IT. A corridor network is present in every variant. Absences are part of the variant (closed world).
**Carried through unchanged:** A1's §2 list (incl. H-BLOCK, H-QUBIT-DRIFT, H-EXTEND); A2's H-CMB-IS-COSMIC and
H-KILLING-SEARCH; A3's H-ALT, H-FAITHFUL and H-R; A4's H-QUDIT, H-ER=EPR, H-PATH, H_flat and H-MIN-SCALAR. Wave 4: A1's H-FIELD-W2
(in N_W2ANC) and H-KR-TS (beside C-KR: KR's foliation dependence, 2511.15935v1 p.4, not shown to be a signal).
**Wave 5:** the support-1 window flag "ADMISSIBLE GIVEN W_W2" (a flag, not a premise; `settle.window_given`), and
**H-MAP-W2** (support 2's field read against the unread precession bound), still adopted nowhere and now reported per
member.

## 9. Sources

| source | status | used for |
|---|---|---|
| Maldacena & Susskind, arXiv:1306.0533v2 | READ (wave 1) | fn.1 p.2; §3.1 p.16; §3.2 pp.16-17; p.17 (N_MS17); §5.4 pp.36-37 |
| Reznik, arXiv:quant-ph/0212044v2 | READ (wave 1); full text pp.1-15 re-READ by W2B-vacuum (Figs. 1-2 reproduced) | p.1; p.10; p.12 Fig. 2; N_VAC (wave 1-6); the compact-window boundary (wave 7, computed by vacuum.py) |
| Majumder et al., PRL 65, 2931 (1990); Walsworth et al., PRL 64, 2599 (1990); Bollinger et al., PRL 63, 1031 (1989); Chupp & Hoare, PRL 64, 2261 (1990) | **READ (abstract)** by W2A-limits, via Firecrawl scrape of the publisher's public abstract pages (route recorded in `settle.BOUNDS_WEINBERG`); used here through settle, never retyped | support 1's window (W_W2R; the tightest, Majumder 3.8 µHz; H-SAME-EPS from the four) |
| Reznik-Retzker-Silman quant-ph/0310058v2; Pozas-Kerstjens & Martín-Martínez 1506.03081v7; Tjoa & Martín-Martínez 2109.11561v3; BBPSSW quant-ph/9511027v2; BDSW quant-ph/9604024v2; Vidal & Werner quant-ph/0102117v1; Verstraete & Verschelde quant-ph/0203073v3; Chen et al. 1310.3530v2 | READ via alphaXiv by W2B-vacuum (pages in vacuum.py); Horodecki ×3 and Marcovitch et al. READ (abstract) | N_VAC's split, O-MAKE-DIST's LEFT-IF set and pathways, through `vacuum.py` |
| Faria et al. 2202.05188v1; Brugger et al. 1609.09757v3; Morel 1805.00929v1; Kervella et al. 1611.03495 (abstract); Lachmann-Newman-Moore cond-mat/9907500v1; Bekenstein PRL 46, 623 (abstract) | READ by W2C-seat (routes in seat.py) | N_S5's content at Proxima, through `seat.py` |
| Porto de Mello, Lyra & Keller 0804.3712v2; Hinkel & Kane 1304.0450v1; BDSW quant-ph/9604024v2 p.29 and Table 1 p.24; Faria 2202.05188v1 Table 1 p.2 (parallax) | READ via alphaXiv by W2-fix (routes in seat.py, vacuum.py, settle.py) | N in α Cen A (N_S5's text); the B_x component map (vacuum.py G6-G8); Proxima's second READ distance (settle.PROXIMA_DISTANCES_READ) |
| Eling-Guedens-Jacobson, gr-qc/0602001v1; Jacobson gr-qc/9504004v2 | READ by A4 | N_EQUIL, ITJ |
| Brun-Harrington-Wilde, arXiv:0811.1209v2 | READ by A2 (pp.1-4 re-READ in wave 3) | N_DCTC, via `frame.four_basis_c2_table` and `bb84_c2_table` |
| Hsu, arXiv:2511.15935v1 | READ by A1 (wave 3; p.4 in wave 4) | N_FRAME3b withdrawn: H-FRAME3b presupposes F1; H-KR-TS beside C-KR |
| Melnychuk et al., arXiv:2411.09611v1 | **READ this pass** (alphaXiv, pp.1-8) | searched for a restatement of the 1989-90 Weinberg-family values: none. Its bound, \|ε\| ≲ 1.15e-12 (90% CL, p.1, p.7), is on the Kaplan-Rajendran causal electromagnetic nonlinearity (dimensionless; "(A^μ + ε⟨Ψ\|A^μ\|Ψ⟩)J^μ", p.1), not on a Weinberg-form precession rate in s⁻¹, so no H-MAP carries it onto ε_max: N_WREAD stays OPEN (*wave 7:* N_WREAD retired — the 1989-90 values were READ at the publisher's pages by W2A-limits) |
| `LEDGER.md` lines 50, 67, 70, 181 | READ (wave 4), never written | B-RECV's conditions beside clash (d) |
| `LEDGER.md` rows S10, S12, S13 | READ (wave 5; `measure.ledger_row`, `board_flags`), never written | B-S10 (REFUSED), B-S13 ("It forms no baryons (C3: the elements were already there)"), the H-SEAT-S12 alternative (OPEN, priced) |
| `LEDGER.md` rows S5, D23, D25 | **READ this pass** (`board_flags`, `measure.seat_route_s5`), never written | B-S5 / N_S5 (S5 OPEN: the reconstruction route; D25 OPEN: the destination stock gate); D23 binds S5's channel |
| `../stockgate.py`, via `measure.seat_route_s5` | imported, never copied | D25's feedstock for the 70 kg payload (749.1 kg CI chondrite, 1.338e5 kg photosphere, P binding); GATE is condition text |
| `M-RULINGS-2026-10-03.md` / CHARTER.md (M's rulings, verbatim) | READ this pass | H-INFO-SHAPE, O-SEAT |
| `../massform.py` (DOCKET 65), via `measure.seat_supply` | imported, never copied | MECHANISM_VERDICT, HELD_SEAT_ROUTE, HIGGS_COUPLING_CARRIES_B_OR_L, the S13 price figures |
| the four A-reports and their instruments (wave 3) | imported and re-run | every ground; each READ citation is the owning A-report's |
| `transit.py`, `emtension.py` | read, never written | B-RECV, B-LOCC, C-ITE |

Wave 6: no external source was read this stage and no host refused a request; the new figures are imported
(`measure.seat_route_s5`, `stockgate`) or READ from the board (LEDGER S5, D23, D25). F-alone, the stage before, READ
CODATA 2022 (arXiv:2409.03787v1) and met 403s at ciaaw.org, www.ciaaw.org, iupac.qmul.ac.uk and physics.nist.gov
(reported there, not routed around). Wave 5: no arXiv source was read this stage, and no host refused a request. The new figures are imported or READ from
the board (LEDGER rows, M-RULINGS). Wave 4: one source READ (2411.09611v1, above); every other figure is computed by an imported instrument or READ by its
owning A-report. No host refused a request (no 403). *Wave 3 first said* "No arXiv source was re-read in this stage".

## 10. Findings (recorded, not repaired)

*Wave 7 notes, appended; the findings below are kept as written, and where wave 7 moved one the note says so.*
Finding 1's "admissible given W_W2, flagged, not settled" now reads **ADMISSIBLE given W_W2R** and its "OPEN via N_WREAD
without H12" reads **EXCLUDED given W_W2R** (at 10³ also H-SAME-EPS). Finding 6 is restated as finding 17. Finding 10's
"N_EPS at the unread limit" is at the READ limit, the same number. Finding 14's first sentence is superseded by
finding 18.

1. **At most one obstruction is removed by the hypotheses themselves, in any consistent variant and account, and it is
   O-BITS** — by W2 × F1 (JOINT) with two supports: R_W2 (N_EPS; at 1 ly, N = 7 and 1 AU, N = 10⁶ **admissible given
   W_W2, flagged, not settled** (wave 5); at 1 AU, N ≤ 10³
   OPEN via N_WREAD without H12, REMOVED-IF with H12 + N_H12W) and R_W2′ (N_W2ANC; zero-error, window unevaluated, so
   in both cells); or by clause 2b's D-CTC (conditional on N_DCTC, at any distance, O-LOOP reintroduced). *Wave 3 first
   said* one support, and "at 1 AU, N ≤ 10³ only with H12 + N_H12W". *Wave 2 first said* "the most is three"; *wave 1*
   "four of the six-way split, with O-HOLD REMOVED".
2. **H-SETTLE alone removes nothing**: the drift needs H-FRAME's slicing. *Wave 2 first said* {W2} alone O-BITS
   REMOVED-IF {W2; N_EPS, N_FRAME3b}.
3. **O-HOLD, O-MAKE-TOPO and the corridor form of O-LOOP are at most NOT-BOUND-IF**, under ITB + N_QTOPO (no READ
   source); what the non-geometric corridor costs is OPEN (N_ILFREE).
   **D66-RULINGS (M-RULINGS item 28):** where a geometric throat is possible -- every consistent variant without
   ITB's non-geometric premise -- O-MAKE-TOPO's own status is OPEN via N_WNCC (specthm's W-create-ncc, OPEN at its
   owner; M-S1A-P3 as a board ruling), not LEFT: 3,840 of 5,760 at 1 ly (the board alone included) and 960 of 1,152 at
   1 AU move LEFT -> OPEN, and N_WNCC joins the removal's via list beside the remaining 1,920 / 192 NOT-BOUND-IF rows.
   Still never removed. *D68 wave 2 graded those 3,840 / 960 LEFT.* *Stated exactly (D66-RULINGS verifier, 2026-10-05;
   "where a geometric throat is possible -- every consistent variant without ITB's non-geometric premise" kept as first
   written): the 3,840 / 960 verdict moves are exactly the variants where Geroch/Tipler bind, **neither ITE nor
   ITB-without-RQ**. ITE variants also hold a forced geometric throat but read NOT-BOUND-IF {ITE; N_MS17}, and
   ITB-without-RQ variants NOT-BOUND-IF {ITB; N_QTOPO}; those 1,920 / 192 move only their removal's via list
   (N_ILFREE -> N_ILFREE, N_WNCC).*
4. **O-LOOP's corridor removal is the geometry's** (exact FRW, N_CORR) and holds only in accounts without N_QTOPO; the
   two corridor accounts clash. Signal loops are removed by N_SIGKEY; the D-CTC reintroduces a loop.
5. **O-SEAT ("supply at the seat", which replaces O-MATTER by M's ruling) is removed or not-bound in no consistent
   variant**: **OPEN via N_S5** under H-SEAT-S5 (the board's route S5, reconstruction from destination stock, with the
   D25 gate unchecked: removed only if both are shown), **LEFT** under the named H-SEAT-ROUTES (S10 REFUSED as a supply;
   S13 forms no baryons, exact under H-C3, so every baryon must already be at the seat; the mass share already there is
   ~0.998 at first order, H-LINEAR, an estimate). *Wave 5 first said* "survives every consistent variant ... so ≥ 0.998
   of the payload must already be at the seat" (V4-0 #3, #4; V4-1 #1). **Clash (d) is ruled**: under H-INFO-SHAPE it is dissolved by relocation (SHAPE ∧ B-RECV SAT; SHAPE in
   no core), not removed by assertion — M's ruling, encoded as C-SHAPE; z3 shows only that the encoding is consistent
   (STRUCTURAL, V4-0 #2). H-INFO-S, kept as the alternative, still clashes with B-RECV in all 2,048 of its
   variants. *Wave 4 first said* "O-MATTER survives every consistent variant ... M's to rule".
6. **O-MAKE-DIST survives every consistent variant** (OPEN via N_VAC only).
7. **H-ZERO, H-NULL, H-INFO's necessity reading and (wave 5) H-INFO-SHAPE are UNTESTED-BY-SCREEN** (they change
   nothing in 4,096, 4,096, 2,048 and 2,048 variants; *wave 4:* 3,072, 3,072, 2,048). *Wave 2 first said* ZERO and NULL were exercised through N_EQUIL.
8. **H-FRAME's two clauses do not contradict each other as M states them**; exact FRW excludes clause 2b's corridor
   route and its D-CTC (a global time function admits no CTC).
9. **ER=EPR with W2 is INCONSISTENT-AS-ENCODED**, and ER=EPR's linearity also excludes the D-CTC channel.
10. **The first transit can beat light with a midpoint source**, conditionally (N_EPS at the unread limit, H-C2, F1,
    H-BLOCK): 0.50153 yr after the source fires, against light's 1 yr. One-end distribution cannot.
11. **Interference exists**: clause 2b undoes the corridor loop removal; R-QUANTUM undoes ITB's non-binding; ITE undoes
    the D-CTC.
12. **One disagreement with the A-reports remains, explained**: A2's partial non-binding of O-MAKE (vocabulary, not a
    fault). (Wave 6: A3's O-SEAT grade moved to OPEN; with S5/D25 encoded the screen agrees, under rule Z6, with no new
    whitelist entry; under H-SEAT-ROUTES exactly that row would disagree.) *Wave 3 first said* two, the second A3's missing corridor NOT-BOUND-IF on O-LOOP — repaired by R3-alone.
13. **The pairs-per-qubit figures "1, zero-error" are constructions', not classes'** (wave 4): the W2 class without
    H-QUBIT-DRIFT reaches 2/(log₂d − 1) — 1, 2/3, 1/2 at d = 8, 16, 32 — with no positive floor in the computed range;
    the D-CTC route is ≤ 1 with its minimum OPEN (BHW p.4).
14. **Support 1's 1 AU, N ≤ 10³ exclusion rests on an unread value** (wave 4): OPEN via N_WREAD, not LEFT. **And its
    open windows rest on the same value** (wave 5, V3 problem 3): at 1 ly, N = 7 and 1 AU, N = 10⁶ it is admissible
    given W_W2, flagged, not settled. Support 2 is distance-free in the screen only because no READ bound reaches its
    field. Under H-MAP-W2 (adopted nowhere) it would need 120–131× the unread ε_max at 1 AU under reading A, and
    240–261× under B, across the computed members (123× / 246× for the four-axis member). *Wave 4 first said* "120×",
    with the four-axis member's max‖H‖T beside k = 4's figures (V3 problem 1).
15. **Q-1s moves no grade here** (wave 4): every bit count the screen uses is over non-negative probabilities, where
    Re H = H by definition, and no board holding names the measure's form; H-INFO necessity is inert. Wave 6: the same
    holds for F-alone's calibration corrections (H-NUCLIDE-GROUND with PT-AVERAGE beside it, the H-MASS-CELLS B beside
    AME's convention, the CODATA edition difference, H-BFL-BINDS): no screen commitment names a calibration or a
    weighting.
16. **The seat's supply has a route the record had left out** (wave 6, V4-1 #1): S5 from destination stock, NOT
    REFUSED by M's mechanism, gated by D25 (unchecked everywhere). It makes O-SEAT OPEN, not removed: the 70 kg payload
    would need 749.1 kg of CI chondrite or 1.338e5 kg of stellar photosphere in the arrival aperture, and S5's price per
    reconstruction is not re-derivable.

17. **O-MAKE-DIST survives, relocated rather than open by assumption** (wave 7, vacuum.py): the vacuum's
    entanglement does reach non-communicating probes (TRUE-IF its four hypotheses), but using it as the channel's pairs
    needs the probes to cross and near-maximal pairs need classical messages each way (FALSE-IF its three); the computed
    floor at 1 ly is 2.50 L/c, after the light time. O-MAKE-DIST is LEFT given the nine, OPEN outside them via N_NLDIST
    (with W2), N_W2WEAK (with W2 and a frame) and N_VACNP — in every consistent variant. *Wave 6 said* "OPEN via N_VAC
    only".
18. **Support 1's 1 AU exclusion rests on READ values now** (wave 7, W2A-limits): EXCLUDED given W_W2R at N = 7, and at
    N = 10³ also given H-SAME-EPS (Chupp-Hoare's limit alone would open reading A). The open windows are ADMISSIBLE given
    W_W2R: not excluded, not found. No headline moved, because support 2 (window unevaluated) carries the 1 AU removal.
19. **No wave-2 result touches O-BITS's two classical bits or O-SEAT's grade** (wave 7): the vacuum route's floors
    arrive after light; seat.py makes S5/D25 concrete at Proxima (binder P, measured nowhere in the system) without
    showing or refusing any conjunct.

## 11. Testable predictions

- **{W2, F1}.** Bob's mean σ_y shifts by tanh(2ε(T − t_A)), t_A Alice's measurement time in the preferred slicing:
  0.537, 0.291 or 0 for t_A at the start, middle or end of his window (ε = 0.1, T = 3), under H-C2 and its no-branch
  rule. Frames that order the events differently disagree, so the slicing is measurable through the signal.
- **W2 on partly entangled pairs (T-B).** The shift follows the shared entanglement: 0.240 at S = 0.53 bits, 0.042 at
  S = 0.13 bits, exactly 0 for product pairs.
- **Clause 2b's D-CTC.** None physical: it needs a CTC at Bob, not shown to exist.
- **ITB.** None READ: ITB has no model that predicts anything beyond linear QM's no-signalling.
- **Any complete holder** of the 70 kg definition at R = 1 m has gravitating energy of at least 33-379 J,
  count-dependent: a floor on O-SEAT's holder, not a price (*wave 4 first said* "O-MATTER's holder").

## 12. Open

- **H-MAP** for support 1 (how each paper's ε maps onto nlcontrol's): OPEN — the full texts, behind a login wall and
  not read, may carry each paper's ε convention. **H-SAME-EPS** (decides 1 AU, 10³, reading A), **H-ERRATUM** (Chupp & Hoare's erratum
  NAMED-NOT-READ) and **H-BEFRAC** (the papers' own binding-energy tables not read): OPEN (wave 7).
- **O-MAKE-DIST outside vacuum.py's nine hypotheses** (wave 7): N_NLDIST (a non-linear local operation raising the
  pair's entanglement), N_W2WEAK (W2 on many weak pairs), N_VACNP (harvesting outside H-UDW / H-PERTURB) — none
  computed; no READ upper bound on harvestable negativity over every window; H-IID; gaps above ΩT = 40 not scanned; the
  minimum number of two-way rounds over all distillation protocols not known.
- **N_S5 at Proxima** (wave 7, seat.py): P and N abundance of any body in the arrival aperture (P in no Proxima-system
  star either, in the sources read; N measured in α Cen A only, "solar" -- W2-fix); Proxima b's primitive status
  (unconstrained by Brugger 2016, which models water only); its true mass (only m sin i is READ); accessible mass and the aperture; E_fab; m_set; H-CONATAL; which count is the specification (H-ALT).
- *Closed in wave 7* (kept as history): "The Weinberg-family values (Majumder+ 1990 and kin): NAMED-NOT-READ; pre-arXiv;
  2509.04320v1, 2511.15935v1 and (this pass) 2411.09611v1 carry none. A READ would settle N_WREAD: support 1 at 1 AU,
  N ≤ 10³ stays OPEN until then." — READ (abstract) by W2A-limits at the publisher's public pages; the cell is EXCLUDED
  given W_W2R.
- Support 2's window: unevaluated (no H-MAP for its field; H-FIELD-W2 unbounded by any READ source); H-EXTEND derived,
  not computed. The W2 class capacity without H-BORN-AT-BOB: OPEN (A1).
- The rest of E-WIN is not screened: refusing H-TRANSFER without H-12 would widen support 1's window (A1 §4b).
- The D-CTC route's minimum pairs per qubit: OPEN (k-axis table not computed, cost).
- Whether KR's foliation dependence (H-KR-TS, 2511.15935v1 p.4) is operational: OPEN.
- N_QTOPO, N_MEASPHYS, N_H12W, N_ILFREE: no READ source.
- **O-SEAT**: an obstruction until the seat's supply is shown, OPEN via S5/D25 (H-SEAT-S5) and LEFT given
  H-SEAT-ROUTES. **Whether S5's supply can be shown at any destination** is OPEN: the D25 gate is unchecked at every
  destination, and S5's price per reconstruction needs DOCKET 56's instrument. Which seat-route reading The Method
  takes (H-SEAT-ROUTES or H-SEAT-S5) is M's. S13's finite nucleon response and its source's fate (H-RELEASE) are OPEN on
  the board; they bear on how much mass returns to templates already at the seat, not on baryon number (H-C3), and
  they leave the ~0.998 share an estimate. Whether S12 counts as a supply at the seat (H-SEAT-S12) is not ruled.
- Sited in signed.py / measure.py (F-alone), listed here so nothing is dropped: whether BFL convex linearity binds The
  Method (H-BFL-BINDS) is M's; **POPULATE-AXES as a calibration is not implemented (OPEN)**; the CIAAW standard atomic
  weights and the NIST Fe II ground configuration are NAMED-NOT-READ at source (403); PT-AVERAGE rests on DOCKET 67's
  raw audit tree (D67-RAW-READ, unverified, not seated).
- Whether any H-IT reading turns H-INFO-SHAPE's "shape" into geometry at the seat: not computed, and no READ source.
- Support 1 wherever its window is open (1 ly and 4.2465 ly, every N; 1 AU, N = 10⁶): **ADMISSIBLE given W_W2R — not
  excluded, not found** (wave 7). *Wave 6 said:* "admissible given W_W2, not settled. Bollinger 1989 and Chupp-Hoare
  1990 have never been checked." — both are now READ (abstract).
- *Closed in wave 6* (kept as history): "O-SEAT LEFT in every variant" with the {S10, S13} restriction unnamed — now
  H-SEAT-ROUTES, named, beside the computed H-SEAT-S5 grade (OPEN).
- *Closed in wave 5* (kept as history): "Clash (d): M's to rule". M ruled on 2026-10-03 for H-INFO-SHAPE, under
  which the clash is dissolved by relocation. INFOS is kept as the alternative, and its clash stands.
- *Closed in wave 4* (kept as history): "A3's R-INDEX grade lacks the corridor NOT-BOUND-IF on O-LOOP" and "A1's
  H-SETTLE-KR × H-12 row ... H12 not load-bearing there" — both repaired by R3-alone and checked here (drift 167/168;
  load-bearing guard 13/13).
