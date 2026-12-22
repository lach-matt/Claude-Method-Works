"""How many languages admit each cell of the box, from the exact rows and from all rows (CENSUS<TAG>.tsv).

Usage: python3 rank_census.py [TAG].  The count is the board's reading of the program's census, not a decision.
"""
import sys

TAG = sys.argv[1] if len(sys.argv) > 1 else ""
CAND = {"5 1 horizon meso 4 match": "H", "5 1 none meso 4 match": "H0", "5 1 closed meso 4 match": "Hc",
        "4 1 horizon meso 4 match": "H4"}
rows = [l.rstrip("\n").split("\t") for l in open("CENSUS" + TAG + ".tsv", encoding="utf-8")][1:]
other = [r for r in rows if r[1] != "row"]
for col, label in ((5, "exact rows"), (6, "all rows")):
    dist = {}
    for r in other:
        n = len([x for x in r[col].split(",") if x])
        dist[n] = dist.get(n, 0) + 1
    print("%s: non-row cells by languages admitting %s" % (label, dict(sorted(dist.items()))))
    for r in rows:
        if r[0] in CAND:
            n = len([x for x in r[col].split(",") if x])
            ahead = sum(1 for o in other if len([x for x in o[col].split(",") if x]) > n)
            print("   %-3s %s: %d (%s); non-row cells admitted by more: %d" % (CAND[r[0]], r[0], n, r[col], ahead))
    top = max(len([x for x in o[col].split(",") if x]) for o in other)
    print("   non-row cells at the top count %d: %s" % (top, [o[0] for o in other
          if len([x for x in o[col].split(",") if x]) == top][:12]))
