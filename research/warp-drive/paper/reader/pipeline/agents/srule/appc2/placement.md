### Placement

This part and the crosswalk rows below are instructions for merging; they are not appendix text. This file revises
the draft Appendix C (P-APPC, unmerged): the tables are not printed, and each case's approximant is defined by the
rule of sec:appc-rule.

*1. Where the appendix goes.* The sections above, from "## Appendix. The certified approximant {#app:approximant}"
through the last line of [[sec:appc-spot]], form a new appendix file placed after the file of Appendix B
([[app:tables]]) and before the references. Its heading has the form "## Appendix. Title {#app:key}" that the assembler
numbers (the draft's "## Appendix C." is not recognised by it). There is no part after the references: the final part
"Tables of the approximant" of the earlier plan does not exist. The appendix defines the labels of the crosswalk rows,
none defined elsewhere; it was checked in a scratch tree with this placement (lint: only the pending markers listed in
item 2; assembler check: no problems).

*2. Pending items.*
- [[pending:lem-tl5-cip-axis]], [[pending:lem-tl5-f3-residual]] and [[pending:lem-tl5-l7-rates]]: as in the draft.
- [[pending:appc-evolution-identity]] (in [[rem:appc-rhs-origin]]): the identity that the sequence of (c) of
  [[def:appc-cell]] evaluates, in exact arithmetic, the solution of the five equations named there for the five second
  derivatives. Neither the definition nor the certificate uses it; it needs a written derivation from [[eq:appc-regular]]
  (exact divisions by 1 ± x and the solution of a 4 × 4 system of determinant −1/(Ω⁸R)), or the remark can be reduced
  to its last two sentences.
- [[pending:computational-appc-parameters]]: the parameters of [[sec:appc-parameters]] are provisional. They are fixed
  once the ratio of the order-3 certificate to the quantum is measured on certified output, and N_o, N_i once
  the iteration's convergence is measured at the production M in every row; the remark [[rem:appc-rule-defined]] is
  then checked by the execution itself.
- [[pending:computational-appc-targets]]: the targets of [[sec:appc-outcomes]] are the level-four rule targets of the
  constants of [[thm:tl5-hfv]] (the stricter of f and ϱ, ϱ in every case), divided by ten. With sec:tl5-hfw merged the
  ϱ coefficient falls by 3.8–5 decades and the stricter target becomes f, near 10^−29.5, 10^−32.6 and 10^−36.0 for
  (1, D_A), (2, D*) and (1, D*); the evaluation of sec:tl5-hfw settles them, the table and the theorem cited are then
  replaced, and the parameters of [[sec:appc-parameters]] are resized to them.
- [[pending:computational-appc-1a]], [[pending:computational-appc-2d]], [[pending:computational-appc-1d]] and
  [[pending:computational-appc-spot]]: the certified outcomes and every ⟨to be entered⟩ slot of [[sec:appc-spot]]
  (digests of the cases, blocks and hand-off states, block sums, spot coefficients, the intermediate values of the first
  cells, and the parameters of each element's certificate). The case-independent spot values are entered.
- [[pending:ref-ieee-754]]: a bibliography entry for the IEEE standard, for example "[IEEE19] IEEE Standard for
  Floating-Point Arithmetic, IEEE Std 754-2019", cited as [IEEE19]. (A title quoted in the references is exempt from the
  word list of the lint; elsewhere the text says "binary64 format" and defines the arithmetic itself.)
- [[pending:ref-fips-180-4]]: a bibliography entry for the Secure Hash Standard, for example "[NIST15] National Institute
  of Standards and Technology, *Secure Hash Standard (SHS)*, Federal Information Processing Standards Publication 180-4
  (2015)", added to the references and cited as [NIST15].

*3a. The level and the contact order.* As in the draft: the bootstrap is at level N ≥ 6 or at level four, the
certificate order K and the contact order κ are parameters, and hypothesis (a) of [[thm:tl5-hf]] on N₀ is either
weakened to a certified mismatch or met by a reference part carrying the solution's v-derivatives of orders 4 to N + 1
on N₀. In the second case the rule must also define those derivatives, by the transport hierarchy along N₀ in the same
arithmetic; that adds one definition to sec:appc-rule.

*3. Other texts.* The introduction lists the appendices; when this appendix is merged, its sentence on [[app:tables]]
(chapter 01, lines 198–200) gains a clause. Old:

[[app:standard-results]] states the results of the literature that the proofs use, each cited with its number and
page where the cited work gives them; [[app:tables]] prints the coefficients of the explicit polynomials, approximants
and enclosures that the proofs use.

New:

[[app:standard-results]] states the results of the literature that the proofs use, each cited with its number and
page where the cited work gives them; [[app:tables]] prints the coefficients of the explicit polynomials, approximants
and enclosures that the proofs use; and [[app:approximant]] defines the approximant of the continuation argument by an
exactly specified rule, with digests of its output, and bounds its residual.

No chapter refers to the final part or to the tables of the approximant. [[rem:tl5-beyond]] and the closing remarks of
[[sec:tl5-beyond]] will cite [[app:approximant]] when the continuation theorem is stated; that change belongs to the
file that states it.

*4. What was dropped from the draft.* sec:appc-format, eq:appc-linecheck and lem:appc-checks (the printed format and
its line checks) and sec:appc-specimen. eq:appc-sums is kept, in [[sec:appc-digest]].
