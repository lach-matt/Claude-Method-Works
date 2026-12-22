#!/usr/bin/env python3
"""Build the final patch sets for RR08 and RR13 from the referees' patches.json plus the second reader's own.
Writes into the directory given as argv[1] (RR08.final.json, RR13.final.json)."""
import json, sys, os
S = "/tmp/claude-0/s/973586964190/scratchpad/fullread"
out = sys.argv[1]
rr08 = json.load(open(os.path.join(S, "RR08", "patches.json"), encoding="utf-8"))
rr13 = json.load(open(os.path.join(S, "RR13", "patches.json"), encoding="utf-8"))
own08 = [{
    "id": "RR08-r2-1",
    "file": "23-s04-compactified.md",
    "old": "If\nα_i ∈ Char(L), [[prop:ii-a1-5-3]], which does not ask its curve to be characteristic, applies to the integral curve of",
    "new": "If\nα_i ∈ Char(L) ∩ Ell(E), its bound, from [[lem:ii-a-8-4]] (c), does not involve L and serves unchanged. If\n"
           "α_i ∈ Char(L) ∖ Ell(E), [[prop:ii-a1-5-3]], which does not ask its curve to be characteristic, applies to the\n"
           "integral curve of",
}]
def keep(lst):
    return [{k: p[k] for k in ("id", "file", "old", "new")} for p in lst]
json.dump(keep(rr08) + own08, open(os.path.join(out, "RR08.final.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(keep(rr13), open(os.path.join(out, "RR13.final.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("RR08", len(rr08) + 1, "RR13", len(rr13))
