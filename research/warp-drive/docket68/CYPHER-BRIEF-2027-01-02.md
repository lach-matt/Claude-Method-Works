# The cypher program: a full brief (what it is, how to run it, how to put a question, what it has been used for)
*[The old session's account, 2027-01-02, by one hand and with no second reader. It is a guide and no part of the
record: where it and `M-RULINGS-2026-10-03.md` differ, the record holds. Every command in part 4 was run on that day,
here at this repository's head and in the collaboration's repository at its `main`, `869e67fa`, which hadn't moved
since 2026-12-23. Two lines there stand for a file of your own and were run on a small made-up table; the runner
in the last line of part 4 wasn't run that day. M's words are quoted from the record.]*

M, to the old session after item 1083: «Would you also please provide a full brief of the cypher program,
instructions,  uses etc» **This message is not yet an item of the record.** The old session stopped writing the record
at 1083, so the new session records it, typing kept, as its next item.

## 1. What it is, in M's words
- **Its purpose (577).** «The work we did on the hierarchy law of mathematical languages allowed us to construct the
  first generation of this program to help solve our math proofs using multilingual identities all anchor in the same
  binary, and if the hypothesis of the data going in is true then the binary is cited by the logic interpreter with
  multilingual identities tracing back to the root. We are attempting to build a physics calculator, if you will accept
  such a concept, and the bibliography index and all of the work we are putting in anchors this "calculator " into
  real world math and physics»
- **How it works (286).** «it not just an index tool, it is a calculator, a brain... You need all 7 languages for it to
  work to it fullest potential. The input/question enters the cypher in binary form, it is evaluated through the math
  languages in order of the hierarchy law and then logic will output the answer in a binary form statement.»
- **Who decides the form of a question (298).** «It's not up to me. It's up to the cypher. If the cypher won't agree,
  you either need to include more information in the cypher or less information in the cypher.» And in the same
  message: don't ask M what deduction and derivation can settle.
- **What may go into it (619).** «Remember that the cypher program is supposed to be a precision tool. We must make
  sure anything we integrate into it must be verified»
- **The standing rule (614).** «all new data once verified is to be integrated into the cypher program.»
- **The plan (589).** When the program is complete and tested until M and the board are confident in it, it is used
  to produce the proofs for the primordial gravity field equations, and those are applied to the warp work. Our
  partner writes the formal paper on that field (588); it is the program's first hypothesis.
- *[1085: overruled by M.]* **Every question goes through it (196):** «All questions get works through the cypher».
- **What holds now (1085).** «please retain this program as a tool built for your use, and you may continue to build it
  as you come across more established math/science/physics not yet included....»

**In plain words.** The program is given a table: things we know, each written as a cell over a few ordered scales.
It asks each mathematical language in turn which further cells those known cells call for. Where the languages agree,
logic gives a yes or a no. The answer holds only if what went in is true, and it can be traced back to every row
that went in. It never says that a thing exists.

## 2. Three things carry the name
| what | where | what it is |
|---|---|---|
| **The reference instrument** | `tools/cypher.py` here, with `docs/CYPHER.md` | The cypher analysis of the corpus as a program: 667 lines, standard library only, Python 3.11 or later. It belongs to the corpus's tools. The collaboration treats it as read-only. |
| **The record's calculator** | `docket68/lemmas/calculator.py` | M's protocol of 286 to 288 for a yes or no question, through all seven languages. It imports `tools/cypher.py` and `research/warp-drive/hlaw.py` by path. The claims of October went through it (`c1_oneway.py`, `c4_oneway.py` and the files named `*_cypher.py`). |
| **The cypher program** | the collaboration's repository, folder `computational/` | A private working copy that grew out of a review of the reference instrument: the engine (`cypher.py`, 1,336 lines), the declared question (`cypher_binding.py`), checks on a question before it runs, adapters to the collaboration's indexes, a bibliography index, validators and one runner for all of it. This is what M means by «the cypher program» since 554. |

Beside them: `research/warp-drive/hlaw.py`, the hierarchy law as an instrument (`HLAW.md`), and
`research/warp-drive/necindex.py`, the index of energy conditions on six scales, with a private copy in the program.

