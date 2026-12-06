## 3. The provisional targets (item 3)

**Re-runs (computed).** Each is on a copy of PREFLIGHT's evaluator in S/rpflt/run/, with the same environment as its
C7p, read from `pflt/run/runs.done`:
- K₃ table L_1A/L_1S;
- PF_K3FAC 1, PF_CELLF 1;
- PF_GRES from P-RES2's element-chart chunks;
- PF_TAU step,tau,opt,strip;
- mk6's G0L_XL.

| run | rule row f/10 / ϱ/10 | same-floor row | against C7p |
|---|---|---|---|
| RC7p (1, D_A), full rule, pf7 | −21.12201 / −21.08148 (θ 0.75, x 0.25) | −21.12633 / −20.36570 (θ 0.625, x 0.45) | the rule row and all 65 front points bit for bit (25 min) |
| RC7s (1, D\*), pf7, restricted (θ 0.8125, ϑ₂ 0.1, s_b 10⁻³ and 3·10⁻⁴, split 0.95), list maxima set as in item 2 | −28.30874 / −28.04449 (θ 0.8125, s_b 10⁻³, x 0.5) | −28.30874 / −28.03585 (s_b 3·10⁻⁴, x 0.485348) | the rule row field for field (all 30 fields) and the same-floor row bit for bit (24 min, peak RSS 1,847 MB) |

RC7s covers only its restricted set, so its rows below the same floor are that set's and are not compared. C7p's rows
there come from other θ and splits, and `myfront.py` re-reads them from C7p's own record.

**Independent reading of every record (computed).** `rpflt/myfront.py` re-reads each record's rule row and its front
(`pfront`, or `rule_th` where no front was recorded). It applies the rule and the floor itself, with
fl2(v) = ⌊100v + 10⁻⁹⌋/100, and reproduces every row of §7's tables to five decimals:
- C7, C7p, C7g, C7r;
- C7s1.02, C7s1.08;
- the chart-g slack rows, from the C7s fronts shifted by Δ log₁₀ 𝒞_f with the rule recomputed by `shiftrule.py`;
- the front table at 394–399.

Every bracketed figure is the unrounded one rounded down. A few spot checks:
- −21.12201 → −21.13;
- −20.36570 → −20.37;
- −19.98048 → −19.99;
- −24.99998 → −25.00;
- −27.65684 → −27.66;
- −20.51581 → −20.52.

**The rule and the rounding against P-APPC2 (read).**
- P-APPC2 1349–1350: the targets are the level-four rule targets "at the choice that sec:appc-outcomes states, each the
  bound divided by ten and rounded down to two decimals". The choice is "chosen again by the evaluation's rule" (1355).
- PREFLIGHT's figures are log₁₀(bound/10) rounded down, and the rule row is the first row of largest min(f, ϱ), as
  COMB27's evaluator takes it. Both agree with the text.

**What the same-floor row is, and whether the text's rule picks it.**
- *Definition.* It is the row of largest ϱ among the rows whose f/10 rounds down to the rule row's two decimals.
- *The text's rule picks the rule row.* It is the rule's optimum.
- *But the text itself records departing from the optimum, and on the same criterion.* For (2, D\*) the table took
  the record's θ = 0.8125 row, not the optimum (θ 0.875), because "f rounds down to 10^(−24.70) in both rows, and this
  row's ϱ_t is 0.034 decades looser … so its pair is the looser one as printed, and both of its targets come from that
  one row" (P-APPC2 1361–1364). It also says "In three cases these are the rule's optimum" (1359).
- *So the same-floor row is admissible under the text's own practice.* Two conditions:
  - the table states the choice, as thm:tl5-hfaleph4 holds at any choice of the data;
  - both targets come from the one row.
- *Two small differences from the precedent* (n6):
  - The precedent took the pins' own θ. It did not search the front for the largest ϱ.
  - PREFLIGHT's "as COMB27 pinned (2, D\*)" (339–340) describes the same criterion, not the same search.

