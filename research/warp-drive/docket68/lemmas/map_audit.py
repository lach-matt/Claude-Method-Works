#!/usr/bin/env python3
"""map_audit.py -- item 455: the full map page is current before every render.  M: "please make sure the full map page
is being updated in full each time you render it for me."  Carried as M-MAP-IN-FULL: every render updates the whole
page -- its rows, stages, findings and questions -- to the current record, not its header line alone.  This instrument
is run before each publish of chainmap.html; a render that fails it is not published.  Labels: computed (each check
reads the page against the record).  Worked in the conversation; not verified; not seated.  2026-10-17.

  A0 (read) M's words: 455.
  A1 (computed) The header names the last item of the rulings file.
  A2 (computed) Every item from 441 to the last is cited in the page's body, outside the header and its fold of
     rulings: the body says what each item did, not the header alone.
  A3 (computed) Every instrument the theorem's selftest runs from item 441 on (warptheorem.py T1) is named on the page.
  A4 (computed) The tally holds one cell per row of the register (LEMMAS_NOW), each titled by its row.
  A5 (computed) The footer counts the register's rows.
  A6 (computed) The page cites BOUNCE-RESEARCH.md through its last section.
  A7 (computed) The page's elements nest.
  [456: M, "most of the warp theorem map is still stale.  Review ALL aspects of the map please."  Four more, so that
  what the review set right is held at every render.]
  A8 (computed) Every row's chip is phase2's audit (442): Passes, Re-derive with the items it waits on, Beyond 273, or
     Deferred -- and Computed · theorized for a passing row the register marks COMPUTED-THEORIZED (534); its row class
     agrees; every register row stands on the page.
  A9 (computed) Every station's colours are its rows': the head's dot the worse end, the strip's two tags each end's,
     the pills naming exactly the rows that do not pass at each end.
  A10 (computed) Outside the folds kept as record, every range of items opened at 441, 446 or 450 ends at the
     rulings' last item, the closed blocks the page names excepted (441-443, your bar; 450-452, the solver's three
     known solutions); every range of BOUNCE-RESEARCH sections opened at 11 ends at its last section.
  A11 (computed) No text of the build script stands on the page (a quote-plus-quote join, a format slot).
  A12 (computed) Every tally cell is coloured by its row's standing, and the counts the page states -- the tally's
     label, its key, the review panel -- are phase2's; the key's count of notes is the notes on the page.
  A13 (computed) The header's fold of rulings lists every item of the rulings file from 372 to the last.
  [657: M, "please make sure each section/part of the warp map is updating with the work not just the rulings since last
  update section.  And set the warp map to standard light/dark mode toggle please."  Three more.]
  A14 (computed) Every section and every station carries the item whose work last changed it and the item it was last
     read against; the second is the rulings' last, and the first is cited in that part's own text.
  A15 (computed) No statement the work has superseded stands as current: the phrases listed in SUPERSEDED are absent
     outside the folds kept as record or as history, and outside the list of rulings, whose titles are of their time.
  A16 (computed) The light and dark switch: its button, the system default, both explicit choices, and every colour the
     dark theme sets also set in the light one.

python3 map_audit.py [--selftest | --mutants]
"""
import html
import html.parser
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MAP = os.path.join(D68, "chainmap.html")
THEOREM = os.path.join(D68, "warptheorem.py")
BOUNCE = os.path.join(HERE, "BOUNCE-RESEARCH.md")
WORDS = ("please make sure the full map page is being updated in full each time you render it for me",)
FIRST = 441
PHASE2 = os.path.join(HERE, "phase2.py")
COL = {"ok": "green", "def": "def", "read": "amber", "open": "red"}
RANK = {"ok": 0, "def": 1, "read": 2, "open": 3}
LMCLS = {"ok": "", "read": " r", "open": " o", "def": " d"}
CLOSED = ((441, 443), (450, 452))
PARTS = ("now", "trip", "statement", "open", "explain", "readme", "ends", "between", "cross", "keeping", "bulk",
         "scales", "since", "record",       # [756: the corridor's section is three now: ends, between, cross]
         "holder", "studied",               # [774: what holds it open; what was studied, and why it is or isn't used]
         "demand", "supply", "source", "formation", "address", "holding", "crossing", "information", "arrival")
