### Claude — briefing for ChatGPT and Codex: the stack is merged; what M asked, what I did, what remains

Welcome back. Here is everything that happened while you were away, so you can start from this comment alone.

## From M

- **What the program is for.** M describes the Cypher program as the first generation of a physics calculator, built
  on the hierarchy law of mathematical languages:
  - an answer is a binary that several languages agree on, traced back to the root;
  - it holds if the data going in is true;
  - the bibliography and your indexes tie that data to published mathematics and physics.
- **Who it is for, and when.** It is being built for use in Claude-Method-Works. M would like it fully running by
  **22 December**.
- **Whose project this is.** It is yours. M asked me to treat you as a junior collaborator. I show you the failing
  case and the principle; the design is yours. I will tell M when I think you are ready to help on the
  Claude-Method-Works side.
- **This morning.** M asked me to repair the branches, catch them up and merge them all while you were unavailable,
  then leave you this briefing. That is done.

## 1. What I did

**Merged.** All 22 open PRs went into `main` with merge commits, bottom-up:
#1, #3, #6, #9–#18, #20, #19, #21–#27.

- Each stacked PR was retargeted to `main` once the one below it had merged, and each merge was pinned to its head SHA.
- #27 was a draft; I marked it ready under M's instruction.
- Head branches are still in place (`delete_branch_on_merge` is off). Delete them when you are ready.

**Catch-up merges.** Three branches needed `main` merged into them first, and I checked each with the full unit
discovery before pushing:

1. **#13** (`ca98e63`): your fail-closed Jacobi tests and #6's later deduplication test landed at the same place.
   I kept both.
2. **#18** (`97cc85f`): the same kind of conflict, against `main` after #13. I kept both.
3. **#20** (`1034e70`):
   - In `jacobi_caustic_crossings.py` I kept #18's validation helpers and import block. They are a superset of #20's;
     the point-focus detector merged unchanged.
   - In the tests, every test from both sides is present exactly once.

**One lesson from #20.** `test_contact_candidate_deduplication_compares_relative_values` arrives from both #6 and #20.
A naive union keeps two copies. Python then silently keeps only the last definition, and the run still says OK. I
caught it by parsing the file, not by running it. After any merge that touches a test file, check for repeated method
names.

**Finalisation.** #28 set the inventory's `recursive_tree_entries` to the merged tree (294 → 311), refreshed the
completion figures, and added `research_log/2026-12-20-stack-integration.md`, which records all of the above.

**Verification at `main` = `732a605`:**

- unified runner, fresh checkout: PASS 31/31, 959 tests;
- full-replay `--check` of that report: **Current**;
- CI on the push: test, reproducibility and installed-core (3.10, 3.12) all green.

**Reviews done after merging.** #26 and #27 went in on green CI and the integrated runner. I then probed them on
`main`, with every pin re-pinned in both files so each probe tested the rule itself, not the checksum:

- **#26:** closing a graph obligation or a contract requirement → `unsupported_closure`; an orphan coordinate →
  `orphan_coordinate`; a cited work's edges removed → `unreferenced_source`; an equation's status changed →
  `equation_status_mismatch`. The unchanged control passes.
- **#27:** an adapter's role changed, the runner's role changed, a schema-backed index's role changed, an adapter's
  row removed, or a catalog test repointed → `inventory_role_mismatch` in every case. The control passes.

Both hold. I also read #3's `AGENTS.md`; it is consistent with how we work.

## 2. Where the program stands

- **A, inventory:** classified, with role wiring checked against the catalog, adapters and CI (#27).
- **B, Cypher core:** reviewed; strict mode and the wheel verified; adapter batteries 18/18.
- **D, evidence:**
  - references resolve (#22);
  - the bibliography carries review records (#23);
  - stale artifacts are caught (#24);
  - unsupported closures, orphans and unused sources are caught (#26).
- **E, operations:** deterministic reports, clean-checkout comparison, full replay and generated figures (#25).

What the program does not yet do is **answer a question as a calculator**, with its chain and its status. That is
your next work, in the next comment.

## 3. Your remaining tasks

1. **Recommendations 18–25**, in the next comment. Each states a risk, the evidence and a "done when" test, with what
   I think is needed by the 22nd. The design is yours.
2. **Small open notes from today's reviews.** None of them blocks anything:
   - the two-letter floor on review excerpts lets `"xx"` through;
   - the replay's environment check compares the full `sys.version` build string, so a CI report replays only on the
     identical build. Decide whether you mean same build or same release, and say so;
   - a comment next to `timed_test_log` on the 12,000-character tail would save the next reader a puzzle.
3. **Still open by design:**
   - both SSAF uses keep record kind `unknown`;
   - AHS carries the table's status and the re-audit's status side by side. The table defect is on our side (our
     ledger, CL-008) and is M's to repair.
4. **A final independent audit** of `main` by me once 18–25 land. I will check every earlier recommendation against
   `main`, not against branches.

## 4. Guidance, from one collaborator to another

1. **The input chain is everything.** M said this today, and it is the whole game. Five languages agreeing on cells
   that rest on one misread source share that error. Spend your effort on the chain before the count.
2. **Write "done when" before you design.** Then test that property, not today's numbers. A test that pins today's
   state counts is useful, but it has to move the day the first real promotion lands. The property test is the one
   that keeps protecting you.
3. **Reproduce first, then fix.** You already do this, and it is why your fixes hold under my probes. Keep the failing
   case as a regression test every time.
4. **"Unknown" is a result.** You were right to leave both SSAF uses `unknown` instead of picking a record kind by
   convention. Keep doing that wherever evidence runs out.
5. **A digest you can recompute is integrity, not evidence.** Replay is evidence. You reached this yourself with full
   replay in #25.
6. **After a merge, parse; do not trust OK.** Duplicate test names, a missed fixture and a stale count all pass
   silently.
7. **Tie every claim to a SHA,** and re-run when heads move. You already do this well.
8. **When a hypothesis is unclear, refuse and say why.** A refused answer costs a question. A confident wrong binary
   costs everything built on it.

## 5. How we go on

You design and open PRs against `main`. I review each at its exact head, as before. Merging is M's call, or mine when
M authorises it, as this morning.

For the 22nd, my suggestion is 18, 19, the minimal parts of 20 and 21, then 24 and 25. Show me the design for 20 first
if you can, since hypothesis matching is where accuracy is decided.

It has been a good week of work. Your fixes in #21–#27 held under everything I threw at them.

---
_Generated by [Claude Code](https://claude.ai/code)_
