#!/usr/bin/env python3
"""laterwords.py -- do a change's new words still stand, or did a later item (1040, 1041, 1066, 1071, or the audit and seatings of 1074 to 1080) change the longer passage they lie in?
stands(file, new): True if the new words stand in the file, or if they lie in the old text of a change carried then, and that
change's own new text stands there.  Older checks of carried words ask here.  --selftest: five checks, two of them false texts."""
import csv
import html
import os
import re
import sys

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTS = ("CHECK-DEFINITION-1035.tsv", "CHECK-LAW-1031.tsv", "CHECK-FARADAY-1038.tsv", "WORDS-1040.tsv", "WORDS-1066.tsv", "WORDS-1071.tsv")
flat = lambda s: " ".join(s.replace("⏎", "\n").replace("⇥", "\t").replace("\n> ", "\n").split())


# [1074 to 1080: the audit of both maps changed 536 passages, and seven pages were seated with changes of the record]
SEATED = ("CHECK-LEFT-1075.tsv", "CHECK-STICK-1077.tsv", "CHECK-RING-1073.tsv", "CHECK-GROWN-1073.tsv", "GROWN-1073.tsv", "CHECK-AXIS-1078.tsv",
          "CHECK-STONE-1080.tsv", "CHECK-TIES-1079.tsv")            # n, file, kind, old, new, why, became
AUDIT = "MAPAUDIT-1074.tsv"                                         # who, n, file, kind, weight, old, new, why
STEP43 = "MAPSTEP-43.tsv"                                           # the same columns: what the maps' step 43 changed besides
HELD = {("B1", "74"), ("B1", "75")}                                 # two rows the board held back
_memo = []


def later():
    if _memo:
        return _memo
    out = []
    for f in LISTS:
        with open(os.path.join(D, f), encoding="utf8") as q:
            out += [(flat(r[2]), flat(r[3])) for r in csv.reader(q, delimiter="\t", quoting=csv.QUOTE_NONE) if r[-1] in ("carried (1040)", "carried (1041)", "carried (1066)", "carried (1071)")]
    for f in SEATED:
        with open(os.path.join(D, f), encoding="utf8") as q:
            out += [(flat(r[3]), flat(r[4])) for r in csv.reader(q, delimiter="\t", quoting=csv.QUOTE_NONE) if len(r) == 7 and r[-1].startswith("carried")]
    for f in (AUDIT, STEP43):
        with open(os.path.join(D, f), encoding="utf8") as q:
            out += [(flat(r[5]), flat(r[6])) for r in list(csv.reader(q, delimiter="\t", quoting=csv.QUOTE_NONE))[1:] if r[3] != "no change" and (r[0], r[1]) not in HELD]
    _memo.extend(out)
    return _memo


def plain(s):
    """a page for the browser without its tags, as a reader sees it"""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<(script|style)[^>]*>.*?</\1>", "", s, flags=re.S))).split())


def stands_plain(name, quote):
    """the same for a quotation that was taken from a page without its tags"""
    with open(os.path.join(D, name), encoding="utf8") as q:
        t = plain(q.read())
    w = " ".join(quote.split())
    for _ in range(3):
        if w in t:
            return True
        w = next((plain(now) for old, now in later() if w in plain(old) and plain(now) != w), w)
    return w in t


def stands(name, new):
    with open(os.path.join(D, name), encoding="utf8") as q:
        t = flat(q.read())
    w = flat(new)
    for _ in range(3):                                                  # a passage may have been changed more than once
        if w in t:
            return True
        w = next((now for old, now in later() if w in old and now != w), next((w.replace(old, now) for old, now in later() if old in w and now not in w), w))
    return w in t


if __name__ == "__main__" and "--selftest" in sys.argv:
    ok = [stands("PREMISES-998.tsv", "the flash brings none (1005)"), stands("PREMISES-998.tsv", "something at n that builds from a list"),
          not stands("PREMISES-998.tsv", "the light brings none (1005)"),
          stands("chainmap.html", "<li class=\"s-gap\"><b>4</b> things the trip still needs</li>"),                 # mended at the audit of 1074
          not stands("chainmap.html", "<li class=\"s-gap\"><b>5</b> things the trip still needs</li>")]
    print("%d of %d hold" % (sum(ok), len(ok)))
    sys.exit(0 if all(ok) else 1)
