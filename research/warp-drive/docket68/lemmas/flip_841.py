#!/usr/bin/env python3
"""The check of FLIP-841.md and FLIP-841.tsv (item 841): a reading page, so what is checked is the reading.

What it checks: every item named is in M's rulings; every page named exists; every quotation stands word for word in the
record, M's words in the very item they are given to; the tallies, the length, the angles the brief asks for; and the six
lines of arithmetic (f1 to f6) that put two angles into the same units.  Figures put in are READ from the pages named in
FIGURES; the sums are exact on them.  Nothing here says that a page is right.

  python3 flip_841.py             the arithmetic, in plain lines
  python3 flip_841.py --selftest  one line a check
  python3 flip_841.py --mutants   each check has to fail on its own broken copy
"""
import glob
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RULINGS = "M-RULINGS-2026-10-03.md"


def find_docket():
    d = HERE
    while d != os.path.dirname(d):
        for c in (d, os.path.join(d, "docket68"), os.path.join(d, "research", "warp-drive", "docket68")):
            if os.path.exists(os.path.join(c, RULINGS)):
                return c
        d = os.path.dirname(d)
    for c in glob.glob("/home/*/*/research/warp-drive/docket68"):
        if os.path.exists(os.path.join(c, RULINGS)):
            return c
    sys.exit("the record (docket68) isn't found from here")


DOCKET = find_docket()


def page(name):
    """a page of the record, or of a helper's folder that isn't seated yet"""
    for c in (os.path.join(DOCKET, name), os.path.join(DOCKET, "lemmas", name), os.path.join(HERE, name)):
        if os.path.exists(c):
            return c
    c = glob.glob(os.path.join(os.path.dirname(os.path.dirname(HERE)), "r8[2-4]*", "*", os.path.basename(name)))
    return c[0] if c else None


def flat(t):
    """one line, without the marks for slanted and heavy type"""
    return re.sub(r"\s+", " ", t.replace("*", "").replace("`", ""))


_cache = {}


def text(name):
    if name not in _cache:
        p = page(name)
        _cache[name] = flat(open(p, encoding="utf-8").read()) if p else ""
    return _cache[name]


def items():
    """each item of the rulings by its number, as one line"""
    t = open(os.path.join(DOCKET, RULINGS), encoding="utf-8").read().split("\n")
    at = [(int(m.group(1)), i) for i, l in enumerate(t) for m in [re.match(r"(\d{1,3})\. +\*\*", l)] if m]
    out = {}
    for k, (n, i) in enumerate(at):
        end = at[k + 1][1] if k + 1 < len(at) else len(t)
        out[n] = out.get(n, "") + " " + flat("\n".join(t[i:end]))
    return out


# ---- the arithmetic
N, LN2 = 2.5e28, math.log(2)                      # the README's bits (record)
CLOCK = (2.8e-26, 7.0e-25)                        # seconds, smallest and largest l
GATE = 6.6e-10                                    # how fast clocks run one least length above the face
LINES = ((1.9e9, 9.6e8), (7.6e7, 3.8e7))          # lines the one hole bears, most and least, at either end
FIGURES = [
    ("4e-8 E a clock", "WHICH-742.md"),
    ("6.6e-10", "NEAR-793.md"),
    ("9.6e8, 3.8e7", "places800/compare/COMPARE-800.md"),
    ("1.9e9, 7.6e7", "places800/check/CHECK-COMPARE-800.md"),
    ("e-fold in 2e18 clocks", "SKIN-797.md"),
    ("and bears 10", "CHECK-SKIN-797.md"),
    ("Clocks × tracks = 4 N ln 2", "INSTANT-830.md"),
    ("9.5 E if each bit passes once a clock", "BOTH-797.md"),
    ("0.96 E, for every hole", "CHECK-BOTH-797.md"),
    ("a passing of 1e-9 of the heat", "CHECK-BOTH-797.md"),
    ("one least length up in 1e9 of ours", "CHECK-BOTH-797.md"),
    ("8e-9 E deep inside", "FACE-793.md"),
    ("4.4e-5", "WHICH-742.md"),
    ("They give 1.05 E in all at any rate", "CHECK-BOTH-797.md"),
    ("the last 44 or 50 clocks", "FACE-793.md"),
    ("2.7 to 4", "INSTANT-830.md"),
    ("that takes 1e8 or 7e10 times the lines", "CHECK-CORE-792.md"),
    ("4.8e-4 or 1.9e-5 E", "OPEN-HOLDER-784.md"),
    ("if alike to 1 in 1e14", "BOTH-797.md"),
]


