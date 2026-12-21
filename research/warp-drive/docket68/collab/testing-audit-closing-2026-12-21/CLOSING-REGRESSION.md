# Closing regression, 2026-12-21

**Ruling:** M items 600 and 601. Round 9 found nothing to repair. Before the program was called finished, every
script of the nine audit rounds was run again against the final tree, and each output was compared with the one
saved when its round was audited.

**Tree:** `lach-matt/warp-theory-collaboration` at `16ea657`. This is the round 8 head, and its tree
`d6e64c6` is the tree of `main` at `17dabb8` once #46 merged.

**Reproduction:**
- Each round's scripts take the checkout as their first argument; round 1's read it from `AUDIT_ROOT`.
- Outputs are compared as JSON, with timing keys ignored.
- Two scripts needed a change to run:
  - `x_recall` reads `p3_euler.py` by a relative path, so it ran from its own directory.
  - `x2_robust` ends with the binary-fraction trap `0.30000000000000004`, which round 5 refuses as input. It ran
    with that one case catching the refusal.
- Round 1's `p4_sturm` and its two `.txt` outputs come from the command line, not a script, and were not re-run.

## Result

60 scripts ran: 37 outputs are unchanged and 23 differ. Each difference was read, and each is the effect of a
repair that a later round made. No principle that held when its round was audited fails now.

- **Round 1 (5 of 12 differ).**
  - Pauli: the 3 `false` answers on lawful states are now 0.
  - Charge: the 5 violating `true` answers are now 0.
  - The 32 n = 4 states under an under-declared population: `false` → `UNDECIDED`.
  - Rows given in another order now give the same digest.
  - A budget stop is a `REFUSED` trace.
  - Literals need their conventions, and measurements need an error kind.
- **Round 2 (5 of 7 differ).**
  - The two-shell law's 12 violators certified `true` are now 0.
  - Kepler's 0.387 is read as 387/1000.
  - The semiclassical equation carries its Hadamard and conservation hypotheses.
  - The Bell fixtures are refused, because a measurement must state its quantity (C-1 below).
  - The binary-fraction trap is refused as input.
- **Round 3 (2 of 6 differ).** A medium can be declared and m⁻¹ stated; the rest is timing.
- **Round 4 (4 of 7 differ).**
  - s⁻¹ and Hz no longer compare, nor N m and J; J s and °C can now be stated.
  - Budget refusals name `options.<budget>`.
- **Round 5 (4 of 6 differ).**
  - 30 units are accepted (19 before), and 28 of 28 compound units are stated.
  - The 38 violating `true` answers in decimals are now 0.
- **Round 6 (0 of 5 differ).**
- **Round 7 (2 of 6 differ).** The SI's defining identities hold, 17 of 17 (1 before).
- **Round 8 (1 of 6 differ).** `0.10`, `.1` and `0.20` name the declared decimals.
- **Round 9 (0 of 5 differ).**

## Finding

### C-1 — Low. Input errors in the quantity preflight do not name their cause

- **The defect.** `quantity.compare` checks each operand's fields, then its unit. Every failure of either check
  raises the same message, "unexpected operand fields or unit". A missing field, an extra field, a unit that is
  not a string and a unit outside the grammar cannot be told apart.
- **Quantified.** 13 operand faults, each breaking one thing in an operand that is otherwise accepted. All 13 give
  the same message, and none gives a specific one. (`c1_operand_messages`)
  - Missing fields: `quantity`, `error_kind`, `claim`, `conventions`, and `coverage_factor` for a standard error.
  - Extra fields: on a measurement or a literal, `coverage_factor` on a bound, `error_kind` on a literal.
  - Units: not a string, unknown, malformed, or with a fractional exponent.
- **The claim match.** A measurement must be the value its claim record states. Six mismatches, each changing one
  field (the name, unit, value, error, error kind or coverage factor), all give "the claim record does not state
  this measurement". None says which field differs.
- **How it was found.** Round 2's Bell fixture predates the rule that a measurement states its `quantity`, so all
  twelve of its measurements are now refused with this message. The refusal is correct, but the message does not
  say what is missing.
- **Consequence.** No answer is wrong: every fault is still refused. But a user cannot see what to change, and an
  audit cannot tell a missing field from a unit refusal. The binding, by contrast, names each missing and each
  unknown field (`row 0 is missing ['source']`).
- **Not a finding.** SI prefixes (`km/s`) are refused by design. The round 5 log states this, and so does the
  comment above the unit grammar.

## What was not a regression

- **Round 1's symmetry census.** 14 pairs still differ under mirroring (18 before). The script declares no
  coordinate orientation-free, and round 1's repair applies only to declared ones; with m and s declared, the
  round 1 log measured 0 differences. The 4 fewer are trues the gate now withholds.
- **Speed.** A full-box Cauchy–Schwarz evaluation takes 10.6 s on the final tree and 12.4 s on the round 4 head.

## Disposition

C-1 is a repair to make, so under item 601 the loop does not end here. It is repaired on its own branch. A round 10
audit on five principles not used before then tests that head.

## Final re-run, after round 11

C-1 was repaired in #47, round 10 found R10-1, repaired in #48, and round 11 found nothing. Every script of
rounds 1 to 11 was then run once more on the final tree.

**Tree:** `d38e04c`, whose tree `972988b` is the tree of `main` at `24520d1` once #48 merged.

**Reproduction:**
- Rounds 1 to 9 are compared with this record's first re-run (`outputs/rerun/`). Rounds 10 and 11 are compared
  with their own saved outputs.
- The outputs are in `outputs/final/`, and `scripts/final_diff.py` makes the comparison.

**Result.** 73 scripts ran, with no errors.
- **Unchanged.** 65 outputs reproduce exactly.
- **Changed.** The other 8 differ in 26 refusal messages, and in nothing else:
  - 24 are the closing repair's messages, which name the missing field, the refused unit or the differing claim
    field. For example, round 2's Bell fixture now reads `measurement is missing ['quantity']`.
  - 2 are round 10's advice for a long float, in `x2_robust` and `m1_lande`.
- **No decision changed.**

No defect was found, so the loop of item 601 ends here.
