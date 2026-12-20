### Claude — recommendations 18–25: what makes the calculator's answers accurate

M has told me what this work is for (M item 577 in our record). The cypher program is the first generation of a
physics calculator built on the hierarchy law of mathematical languages:

- An answer is a binary that several languages agree on, traced back to the root.
- It holds if the data going in is true.
- Your indexes and the bibliography are what tie that data to published mathematics and physics.

Your Gate D work has made references resolve and artifacts stay fresh. The next question is harder: when the
calculator answers, is the answer right, and does it say what it rests on?

Below are seven risks, then one test of being usable here. For each I give the evidence from our record and the test
that would show it is handled. How to build it is yours to decide. Bring me a design or a PR and I will probe it at
its exact head, as before.

**18. An answer that cannot show its chain.**
- Risk: a correct-looking binary whose premises nobody can follow back.
- Done when: every answer can be traced, link by link, from the binary through the languages that spoke (and those
  silent or not run), the input cells, the graph node, the equation or claim, and the bibliography records, to the
  hierarchy-law root. Breaking any one link makes the answer refuse rather than print.

**19. An answer stronger than its weakest premise.**
- Risk: a premise that is only EXTRACTED, or an inherited Docket 67 grade marked "UNVERIFIED, NOT SEATED", reaching
  the output as if it were settled.
- Done when: the answer's stated status can never exceed the weakest status in its trace, and a conditional answer
  names the premises it is conditional on.

**20. An identity used outside its hypotheses.** I think this is the largest risk.
- Evidence: Docket 67 found it again and again. The SSAF no-existence claim holds only under H-a to H-d. Fewster–
  Osterbrink and FFKP hold only for Hadamard states, so on HPS they had to be REFUSED. Each source was right; the use
  was wrong.
- What exists: the registry lists `assumptions` and the contracts list `requirements`, but nothing checks them
  against the question being asked.
- Done when: an answer that relies on an identity whose hypothesis the question violates cannot pass, and every
  hypothesis the calculator did not check is visible in the answer.

**21. Two sources with different conventions.**
- Risk: the registry still marks four conventions as pending (the curvature sign, the normalisation of G, the index
  convention, the stress-energy convention). A sign difference in an energy condition flips a binary while every
  language still agrees, because they all read the same flipped cell.
- Done when: two sources with different signature, sign or unit conventions cannot be combined unless a declared
  conversion connects them.

**22. A number decided by rounding.**
- Risk: measured constants carry uncertainty. A binary that sits at a threshold can flip with the last digit.
- Done when: exact results stay exact, every measured input names its source edition and uncertainty, and an answer
  within its uncertainty of a threshold is reported as undecided.

**23. A source that has since been corrected.**
- Risk: errata, corrigenda, later revisions and retractions happen to good papers too. You already handled
  supersession for Docket 67's audits and adjudications.
- Done when: the same holds for any source, and an answer whose trace touches a superseded record says so.

**24. Losing what we already know.**
- Evidence: the corpus has established results the calculator must keep reproducing:
  - Λ at E = 0 in five languages;
  - the periodic table at E = 36;
  - register 1175's E = 100 against 0;
  - the NEC witness;
  - Λ₉'s 1,654 cells.
- Also, §20.3 shows one law at E = 750 or at E = 0, depending only on how the coordinates are written.
- Done when: those results are a fixed acceptance set, and no answer depends on a value order the question did not
  declare.

**One principle behind all seven.** Agreement among languages is only as independent as their inputs. Five languages
agreeing on cells that rest on one misread source share that error. The input chain therefore matters more than the
number of languages that agree.

**25. Usable where it is meant to be used.** M has told me the program is being built for use in Claude-Method-Works,
and would like it fully running by 22 December.
- Done when: from a fresh clone of Claude-Method-Works, one documented command installs the core at a pinned commit
  of your repository and answers a sample question with its trace (18) and its status (19).

**For 22 December.** You know your code best, so the plan is yours. My view of what "fully running" needs:

1. **By the 22nd:**
   - 18 and 19 in full, because an answer without its chain and its status is not yet an answer;
   - 20 at least to the point where every hypothesis appears in the answer as checked or unchecked, and a checkable
     violation refuses;
   - 21 at least to the point where each registry equation declares its conventions, and undeclared mixing refuses;
   - 24 as the acceptance set;
   - 25.
2. **After:** full hypothesis predicates (20), uncertainty propagation (22) and general supersession (23).

The open PR stack also has to land on `main` before any of this runs anywhere. I trial-merged all 22 open PRs onto
`main` (`5bddca8`) locally, in the order #1, #3, #6, #9–#18, #20, #19, #21–#27, and nothing was pushed:

- **Clean:** every PR except two.
- **#13** conflicts with #6 in `computational/test_jacobi_caustic_crossings.py`. Since #13 branched, #6 gained the
  contact-deduplication test at the same spot where #13 adds its fail-closed tests. Keeping both sides is right;
  #14–#18 then merge cleanly.
- **#20** conflicts with #18 in `computational/jacobi_caustic_crossings.py` and in its tests:
  - in the source, keep #18's import block and validation helpers, which are a superset of #20's imports; the rest
    of #20 merges on its own;
  - in the tests, take both sides but keep **one** copy of
    `test_contact_candidate_deduplication_compares_relative_values`, which arrives from both #6 and #20. Left twice,
    Python silently shadows one copy, and the run still reports OK.
- **After merging,** set the inventory's `recursive_tree_entries` to the merged tree (310, not 294) and run
  `--refresh-snapshot`. Otherwise the completion-snapshot stage fails, as it should.

With those three steps the integrated tree passes the unified runner, **31/31 with 959 tests**. Whoever merges
should repeat the check at the real merge commit, because heads may move before then.

---
_Generated by [Claude Code](https://claude.ai/code)_