def sig(x, n=1):
    s = "%.*e" % (n - 1, x)
    m, e = s.split("e")
    return "%se%d" % (m, int(e))


def sums(wrong=None):
    lanes = 4 if wrong != "f5" else 1
    bill = lambda w: 4 * w ** (2 if wrong != "f1" else 1)
    out = {}
    out["f1"] = (bill(4.4e-5), 7e-9 < bill(4.4e-5) < 9e-9, "bill of QB's own deep turn, 4 E (width/c)^2: %.1e E")
    out["f2"] = (3 * 4e-8, 1e-7 <= 3 * 4e-8 < 1.5e-7, "light that turn stirs up in an instant of 3 clocks: %.1e E")
    per = 2 * math.pi ** 2 / (3 * LN2) / (4 if wrong != "f3" else 8)
    out["f3"] = (per, abs(per - 2.4) < .05, "each bit passes once in %.2f clocks: that is worth the 4 E")
    heat = 2 / 3 / LN2                            # all bits at the hole's own heat, in E
    z = math.sqrt(4 * GATE ** 2 / heat)           # passing over heat that weighs 4 E x pace one least length up
    out["f4"] = (z, 1e-9 < z < 2e-9 and abs(1 / GATE - 1.5e9) < 5e7,
                 "one least length up a passing of %.1e of the heat pays; the place then lasts some 1e9 clocks, "
                 "the way takes 44")
    t = [[lanes * N * LN2 / l for l in e] for e in LINES]
    s = "%s to %s; %s to %s" % tuple(sig(x) for e in t for x in e)
    lean = [x / 2e18 for e in t for x in e]
    f = "%.0f to %.0f; %.0f to %.0f" % (lean[0], lean[1], round(lean[2], -1), round(lean[3], -1))
    sec = [x * CLOCK[0] * 1e6 for x in t[0]] + [x * CLOCK[1] * 1e3 for x in t[1]]
    out["f5"] = ((s, f, sec), s == "4e19 to 7e19; 9e20 to 2e21" and f == "18 to 36; 460 to 910"
                 and [round(x, 1) for x in sec] == [1.0, 2.0, .6, 1.3],
                 "the order on the hole's own lines: %s clocks; 797's lean makes %s e-folds; %s "
                 "(the first two in 1e-6 s, the others in 1e-3 s)")
    r = (1 / 4.8e-4, 1 / 1.9e-5)
    out["f6"] = (r, 2000 < r[0] < 2100 and 5e4 < r[1] < 5.4e4 and 4e19 / 64 > 1e17,
                 "E is %.0f; %.0f times the weight that presses at 784; the order takes over 1e17 times the 64 clocks "
                 "of a white face")
    return out


# ---- the reading
BRIEF = [273, 685, 725, 742, 743, 734, 735, 736, 724, 752, 755, 740, 719, 689, 775, 770, 774, 751, 792, 793, 797, 798,
         795, 800, 823, 767, 835, 768, 788, 834, 764, 772, 830, 97, 170, 446, 776, 836]
NEEDED = ["QB-793.md", "NEAR-793.md", "FACE-793.md", "LIT-793.md", "SKIN-797.md", "BOTH-797.md", "ONE-798.md",
          "CORE-792.md", "CASE-795.md", "MIRROR-795.md", "INSTANT-830.md", "TWO-PICTURES-734.md", "CHECK-736.md"]


def load():
    t = {}
    for f in ("FLIP-841.tsv", "FLIP-841.md"):
        p = page(f) or sys.exit("%s isn't found" % f)
        t[f] = open(p, encoding="utf-8").read()
    rows = [l.split("\t") for l in t["FLIP-841.tsv"].rstrip("\n").split("\n")]
    return t["FLIP-841.md"], [dict(zip(rows[0], r)) for r in rows[1:]], rows


