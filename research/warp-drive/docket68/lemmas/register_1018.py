#!/usr/bin/env python3
"""register_1018.py -- is the theorem's register what M said yes to (items 1018, 1032, 1036, 1040, 1041, 1066 and 1071)?  Own code; it reads and adds nothing.

It holds five places against one another: ROWS-998.md (the page M saw), ROWS-998.tsv and PREMISES-998.tsv (the tables),
STATEMENT-998.md, WARPTHEOREM.md ("The theorem now", "The register now") and warptheorem.py (REGISTER_1018), and sees that
the register as it stood from 331 to 1017 is still there word for word.
  r01 names     the 99 names of before and OURS, none twice, in the page's tables and in the program
  r02 counts    61, 30, 1, 8 of 100; 40, 21, 1, 7 of 69 laws, by own count of the pairs
  r03 premises  every premise a row names is in the table, which counts its rows rightly; "stands" and a name name none
  r04 fourteen  the statement's hypotheses (fifteen until 1066) are the same in all four places, and each is used in its formal table
  r05 page      the table in WARPTHEOREM.md is the one the program prints, and each row's words are those M saw
  r06 words     the statement and its opening: one text in three places; the opening is 999's, word for word
  r07 old       LEMMAS_NOW's 99 rows are as pinned, and every old word quoted in the table is there
  r08 kept      the old sections of WARPTHEOREM.md stand as they did at 1017, but for the two notes of 1018 and one of 1043
  r09 yes       item 1018 is in the record with M's words, and the pages say "in the register"
  r10 approved  the seven sentences beside the statement are in M's record
  r11 lean      Statement998.lean has the statement and its four neighbours, and runs clean where Lean is at hand
  r12 mended    1032 is in the record with M's yes; each of its changes of words stands in its file, and no old word is left
  r13 light     1036 is in the record with M's yes; its changes stand too, in the theorem's own page as well; the table «The light in
                the theorem» is one text in two places and names every row and premise it speaks of as the register does
  r14 defines   1040 is in the record with M's yes; its changes stand, each once, in the theorem's own page as well; the README is
                told as a definition, and LOADED claims no maker
  r15 two       1041 is in the record with M's yes; HEAVY has both numbers, R5 says "where n shares it", and no change of the lists waits
  r16 seven     1066 is in the record with M's yes; each of its changes stands, no row and no clause takes like sides as given, LOADED says
                how hard the lines hold, and the statement says how it stands; three second roads have a name
  r17 five      1071 is in the record with M's yes; each of its changes stands, in the theorem's page too; TURN asks no round inside, B3s says from when
                it is round, and the table's program does what its line t9 says
The page that M saw at 1018 is kept as it was sent. So r05 and r06 put the words of 1071, 1066, 1041, 1040, 1036 and 1032 back (the lists say which) before
they hold the tables and the statement against it.
Run: --selftest | --mutants | nothing: the selftest.  Some 15 s, Lean and the loading of warptheorem.py included.
"""
import csv
import hashlib
import importlib.util
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(HERE)
LEAN = "/root/sci/bin/lean/lean"
STANDS = ("stands", "on named premises", "computed and theorized", "a name")
OLD_ROWS = "00ec4444f011848358effb9d9924daa07dad683f35c2143b47801b36cb634c0a"                     # sha256 of LEMMAS_NOW's (clause, words, status), item 1017
OLD_PAGE = "221817ce39fa8903660232bd82927764545f82a9234f34ea663b43b40dcc5ae8"                     # sha256 of WARPTHEOREM.md from "as it stands (item 331)" on, notes of 1018 out
NOTES = ("\n*[Item 1018: this section and the four after it are the record of how the theorem and its register stood from "
         "item 331 to\nitem 1017. What holds now is above.]*\n",
         "\n*[Item 1018: the record, from item 331 to item 1017. The register now is above.]*\n",
         '  *[1043, 2027-01-02: «N bits shared, in amount» holds if n gets the glow, or as much of it as we do; it is half of that\n  if all the glow is ours (`CHECK-CHAINRUN-1043.md`).]*\n')


def rd(name):
    with open(os.path.join(D, name), encoding="utf8") as f:
        return f.read()