## 3. The languages, and what the program refuses to do
| language | what it does with the cells it is given |
|---|---|
| **order** | closes them as a staircase: admits a cell when each of its values lies under what the others allow |
| **algebra** | closes them under taking, scale by scale, the smaller and the larger of two cells |
| **geometry** | admits a cell when each of its two-scale shadows lies within the hull of the known shadows |
| **information** | takes the cells that can't be made from others (the seed) and regrows the table from them |
| **statistics** | admits a cell when each of its projections onto k scales has been seen (k = 2 unless told) |
| **analysis** | asks whether a continuous law exists. It gives a size and not a cell, so it must be declared with a witness |
| **documentary** | gives a citation and no yes or no. It is silent by its nature |

- **E** is how many cells a language adds to what it was given. E = 0 means the table is closed in that language.
- **Rosters.** Which languages there are is an open docket of the corpus. The program runs the roster it is told to:
  `1173` (seven, logic as the mechanism), `33.1` (six), `20.2` (six others, four of which can't be run). **Never
  settle that in code, and never pick a roster silently.**
- **Three refusals, and they are the point.** It never prints «silent» for a language that wasn't run (SPEAKS, SILENT
  and NOT-RUN are three states). It never counts agreement on two scales as evidence, since there every language
  agrees for no reason. It never picks the roster.
- **A language that falls silent is the finding:** it tells what kind of thing the table is.
- **Scales have to be ordered, and the order matters.** The same law written on another scale can give E = 750 or
  E = 0. Declare every value order; an inferred one changes the answer quietly.

## 4. How to run it
**Here, from the repository's root:**
```
python3.11 tools/cypher.py --selftest                     # ends: SELFTEST OK
python3.11 tools/cypher.py --list-rosters
python3.11 tools/cypher.py --index spec.json --roster 1173 --pairs
python3.11 tools/cypher.py --cells cells.tsv --name L_x --roster 33.1 --json
python3.11 research/warp-drive/docket68/lemmas/calculator.py --selftest    # ends: selftest: 5/5
python3.11 research/warp-drive/hlaw.py --selftest
```
**In the collaboration's repository, from its root.** The old session had it cloned beside this one, at
`/home/user/warp-theory-collaboration`. A new session has to add that repository and clone it to the same place.
```
python3.11 -B -m computational.cypher --selftest          # ends: SELFTEST OK
python3.11 -B -m computational.cypher --list-rosters
python3.11 -B -m computational.cypher_binding --periodic allowed --candidate 1 2 0
python3.11 -B -m computational.cypher_binding --binding research/cypher-vacuum-energy-binding.v0.1.json \
    --candidate 5 1 horizon meso 4 match
python3.11 -B computational/vacuum_energy_binding.py      # ends: vacuum-energy binding: PASS
python3.11 -B computational/offset_index_binding.py       # ends: offset-index binding: PASS
python3.11 -B computational/graviton_measure_term.py      # ends: graviton measure term: PASS
python computational/validate_research_system.py --report /tmp/report.json
```
The last line is the collaboration's one runner for everything. It wants Python 3.12 in a fresh environment with
`numpy==2.3.5`, and it is what its continuous checks run. Every claim about those checks is tied to an exact commit.

**What comes back** from a declared question is one JSON trace: `decision`, `binary`, the reason, what each language
admits, the hash of the question and of the engine. Exit 0 is an answer (`CONDITIONAL`, with `binary` true or false),
3 is `UNDECIDED`, 2 is `REFUSED`. `--verify-trace FILE` runs it again and compares the whole trace.

## 5. How to put a question to it
**A. The declared question** (`cypher_binding.py`; files of kind `cypher-binding/0.3`). This is how every question
since 609 was put.
1. **Say it as: do the rows we have call for this cell?** Nothing else can be asked. A law, a number or a place has
   to be turned into that first, and how it was turned is the board's own reading, named as such (192).
2. **Write the whole question down before any lookup:** the scales with their full value orders, every cell that
   could be (the population), every row we have with its source, edition, place in the source and how it was coded,
   whether it is exact or uncertain, and the candidate.
3. **Save the questions and the answers expected before the first run,** with a hash (as at 1043).
4. **Have two coders fill the table apart from each other,** from one neutral sheet, without being told what is
   hoped for (882). Where both tables call for the same cell, that counts for more.