def checks(md, tab, raw, wrong=None):
    it, res = items(), []
    para = re.split(r"\n(?=- |\n|\||#|\d\. )", md)

    def say(name, bad, good):
        res.append((name, not bad, "WRONG: %s" % bad[:4] if bad else good))

    bad = [(r["nr"], n) for r in tab for n in r["items"].split() + [r["m_item"]] if int(n) not in it]
    three = r"(?<![\d.,e/~-])(\d{3})(?![\d.,e%/]|\s*(?:clocks|E\b|times|lines|e-folds))"
    bad += [n for n in re.findall(three, re.sub(r"`[^`]*`", "", md)) if int(n) not in it]
    have = {int(n) for r in tab for n in r["items"].split()}
    say("c1 items", bad, "every item named is in the rulings, %d in the table" % len(have))

    names = {p for r in tab for p in r["pages"].split() + [r["page"]]}
    names |= set(re.findall(r"`([A-Za-z0-9/_-]+\.(?:md|tsv|py))`", md))
    bad = [p for p in sorted(names) if not page(p) and not glob.glob(os.path.join(DOCKET, "places800", "*", p))]
    say("c2 pages", bad, "every page named exists, %d of them" % len(names))

    bad = [(r["nr"], r["m_words"]) for r in tab if flat(r["m_words"]) not in it.get(int(r["m_item"]), "")]
    say("c3 M's words", bad, "M's words of all %d angles stand in the item they are given to" % len(tab))

    bad = [(r["nr"], r["page_words"]) for r in tab if flat(r["page_words"]) not in text(r["page"])]
    say("c4 pages' words", bad, "the pages' words of all %d angles stand on the page they are given to" % len(tab))

    whole = " ".join(it.values()) + " ".join(text(p) for p in names if p.endswith(".md") and not p.startswith("FLIP-"))
    quo = [flat(q) for p in para for q in re.findall(r'"([^"]+)"', p)]
    bad = [q for q in quo if q.rstrip(".") not in whole]
    n = 0
    for p in para:
        if p.startswith("- ") and '"' in p:
            left = re.sub(r'"[^"]+"|`[^`]*`', "", p)
            nums = [int(x) for x in re.findall(r"\b(\d{2,3})\b", left) if int(x) in it]
            for q in re.findall(r'"([^"]+)"', p):
                n += 1
                if not any(flat(q).rstrip(".") in it[k] for k in nums):
                    bad.append((q, nums))
    say("c5 quotations", bad, "all %d on the page are in the record, %d of them in an item named beside them" % (
        len(quo), n))

    used = {q for r in tab for q in r["pages"].split()}
    bad = [n for n in BRIEF if n not in have] + [p for p in NEEDED if p not in used]
    say("c6 the brief", bad, "all %d items and %d pages that the brief names are among the angles" % (
        len(BRIEF), len(NEEDED)))

    own = {k: sum(r["owed_here"] == k for r in tab) for k in ("yes", "part", "no")}
    last = sum(r["did_not_last_a_write"] == "yes" for r in tab)
    want = ["from %d angles.* On the one hole %d of them ask no price or drop out, %d ask a part, %d ask theirs in full."
            % (len(tab), own["no"], own["part"], own["yes"]),
            "%d had against them" % last, "found %d angles" % len(tab)]
    one = re.sub(r"\s+", " ", md)
    bad = [w for w in want if w not in one] + [r["nr"] for r in tab if "**%s**" % r["angle"] not in md]
    bad += [i for i, r in enumerate(tab, 1) if r["nr"] != str(i)] + [r[0] for r in raw if len(r) != len(raw[0])]
    say("c7 tallies", bad, "%d angles; owed %s; %d on what doesn't last; page and table agree" % (
        len(tab), own, last))

    lines = md.rstrip("\n").split("\n")
    bad = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]
    bad += ["%d lines" % len(lines)] if len(lines) > 175 else []
    sec = md[md.index("## 5."):md.index("*Closed here:* how")].strip().split("\n")
    bad += ["section 5: %d lines" % len(sec)] if len(sec) > 16 else []
    never = ("cl" + "aude", "g" + "pt", "op" + "us", "son" + "net", "common " + "leak")
    bad += [w for w in never if w in (md + str(tab)).lower()]
    last_para = md.rstrip("\n").split("\n\n")[-1]
    bad += [] if md.count("*Closed here:*") == 3 and last_para.startswith("**For M, in plain words**") else ["the end"]
    say("c8 form", bad, "%d lines, none over 121 but table rows; the beginning in %d; three closed lines; For M last" % (
        len(lines), len(sec) - 1))

    s = sums(wrong)
    figs = ("4e19 to 7e19; 9e20 to 2e21", "18 to 36; 460 to 910", "2.4 clocks", "8e-9 E", "some 1e9 clocks")
    bad = [k for k, v in s.items() if not v[1]] + [w for w in figs if w not in md]
    say("c9 arithmetic", bad, "f1 to f6 come out, and the page has their figures")

    bad = [(f, p) for f, p in FIGURES if flat(f) not in text(p)]
    say("c10 figures", bad, "all %d figures put in stand on the pages they are read from" % len(FIGURES))
    return res


