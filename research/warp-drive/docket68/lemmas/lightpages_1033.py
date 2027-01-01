"""lightpages_1033.py -- the record's 904 pages that say light, and the line at the head of each that tells which light is meant
and what makes it (item 1033; page LIGHTPAGES-1033.md, table LIGHTPAGES-1033.tsv, codes KINDS-1033.tsv and KINDS-1033B.tsv).
  --selftest   every line stands at the head of its page just as the table gives it; the page's counts come out of the table
  --mutants    one broken copy a check       --line PAGE   prints the line of one page       (run with python3.11 -B)"""
import collections
import os
import re
import sys
import textwrap

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(HERE); BROKEN = None
GAP = {"F4", "F5", "F13", "B3", "B4", "B5", "K1", "K2", "K3", "K4", "K6", "K7", "K8", "H3", "N3", "N5"}   # a maker, sender or keeper isn't known, or a premise
SAY = {
    "F1": "light on its way (made by charges that are pushed or step down, by opposites that end each other, and by heat)",
    "F2": "starlight (hot charges in a star's skin)",
    "F3": "the oldest light in our sky (heat of the hot start)",
    "F4": "the flash that makes the hole (for a body gamma rays; each quantum has known makers, what would gather them isn't known)",
    "F5": "the README, or what its energy comes out as, taken for light (our choice, no find; each quantum has known makers, what would send them all isn't known)",
    "F6": "the light in the hole's glow (made at the hole's edge by known law; never seen for a hole)",
    "F7": "light in the colour of one step (a charge that steps down in an atom, a molecule or a core, or a spin that flips)",
    "F8": "light shut in a box, as in an oven (electrons that swing in step)",
    "F9": "light in very strong magnetic lines (made as any light; never measured in lines so strong)",
    "F10": "X-rays and gamma rays to look with (quick electrons that are stopped, cores that step down)",
    "F11": "light stirred up inside the hole (room that changes fast shakes it out of light's unrest; never seen for room)",
    "F12": "X-rays led along a gap between two walls of charge, 5.11 keV a quantum (quick electrons that are bent or stopped could make them; the page doesn't say who does)",
    "F13": "plain light that somebody at position n sends back (any pushed charge or heat could make it; who would send it isn't known)",
    "B1": "the electric pull (made by charge that is there; no light on its way)",
    "B2": "a magnet's lines (charge that moves, and spin; no light on its way)",
    "B3": "magnetic lines through the hole, tube or street (no light on its way; what puts and keeps them there isn't known)",
    "B4": "a magnetic pole's lines (no light on its way; the pole makes them, and nobody has seen one)",
    "B5": "the bulk's magnetic filling, loose magnetic charge that keeps light on our plane (a premise; no light on its way; nothing known makes it)",
    "U1": "light's unrest in empty space (needs no maker)",
    "U2": "the bulk's own unrest (needs no maker, if the bulk is there; no light to see by)",
    "H1": "the W and the Z (made by hard knocks; no light)",
    "H2": "heavy partners of light (carriers of forces that nobody has seen; no light)",
    "H3": "heavier copies of our light (not seen; very hard knocks would make them, if light has room in a hidden way)",
    "K1": "a light field of the whole bulk (a premise; charges would make its waves, as they make ours)",
    "K2": "a light of the bulk that isn't ours, M's primordial light (a hypothesis; as unrest it needs no maker, as something that travels none is known)",
    "K3": "the field with three marks (no light; put in by hand, no maker known)",
    "K4": "a field that would take hold of neutrons too, «the count's light» (a candidate nobody has seen; every neutron would make it)",
    "K5": "another universe's own light, or the pace it has there (made by its own charges, if it has any)",
    "K6": "the separate field of 649 (no light; its source was never told)",
    "K7": "a light of another kind of matter on our own plane (a premise; that matter's own charges would make it; nothing of it would show in our light)",
    "K8": "664's field of next to no weight, called «the light field» (no light; its law is the board's choice, and nobody has seen it, unless dark energy is it)",
    "G1": "gravity's waves (made by masses that are pushed; no light)",
    "G2": "gravity's waves in the bulk (made by pushed masses and by the hole's edge; not seen; no light)",
    "G3": "light turned into gravity's wave and back (by strong magnetic lines; known law, never seen)",
    "G4": "gravity's one held wave (it stands, needs no maker and is no light)",
    "N1": "free waves of every known kind (made by heat or at the hole's edge; light is 2 of their 106.75 ways)",
    "N2": "the hole's glow (made at the hole's edge by known law, never seen for a hole; 2 to 7 parts in 100 of it are light)",
    "N3": "the README as charge along the lines (no light; what sends it isn't known)",
    "N4": "anything that moves as light does, of whatever kind (so no maker has to be named)",
    "N5": "light with energy below nought (nothing known makes a stream of it; in a laboratory it is there for a moment and paid for at once)",
    "W6": "a wave of chances (no light)",
}
OTH = {
    "W1": "small weight",
    "W2": "a way of speaking",
    "W3": "light's pace",
    "W4": "a ray or a cone at light's pace",
    "W5": "light's strength, 1/137 with us",
}