def table(text):
    rows = [x.split("\t") for x in text.split("\n") if x]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def load():
    spec = importlib.util.spec_from_file_location("wt_r1018", os.path.join(D, "warptheorem.py"))
    wt = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wt)
    return {"now": wt.REGISTER_1018, "old": wt.LEMMAS_NOW, "print": wt.register_table_1018(), "count": wt.counts_1018(),
            "rows": table(rd("ROWS-998.tsv")), "prem": table(rd("PREMISES-998.tsv")), "page": rd("ROWS-998.md"),
            "state": rd("STATEMENT-998.md"), "wt": rd("WARPTHEOREM.md"), "rec": rd("M-RULINGS-2026-10-03.md"),
            "lean": rd("lemmas/Statement998.lean"), "signs": rd("SIGNS-998.md"), "premtext": rd("PREMISES-998.tsv"),
            "rowstext": rd("ROWS-998.tsv"), "mend": mended("1032"), "mend2": mended("1036"), "mend3": mended("1040"), "mend4": mended("1041"),
            "mend5": mended("1066"), "mend6": mended("1071"),
            "joins": rd("JOINS-998.tsv"), "tabprog": rd("lemmas/table_998.py"),
            "waits": [(k, r["n"]) for k in LISTS["1040"] for r in table(rd(k)) if r["became"] == "waits for M"]}


LISTS = {"1032": ("WORDS-1024.tsv", "WORDS-1015.tsv", "CHECK-KNOWNHOLE-1017.tsv", "CHECK-EMLINES-1020.tsv"),
         "1036": ("WORDS-1033-R.tsv", "CHECK-CANSHARE-1030.tsv", "WORDS-1027.tsv", "WORDS-1028.tsv"),
         "1040": ("CHECK-DEFINITION-1035.tsv", "CHECK-LAW-1031.tsv", "CHECK-FARADAY-1038.tsv", "WORDS-1040.tsv"),
         "1041": ("CHECK-FARADAY-1038.tsv", "WORDS-1040.tsv"),
         "1066": ("WORDS-1066.tsv",),
         "1071": ("WORDS-1071.tsv",)}


def mended(item):
    """the changes of words of item 1032, 1036, 1040, 1041, 1066 or 1071: (file, old, new), from their lists"""
    out = []
    for f in LISTS[item]:
        for c in csv.reader(rd(f).splitlines(), delimiter="\t", quoting=csv.QUOTE_MINIMAL if f == "WORDS-1028.tsv" else csv.QUOTE_NONE):
            if c[-1] == "carried (%s)" % item and not c[1].endswith(".html"):                # the map has its own audit
                out.append((c[1], c[2].replace("⏎", "\n").replace("⇥", "\t").replace("¦", "\t"), c[3].replace("⏎", "\n").replace("⇥", "\t").replace("¦", "\t")))
    return out


def back(text, s, name):
    """the text as it stood at 1018: each new word of that file turned back into the old one, the latest first"""
    for f, old, new in s["mend6"][::-1] + s["mend5"][::-1] + s["mend4"] + s["mend3"] + s["mend2"] + s["mend"]:
        if f == name and one(new) and one(new) in text:
            text = text.replace(one(new), one(old))
    return text


def later(text, s, name, lists=("mend2", "mend3", "mend4", "mend5", "mend6")):
    """a text of 1032 as 1036, 1040, 1041, 1066 and 1071 left it, or one of 1036 as the later four did"""
    for f, old, new in [c for k in lists for c in s[k]]:
        f = name if name == "WARPTHEOREM.md" and f in ("ROWS-998.tsv", "PREMISES-998.tsv", "STATEMENT-998.md") else f       # the theorem's page has their words too
        if f == name and one(old) in text and one(new) not in text:
            text = text.replace(one(old), one(new))
        elif f == name and text in one(old) and text not in one(new):                       # a phrase inside a longer one that was changed whole
            text = one(new)
    return text


one = lambda s: " ".join(s.replace("\n> ", "\n").replace("\n>", "\n").split())
names = lambda s: [x for x in s.split() if x not in ("–", "--", "-")]
cut = lambda t, a, b: t[t.index(a):t.index(b, t.index(a) + 1)]