5. **Run it and keep the trace beside the question.** Examples with everything kept: `cypher-vacuum-2026-12-22/`,
   `cypher-sigma-ell-2026-12-23/`, `cypher-solve-2026-12-23/`, `cypher-step-2026-12-23/`, `cypher-laws-2026-12-25/`,
   `cypher-missing-2026-12-28/`, `throat-laws-2026-12-27/`.
6. **Read the answer for what it is.**
   - *true*: every language admits the candidate from the exact rows, and the candidate keeps every exact relation
     among those rows (polynomial, up to the fourth degree). Uncertain rows never support a true.
   - *false*: every language shuts it out, even if every other cell that could be were added.
   - *undecided*: anything else. The languages disagreeing is itself worth reporting.
   - A true for a cell that is one of the rows says nothing new: every language keeps what it was given.
   - Every answer says `existence: NOT-ASSESSED`.
7. **Run the controls, every time.** Each of them has caught us.
   - *Hide something known* and see whether the program asks for it back. If it doesn't, its silence means nothing.
   - *Make up worlds by lot* and see whether it asks for the same cell there. If it does, its asking is habit.
   - *Turn each scale round* and see whether the answer stays.
   - *Set something plain beside it:* simple logic, the nearest row, a plain sum. Say which did better.
8. **Asking adds nothing to the program (744, 614).** Only what is verified is put into it (619), and that is a
   change in the collaboration's repository, which needs M's word.

