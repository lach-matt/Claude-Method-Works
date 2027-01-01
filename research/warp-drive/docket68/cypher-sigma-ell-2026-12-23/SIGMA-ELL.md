# σ and ℓ, put to the cypher program (item 647)
*[Item 1033, which light is meant here. No sum here relies on light. «by light» is the heat left over in the oldest
light. (`LIGHTKINDS-1033.md`)]*

M, 647: "Lets ask the cypher program about σ and ℓ".

Carried as M-ASK-SIGMA, a direction. σ is our plane's push and ℓ the bulk's length, one number in two units (645). No
register row rests on this, and none changes.

**In short.**
- **The program does not give σ or ℓ.** It is a tool for structure: it says whether the rows it is given demand a cell.
  It demanded nothing beyond the rows in any of the three questions.
- **From measurement:** everything measured so far leaves ℓ out completely, and every reading that touches σ has given
  only a limit.
- **From theory:** gravity alone has not fixed ℓ in any case computed. Gravity plus one more bulk field is the only
  route that needs no scale named by hand and breaks none of the rows' laws. A single uncertain result stands between
  it and all five languages agreeing.
- **So the program points at one job:** make that uncertain result certain.

## 1. What the program already holds

- It has four registered equations, and none contains σ.
- ℓ appears only as a window, inside the vacuum-energy and offset bindings.
- The results of items 631 to 646 are not in it yet.

So σ and ℓ had to be put to it as new questions. A question to the program is a set of rows and a candidate. A "yes"
means all five of its languages find the candidate already implied by the other rows. Every result states that
existence is not assessed.

## 2. The three questions

`make_bindings.py` computes or checks every row against the lemma that holds it. It was written before the first run,
and the rows were not changed afterwards.

| Question | Rows | Candidates |
|---|---|---|
| **MADE**: what are they made of? | the known lengths as products of the Planck length, the horizon and ℓ | ℓ; σ as a length; the simplest blend of the other two that lands in ℓ's window |
| **READ**: which readings could give σ? | the kinds of reading in item 646, by where they are made and what they fix; the two not yet made are uncertain | a value of σ, read far from ℓ, near it, or inside it, by light, gravity or waves |
| **FIX**: can the theory give ℓ? | every field content computed in items 613 to 638, by where it puts ℓ; the tuned pair of 633 is uncertain | gravity alone; gravity and one added field; gravity with a scale named |

FIX takes 608's condition, that all of the dark energy is these fields' vacuum energy. Since 639 the record also carries
the offset as a constant of its own, and then FIX does not apply.

## 3. What the program returned

Run on the collaboration's main at 869e67fa, engine `5dfaaebd...`, the pinned one. The five languages are algebra,
geometry, information, order and statistics.

| Candidate | Decision | Languages, from the exact rows | With the uncertain rows |
|---|---|---|---|
| ℓ, from the known lengths | false, for an empty reason (below) | 0 | 0 |
| σ as a length | undecided | 0 | 0 |
| the blend | false, for the same empty reason | 0 | 0 |
| σ read far from ℓ | undecided | 0 | 0 to 2 |
| σ read near ℓ | undecided | 0 to 3 | 3 to 4 |
| σ read from inside, by light | undecided | 0 to 3 | 4 to 5 |
| σ read from inside, by gravity | undecided | 0 to 3 | 4 |
| σ read from inside, by waves | undecided | 0 to 3 | 2 to 3 |
| ℓ from gravity alone | undecided | 3 | 3 |
| **ℓ from gravity and one added field** | **undecided** | **3 to 4** | **4 to 5** |
| ℓ from gravity with a scale named | undecided | 3 | 3 |

A range means the count depends on which way round a label with no natural order is read (carrier, what is fixed, whether
gravity is counted, whether a scale is named). The program checks every way and gives a yes or no only if all agree.

**The two falses are empty.** The program says so itself: the candidate's value "occurs in no other admissible position",
so "this false says nothing about the law between those values". They are not evidence against ℓ.

## 4. The laws the rows obey

These come from the program's own exact check, applied to every candidate.

1. **Everything measured leaves ℓ out.** The known lengths are all made of the Planck length and the horizon, whose
   powers add up to one. ℓ and σ break that: they need a third ingredient.
2. **No simple blend gives ℓ.** The dark energy's own length is the halfway blend of the two, and it lies above the
   window. The simplest blend inside is three sevenths of the way, and the rows' pattern of halves refuses it.
3. **A reading that touches σ has so far been a limit, never a value.**
4. **Gravity alone never lands in the window.** With nothing added and no scale named, its vacuum energy is negative in
   every case computed. Something has to be paid first: a field or a scale.
5. **Gravity and one added field breaks no law of the rows.** It is the only one of the three routes that needs no scale
   named and is not refused.

## 5. The one result that decides it

Item 633 found that two bulk fermions of different masses can put ℓ in the window. It is coded uncertain because the
method's constant is unsure by 0.022, and the window is only 0.033 wide.

I asked the program what would happen if that result were certain. For "gravity and one added field", all five languages
then agree and no law is broken. In the natural direction, where counting gravity is more than not counting it, the
answer becomes yes: the rows would demand a field content, not finely tuned, that puts ℓ in the window. With that
label reversed it stays undecided, so the program as asked would still say undecided.

That is a statement about the pattern of the rows. It does not name the field, and it does not say one exists.

**What would make it certain (deduced).** The unsure part is a constant that the method leaves free. Item 633 noted one
way to test it: unbroken supergravity must have no vacuum energy, and the method now gives it −0.022. Requiring zero is
one condition. Whether it fixes each field's own share has to be worked out. If it does, every simple field content can
be recomputed and compared with the window.

## 6. How much each answer rests on

- **FIX.** Every vote for the window rests on one exact row, the even-and-odd scalar pair (8.24 μm), because it is the
  only exact row that lands there. Its graviton is not counted. Dropping any other row changes nothing for the added
  field.
- **READ.** Counting LISA alone gives the light-borne reading four languages. Counting the sharper balance alone gives
  it two. So if LISA hears the note, the leftover heat of 646 is the reading that gains most.
- **Calibration.** Of the 28 cells of FIX that are not exact rows, 24 get no language in every direction, 3 get three and
  1 gets four. That one is gravity alone landing above the window. So three or four languages is well above the usual,
  but not unique.

## 7. Limits

- The coding is the board's. READ's labels are judgements; FIX's landings and MADE's powers are computed.
- The indexes are small, with 3, 7 and 8 exact rows.
- FIX is one loop, with the graviton as five simple fields, as in 629 to 638.
- Undecided is what most cells get. It is not a no.

## Files

- `make_bindings.py` writes the three `.binding.json` and `.candidates.json` files.
- `run_sigma_ell.py ENGINE [--check]` runs them on a checkout of the collaboration repository, and with `--check` replays
  the run and compares. It writes the traces, `CENSUS-*.tsv` and `SUMMARY.json`.