def r01(s):
    a = [r["row"] for r in s["rows"]]
    page = re.findall(r"^\| \*\*(\S+?)\*\*", s["page"], re.M)
    return len(a) == len(set(a)) == 100 and a[0] == "OURS" and s["now"] == s["rows"] and \
        set(a) - {"OURS"} == {n.split()[0] for _, n, _, _ in s["old"]} and sorted(page) == sorted(a)


def r02(s):
    how = {r["row"]: r["stands"] for r in s["rows"]}
    c = [sum(v == k for v in how.values()) for k in STANDS]
    law = {r["row"]: frozenset([r["row"]] + [x for x in r["one law with"].split() if x in how]) for r in s["rows"]}
    sets = {law[k] for k in how if k != "OURS"}
    apart = sum(len(x) for x in sets) == 99                     # the pairs agree from both sides: no row in two laws
    kinds = [{how[x] for x in g} for g in sets]
    d = [sum(k == {t} for k in kinds) for t in STANDS]
    text = one(s["wt"])
    return c == [61, 30, 1, 8] and d == [40, 21, 1, 7] and apart and list(s["count"][0].values()) == c and \
        list(s["count"][1].values()) == d and "100 rows: 61 stand with no premise, 30 on named premises, 1 is " in text \
        and "counted by laws the 99 are 69: 40, 21, 1 and 7" in text


def r03(s):
    by = {p["name"]: int(re.match(r"\d+", p["rows"]).group(0)) for p in s["prem"]}
    used = {}
    for r in s["rows"]:
        p = names(r["premises"])
        if (r["stands"] in ("stands", "a name")) != (not p) or any(x not in by for x in p) or len(p) != len(set(p)):
            return False
        for x in p:
            used[x] = used.get(x, 0) + 1
    return {k: v for k, v in by.items() if v} == used and len(used) == 22


def r04(s):
    yes = {p["name"] for p in s["prem"] if p["in the statement"] == "yes"}
    for t in (s["state"], s["wt"]):
        t = cut(t, "**Hypotheses, each a claim", "**Joined:**")
        if set(re.findall(r"\b[A-Z]{3,}\b", t[:t.index("Each is used")])) != yes:
            return False
        cells = [l.split(" | ")[2] for l in t.split("\n") if re.match(r"\| \([A-Z]\) ", l)]
        if len(cells) != 7 or set(re.findall(r"\b[A-Z]{4,}\b|\bLAW\b|\bEND\b", " ".join(cells))) != yes:
            return False
    saw = set(re.findall(r"^\| ([A-Z]+) \|.*\| S \|$", s["page"], re.M))
    return len(yes) == 14 and saw == yes | {"SIDES"}                     # the page that M saw had it


def r05(s):
    now = cut(s["wt"], "## The register now (item 1018)", "## The theorem as it stands (item 331)")
    i = now.index(s["print"][0])
    same = now[i:].split("\n")[:len(s["print"])] == s["print"] and len(s["print"]) == 102
    page = one(s["page"])
    was = [back(one(r["plain"]), s, "ROWS-998.tsv") for r in s["rows"]]
    return same and all("| %s | " % x in page or "| %s |" % x in page for x in was)


def r06(s):
    top = cut(s["wt"], "## The theorem now (item 1018)", "## The theorem as it stands (item 331)")
    a = lambda t: (lambda u: re.search(r"\*\*A thing's README is .*?in n's own lengths(?: and by n's own clocks)?\.\*\*", u).group(0))(one(t))
    opening = one("""**Space has more axes than those we walk along. One of them, in and out, is far wider than the
        README's hole, and empty near it. Light and all we are made of keep to one place on it. Gravity runs along it as
        one wave, and still reaches far in our sky.**""")
    under = lambda t: one(cut(t, "**Under it, and not smaller:**", "two million times the energy"))
    return a(top) == a(s["state"]) and back(a(top), s, "STATEMENT-998.md") == a(s["page"]) and all(opening in one(t) for t in (top, s["state"], s["page"])) \
        and opening.strip("*") in one(s["rec"]) and under(top) == under(s["state"])


def r07(s):
    h = hashlib.sha256("\n".join("%s|%s|%s" % (c, n, t) for c, n, t, _ in s["old"]).encode()).hexdigest()
    old = {n.split()[0]: one(n) for _, n, _, _ in s["old"]}
    ok = all(one(r["the register's words"]).strip("* ") in old[r["row"]] or
             old[r["row"]].split(" ", 1)[1] in one(r["the register's words"]) for r in s["rows"] if r["row"] != "OURS")
    return h == OLD_ROWS and len(old) == 99 and ok