# written by programs of the record (ledger.py, two laws_page.py): told in the table, and no line by hand
MADE = {"LEDGER.md", "docket68/cypher-laws-2026-12-25/LAWS.md", "docket68/throat-laws-2026-12-27/LAWS.md"}


def m(k): return BROKEN == k


def read(n): return open(os.path.join(HERE, n), encoding="utf-8").read()


def table(): return [l.split("\t") for l in read("LIGHTPAGES-1033.tsv").rstrip("\n").split("\n")[1:]]


def cod(x): return [] if x == "–" else x.split(",")


def note(r):
    """the line at a page's head, from its row; None where the page needs none"""
    page, rel, nam, oth, gap, was, ext = r; R = list(dict.fromkeys(cod(rel))); O = [OTH[c] for c in cod(oth)]
    w = re.sub(r"^(?:Took the|The)? ?README(?: was| is)? ?(?:for|as|taken for) light", "the README is taken for light", was) if was != "–" else ""
    e = ext if ext != "–" else ""
    if not (R or w or e) or page in MADE: return None
    cap = lambda x: x[0].upper() + x[1:] + ("" if x.rstrip().endswith((".", "!")) else ".") + " "
    s = "Item 1033, which light is meant here. " + ("Its sums use: " + "; ".join(SAY[c] for c in R) + ". " if R else "No sum here relies on light. ")
    if O: s += "Elsewhere the word means " + (", ".join(O[:-1]) + " or " if len(O) > 1 else "") + O[-1] + ". "
    s += (cap(w) if w else "") + (cap(e) if e else "") + ("(`LIGHTKINDS-1033.md`; the README as charge: `CHARGEREADME-1033.md`)" if "F5" in R or w else "(`LIGHTKINDS-1033.md`)")
    return "*[" + re.sub(r"\s+", " ", s).strip() + "]*"


def put(t, n):
    """the line goes under the first heading; where text followed there without a blank line, one goes before it and one after
    (so lightline.unlit can take it off again and leave the page as it was)"""
    L = t.split("\n"); i = next((k for k, l in enumerate(L) if re.match(r"#{1,3} ", l)), None)
    W = textwrap.wrap(n, 119, break_long_words=False, break_on_hyphens=False)
    if i is None: return "\n".join(W + [""] + L)
    return "\n".join(L[:i + 1] + (W if i + 1 < len(L) and not L[i + 1].strip() else [""] + W + [""]) + L[i + 1:])


def flat(t): return re.sub(r"\s+", " ", t)


def a01():
    """904 pages, each once, each there"""
    A = table(); P = [r[0] for r in A]; there = [p for p in P if os.path.exists(os.path.join(ROOT, p))]
    if m("a01"): P = P[:-1]
    return len(P) == 904 and len(set(P)) == len(P) and len(there) == 904 and all(len(r) == 7 for r in A), "%d pages, %d there" % (len(P), len(there))


