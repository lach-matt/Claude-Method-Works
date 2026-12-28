# Brief for a coder
You are given a fact sheet, FACTS-882.md, and nothing else: read no other file of the project but the two named here, and don't guess what the sheet is for. Another person codes the same sheet by another road; don't look for that work.
**The task:** turn the sheet into a table that an index program can read, honestly and without favour.
1. Read how the program takes an index: docs/CYPHER.md (the parts on the input, on what a coordinate is, and on E).
2. **Choose 4 to 6 coordinates** that tell the entries apart by what they *are* (not by whether they are known). Each coordinate is an ordered scale of whole numbers, with one line for why that order and not another. Rules: no coordinate may be "candidate yes/no", "missing", "is the answer" or the like; a coordinate must take at least two values among the entries 1 to 3 or else be a place-like one; no two coordinates may say the same thing. If a sensible coordinate has a sign (below nought, nought, above), use it as it stands.
3. **Give every entry its cell** (or its few cells, if it may be more than one thing; for "free" and "unknown" give the range). Mark each cell *occupied* (measured), *possible* (allowed, not seen) or *shut* (a bound forbids it), with the reason.
4. **State the constraints** that the sheet's laws put on cells as plain rules in your coordinates.
5. Do the whole thing **a second time with other coordinates** that you think are just as fair.
6. Say in five lines what in your coding was a free choice and could have gone another way.
Write to your own folder: CODING.md (at most 90 lines of 121 characters), coding1.tsv and coding2.tsv (columns: entry, state, one column per coordinate, reason), rules1.txt and rules2.txt. No repo edits, no git, no agents of your own, no outside services. Last message: at most 100 words, with your coordinates named.