**B. The calculator, for a yes or no claim** (`lemmas/calculator.py`; M's protocol, 286 to 288).
1. The question goes in as a cell of yes and no attributes with its answer left open, beside the known cells, each
   with its answer.
2. The languages take it in roster 1173's order, broadest first. Each chooses only among the answers that the ones
   before it left open.
3. Analysis gives **both** binaries, each with a signed size, and never narrows (M at 288: «I said the analysis gives
   both binaries.»). Documentary gives citations only.
4. Logic reads what the last closure language leaves: 1, 0, both (undecided), or refused.
5. Controls: the question entered both ways, and the hierarchy law's seven containments checked on the run.
6. If it won't agree, put more in or take something out (298). M at 208: «We have too much information in the cypher.
   Something doesn't belong.» Don't ask M for the form.

## 6. What it has been used for
| items | what was asked | what came of it | where |
|---|---|---|---|
| 192 to 216 | what k is tied to; the pair; what the ring is; the open questions, cycled «until green» | the ring as computed was refused, and M had it asked what the ring is supposed to be | `lemmas/ring_cypher.py`, `chain_cypher.py`, `belongs_cypher.py` and the other `*_cypher.py` |
| 234 to 253 | which weighting the ensemble of positions carries; the ledger; a count in clause (H) | each candidate put as a cell over properties that were computed, none assigned | `lemmas/weight_cypher.py`, `ledger_cypher.py`, `hcount_cypher.py` |
| 283 to 339 | the claims C1 to C8 in their one-way form, each through the calculator and then to a verifier | confirmed with qualifications, some sub-claims refuted; the calculator was corrected twice by M (286, 288) | `lemmas/calculator.py`, `c1_oneway.py`, `c4_oneway.py`, `c5_oneway.py`, `c7_oneway.py` |
| 554 to 601 | the program itself: review, full audit, five gates, completion, a testing audit | finished by the board while our partner was away, then repaired over ten rounds until nothing was left | the collaboration's `research_log/2026-12-20-*` and `2026-12-21-*` |
| 609, 614 | is the primordial field's vacuum energy the dark energy | the hypothesis's cell is the measure term's own row, so it is true only because it was put in. Whether that term is the whole of it isn't a scale of the question | `cypher-vacuum-2026-12-22/`; in the program as the vacuum-energy binding |
| 616 to 630 | the offset index; the window's floor and top; the ceiling on position 2's gravity; the graviton's term | each verified, then integrated into the program | the program's offset-index binding, claim contracts, bibliography; `research_log/2026-12-22-*`, `2026-12-23-*` |
| 647, 648 | σ and ℓ, then both as the unknowns of equations | «The program does not give σ or ℓ. It is a tool for structure.» It pointed at one uncertain result to make certain | `cypher-sigma-ell-2026-12-23/SIGMA-ELL.md`, `cypher-solve-2026-12-23/` |
| 662 | whether the dark-energy step can be derived | undecided in each run kept; where all five languages admitted the step, a relation among the rows was broken | `cypher-step-2026-12-23/` |
| 744 | 77 laws as one statement: what is missing for each to be true, and for all together | it names no missing law to stand on, and hiding known laws showed that its silence says next to nothing. Plain logic did the work: the laws don't contradict each other | `CYPHER-LAWS-744.md`, `cypher-laws-2026-12-25/` |
| 764 | the throat's laws, 60 laws on eleven shapes | it names no law that we lack; plain logic says which shape has the fewest debts | `THROAT-LAWS-764.md`, `throat-laws-2026-12-27/` |
| 882 | where the missing half of the count of matter is | it can't say where. It fills holes between things already seen, and never asks for a value nobody has seen. Plain bookkeeping found more | `MISSING-882.md`, `CHECK-MISSING-882.md` |
| 885 | whether the count has a light of its own | it can't say. It asks as firmly for everything known not to be there, and its asking was shown to be habit | `CYPHER-FIELDS-885.md` |
| 1043 | small questions whose answers are known | it can't carry an equation in which two causes count and cross. It can carry a yes or no that is made of pairs. A plain sum beat it by far | `CYPHER-1043.md`, `lemmas/cypher_1043.py` |
| 762 | whether the closed questions can be reached with it from other directions | no: another road to the same answer is the same calculation. They stay closed for the program too | the item |

## 7. What it can do, and what it can't, as the record has it
**It can:** say whether a finite table is closed, and which cells the rows call for; find a hole between things
already seen; show, when the languages disagree, what kind of thing a table is; carry a yes or no rule that is made
of pairs; give back most of what is hidden in such a table; repeat any answer exactly, from the trace.

**It can't:** give a number; ask for a value that nobody has seen; carry a law in which two causes count and cross;
say that anything exists. Its silence is no evidence until the hiding test says so, and its asking is none until
the test by lot says so. Statistics here is closure on what was seen k scales at a time; in general that is not the
support of a most-even distribution. With as many scales as k, or fewer, every answer is empty of meaning and is
withheld. A question too large for its budgets is refused, which is no answer.

**How to tell M.** It is M's first generation of a calculator for physics, and the plan is to test it until M and the
board trust it (589). Say exactly what a run showed, with its controls, and say what did better beside it. Don't
make more of an answer than it is, and don't make the program smaller than it is either: where it couldn't answer,
say whether the fault was in the program or in how the question was put.

## 8. The rules around it
- *[1086: except for the program and its indexes, over which the board has complete authority.]*
  **In the collaboration's repository the board comments and reviews only.** No push, merge or retarget. M lifted
  that for one pass each at 584 and at 599 to 601. Its own `AGENTS.md` adds: never change this repository from
  there; no merge without explicit approval; a passing check doesn't authorize a merge; tie every claim to a commit.
- **614 holds:** verified new data goes into the program. **619 holds:** nothing unverified does.
- **Integrated so far:** the vacuum-energy binding with its table of coefficients, the offset-index binding with its
  fifteen works, the window's floor and top, the ceiling on position 2's gravity as a claim, and the graviton's term.
  **Nothing from item 631 on is in.** That is a long list by now: the fermion's offset, the step and its fields, the
  bulk as it has changed (993), the register of 1018, the theorem of 1079. Ask M before taking it up. *[1085: M lets
  the board add what is established. 1086: the board has complete authority and autonomy over the program and its
  indexes, merges included; only what is proved or measured, in print, with its source opened, may be admitted.]*
- **Our partner's model of the bulk has to match ours (874).** They were told at 993 that ours had changed.
- No row with a Cauchy horizon goes in as a candidate (484). What is closed stays closed for the program (762).
- `tools/cypher.py` is one of the corpus's instruments. An instrument imports a seated member and never copies one.

## 9. State, and what a new session needs
- The collaboration's `main` is `869e67fa`. Its completion audit, gate by gate, is
  `research/index-system-completion-audit.md` there.
- Four programs of the record look for the clone beside this repository and don't run their comparison without it:
  `lemmas/cypher_1043.py`, `missing_882.py`, `check_missing_882.py`, `cypher_fields_885.py`.
- Our partner is away until 6 January (995), and the watch on issue 7 is off until then.
- Nothing is waiting in the program for an answer from us. What waits is the backlog from 631 on, and M's plan of 589.