**What each costs, in (1, D_A) at C7 (computed from C7p's front).**

| row | data | f/10 unrounded [printed] | margin of f above its floor | ϱ_t [printed] | (2,1) margin (§4 below) |
|---|---|---|---|---|---|
| rule | θ 0.75, ϑ₂ 0.03, s_b 3·10⁻⁴, split 0.99, x 0.25 | −21.12201 [−21.13] | 0.0080 | −21.08148 [−21.09] | 0.64 |
| same-floor | θ 0.625, ϑ₂ 0.03, s_b 3·10⁻⁴, split 0.99, x 0.45 | −21.12633 [−21.13] | 0.0037 | −20.36570 [−20.37] | 1.36 |

- The two rows print the same f.
- The same-floor row gives up 0.0043 of unrounded f, so a later downward move of 0.004 drops its printed f to
  −21.14, where the rule row's would survive 0.008. In exchange it gains 0.72 decades of ϱ_t.
- **Neither margin survives M1 or M2.** M1 lowers f by 0.071 (RC7cr, below); M2's enclosures lower it by up to 0.16 more.
  So whichever row is chosen, both printed f targets move again. The choice between the rows is a choice about ϱ_t.
- **Neither row's ϱ_t is robust; the front is.** Once f binds, the rule takes the first row of largest min(f, ϱ), so
  its ϱ is whatever that row carries. The same-floor row's ϱ is the front's value at the printed floor, and the front is
  steep there: a few thousandths of f move it by tenths. §7's own tables show both rows jumping:
  - chart g at ×1.08: rule −20.58, same-floor −20.37;
  - (1, D_A) at ×1.02 against ×1.08: same-floor −20.35 and −20.56, for a 0.025 shift of f.
  What does not jump is ϱ_t a few hundredths of f below the floor: −19.44 at 0.05, −19.21 at 0.10 (C7p).

**The slack rows (computed).**
- Every slack figure of §7 (369–392) and §0 re-reads from the C7s records. The chart-g rows re-compute by shifting.
- Δf at the rule row is log₁₀ 1.02 = 0.00860 and log₁₀ 1.08 = 0.03342 in D_A, as stated.
- **What the slack does not cover (M2, M1).** The slack multiplies the face integrals, 𝔯, ε, R_ϱ, R₀ and sup W per
  cell (patch6, from the diff). It leaves 𝒞_f, the one input R-PHI-C shows can move by up to +0.16 decades.
- In (1, D_A) the text's S_F stands about 0.08 decades above the record (item 1). That is more than the slack's far end
  of 0.033, and it falls on the face integrals alone.
- So "at the slack's far end the f pins fall by a further 0.03–0.07 decades" (390–391) is not an envelope of what the
  text's forms will do. It is a fixed allowance smaller than two known effects.

**M1's effect on the targets (computed: RC7cr, (1, D_A)).**

- **What was run.** RC7cr is C7p on levelM_pf7c.py, with the switches `corner` and `tauw` on and every other setting
  C7p's.
- **Restricted lists.** A full-rule RC7c ran 90 minutes at about a fifth of a core and was stopped by its own time limit,
  with no record (runs.done). So RC7cr is restricted:
  - θ 0.625, 0.6875, 0.75; ϑ₂ 0.03; s_b 3·10⁻⁴; split 0.99, 0.9, 0.8. These hold C7p's rule, same-floor and front rows.
  - The four list maxima are set to C7p's values, by the device of item 2, which reproduces a full-rule row exactly.
  - The full rule's max-min is at least the restricted one's, so its printed f target is −21.20 or higher.

| row | C7p, full rule (the report) | RC7cr, the text's faces (restricted) | (2,1) margin, C7p → RC7cr |
|---|---|---|---|
| rule | −21.12201 / −21.08148 [−21.13 / −21.09] (θ 0.75, split 0.99, x 0.25) | −21.19323 / −20.94121 [−21.20 / −20.95] (θ 0.75, split 0.99, x 0.17) | 0.64 → 0.78 |
| same-floor | −21.12633 / −20.36570 [−21.13 / −20.37] (θ 0.625, split 0.99, x 0.45) | −21.19661 / −20.25430 [−21.20 / −20.26] (θ 0.625, split 0.99, x 0.35) | 1.36 → 1.47 |
| next-floor | −21.12633 / −20.36570 [−21.13 / −20.37] (θ 0.625, split 0.99, x 0.45) | −21.20539 / −20.24386 [−21.21 / −20.25] (θ 0.625, split 0.99, x 0.34) | 1.36 → 1.48 |
| floor − 0.05 | −21.16929 / −19.43547 [−21.17 / −19.44] (θ 0.625, split 0.9, x 0.45) | −21.24746 / −19.36821 [−21.25 / −19.37] (θ 0.625, split 0.9, x 0.34) | 2.29 → 2.36 |
| floor − 0.10 | −21.22578 / −19.20356 [−21.23 / −19.21] (θ 0.6875, split 0.8, x 0.27) | −21.28886 / −19.22148 [−21.29 / −19.23] (θ 0.6875, split 0.8, x 0.25) | 2.52 → 2.50 |

- **f falls by 0.071 at the rule row and 0.070 at the same-floor row** (computed). That is the face integrals'
  prediction at XSC's row: −log₁₀(0.42 · 10^0.1526 + 0.58) = −0.0707, with S_M's share 0.58 from PREFLIGHT's §5.
- **The printed f pin moves from −21.13 to −21.20.**
- **ϱ_t rises by 0.11 to 0.14** at the rule and same-floor rows. This is incidental: the rule re-chooses x, 0.25 → 0.17
  and 0.45 → 0.35.
- **The (2,1) margin at the rule row rises from 0.64 to 0.78.** The front a few hundredths below barely moves.
- **One caution.** The one front row common to both runs (θ 0.6875, split 0.8, x 0.25) moved by only −0.032 in both f and
  ϱ. So the shift is not uniform over rows, and a full-rule run should confirm the rule row.
- **(2, D_A) was not re-run.** From its face integrals, f falls by about 0.049 at XSC's row (estimated).
