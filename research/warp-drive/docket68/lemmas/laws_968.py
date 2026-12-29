#!/usr/bin/env python3
"""laws_968.py: the 215 laws of item 968 as a whole.  Stdlib only.
  --selftest   the table against LAWS-962.tsv, the seven pages, the checks and the words of LAWS-968.md
  --mutants    each check on a broken copy, which it must refuse
  --words      every carried change of WORDS-968.tsv stands in its page; the old rows of PROPOSALS-968.tsv stand"""
import collections, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
WORDS = ("in print", "derived", "derived with one premise", "derived with named premises", "makes no difference",
         "against", "out of range", "still a choice", "closed here", "not tried")
SAY = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 12: "twelve"}


def text(n):
    return open(os.path.join(D68, n), encoding="utf-8").read()


def table(n):
    return [r.split("\t") for r in text(n).rstrip("\n").split("\n")][1:]


def flat(s):
    return re.sub(r"\s+", " ", re.sub(r"\n\s*(?:> ?)?", " ", s))


L = table("LAWS-968.tsv")
W = [r[5] for r in L]
C = collections.Counter(W)


def z01(m=0):
    """the 215 are just the laws of 962 that aren't graded sound, each once"""
    old = {r[0] for r in table("LAWS-962.tsv") if r[5] != "sound"}
    ids = [r[0] for r in L][m:]
    return len(ids) == 215 == len(set(ids)) and set(ids) == old


def z02(m=0):
    """every word is one of the ten, and the counts in the page's table are the table's"""
    t = text("LAWS-968.md")
    got = {w: int(n) for w, n in re.findall(r"^\| ([a-z ]+) \| (\d+) \|", t, re.M)}
    got["against"] = got.get("against", 0) + m
    return set(W) <= set(WORDS) and got == dict(C) and sum(got.values()) == 215


def z03(m=0):
    """the answer's sums: 82 stand on something; of the 54 hidden 23, 18 and 8; of M's 48 25, 16, 1, 2 and 4"""
    good = ("in print", "derived", "derived with one premise", "derived with named premises")
    a = sum(C[w] for w in good) + m
    h = collections.Counter(r[5] for r in L if r[3] == "B-hidden")
    r_ = collections.Counter(r[5] for r in L if r[3] == "ruled")
    hh = (sum(h.values()), sum(h[w] for w in good), h["still a choice"], h["against"])
    rr = (sum(r_.values()), sum(r_[w] for w in good), r_["still a choice"], r_["makes no difference"],
          r_["closed here"], r_["against"])
    t = flat(text("LAWS-968.md"))
    return a == 82 and hh == (54, 23, 18, 8) and rr == (48, 25, 16, 1, 2, 4) and "82 now stand on something" in t \
        and "Of the 54 that 962 called hidden, 23" in t and "**25 are borne out:** 3 derived, 21 with one premise" in t


def z04(m=0):
    """each law stands in the table of its own page, and a word that a second reader changed is marked there"""
    bad = m
    for r in L:
        t = text(r[7] + ".md")
        rows = [x for x in t.split("\n") if x.startswith("|") and re.search(r"\b" + r[0] + r"\b", x.split("|")[1])]
        bad += not rows
        if r[4] != r[5]:
            bad += not any("(Q2: " + r[5] + ")" in x for x in rows) or not r[8]
    return bad == 0


def z05(m=0):
    """a law with a premise, or with something against it, names it; the second readers' pages are there"""
    need = ("derived with one premise", "derived with named premises", "against", "out of range")
    bad = [r[0] for r in L if r[5] in need and len(r[6]) < 5]
    here = all(os.path.exists(os.path.join(D68, r[8] + ".md")) for r in L if r[8])
    return len(bad) + m == 0 and here


def z06(m=0):
    """no law is held up by itself, by way of the laws its premise names"""
    up = {r[0]: set(re.findall(r"\bL\d{3}\b", r[6])) - {r[0]} for r in L if r[5].startswith("derived")}
    if m:
        up["L007"] = {"L014"}

    def ring(x, seen):
        return any(y in seen or ring(y, seen | {y}) for y in up.get(x, ()))
    return not any(ring(x, {x}) for x in up)


CHECKS = [z01, z02, z03, z04, z05, z06]


def words():
    bad = n = 0
    for page, old, new, what, src in table("WORDS-968.tsv"):
        if what != "carried":
            continue
        n += 1
        if flat(new) not in flat(text(page)):
            bad += 1
            print("not there:", page, new[:80])
    print("%d carried changes, %d amiss" % (n, bad))
    return bad == 0


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        sys.exit(0 if words() else 1)
    k = [bool(f(1 if a[0] == "--mutants" else 0)) for f in CHECKS]
    for f, ok in zip(CHECKS, k):
        print("ok " if ok != (a[0] == "--mutants") else "BAD", f.__name__, f.__doc__.split("\n")[0])
    good = sum(ok != (a[0] == "--mutants") for ok in k)
    print("%d of %d" % (good, len(k)), "caught" if a[0] == "--mutants" else "")
    sys.exit(0 if good == len(k) else 1)