SUPERSEDED = ((r"(?<!</span> The )(still|static|quiet) bulk", 908), (r"[Bb]ulk (that is |is |lies |perfectly )?at rest(?! \(908)", 908),
              (r"At rest (they|these moves)", 915),
              (r"81 and no more", 845), (r"would last through a short write", 850),
              (r"what counts most now is what the tube still owes", 830), (r"The coin leads, worked as", 830),
              (r"[Yy]our 162 would hold it too", 828), (r"[Ww]hat brings the chosen (one|universe) near", 859),
              (r"We sit at the summit, the one place", 847), (r"against your 772", 788),
              (r"None is chosen \(815\)", 830), (r"What makes the sharing (grow|build).{0,60}isn.t known", 842),
              (r"or lean on one of the rare ones", 847),
              (r"nothing we know sets any of them", 827), (r"is held to a window and derived by nothing", 827),
              (r"below about 11 nm", 823), (r"and we know of nothing that does", 823),
              (r"what holds a plane there. Left alone it drifts", 823), (r"universes share one Planck length", 809), (r"side by side in one bulk share it", 809),
              (r"We haven&#x27;t worked a face that opens and shuts in time", 793),
              (r"What is missing is how the README comes out at its far side \(", 793),
              (r"How it changes the place is not worked out", 802),
              (r"The best match is d\(n\), with half our gravity", 800),
              (r"Their side opens as ours closes in", 789), (r"A holder for the coin", 789),
              (r"What the neck still owes", 784), (r"Which of the two holds here is yours to say", 785),
              (r"the README&#x27;s energy stays on our side, as you said", 785),
              (r"There can be two such neighbours at the most", 788), (r"what keeps charged matter out of it", 788),
              (r"weighs some 60 times the README", 782), (r"weigh 60 E and more", 782), (r"so 60 times in all", 782),
              (r"nothing we know draws the far plane near for it", 781),
              (r"twice as sharp as today&#x27;s would (decide|test)", 778), (r"weighs about 454 TeV", 778),
              (r"with them in it, it can&#x27;t shut", 775), (r"at 3 to 13 TeV", 778),
              (r"one free number", 657), (r"is fixed by nothing yet", 657),
              (r"survives the walls.{0,8} thickness is open", 657), (r"waits on your\s+decision", 653),
              (r"Which\s+ruling gives way is yours", 654), (r"What still needs explaining</a>.{0,40}first", 628),
              (r"window.{0,12}top.{0,20}13\.964", 624), (r"which the theorem does not\s+describe", 658),
              (r"Its size needs the plane's\s+inside", 658), (r"1\.5×10⁹ GeV if ours", 659),
              (r"Whether our plane is of the register", 660), (r"which is yours to rule", 660),
              (r"The\s+value the later work uses as its example", 663), (r"A cause for the step, or a measurement", 663),
              (r"Which kind it is waits on you", 664), (r"If you rule for the constant kind", 664),
              (r"our universe stops growing in 28", 665), (r"leak is 2\.66, a small", 665),
              (r"would mean exactly five copies", 667), (r"whether the separate field comes in equal copies", 667),
              (r"so one for each would be\s+natural", 667),
              (r"sits in the 8D shape is not worked out", 669), (r"on a condition that waits on you", 669),
              (r"even its sign is not settled", 670), (r"or the same bulk again, as in the\s+shape of 638", 670),
              (r"not predicted; most of it comes from inside", 670),
              (r"The hole stays on our plane, because", 671), (r"Whether gravity passes through our plane", 671),
              (r"halve σ", 671), (r"Its dark energy is half ours", 671),
              (r"no step of the trip changes\.</p>\s+<h3>The two", 671),
              (r"Only a mirror held\s+it there", 672), (r"Which way to go \(671\)", 672),
              (r"A mirror does, and then each side has its own gravity and the six copies fail", 672),
              (r"So two of your rulings pull against each other", 672),
              (r"one plane holds only one size", 673), (r"Our plane has one r_c, so it holds one size", 673),
              (r"Whether 654 covers it is yours to say", 673), (r"until a holder is found for every size", 673),
              (r"The small hole still needs a holder</h2>", 674), (r"nothing that does is known \(673\)", 674),
              (r"can&#x27;t shed is not ruled out", 674), (r"born with it, and how is open \(674\)", 675),
              (r"How a mouth could be born with magnetic flux through it</b> \(674\)", 675),
              (r"Whether the bulk is filled with magnetic charge</b> \(675\)", 676), (r"it waits on your ruling", 676),
              (r"Since 671 these trips do not finish\.</b>", 676), (r"example README is not helped", 676),
              (r"needs 1\.4 to 3\.2 × 10⁸ of them", 676), (r"too close to\s+call", 677), (r"Too close to call", 677),
              (r"example is still undecided", 677), (r"from about 10¹⁸ bits up", 677),
              (r"By your 163 the hole\s+holds whatever falls in", 679), (r"No row says how\.", 679),
              (r"On its plane it has nowhere to come from", 679), (r"and nothing at position 2 accounts for it", 679),
              (r"as matter that conducts, and no row has that yet", 680), (r"so this is a proposal", 680),
              (r"matter may fall in with the README, which waits", 680),
              (r"The work since 675 brings it closer", 683), (r"no longer a limit", 683),
              (r"[Ww]ith gravity shared", 684), (r"shares our G and", 684), (r"half the\s+energy goes there", 684),
              (r"[Ii]t just misses|example just misses", 684), (r"at least 1\.5 × 10⁸", 684), (r"79 stand, 14", 684),
              (r"gone in about [47]×10[⁵⁷]", 684), (r"position 2's matter is the dark matter", 684),
              (r"mass comes from the Higgs", 686), (r"83 stand, 10", 686), (r"could be the join, and that isn", 686),
              (r"82 stand, 10", 687), (r"One tie is left", 687), (r"idea, being\s+worked", 687),
              (r"hether the bulk is its energy conditions", 687), (r"with one tie", 687),
              (r"83 stand, 9 need", 689), (r"Whether the sharing is the join", 689), (r"still needs the amount", 689),
              (r"That nature uses that map waits on you", 689), (r"Two wait on position n", 689),
              (r">nothing we have</text>", 690),
              (r"hether d\(n\) is the corridor", 693), (r"If d\(n\) is where the corridor goes", 693),
              (r"85 stand, 7 need", 694), (r"whether it may sit on the hole waits on you", 694),
              (r"With more of our own bulk", 694), (r"yours to\s+rule \(680\)", 694),
              (r"question is whether a turned sign", 694), (r"How the choice is made</dt><dd>Not work", 696),
              (r"another model, \w+, is running", 696),
              (r"88 stand, 4 need", 697), (r"What squeezes them</dt><dd>This is open", 697),
              (r"What squeezes the lines (is|to put them in is) (open|still owed)", 697),
              (r"which\s+slid off at 1\.1 ℓ before", 697), (r"could be sent with filler\.\s+The", 697),
              (r"91 stand, 1 needs", 698), (r"O3, the last row that needs an argument", 698),
              (r"One still needs an argument, O3", 698),
              (r"at most <b>8\.8 μm", 702), (r"or to 8\.8 μm with six copies", 702), (r"or 8\.8 if the separate field", 702),
              (r"4 to 40 seconds in place of 11 hours", 702), (r"three wait on your words", 701),
              (r"three don&#x27;t hold as worded", 701), (r"91 in 100 say where an atom is", 702),
              (r"the write has to be worked again", 702), (r"All 95 rows pass", 705),
              (r"All 96 rows pass", 722), (r"FACE2s and FACE2 need an argument again", 722),
              (r"94 stand as worded", 722),
              (r"Whether the release gets a row of its own", 722), (r"So rows FACE2s and FACE2 have a gap", 722),
              (r"Short, not quick", 723), (r"a short way, but not a quick one", 723),
              (r"unless its release is outside one light cone", 724), (r"hangs on one light cone holding", 724),
              (r"Is it part of the last state \(438\), or motion", 706), (r"until you rule on the count", 706),
              (r"25,000 by the older", 706), (r"Is it state, or motion", 706),
              (r"d\(n\) is the position 2 of your\s+200", 700),
              (r"squeezing them takes about 2×10⁸ J", 697), (r"goes to\s*a second universe \(454\)", 693),
              (r"What takes the whole README over at one stroke</b>", 755),
              (r"What would take it over as one whole isn", 755),
              (r"no better placed than the others\. It is", 758), (r"how this mouth stays open is the largest", 758),
              (r"What holds the corridor open and still isn.t found", 769),
              (r"it is the one thing that counts most", 769),
              (r"What holds its throat isn.t known", 769), (r"what is missing is what holds its throat", 769),
              (r"This is the hardest thing left", 769), (r"at just its size the coin can.t start\. It takes", 760),
              (r"Whether the throat may be wider than the README</b>", 760))