def r08(s):
    t = s["wt"][s["wt"].index("## The theorem as it stands (item 331)"):]
    for n in NOTES:
        if t.count(n) != 1:
            return False
        t = t.replace(n, "")
    return hashlib.sha256(t.encode()).hexdigest() == OLD_PAGE


def r09(s):
    it = one(cut(s["rec"], "\n1018. ", "\n1019. "))
    return "and your eight names as the page has them? - yes" in it and "M-ROWS-998-INTO-THE-REGISTER" in it and \
        "In the register since item 1018" in one(s["page"]) and "register since item 1018" in one(s["state"]) and \
        "Nothing is in the register yet" not in s["page"] and "waits for M's yes" not in s["state"]


def r10(s):
    t = cut(s["wt"], "### What stands beside it, in words you approved", "### What is being worked on it")
    q = [x.rstrip(".") for x in re.findall(r'"([^"]{60,})"', one(t))]
    rec = one(s["rec"]).replace("«", "").replace("»", "")
    old = one(s["wt"][s["wt"].index("## The theorem as it stands (item 331)"):]).replace("**", "")
    return len(q) == 7 and all(x in rec or x in old for x in q)


def r11(s):
    need = ("the_statement", "pairs_are_needed", "taker_is_needed", "how_many_pairs", "or_room_for_both")
    if not all("theorem %s" % x in s["lean"] for x in need) or "sorry" in s["lean"] or "axiom" in s["lean"]:
        return False
    if not os.path.exists(LEAN) or s.get("nolean"):
        return True
    return subprocess.run([LEAN, os.path.join(HERE, "Statement998.lean")], capture_output=True).returncode == 0


def r12(s):
    it = one(s["rec"][s["rec"].index("\n1032. "):])
    text = {"ROWS-998.tsv": one(s["rowstext"]), "PREMISES-998.tsv": one(s["premtext"]), "STATEMENT-998.md": one(s["state"]),
            "SIGNS-998.md": one(s["signs"]), "WARPTHEOREM.md": one(s["wt"][:s["wt"].index("## The theorem as it stands (item 331)")])}
    left = [f for f, old, new in s["mend"] if text[f].count(later(one(new), s, f)) < 1 or (one(old) not in one(new) and one(old) in text[f])]
    light = re.search(r"README[^.|]{0,40}(sent in|goes in|itself in there),? as light", text["STATEMENT-998.md"] + text["PREMISES-998.tsv"])
    return "Yes, put the mended words into the register and both maps" in it and len(s["mend"]) == 67 and not left and not light


def r13(s):
    it = one(s["rec"][s["rec"].index("\n1036. "):])
    wt = one(s["wt"][:s["wt"].index("## The theorem as it stands (item 331)")])
    text = {"ROWS-998.tsv": one(s["rowstext"]), "PREMISES-998.tsv": one(s["premtext"]), "STATEMENT-998.md": one(s["state"]),
            "SIGNS-998.md": one(s["signs"]), "WARPTHEOREM.md": wt, "ROWS-998.md": one(s["page"])}
    left = [(f, old[:50]) for f, old, new in s["mend2"] if text[f].count(later(one(new), s, f, ("mend3", "mend4", "mend5", "mend6"))) != 1 or (one(old) not in one(new) and one(old) in text[f])]
    # what the theorem's own page has word for word from the tables and the statement is mended there too
    left += [("wt", old[:50]) for f, old, new in s["mend2"] if f in ("ROWS-998.tsv", "PREMISES-998.tsv", "STATEMENT-998.md") and one(old) not in one(new) and one(old) in wt]
    a = one(cut(s["state"], "### The light in the theorem (1033)", "## 4. What changed")); b = one(cut(s["wt"], "### The light in the theorem (1033)", "### What stands beside it"))
    known = {r["row"] for r in s["rows"]} | {p["name"] for p in s["prem"]}
    cells = [l.split(" | ")[2] for l in s["state"][s["state"].index("### The light in the theorem"):].split("\n") if l.startswith("| **")][:16]
    said = {w for c in cells for w in re.findall(r"\b(?:[A-Z]\d\w*|[A-Z]{2,}s?|[A-Z]{3,})\b", re.sub(r"\([A-Z]\)", "", c))}
    return "Shall I put these changes into the theorem's register and carry them onto both maps? - yes" in it and len(s["mend2"]) == 49 \
        and not left and a == b and len(said) > 40 and said <= known | {"TABLE"}


