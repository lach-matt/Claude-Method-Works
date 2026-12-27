"""Item 764: writes LAWS.md, the statement of the throat's laws, from laws.json, conditions.json and LOGIC.json.

After 744's laws_page.py, with three more tables: M's words and what they feed (rulings.json), what each shape does with
them, and the knots.
Usage: python3 -B laws_page.py [--selftest] [M-RULINGS-2026-10-03.md]      stdlib, no time at all
With the rulings file given, every quotation is looked up in the item it is said to come from."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHORT = {"our space": "our space", "our mouth": "our mouth", "the inside or throat": "throat",
         "position n's mouth": "n's mouth", "position n's space": "n's space"}


def errors(laws, conds):
    """every condition that a law names is on the list, every bill is given too, and every law has a place"""
    known = {c["id"] for c in conds}; bad = []
    for x in laws:
        bad += [(x["id"], c) for c in x["needs"] + x["gives"] + x["asks"] if c.replace("not ", "") not in known]
        bad += [(x["id"], "asked and not given", c) for c in x["asks"] if c not in x["gives"]]
        bad += [] if x["cells"] and x["source"] else [(x["id"], "no place or no source")]
    return bad


def misquoted(rulings, path):
    """quotations that don't stand, word for word, in the item they are given for"""
    flat = lambda t: re.sub(r"\s+", " ", t); part = {}; now = None
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^(\d+)\. ", line); now = int(m.group(1)) if m else now
        part[now] = part.get(now, "") + line
    return [r["item"] for r in rulings if r["words"] not in flat(part.get(r["item"], ""))]


def page(laws, conds, logic, rulings):
    name = {c["id"]: c["short"] + (" [R]" if "reading" in c else "") for c in conds}
    name["SIZE"] = "own size, or the least demanded"
    say = lambda c: ("not: " if c.startswith("not ") else "") + name[c.replace("not ", "")]
    put = lambda t: re.sub(r"D\d\d|SIZE", lambda m: name[m.group()].replace(" [R]", ""), t)
    out = ["# The laws of the throat, as one statement (item 764)", "",
           "Written by `laws_page.py`; don't edit by hand. *Wherever* a law's needs hold, what it gives follows.",
           "\"Asks for\" is a bill: the thing has to be there, and the law doesn't bring it. **[R]** marks the board's",
           "reading of a ruling.",
           "How it was made and what it says is in `throat.md`.", "",
           "| | law | applies to | needs | gives | asks for | how sure | page and section |",
           "|---|---|---|---|---|---|---|---|"]
    for x in laws:
        out.append("| %s | **%s.** %s%s | %s | %s | %s | %s | %s | %s |" % (
            x["id"], x["name"], x["law"], " *%s*" % x["note"] if x.get("note") else "",
            ", ".join(SHORT[p] for p in x["places"]), "; ".join(map(say, x["needs"])) or "nothing",
            "; ".join(say(g) for g in x["gives"] if g not in x["asks"]) or "nothing on the list",
            "; ".join(map(say, x["asks"])), x["status"], x["source"]))
    out += ["", "## The conditions", "", "| | condition | how it stands | source |", "|---|---|---|---|"]
    out += ["| %s | **%s.** %s%s%s | %s | %s |" % (c["id"], c["short"], c["words"], " *[R]: %s.*" % c["reading"]
            if "reading" in c else "", " *%s*" % c["note"] if "note" in c else "", c["state"], c["source"])
            for c in conds]
    out += ["", "## Your words, and what they feed", "", "| item | your words | condition | note |", "|---|---|---|---|"]
    out += ["| %d | \"%s\" | %s | %s |" % (r["item"], r["words"].replace("|", "/"), "; ".join(
        name[c].replace(" [R]", "") for c in r["conditions"]) or "none", r["note"]) for r in rulings]
    shapes = logic["shapes"]; wants = list(next(iter(shapes.values()))["stand"])
    out += ["", "## What each shape does with your rulings", "", "*needs*: holds only if that is found.", "",
            "| ruling | " + " | ".join(shapes) + " |", "|---|" + "---|" * len(shapes)]
    out += ["| %s | " % name[w] + " | ".join(put(r["stand"][w]) for r in shapes.values()) + " |" for w in wants]
    out += ["| **finds in all** | " + " | ".join("; ".join(name[f].replace(" [R]", "") for f in r["bills"][0]["finds"])
                                               for r in shapes.values()) + " |"]
    out += ["", "## The knots", "", "| for | these can't all hold | unless this is found |", "|---|---|---|"]
    out += ["| %s | %s | %s |" % (k["kind"], " + ".join(name[w] for w in k["wants"]) or "any way at all",
                                  put("; ".join(k["untied_by"]))) for k in logic["knots"]]
    return "\n".join(out) + "\n"


def main():
    read = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
    laws, conds, rulings = read("laws.json"), read("conditions.json"), read("rulings.json"); bad = errors(laws, conds)
    said = [a for a in sys.argv[1:] if a.endswith(".md")]
    if said:
        wrong = misquoted(rulings, said[0]); print("quotations", len(rulings), "not word for word", wrong)
        made_up = misquoted([dict(rulings[0], words="words nobody said")], said[0])
        if wrong or not made_up:
            return 1
    if "--selftest" in sys.argv:
        turned = [dict(laws[0], needs=["D99"])] + laws[1:]                       # the mutant: a condition nobody has
        ok = not bad and errors(turned, conds) == [(laws[0]["id"], "D99")]
        print("selftest", "ok" if ok else "BAD"); return 0 if ok else 1
    assert not bad, bad
    open(os.path.join(HERE, "LAWS.md"), "w", encoding="utf-8").write(page(laws, conds, read("LOGIC.json"), rulings))
    print(len(laws), "laws", len(conds), "conditions"); return 0


if __name__ == "__main__":
    sys.exit(main())