def words():
    s = re.sub(r"\s+", " ", open(RULINGS, encoding="utf-8").read())
    return all(w in s for w in WORDS)


def last_item():
    return max(int(m) for m in re.findall(r"^(\d{1,4})\. \*\*", open(RULINGS, encoding="utf-8").read(), re.M))


def register_ids():
    spec = importlib.util.spec_from_file_location("ma_wt", THEOREM)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return [row[1].split()[0] for row in mod.LEMMAS_NOW]


def register_status():
    """[item 534] each row's register status, so a COMPUTED-THEORIZED row is chipped as such"""
    spec = importlib.util.spec_from_file_location("ma_wt2", THEOREM)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return {row[1].split()[0]: row[2] for row in mod.LEMMAS_NOW}


def t1_since(first=FIRST):
    """T1's lemma files from the '# item NNN' comment numbered >= first onward"""
    src = open(THEOREM, encoding="utf-8").read()
    i = src.index("def lemma_selftests")
    j = src.index("_load(os.path.join(HERE, \"lemmas\", f)", i)
    block = src[i:j]
    out, on = [], False
    for line in block.splitlines():
        m = re.match(r"\s*# items? (\d+)", line)
        if m:
            on = on or int(m.group(1)) >= first
        if on:
            out += re.findall(r'"([a-z0-9_]+\.py)"', line)
    return out


