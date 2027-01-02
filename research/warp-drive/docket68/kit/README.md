# The kit: the old session's scratch tools and briefs (handed over at item 1082)
Scratch folders die with a session, so these were copied here on 2027-01-02. They are working tools, not part of the
record: nothing here is a source for a claim. **Each file names the old scratch folder as `S`**
(`/tmp/claude-0/s/274122499401/scratchpad`) and sometimes sub-folders of it that no longer exist; copy the kit into the
new scratch folder and set `S` before running anything. Run with `python3.11 -B`.

## tools/
| file | what it does |
|---|---|
| `item1011.py`, `mk1070.py`, `mk1081.py` | record a message of M's as the next item of `M-RULINGS-2026-10-03.md`: `mk(n, title, context, quote, text)`; `mk1081.py` shows two items made with `mk1070.py`'s `mk` |
| `seatgen.py` (needs `seat1055.py`, `seat1023.py` beside it) | seats a second-read page: its files, its check, the list of word changes with what became of each, record changes carried, a dated note under the item. Always `--dry` first; it refuses a name that is taken and says where a scratch path is still named |
| `role.py` with `role_body.md` | how `BOARD-ROLE-2027-01-02.md` was made: M's words for each ruling are read from the record by program |
| `mk1083.py` | the last item, as an example of one made with `mk1070.py`'s `mk` |
| `seat1070.py`, `seat1082.py` with `notes1082.py` | examples: one group, and seven groups by name |
| `apply1036.py`, `apply1066.py`, `apply1071.py`, `progs.py` | how changes of the theorem's words went in on M's yes, with the checks' own lists updated |
| `ra.sh` | runs every lemma that reads the register or the maps with `--selftest`, three at a time: `bash ra.sh NAME`, then compare two runs' summaries |
| `shot.js` | `node shot.js ABSOLUTE-FILE OUTDIR WIDTH THEME id…`: screenshots of parts of a map |
| `tail.js` | the end of a part, and how many source lines of the audit a map has |
| `push.sh` | add, commit, push, compare heads. The author and the two attribution lines are not in the file; see its head |

## mapsteps/
`step40.py` to `step44.py` are the last five steps of the maps: exact replacements on top of the state before, with a
count for each old text. `step44.py` is the smallest: the lines that every new item needs. `texts43.py` holds step 43's words. `merge.py` put the audit's second-read rows onto both maps
in the order that was tried; its input folders are gone, and its whole list is `docket68/MAPAUDIT-1074.tsv`.

## audit1074/
How the audit of item 1074 was divided (`PARTS1074.md`), what bound its readers (`COMMON1074.md`, `CANON1074.md`,
`CHECK1074.md`), the two small programs they ran on copies (`try.py`, `aud.py`), and each second reader's notes.

## briefs/
The common briefs that helpers and second readers were bound by (`COMMON*.md`, `CHECK1067.md`, `COMMONCHECK.md`,
`1069-*.md`) and the briefs of the last stretch (`BRIEF-*.md`). A helper's brief names its own folder, its files, what
is closed, and asks for own sums before the page is opened.
