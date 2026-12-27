# `tables/spectra-119-120/` — the rows of elements 119 and 120 in the spectra index

`ROWS.csv` holds **3,504 rows**: 1,744 of element 119 and 1,760 of element 120, in the ten columns
of COORDINATES-2.13 and in its order. **`tools/fill119.py` writes it; never edit it by hand.**

**Why it is here.** The index admitted both elements on Janet's authority (register 1656), each row
with the grade `computed` and the source `the channel equation`. But the equation was never run for
them: every row holds a bare 0 for the shift δ and for the bound B. On 2026-12-27 the author ruled
that the numbers go in (item 775 of the warp-drive record, answering its open item O118).

**What the numbers are.** The index's own channel equation and its own Pauli bound, on the aufbau
configurations its whole computed column was built on. The same call gives back all 100,041
computed rows up to Z = 118, digit for digit, and every B. Of the 3,504 rows 1,744 have a shift and
1,760 are a true 0: 1,752 channels from g on, and 8 one-electron ions. The first channels of
element 119 are 6.03693, 5.6763, 4.82728 and 3.65947.

**How far to trust them.** Every row is **extrapolated**. The equation is validated up to Z = 103 and
charge 10 (registers 1191–1194), and no nuclide of either element has been made.

**What wasn't changed.** `drive/The Method Materials/COORDINATES-2_13.csv` is a byte-exact copy of the
file on Drive and still holds the zeros; its md5 is in `drive/MANIFEST.tsv`. `populate.Spectra` lays
`ROWS.csv` over it when it reads the index, and marks those rows `filled`. For the whole index with the
rows in place, ready to put on Drive, run `python3 tools/fill119.py --full OUT.csv`.

**What the zeros had fed.** The research tree's index of channel shapes counted 209 shapes, and twenty of
them existed only as these blanks. On the filled rows it counts **191**, seated on the author's ruling the
same day (item 777). It helps the rule behind the bound: as built, one core could have two bounds and the
bound fell as the core grew, at 388 places; filled, at none. And of the cells the index asks for, 28 of 367
used to lie under a bound already reached; now none of 409 does (`research/warp-drive/channels.py`).

```sh
python3 tools/fill119.py              # write ROWS.csv
python3 tools/fill119.py --verify     # the file on disk against the equation
python3 tools/fill119.py --selftest   # the checks, with controls that must fail
```