def r14(s):
    it = one(s["rec"][s["rec"].index("\n1040. "):])
    wt = one(s["wt"][:s["wt"].index("## The theorem as it stands (item 331)")])
    text = {"ROWS-998.tsv": one(s["rowstext"]), "PREMISES-998.tsv": one(s["premtext"]), "STATEMENT-998.md": one(s["state"]),
            "SIGNS-998.md": one(s["signs"]), "WARPTHEOREM.md": wt}
    for f in {f for f, _, _ in s["mend3"]} - set(text):
        text[f] = one(rd(f))
    flat = lambda t: one(t.replace("\n> ", " "))
    now = lambda t, f: one(flat(t))
    left = [(f, old[:50]) for f, old, new in s["mend3"] if later(now(new, f), s, f, ("mend5", "mend6")) not in text[f] or (flat(old) not in flat(new) and flat(old) in text[f])]
    left += [("wt", old[:50]) for f, old, new in s["mend3"] if f in ("ROWS-998.tsv", "PREMISES-998.tsv", "STATEMENT-998.md") and flat(old) not in flat(new) and flat(old) in wt]
    a = [re.search(r"\*README: the definition of a thing.*?and behave as defined\.(?: Beforehand: [^*]*)?\*", t).group(0) for t in (text["STATEMENT-998.md"], wt)]
    loaded = next(p for p in s["prem"] if p["name"] == "LOADED")
    return "Yes, put both changes into the register and both maps" in it and len(s["mend3"]) == 35 and not left and a[0] == a[1] \
        and "is its geometry, written" not in cut(wt, "## The theorem now", "## The register now") and "something puts" not in str(loaded) \
        and "theorem it_behaves_as_defined" in s["lean"]


def r15(s):
    it = one(s["rec"][s["rec"].index("\n1041. "):])
    wt = one(s["wt"][:s["wt"].index("## The theorem as it stands (item 331)")])
    text = {"ROWS-998.tsv": one(s["rowstext"]), "PREMISES-998.tsv": one(s["premtext"])}
    good = all(t.count(later(one(new), s, f, ("mend5", "mend6"))) == 1 and one(old) not in t for f, old, new in s["mend4"] for t in (text[f], wt))
    return "Yes, put both small changes into the register and warp map" in it and len(s["mend4"]) == 2 and good and not s["waits"]


def r16(s):
    it = one(s["rec"][s["rec"].index("\n1066. "):])
    wt = one(s["wt"][:s["wt"].index("## The theorem as it stands (item 331)")])
    text = {"ROWS-998.tsv": one(s["rowstext"]), "PREMISES-998.tsv": one(s["premtext"]), "STATEMENT-998.md": one(s["state"]),
            "SIGNS-998.md": one(s["signs"]), "WARPTHEOREM.md": wt, "TABLE-998.md": one(rd("TABLE-998.md"))}
    left = [(f, old[:50]) for f, old, new in s["mend5"] if later(one(new), s, f, ("mend5", "mend6")) not in text[f] or (one(old) not in one(new) and one(old) in text[f])]
    sides = [r["row"] for r in s["rows"] if "SIDES" in names(r["premises"])]
    by = {p["name"]: p for p in s["prem"]}
    how = "The trip is computed and theorized until the device is built and tested or outside institutions bring the data."
    return "Yes, put all seven changes into the register and both maps" in it and len(s["mend5"]) == 87 and not left and not sides \
        and "drawn back harder than our plane's thickness" in str(by["LOADED"]) and how in text["STATEMENT-998.md"] and how in wt \
        and all(by[x]["rows"].startswith("0: on second roads only") for x in ("SIDES", "TIGHT", "THREAD", "TWOENDS"))


