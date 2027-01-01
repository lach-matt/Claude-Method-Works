# Why Janet stopped at 120 (item 688)
*[Item 1033, which light is meant here. No sum here relies on light. Elsewhere the word means light's strength, 1/137
with us. «weaker light» means that light's strength, and so the electric pull in atoms, is weaker there.
(`LIGHTKINDS-1033.md`)]*

M, 688: "Incidently, also look at why Janet claimed 120 elements and not more".

Instrument: `lemmas/janet_120.py` (8 checks). One agent in this session searched the sources. I read the page that
matters myself.

## 1. In short

- **He got to 120 by completing a pattern.** His rows came in equal pairs, 2, 2, 8, 8, 18, 18, 32, and he gave the
  last one its partner. That sums to 120.
- **He stopped there for a reason of arithmetic,** and he put it carefully: "perhaps one of the reasons".
- **It isn't a law of nature.** The rule he relied on fails once, by an accident of numbers, and then works again.
- **But it fails at just the right place.** 121 is where a new kind of orbit has to begin. That is the seam you
  pointed at in 687.

## 2. What he says (READ at source)

*La classification hélicoïdale des éléments chimiques*, Beauvais, November 1928.

**Where 120 comes from (p. 24).** The steps between the elements of the calcium family go 2, 2, 8, 8, 18, 18, 32. He
completes the series "par la répétition du nombre 32", by repeating 32, and so adds element 120. He calls it
"hypothétique ou virtuel", without prejudging whether it really exists.

**Why it ends (p. 26).** He wound the elements on a helix, one turn for each kind of orbit in each shell, and numbered
the turns. Each new kind starts at turn 1, 3, 7 and 13. He sees in these "des nombres premiers pris de deux en deux",
every other prime with 1 counted. Then:

> "mais cette règle ne s'applique plus à la Spire élémentaire virtuelle 21, ce qui, vu le rôle essentiel, que les
> caractères arithmétiques jouent dans la constitution des atomes, est peut-être une des raisons pour lesquelles notre
> Tableau scalariforme hélicoïdal doit s'arrêter immédiatement après la Spire élémentaire 20."

In English: but this rule no longer holds for the virtual turn 21. Given the essential part that arithmetic plays in
the make-up of atoms, that is perhaps one of the reasons why our table has to stop right after turn 20.

Turn 20 is elements 119 and 120. Turn 21 would be elements 121 to 138.

**Two things to notice.** He says "perhaps", and he says "our table", not "the elements". Later authors made it
stronger: Stewart (2010, read by the agent) has him conclude that there "cannot be any elements heavier than 120". The
record's own Register follows that reading (entry at line 5345). It's recorded here and not repaired.

## 3. Does his reason hold? (computed, exact)

Not as a law. The first turns are k² − k + 1 for each new kind k:

| Kind | s | p | d | f | g | next | next |
|---|---|---|---|---|---|---|---|
| first turn | 1 | 3 | 7 | 13 | **21** | 31 | 43 |
| prime, or 1 | yes | yes | yes | yes | **no** | yes | yes |

21 is 3 × 7, and after it the primes come back. So the rule fails once. Nothing in atoms depends on that.

The filling rule itself has no end. It goes on to 170, 220, 292 and 364.

## 4. What is special about 120 (computed)

**It is where four kinds of orbit are used up.** A new kind starts right after 4, 20, 56 and 120, each time when a
pair of equal rows is done. 120 is the last element that can be built from s, p, d and f. The next one needs g, and no
known element does.

**In the Method's terms the table is done there and then opens again.** Drawn Janet's way, the number of missing cells
is 2 at 118, 1 at 119, **0 at 120**, then 31 at 121 and 30 at 122. That is the starting over you saw. One caution:
every finished row closes in this way, 88 and 170 as well, so closure doesn't pick out 120 by itself.

## 5. What a new kind does at its turn (computed from the walk table)

| Kind | Its turn | Stands outside, at hydrogen's level | Drops inside |
|---|---|---|---|
| d | 21 | to 19 | at 21 |
| f | 57 | to 57 | at 58 |
| g | 121 | past its turn | later (687) |

The first orbit of each kind has no node, as hydrogen's lowest has none. Until its turn it stands outside the atom at
hydrogen's own level, and then it drops in. Each kind is later than the one before. For g the delay is long enough to
see, and that is why elements 119 to 122 look the way they do: two finish the old table, and two are due to start a
new one that still looks like hydrogen.

## 6. What others say

- **Symmetry gives no end at 120.** Varlamov (1911.09506, READ) finds that 119 and 120 complete a level, and goes on
  to 220 and 364. Fet's group theory takes the number of elements to be infinite (extract).
- **The real limits people give are physical.** One is how long a nucleus holds together. By chance one estimate of
  that also comes out "near Z = 120" (Möller 2016, extract). The other is the electrons' own limit, near 172.

## 7. What is open

- I couldn't get his papers of April 1928, 1929 and 1930. The words "one of the reasons" mean he had others in mind,
  and we don't know them.

*[Items 689 to 692: elements 121 to 240, 241 to 360 and 1 to 240 are built as positions y(n), b(n) and e(n). Drawn his
way none of them is closed. With weaker light they fill in his order again but for a few places (`TABLES-689.md`,
`POSITIONS-691.md`).]*
