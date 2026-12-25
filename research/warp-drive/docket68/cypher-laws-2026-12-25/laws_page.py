"""Item 744: writes LAWS.md, the statement as a table, from laws.json and conditions.json.

Usage: python3 -B laws_page.py"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
L, C = read("laws.json"), {c["id"]: c for c in read("conditions.json")}
say = lambda c: ("not: " if c.startswith("not ") else "") + C[c.replace("not ", "")]["short"]
short = {"our space": "our space", "our mouth": "our mouth", "the inside or throat": "throat",
         "position n's mouth": "n's mouth", "position n's space": "n's space"}
out = ["# The laws of the corridor and the bulk, as one statement (item 744)", "",
       "Written by `laws_page.py` from `laws.json` and `conditions.json`; don't edit by hand. *Wherever* a law's",
       "needs hold, what it gives follows. \"Asks for\" is a bill: the thing has to be there, and the law doesn't",
       "bring it. How it was made and what it says is in `../CYPHER-LAWS-744.md`.", "",
       "| | law | applies to | needs | gives | asks for | how sure |",
       "|---|---|---|---|---|---|---|"]
for x in L:
    out.append("| %s | **%s.** %s | %s | %s | %s | %s | %s |" % (
        x["id"], x["name"], x["law"], ", ".join(short[p] for p in x["places"]),
        "; ".join(map(say, x["needs"])) or "nothing",
        "; ".join(say(g) for g in x["gives"] if g not in x["asks"]) or "nothing on the list",
        "; ".join(map(say, x["asks"])), x["status"]))
out += ["", "## The conditions", "", "| | condition | how it stands |", "|---|---|---|"]
out += ["| %s | %s | %s |" % (c["id"], c["words"], c["state"]) for c in C.values()]
open(os.path.join(HERE, "LAWS.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(L), "laws", len(C), "conditions")