def r17(s):
    it = one(s["rec"][s["rec"].index("\n1071. "):])
    wt = one(s["wt"][:s["wt"].index("## The theorem as it stands (item 331)")])
    text = {"ROWS-998.tsv": one(s["rowstext"]), "PREMISES-998.tsv": one(s["premtext"]), "STATEMENT-998.md": one(s["state"]), "WARPTHEOREM.md": wt,
            "TABLE-998.md": one(rd("TABLE-998.md")), "JOINS-998.tsv": one(s["joins"]), "lemmas/table_998.py": one(s["tabprog"])}
    left = [(f, old[:50]) for f, old, new in s["mend6"] if later(one(new), s, f, ("mend6",)) not in text[f] or (one(old) not in one(new) and one(old) in text[f])]
    turn, b3s = next(p for p in s["prem"] if p["name"] == "TURN"), next(r for r in s["rows"] if r["row"] == "B3s")
    asks = "That asks two things, each a yes or no for every observer: our side ends as the README is in, and the hole and position n's plane meet and stay together till all is out."
    return "Yes, put all five changes into the register and warp map" in it and len(s["mend6"]) == 24 and not left \
        and turn["rows"].split()[0] == "5:" and "inside is round" not in str(turn) and "26 beats" in str(b3s) and "26β after the flash" in str(b3s) \
        and all(asks in t and "and room for whatever more glows out than comes in" in t for t in (text["STATEMENT-998.md"], wt))


CHECKS = [r01, r02, r03, r04, r05, r06, r07, r08, r09, r10, r11, r12, r13, r14, r15, r16, r17]


def selftest(s=None):
    s, ok = s or load(), 0
    doc = {l.split()[0]: l.strip() for l in __doc__.split("\n") if re.match(r"  r\d\d ", l)}
    for f in CHECKS:
        good = f(s)
        ok += good
        print("[%s] %s" % ("ok" if good else "FAIL", doc[f.__name__]))
    print("selftest: %d/%d" % (ok, len(CHECKS)))
    return ok == len(CHECKS)


