"""Item 764: the second sorting of the throat's laws, by a rule of words and no reader.

At 744 a second reader sorted every law again and saw only its sentence.  Nobody but the writer was at hand here, so the
second list is made by fixed words, written down before the program was asked.  It is worse than a reader: it can't
understand.  It is honest in one way: it doesn't know what the program will say.
RULE.  Only the law's sentence is read.  Place: every place whose words occur (at most two, the oftenest first), else the
throat.  Layer, time, about: the one whose words occur oftenest; a tie goes to the first in the list; with no word at all
the bulk of five, at rest, the shape of space.
Usage: python3 -B sort_words.py [--selftest]     writes second.json and second_conditions.json.  Stdlib, no time at all.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE = {"our space": "our space|our sky|empty space|measured gravity|gravity on our plane|our universe",
         "our mouth": "our mouth|our face|our sphere|each mouth|the mouths|no mouth|one mouth|an? open mouth",
         "the inside or throat": "throat|gates?|gap|tube|neck|bubble|holder|skin|lined|inside|centre|way|bridge|between",
         "position n's mouth": "position n's mouth|position n's face|white door|over there|the mouths|no mouth|"
                               "the other",
         "position n's space": "position n's plane|at position n|position n's gravity|their|theirs|each universe|planes"}
LAYER = {"our plane": "planes?|sheets?|neck|676's|magnetic|charged|matter|our space stops",
         "bulk of five": "bulk|throat|gates?|holder|skin|bubble|gravity|lines|sphere",
         "bulk of eight": "more directions|hidden|walls"}
TIME = {"at rest": "still|stands?|holds?|keeps?|weighs?|at rest|sits?",
        "while something goes through": "goes over|goes through|going through|while the readme|lets?|passes|comes? back|"
        "over at one time|meets?|run through|runs? home|one go|sent in|ripples|dented|shaken|shakes",
        "at the opening or the end": "opens?|opening|begins?|beforehand|before|shuts?|ends?|vanish|closes?"}
ABOUT = {"light and what it carries": "light|readme|rays?|colours?|waves?|charged|hand",
         "the shape of space": "wide|width|size|shape|shakes?|round|dents?|dented|bent|closes|gates?|gravity|still",
         "energy and weight": "energy|weighs?|weight|nought|pull|push|e\\b",
         "a field that holds or makes a plane": "lines?|holder|holds?|field|skin|wall|gap",
         "bits and sharing": "bits|shared?|sharing|held whole|entangle"}


def count(words, text):
    return len(re.findall(r"\b(?:%s)\b" % words, text.lower()))


def best(table, text, default):
    n = {k: count(w, text) for k, w in table.items()}
    top = max(n.values())
    return default if top == 0 else next(k for k in table if n[k] == top)


def cells(text):
    n = {k: count(w, text) for k, w in PLACE.items()}
    order = sorted((k for k in PLACE if n[k]), key=lambda k: -n[k])[:2] or ["the inside or throat"]
    rest = [best(LAYER, text, "bulk of five"), best(TIME, text, "at rest"), best(ABOUT, text, "the shape of space")]
    return [[p] + rest for p in order]


def selftest():
    a = cells("Light goes over the neck on our plane.")
    b = cells("Nothing.")
    ok = a == [["the inside or throat", "our plane", "while something goes through", "light and what it carries"]]
    ok = ok and b == [["the inside or throat", "bulk of five", "at rest", "the shape of space"]]
    keep = LAYER["our plane"]; LAYER["our plane"] = "nothingatall"                  # the mutant: the plane's words gone
    bad = cells("Light goes over the neck on our plane.") != a; LAYER["our plane"] = keep
    print("selftest", "ok" if ok and bad else "BAD"); return 0 if ok and bad else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    read = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
    for src, out, key in (("laws.json", "second.json", "law"), ("conditions.json", "second_conditions.json", "words")):
        rows = read(src); two = {x["id"]: cells(x[key]) for x in rows}
        json.dump(two, open(os.path.join(HERE, out), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        same = [0] * 4; whole = 0
        for x in rows:
            a, b = x["cells"], two[x["id"]]
            for i in range(4):
                same[i] += bool({c[i] for c in a} & {c[i] for c in b})
            whole += bool({tuple(c) for c in a} & {tuple(c) for c in b})
        print(src, len(rows), "agree on place %d, layer %d, time %d, about %d, a whole cell %d" % (*same, whole))
    return 0


if __name__ == "__main__":
    sys.exit(main())
