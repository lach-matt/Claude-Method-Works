## 4. The checkpoint guard (check 4)

**What it binds.** `gphi_element_prod` (prodbg.py 892–939) writes, beside the finished batches, `n`, `batch`, `mu`, `kmax`,
`K`, `nb`, `method`, `case` (the case sha256), `el` and `cells_md5` (an md5 of the cover's float endpoints), and refuses
any run whose value of any of them differs (905–911). An element is complete only when the union of the finished batches'
recorded cells is the whole cover, `covered == set(range(len(cells)))` (937), not when every batch number is present. The
checkpoint's file name carries the element and the chart. So a mismatch of case, cover, batch size or parameters cannot be
resumed, and nothing short of every cell is reported complete.

**Tried, on the API** (`code_fix/t_ck_mine.py`: tB2, element (2, 1), batch 4, hand-written checkpoints with the run's own
metadata and made-up numbers, the driver called with `max_batches=0` so that it only checks and aggregates):

| case | a55e57a0 | fixed module |
|---|---|---|
| 1. every batch, every cell | complete, 1,296 of 1,296 | the same |
| 2. one cell dropped from batch 5's record | not complete, 1,295 of 1,296 | the same |
| 3. another case sha | refused (`case`) | the same |
| 4. the same cells, two swapped (another cover order) | refused (`cells_md5`) | the same |
| 5a–g. μ 0.5; kmax 2; K 4; nb 8; method `cover`; element (2, 2) with (2, 1)'s checkpoint; batch 3 | each refused, naming the field | the same |
| 6. a NaN in one cell's k = 3 bound (batch 7) | complete, **𝒢^ρ 2.99957**: the k = 3 maximum is NaN and Python's `max` drops it, so the element reports less than the other cells' finite k = 3 bounds (3.99996) | 𝒢^ρ = ∞ |
| 7. a NaN 𝒢^Φ_w in batch 7, k = 3 | 𝒢^Φ_w(3) = **4.0**, the NaN dropped | 𝒢^Φ_w(3) = ∞ |
| 8. no finished batch | numpy's "zero-size array to reduction operation maximum" | "element (2,1): no finished batch to report" |

So the guard refuses every mismatch the brief names (case, cover, batch size, parameters) and also the element, and
completeness is by cells (case 2). What it does not do is the aggregation: m1 (cases 6, 7) and n6 (case 8).

**Tried, on the command line** (PHI-G's own pilot checkpoint `el_2_1_global.json`, copied to `code_fix/ck_real/`):

- **Resume.** `prodbg.py grho --elements "2,1" --batch 4 --batches 1` on tB2 with PHI-G's checkpoint resumes without
  computing (the whole job 5 CPU-s) and prints `PILOT, PARTIAL: G^rho >= 8.26732` (a55e57a0) or `>= 8.267321140779895`
  (fixed).
- **The one mismatch tried:** the same checkpoint copied to `el_2_2_global.json` and `--elements "2,2"`: refused by both,
  `checkpoint … was written with el = [2, 1], this run has [2, 2]`, exit 1. (PHI-G tried another `--batch` the same way.)
- **The printed line of a complete element** (`t_cli_print.py`: case 1's and case 6's checkpoints through the command
  line, nothing computed): a55e57a0 prints `G^rho = 3.99996` for a bound of 3.99996338171663, below it (m2), and
  `G^rho = 2.99957` with the NaN (m1); the fixed module prints `G^rho <= 3.99997 (rounded up; float 3.99996338171663)`
  and `NO BOUND (a cell gave NaN or inf): G^rho <= inf`.
- **The binding of case.txt** (`t_cli_mine.sh`, `prodbg.py check`): on tB2 both accept. With digests.txt's hand-off 1
  digest altered (case.txt, its sha and every block digest unchanged, the element files and hand-offs those of the
  configuration), a55e57a0 accepts (exit 0) and the fixed module refuses (exit 1, naming both digest sets). With a
  `--dir` holding only case.txt and digests.txt, a55e57a0 accepts (exit 0: its header loop is empty) and the fixed module
  refuses (exit 1) (m3).
- t_a and t_b on the fixed module: PASS with the same numbers (its changes touch only the driver's aggregation and the
  command line).

**What it does not bind** (n7, n8). The checkpoint carries no version of prodbg or phic, so a resume after either is changed
mixes batches of two versions without a word; and the case-side checks in `Case` (317–363) and the seed's branch guard (622)
are `assert`s, which `python3 -O` removes. Neither bites the recipe as written (no change of code mid-run, no -O); the
fixed copy's §7 says both.