def swap(tab, key, old, new):
    """the table with one word changed wherever it stands in one column"""
    return [dict(x, **{key: x[key].replace(old, new)}) for x in tab]


MUTANTS = [
    ("c1", "an item that isn't there", lambda m, t, r: (m, swap(t, "items", "273", "999"), r, None)),
    ("c1", "an item in the text that isn't there", lambda m, t, r: (m.replace("(830, 831)", "(830, 931)"), t, r, None)),
    ("c2", "a page that isn't there", lambda m, t, r: (m.replace("`CORE-792.md`", "`CORE-793.md`"), t, r, None)),
    ("c3", "one word of M's changed", lambda m, t, r: (m, swap(t, "m_words", "light never", "light hardly"), r, None)),
    ("c3", "M's words given to another item", lambda m, t, r: (m, swap(t, "m_item", "775", "776"), r, None)),
    ("c4", "a page's words changed", lambda m, t, r: (m, swap(t, "page_words", "44 clocks", "4 clocks"), r, None)),
    ("c5", "a quotation changed", lambda m, t, r: (m.replace("for/at the sign", "for the sign"), t, r, None)),
    ("c5", "a quotation beside the wrong item", lambda m, t, r: (m.replace("- **843:**", "- **839:**"), t, r, None)),
    ("c6", "an angle of the brief dropped", lambda m, t, r: (m, swap(t, "items", "776", "775"), r, None)),
    ("c7", "a price moved, the tally left", lambda m, t, r: (m, [dict(t[0], owed_here="no")] + t[1:], r, None)),
    ("c8", "a line too long", lambda m, t, r: (m.replace("## 4. What", "x" * 130 + "\n## 4. What"), t, r, None)),
    ("c9", "one patch for a bit and not four", lambda m, t, r: (m, t, r, "f5")),
    ("c9", "the bill by the width, not its square", lambda m, t, r: (m, t, r, "f1")),
    ("c9", "half the pace of the bits", lambda m, t, r: (m, t, r, "f3")),
    ("c10", "a figure that no page has", None),
]


def main():
    md, tab, raw = load()
    if "--mutants" in sys.argv:
        ok = 0
        for c, what, f in MUTANTS:
            if f is None:
                FIGURES.append(("e-fold in 3e18 clocks", "SKIN-797.md"))
                res = checks(md, tab, raw)
                FIGURES.pop()
            else:
                m, t, r, w = f(md, tab, raw)
                res = checks(m, t, r, w)
            hit = [n.split()[0] for n, good, _ in res if not good]
            ok += c in hit
            print("%-4s %-42s %s (%s)" % (c, what, "caught" if c in hit else "MISSED", ", ".join(hit)))
        print("%d of %d broken copies caught" % (ok, len(MUTANTS)))
        return 0 if ok == len(MUTANTS) else 1
    if "--selftest" in sys.argv:
        res = checks(md, tab, raw)
        for n, good, msg in res:
            print("%-16s %s  %s" % (n, "ok   " if good else "FAILS", msg))
        print("%d of %d" % (sum(g for _, g, _ in res), len(res)))
        return 0 if all(g for _, g, _ in res) else 1
    for k, (v, good, msg) in sums().items():
        if k == "f5":
            v = (v[0], v[1], ", ".join("%.1f" % x for x in v[2]))
        print(k, msg % v)
    return 0


if __name__ == "__main__":
    sys.exit(main())