def mutants():
    """Broken copies: each has to be caught by the check named."""
    import copy
    base = load()
    base["nolean"] = True

    def sub(key, a, b):
        def f(s):
            assert a in s[key], (key, a[:40])
            s[key] = s[key].replace(a, b, 1)
        return f

    def row(i, key, v):
        def f(s):
            s["rows"][i][key] = v
        return f
    at = {r["row"]: i for i, r in enumerate(base["rows"])}
    M = [("a row's name lost", r01, lambda s: s["rows"].pop(7)),
         ("the page lacks a row", r01, sub("page", "| **RL** |", "| RL |")),
         ("one row stands that doesn't", r02, row(at["B7"], "stands", "stands")),
         ("a law told of one side only", r02, row(at["G1"], "one law with", "–")),
         ("a count in the text is wrong", r02, sub("wt", "**100 rows: 61 stand", "**100 rows: 62 stand")),
         ("a premise without a name", r03, row(at["R5"], "premises", "BLANK PAIRS BUILDER")),
         ("a standing row with a premise", r03, row(at["B2"], "premises", "LAW")),
         ("a premise's rows counted wrong", r03, lambda s: s["prem"][0].update(rows="21: G1")),
         ("the statement drops PAIRS", r04, sub("wt", "END, and PAIRS:", "END, and then:")),
         ("a hypothesis nobody uses", r04, sub("state", "| PAIRS TAKER | R5", "| TAKER | R5")),
         ("the table in the page is another", r05, sub("wt", "| OURS | Seen from outside", "| OURS | Seen from inside")),
         ("a row says what M didn't see", r05, row(at["H1"], "plain", "A round hole has room for more.")),
         ("the statement says more", r06, sub("wt", "under 2 in 1,000 of it gets out", "all of it gets out")),
         ("the opening isn't 999's", r06, sub("wt", "and\n> empty near it", "and\n> empty")),
         ("an old row's words changed", r07, lambda s: s["old"].__setitem__(3, (s["old"][3][0], s["old"][3][1] + " x",
                                                                                 s["old"][3][2], ""))),
         ("an old row's status changed", r07, lambda s: s["old"].__setitem__(0, (s["old"][0][0], s["old"][0][1], "OPEN",
                                                                                  ""))),
         ("the old section was edited", r08, sub("wt", "For an object whose README has N bits, N ≥ 7.12e9",
                                                 "For an object whose README has N bits, N ≥ 7.12e8")),
         ("no note on the old section", r08, sub("wt", "What holds now is above.]*", "]*")),
         ("M's yes isn't there", r09, sub("rec", "as the page has them? - yes", "as the page has them?")),
         ("the page still waits", r09, sub("page", "In the register since item 1018", "Nothing is in the register yet")),
         ("a sentence M didn't approve", r10, sub("wt", "nobody will ever see anything reach an end",
                                                  "everybody will see the end")),
         ("the proof has a hole", r11, sub("lean", "by omega", "by sorry")),
         ("M's second yes isn't there", r12, sub("rec", "Yes, put the mended words into the register", "Put the mended words")),
         ("WRITEs has its old number again", r12, sub("rowstext", "0.24 N beats or more, if no lines cross its edge.",
                                                      "0.28 N beats or more.")),
         ("the README is light once more", r12, sub("state", "the README itself is sent in", "the README is sent in as light")),
         ("the W isn't named", r12, sub("premtext", "but one: the weak force's own W, 0.08 TeV.", "")),
         ("M's third yes isn't there", r13, sub("rec", "carry them onto both maps? - yes", "carry them onto both maps?")),
         ("the pairs are shares again", r13, sub("state", "enough pairs beforehand with", "enough shared beforehand with")),
         ("the two tables of light differ", r13, sub("wt", "short-lived particles that fall apart", "short-lived particles")),
         ("the table of light names a row there isn't", r13, lambda s: [s.__setitem__(k, s[k].replace("OURS B3s B4ds", "OURS B3z B4ds", 1)) for k in ("state", "wt")]),
         ("M's fourth yes isn't there", r14, sub("rec", "Yes, put both changes into the register", "Put both changes into the register")),
         ("the README is a geometry again", r14, sub("wt", "**A thing's README is the definition of what its geometry", "**A thing's README is its geometry, written and what its geometry")),
         ("LOADED has a maker again", r14, lambda s: [p.update(plain="something puts them there", **{k: "something puts them there" for k in list(p) if k not in ("name", "rows")}) for p in s["prem"] if p["name"] == "LOADED"]),
         ("a change of the lists still waits", r15, lambda s: s.__setitem__("waits", [("CHECK-FARADAY-1038.tsv", "80")])),
         ("HEAVY's old number alone", r15, sub("premtext", "with the fewest lines some 180 to 230; 4 to 5 TeV", "with more")),
         ("M's fifth yes isn't there", r15, sub("rec", "Yes, put both small changes into the register", "Put both small changes into the register")),
         ("M's sixth yes isn't there", r16, sub("rec", "Yes, put all seven changes into the register", "Put all seven changes into the register")),
         ("a row takes like sides as given", r16, lambda s: s["rows"][0].update(premises=s["rows"][0]["premises"] + " SIDES")),
         ("LOADED doesn't say how hard", r16, lambda s: [p.update(**{k: v.replace("drawn back harder", "drawn back") for k, v in p.items()}) for p in s["prem"]]),
         ("M's seventh yes isn't there", r17, sub("rec", "Yes, put all five changes into the register", "Put all five changes into the register")),
         ("TURN asks for a round inside again", r17, lambda s: [p.update(**{k: v.replace("turns round as one", "turns round, the inside is round, and goes as one") for k, v in p.items()}) for p in s["prem"]]),
         ("the way out asks nothing", r17, sub("state", "meet and stay together", "stay together")),
         ("the table's line and its program disagree", r17, lambda s: s.update(tabprog=s["tabprog"].replace("16 in (s.Z[a], s.Z[b])", "8 in (s.Z[a], s.Z[b])"))),
         ("the head doesn't say how it stands", r16, sub("state", "The trip is computed and theorized until", "The trip stands until")),
         ("the warmth left out of TAKER", r14, sub("premtext", "defines, as warm as its list tells.", "defines.")),
         ("a word mended that no list has", r05, row(at["RL"], "plain", "In a quiet sky nearly all of it gets out."))]
    bad = 0
    for name, f, hurt in M:
        s = copy.deepcopy(base)
        hurt(s)
        try:
            caught = not f(s)
        except (ValueError, KeyError, IndexError):
            caught = True
        bad += not caught
        print("[%s] %s: %s" % ("caught" if caught else "MISSED", f.__name__, name))
    print("mutants: %d/%d caught" % (len(M) - bad, len(M)))
    return not bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