def a02():
    """every code is told in a table of kinds and has its words here"""
    K = {l.split("\t")[0] for f in ("KINDS-1033.tsv", "KINDS-1033B.tsv") for l in read(f).split("\n")[1:] if l}
    if m("a02"): K.discard("F13")
    used = {c for r in table() for k in (1, 2, 3) for c in cod(r[k])}; words = set(SAY) | set(OTH)
    return used <= K and words <= K and {c for r in table() for c in cod(r[1])} <= set(SAY) and {c for r in table() for c in cod(r[3])} <= set(OTH), "%d codes used, %d told" % (len(used), len(K))


def a03():
    """each page has its line just once, as the table gives it, and right under its title; no other page has one"""
    bad = []; n = 0
    for r in table():
        t = open(os.path.join(ROOT, r[0]), encoding="utf-8").read(); want = note(r); k = t.count("*[Item 1033, which light is meant here.")
        if want is None: bad += [r[0]] * (k != 0); continue
        n += 1; f = flat(t); w = flat(want).replace("starlight", "sunlight") if m("a03") else flat(want)
        if k != 1 or f.count(w) != 1: bad.append(r[0])
    return not bad, "%d lines%s" % (n, "" if not bad else "; wrong: " + str(bad[:5]))


def counts():
    A = table(); c = collections.Counter(x for r in A for x in set(cod(r[1]))); line = sum(note(r) is not None for r in A)
    none = sum(not cod(r[1]) for r in A); gap = sum(bool(set(cod(r[1])) & GAP) for r in A)
    return {"pages that say light, or a word for it": len(A), "a line at the head": line, "no sum of theirs relies on light": none,
            "only forms whose makers are known, or for which none is owed": len(A) - none - gap, "a form whose maker, sender or keeper isn't known, or that is a premise": gap,
            "anything that moves as light does, of whatever kind": c["N4"], "of these, on nothing else": sum(cod(r[1]) == ["N4"] for r in A), "the README, or its energy, taken for light": c["F5"],
            "light on its way, of no told colour": c["F1"], "magnetic lines through the hole, tube or street": c["B3"], "the hole's glow": c["N2"], "the flash that makes the hole": c["F4"],
            "a word on the README having been taken for light, in passing or not": sum(r[5] != "–" for r in A)}


def a04():
    """the page's counts come out of the table"""
    t = read("LIGHTPAGES-1033.md"); C = counts(); bad = []
    for k, v in C.items():
        if m("a04") and k == "a line at the head": v += 1
        if "| %s | %d |" % (k, v) not in t: bad.append((k, v))
    return not bad, "%d counts%s" % (len(C), "" if not bad else "; not in the page: " + str(bad))


def a05():
    """no line holds a bare code, and none is longer than the record's width once it is wrapped"""
    bad = []
    for r in table():
        n = note(r)
        if n is None: continue
        if m("a05"): n += " K4x " + "x" * 140
        if re.search(r"\b[FBUHKGNW]\d+x?\b", re.sub(r"door F7|L\d+|B7 is told", "", n)) or max(map(len, put("# t\n", n).split("\n"))) > 121: bad.append(r[0])
    return not bad, "clean" if not bad else str(bad[:5])


CHECKS = [a01, a02, a03, a04, a05]


def run(show=True):
    ok = True
    for f in CHECKS:
        try: r, s = f()
        except Exception as x: r, s = False, "%s: %s" % (type(x).__name__, x)
        ok &= bool(r)
        if show: print("%s %s  %s | %s" % (f.__name__, "ok  " if r else "FAIL", f.__doc__, s))
    return ok


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--line": print("\n".join(textwrap.wrap(note(next(r for r in table() if r[0].endswith(a[1]))) or "none", 119))); sys.exit(0)
    if a[0] == "--counts": print(counts()); sys.exit(0)
    if a[0] == "--mutants":
        bad = []
        for f in CHECKS:
            BROKEN = f.__name__; r = False
            try: r = f()[0]
            except Exception: r = False
            if r: bad.append(BROKEN)
        BROKEN = None; print("%d broken copies, %d caught" % (len(CHECKS), len(CHECKS) - len(bad)), bad); sys.exit(bool(bad))
    k = run(); print("selftest: %s" % ("all pass" if k else "FAIL")); sys.exit(not k)
