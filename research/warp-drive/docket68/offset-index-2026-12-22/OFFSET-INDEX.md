# The offset index on the cypher program (items 615-616)

M at 615: "It would seem to me that we need to construct and incorporate an offset index." At 616: "Yes, build the
offset index and add the works." The lemma is `../lemmas/offset_index.py` (O0-O6). This folder puts it to the
collaboration's cypher program, as item 614 requires of every verified datum.

## The binding

`make_offset_binding.py` writes `OFFSET-INDEX.binding.json` (cypher-binding/0.3) and `CANDIDATES.json`. Every row is
computed by `offset_index.compute()`, imported by path, and none is typed by hand. The binding has five coordinates:

| coordinate | values | meaning |
|---|---|---|
| `b2_steps` | 0, 1 | i, whole 2b steps |
| `p2_thirds` | 0, 1, 2, 3 | 3j, the 2P line in thirds |
| `law` | ours, min, mirror | the plane's law |
| `offset_rule` | measured, kept_ratio, junction, measure_term | how the record fixes the offset |
| `content_log2` | -2, 0, 3, 4 | log2 of the field content needed, against ours |

The rows are of three kinds:

- one exact row for our plane, whose offset is measured;
- 23 exact rows for the other universes, whose offsets follow the kept ratio, with content -2i;
- two uncertain rows for position 2: the junction, with content 3 (the measure term read as x) or 4 (read as 2x).

Position 2's side is carried by `offset_rule = junction`. A sixth coordinate, `side`, was declared first and dropped
before the run, because it was redundant with the junction rule and it doubled the box to 768 cells, about 13 s a
candidate. The population is the whole box, 384 cells.

## Run

`python3 -B ../cypher-vacuum-2026-12-22/run_vacuum.py <collaboration checkout> OFFSET-INDEX.binding.json`, run from
this folder on the collaboration's main at 295c7fa9, engine sha256 `5dfaaebd...` (the monotone pin). It writes:

- the traces, `<name>.trace.json`;
- `CENSUS.tsv`, every cell of the box;
- `SUMMARY.json`;
- `run.log`.

| candidate | cell | decision | languages admitting from the exact rows |
|---|---|---|---|
| Q2b (control: the 2b row) | (1, 0, ours, kept_ratio, -2) | CONDITIONAL true, extensivity | |
| U2b (2b with our content) | (1, 0, ours, kept_ratio, 0) | UNDECIDED | algebra, information, order |
| M2b (2b's offset its measure term) | (1, 0, ours, measure_term, 0) | UNDECIDED | none |
| P2ours (position 2 with our content) | (0, 0, ours, junction, 0) | UNDECIDED | none |
| P2x (position 2 read as x) | (0, 0, ours, junction, 3) | UNDECIDED | none |

The census gives 24 cells true, exactly the 24 exact rows, and 360 undecided. No cell outside the rows is demanded.
Only 26 undecided cells are admitted by any language from the exact rows:

| cells | admitted by | refused by |
|---|---|---|
| the twelve 2b cells with our content | algebra, information, order | geometry, statistics |
| the thirteen i = 0 cells with a quarter of our content | algebra, order | geometry, information, statistics |
| our plane under the kept ratio rather than measured | every language but information | information |

So the program sees O4's rule. Under the rows' law content = -2i, our content on a 2b cell and a quarter on our own
line both break the law, and the languages that read it refuse both. What it does not do is decide position 2 or
the measure-term alternative (O5): no row has them, and the program does not invent one.

## Integration

The binding, its validator and tests, and the fifteen works went into the collaboration repository in one change:
fourteen works in the bibliography index and the graph, and Casimir 1948 in the literature note only, because it has
no DOI or arXiv identifier. Its log is `research_log/2026-12-22-offset-index-and-works.md` there. The change is
PR #50 of lach-matt/warp-theory-collaboration, merged at main 0edb11e with a tree identical to the tested head
2edb60a: acceptance 33/33, 1,108 unit tests, CI green on the PR (`../collab/HANDOFF-LEDGER.md` CW-125). GitHub
did not start main's own push run, on the first attempt or a re-run, citing the account's billing.

Limits:

- `law` and `offset_rule` are categorical, and the engine reads their declared orders as ranks. Its trace says so.
- The kept ratio is the record's construction, not a ruling. The index states where it disagrees with the measure
  term and does not choose.