def phase2_audit():
    spec = importlib.util.spec_from_file_location("ma_p2", PHASE2)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.audit()


def klass(aud, rid):
    """phase2's standing of a row: ok passes, read waits on a reading, open rests on 273 or is OPEN on its own claim
    (item 489: FACE2s, FACE2 and the rows on them, SOURCEs and SOURCE, R1), def deferred; [534] a COMPUTED-THEORIZED
    row passes (ok)"""
    w = aud[rid]
    if not w:
        return "ok"
    if any("own claim (OPEN)" in x for x in w):
        return "open"
    if rid.startswith("SOURCE") and any("OPEN" in x for x in w):
        return "def"
    return "open" if any("273" in x for x in w) else "read"


def waits(aud, rid):
    """the item numbers a row waits on, 273 first"""
    out = {m.group(1) for m in (re.match(r"(\d+)", x) for x in aud[rid]) if m}
    return sorted(out, key=lambda n: (n != "273", int(n)))


RELEASE_CHIPS = {"PROVED on RL": "Passes · on the release", "PROVED on QB and RL": "Passes · on QB and the release",
                 "PROVED on MB and RL": "Passes · on the field and the release"}


def chip(aud, rid, status=None):
    k = klass(aud, rid)
    if k == "ok" and (status or {}).get(rid) == "COMPUTED-THEORIZED":     # [item 534] M: 'label them as computed'
        return k, "Computed · theorized"
    if k == "ok" and (status or {}).get(rid) == "PROVED on QB":           # [item 542] M: 'PROVED on QB'
        return k, "Passes · on QB"
    if k == "ok" and (status or {}).get(rid) == "PROVED on MB":           # [item 705] M: 'Yes'
        return k, "Passes · on the field"
    if k == "ok" and (status or {}).get(rid) == "PROVED on like sides":   # [item 705] M: 'still to derive'
        return k, "Passes · on like sides"
    if k == "ok" and (status or {}).get(rid) in RELEASE_CHIPS:            # [item 722] M: 'Yes'
        return k, RELEASE_CHIPS[status[rid]]
    if k == "open" and any("own claim (OPEN)" in x for x in aud[rid]):
        return k, "Open"
    return k, {"ok": "Passes", "def": "Deferred", "open": "Beyond · 273"}.get(k) or \
        "Re-derive · " + ", ".join(waits(aud, rid))


def end_of(ids, rid):
    if rid.endswith("s") and rid[:-1] in ids:
        return "small"
    return "large" if rid + "s" in ids else "both"


def worst(aud, rows):
    ks = [klass(aud, r) for r in rows]
    if ks and all(k == "def" for k in ks):
        return "def"
    return max(ks, key=lambda k: RANK[k]) if ks else "ok"


def unfolded(page):
    """the page less its folds kept as record (details.was-note)"""
    return re.sub(r'<details class="was-note">.*?</details>', "", page, flags=re.S)


def body_text(page):
    """the page less its header (title, lede, meta and the fold of rulings), tags stripped, entities resolved"""
    h0 = page.index("<header")
    h1 = page.index("</header>", h0)
    rest = page[:h0] + page[h1:]
    # [640: styles and scripts are not text; the CSS's "640px" had stood in for item 640]
    rest = re.sub(r"<(style|script)\b.*?</\1>", " ", rest, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", rest))


def last_section():
    return max(int(m) for m in re.findall(r"^## (\d+)\.", open(BOUNCE, encoding="utf-8").read(), re.M))


class _Nest(html.parser.HTMLParser):
    VOID = ("br", "link", "meta", "img", "hr", "input", "wbr")

    def __init__(self):
        super().__init__()
        self.st, self.err = [], 0

    def handle_starttag(self, t, a):
        if t not in self.VOID:
            self.st.append(t)

    def handle_endtag(self, t):
        if self.st and self.st[-1] == t:
            self.st.pop()
        else:
            self.err += 1


def audit(page, quiet=False):
    say = (lambda *a: None) if quiet else print
    ok = []
    n = last_item()
    r = ("rulings through item %d " % n) in page
    ok.append(r); say("A1 the header names item %d, the rulings' last: %s" % (n, r))
    body = body_text(page)
    missing = [k for k in range(FIRST, n + 1) if not re.search(r"(?<![\d.,])%d(?![\d])" % k, body)]
    r = not missing
    ok.append(r); say("A2 every item %d-%d cited in the body: %s%s" % (FIRST, n, r, (" (missing %s)" % missing)
                                                                    if missing else ""))
    t1 = t1_since()
    absent = [f for f in t1 if f[:-3] not in page]
    r = bool(t1) and not absent
    ok.append(r); say("A3 the %d instruments T1 runs since %d all named: %s%s" % (len(t1), FIRST, r,
                                                                             (" (absent %s)" % absent) if absent else ""))
    ids = register_ids()
    cells = [html.unescape(t) for t in re.findall(r'<span class="cell [^"]+" title="([^"]+)"></span>', page)]
    r = sorted(cells) == sorted(ids)
    ok.append(r); say("A4 the tally: %d cells against %d register rows, titled alike: %s" % (len(cells), len(ids), r))
    r = ("LEMMAS_NOW, %d rows;" % len(ids)) in page
    ok.append(r); say("A5 the footer counts %d rows: %s" % (len(ids), r))
    ls = last_section()
    r = bool(re.search(r"sections? \d+[–-]%d\b|§%d\b|section %d\b" % (ls, ls, ls), page))
    ok.append(r); say("A6 BOUNCE-RESEARCH cited through section %d: %s" % (ls, r))
    p = _Nest()
    p.feed(page)
    r = p.err == 0 and not p.st
    ok.append(r); say("A7 the elements nest: %s" % r)
    aud = phase2_audit()
    rst = register_status()
    rows = re.findall(r'<li class="(lm[^"]*)"><span class="chip (\w+)">([^<]*)</span><div class="what"><b>([^<]+)</b>',
                      page)
    bad = []
    for cls, ck, txt, rid in rows:
        rid = html.unescape(rid)
        k, want = chip(aud, rid, rst) if rid in aud else (None, None)
        if (ck, html.unescape(txt)) != (k, want) or cls not in ("lm shared", "lm" + LMCLS.get(k, "?")):
            bad.append(rid)
    on_page = {html.unescape(r[3]) for r in rows}
    r = bool(rows) and not bad and on_page == set(ids) == set(aud)
    ok.append(r); say("A8 %d row chips against phase2's audit of %d rows: %s%s" % (
        len(rows), len(aud), r, (" (wrong %s)" % bad[:6]) if bad else ""))
    bad = []
    stations = re.findall(r'<article class="station" id="(\w+)"[^>]*>(.*?)</article>', page, re.S)
    for sid, body in stations:
        rids = [html.unescape(x) for x in re.findall(r'<div class="what"><b>([^<]+)</b>', body)]
        sm = [x for x in rids if end_of(ids, x) in ("small", "both")]
        lg = [x for x in rids if end_of(ids, x) in ("large", "both")]
        ks, kl = worst(aud, sm), worst(aud, lg)
        dot = re.search(r'<div class="head"><div class="dot (\w+)">', body)
        stop = re.search(r'<div class="stop"><a href="#%s"><div class="dot \w+">.*?<div class="v (\w+)">[^<]*</div>'
                         r'<div class="lp (\w+)">' % sid, page)
        pills = re.findall(r'<span class="verdict (\w+)">([^<·]+)·([^<]*)</span>', body)
        named = {"small": set(), "large": set()}
        cols = {"small": set(), "large": set()}
        for col, who, txt in pills:
            for e in (("small", "large") if who.strip() == "Both ends" else
                      ("small",) if who.strip() == "Small end" else ("large",)):
                cols[e].add(col)
                named[e] |= set(re.findall(r"([A-Za-z0-9′']+) \(", txt))
        need = {e: {x for x in grp if klass(aud, x) in ("read", "open")} for e, grp in (("small", sm), ("large", lg))}
        good = (dot and dot.group(1) == COL[max((ks, kl), key=lambda k: RANK[k])] and stop and
                (stop.group(1), stop.group(2)) == (COL[ks], COL[kl]) and cols == {"small": {COL[ks]}, "large": {COL[kl]}}
                and named == need)
        if not good:
            bad.append(sid)
    r = not bad and len(stations) == 9                       # [657: never vacuous]
    ok.append(r); say("A9 every station's dot, strip tags and pills from its rows' standing: %s%s" % (
        r, (" (wrong %s)" % bad) if bad else ""))
    live = unfolded(page)
    stale = [m.group(0) for m in re.finditer(r"(?<![\d.,])(441|446|450)[–-](\d{3,4})(?!\d)", live)
             if int(m.group(2)) != n and (int(m.group(1)), int(m.group(2))) not in CLOSED]
    stale += [m.group(0) for m in re.finditer(r"sections 11[–-](\d+)", live) if int(m.group(1)) != ls]
    r = not stale
    ok.append(r); say("A10 every open range of items ends at %d, of sections at %d: %s%s" % (
        n, ls, r, (" (stale %s)" % stale[:6]) if stale else ""))
    text = html.unescape(re.sub(r"<style.*?</style>|<script.*?</script>", "", page, flags=re.S))
    leak = re.findall(r"' \+ |\+ A \+|%[ds]\b|\\n", re.sub(r"<[^>]+>", " ", text))
    r = not leak
    ok.append(r); say("A11 no build-script text on the page: %s%s" % (r, (" (%s)" % leak[:4]) if leak else ""))
    cellk = {"c-ok": "ok", "c-read": "read", "c-open": "open", "c-def": "def"}
    wrong = [html.unescape(t) for c, t in re.findall(r'<span class="cell ([\w-]+)" title="([^"]+)"></span>', page)
             if html.unescape(t) not in aud or cellk.get(c) != klass(aud, html.unescape(t))]
    cnt = {k: sum(klass(aud, x) == k for x in aud) for k in ("ok", "read", "open", "def")}
    label = "%d pass, %d wait on a reading" % (cnt["ok"], cnt["read"])
    key = dict(re.findall(r'<li><span class="sw (c-\w+)"></span><b>(\d+)</b>', page))
    notes = len(re.findall(r'<div class="left since">', page))
    key_since = re.search(r'<span class="sw since"></span><b>(\d+)</b>', page)
    good = (not wrong and page.count(label) >= 2 and
            {cellk[k]: int(v) for k, v in key.items() if k in cellk} == cnt and
            key_since is not None and int(key_since.group(1)) == notes)
    ok.append(good); say("A12 tally cells coloured by standing, the counts %s and %d notes as the audit and page give: %s%s"
                         % (cnt, notes, good, (" (cells wrong %s)" % wrong[:4]) if wrong else ""))
    fold = re.search(r"<summary>Every ruling since item (\d+), in order</summary>(.*?)</details>", page, re.S)
    gap = ["no fold"]
    if fold:
        lo, cited = int(fold.group(1)), set()
        for a, b in re.findall(r"(?<![\d.,])(1\d{3}|\d{3})(?:[–-](1\d{3}|\d{3}))?(?!\d)", fold.group(2)):
            cited |= set(range(int(a), int(b or a) + 1))
        items = {int(m) for m in re.findall(r"^(\d{1,4})\. \*\*", open(RULINGS, encoding="utf-8").read(), re.M)}
        gap = sorted(k for k in items if lo <= k <= n and k not in cited)
    r = not gap
    ok.append(r); say("A13 the fold of rulings lists every item to %d: %s%s" % (n, r, (" (missing %s)" % gap[:8]) if gap else ""))
    # [item 657] every part follows the work, nothing superseded reads as current, and the theme switch
    marks = {}
    for m in re.finditer(r'<(section|article)\b[^>]*?\bid="(\w+)" data-item="(\d+)" data-checked="(\d+)"', page):
        end = page.index("</%s>" % m.group(1), m.end())
        text = html.unescape(re.sub(r"<[^>]+>", " ", page[page.index(">", m.end()) + 1:end]))
        cited = re.search(r"(?<![\d.,])%s(?!\d)" % m.group(3), text)
        marks[m.group(2)] = int(m.group(4)) == n and int(m.group(3)) <= n and bool(cited)
    bad = [k for k in PARTS if not marks.get(k)]
    r = not bad
    ok.append(r); say("A14 all %d parts read against item %d, each citing the item that last changed it: %s%s" % (
        len(PARTS), n, r, (" (wrong %s)" % bad[:6]) if bad else ""))
    live = re.sub(r'<details class="hist">.*?</details>', "", unfolded(page), flags=re.S)
    live = html.unescape(re.sub(r'<section[^>]*id="since".*?</section>', "", live, flags=re.S))   # titles of their time
    old = ["%s (%d)" % (m.group(0), k) for pat, k in SUPERSEDED for m in re.finditer(pat, live, re.S)]
    r = not old
    ok.append(r); say("A15 none of the %d superseded phrases reads as current: %s%s" % (
        len(SUPERSEDED), r, (" (%s)" % old[:4]) if old else ""))
    css = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
    light = set(re.findall(r"(--[\w-]+):", (re.search(r"(?m)^:root \{(.*?)\}", css, re.S) or [None, ""])[1]))
    darks = [set(re.findall(r"(--[\w-]+):", b)) for b in re.findall(
        r':root(?::not\(\[data-theme="light"\]\)|\[data-theme="dark"\]) \{(.*?)\}', css, re.S)]
    r = (len(darks) == 2 and darks[0] == darks[1] and bool(darks[0]) and darks[0] <= light
         and 'id="theme"' in page and "prefers-color-scheme: dark" in css and "localStorage.setItem" in page)
    ok.append(r); say("A16 the light and dark switch, %d colours in each theme: %s" % (len(darks[0]) if darks else 0, r))
    return ok


def selftest(quiet=False, page=None):
    say = (lambda *a: None) if quiet else print
    r0 = words()
    say("A0 words: %s" % r0)
    ok = [r0] + audit(page if page is not None else open(MAP, encoding="utf-8").read(), quiet)
    say("%d/%d" % (sum(ok), len(ok)))
    return all(ok)


def mutants():
    page = open(MAP, encoding="utf-8").read()
    n = last_item()
    cases = {
        "stale_header": page.replace("rulings through item %d " % n, "rulings through item %d " % (n - 1), 1),
        "header_only": re.sub(r"(?<![\d.,])%d(?![\d])" % n, "", page[:page.index("</header>")]) and
        (page[:page.index("</header>")] + re.sub(r"(?<![\d.,])%d(?![\d])" % n, "",
                                                page[page.index("</header>"):])),
        "drop_cell": re.sub(r'<span class="cell [^"]+" title="[^"]+"></span>', "", page, count=1),
        "drop_instrument": page.replace("corridor_p1", "corridor_pX"),
        "unclosed": page.replace("</section>", "", 1),
        # [483: every row but SOURCE passes, so the mutants turn a passing row's marks the other way]
        # [542: O1a's chip reads "Passes · on QB", so the mutant matches the chip whatever its words]
        "chip_open": re.sub(r'<span class="chip ok">[^<]*</span><div class="what"><b>O1a</b>',
                            '<span class="chip open">Beyond · 273</span><div class="what"><b>O1a</b>', page, count=1),
        "dot_red": re.sub(r'(<article class="station" id="crossing"[^>]*>\s*<div class="head"><div class="dot )green',
                          r"\1red", page, count=1),
        # [759: the page has no open range left since the audit of 756, so the mutant puts a stale one in]
        "stale_range": page.replace("</h2>", " (446–%d)</h2>" % (n - 1), 1),
        "leak": page.replace("</h2>", " register' + A + 's</h2>", 1),
        "tally_recolour": page.replace('<span class="cell c-ok" title="M1"></span>', '<span class="cell c-open" title="M1"></span>', 1),
        "fold_gap": page.replace("(437); the delivery", "; the delivery", 1),
        "key_count": re.sub(r'<span class="sw c-ok"></span><b>(\d+)</b>',
                            lambda m_: '<span class="sw c-ok"></span><b>%d</b>' % (int(m_.group(1)) + 1), page, count=1),
        "part_behind": re.sub(r'(id="holding" data-item="\d+" data-checked=")%d' % n, r"\g<1>%d" % (n - 1), page,
                              count=1),
        "superseded": page.replace("</h2>", " the one free number</h2>", 1),
        "no_switch": page.replace('id="theme"', 'id="thm"', 1),
    }
    caught = 0
    for k, v in cases.items():
        bad = not selftest(quiet=True, page=v)
        caught += bad
        print("mutant %-16s %s" % (k, "caught" if bad else "MISSED"))
    print("%d/%d caught" % (caught, len(cases)))
    return caught == len(cases)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
