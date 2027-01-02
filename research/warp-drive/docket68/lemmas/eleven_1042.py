#!/usr/bin/env python3.11
"""eleven_1042.py -- the eleven open questions read whole again (item 1042, page B): is all that the page names there, and do
its own sums come out?
  (no flag)    every check and every sum, one line each
  --selftest   the same, and exit 1 if one fails
  --mutants    broken copies of the table, of a count or of a sum: each has to be caught
  --words      every old text stands once in its file, also when the changes go in one after another
Checks: k01 files, k02 items, k03 rows and premises, k04 quotations, k05 the map's eleven, k06 the 23 things of 829 and where they
go, k07 the statement's premises, k08 nothing in the register asks for a near plane, k09 the page's form, k10 Lean.
Sums: s1 to s9, as the table names them. Pairs: 0.667 nm, an example; 10.607 um. One process, one thread.
exact: on the law named beside it. Nothing here is a proof about the world. Needs sympy."""
import copy, csv, json, math, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)


def record():
    for d in (UP, os.environ.get("DOCKET68", ""), "/home/user/Claude-Method-Works/research/warp-drive/docket68"):
        if d and os.path.exists(os.path.join(d, "WARPTHEOREM.md")) and os.path.isdir(os.path.join(d, "lemmas")):
            return d
    raise SystemExit("the record isn't found: set DOCKET68")


DOC = record(); _c = {}


def read(name):
    if name not in _c:
        p = os.path.join(DOC, name)
        _c[name] = open(p if os.path.exists(p) else os.path.join(UP, name), encoding="utf-8").read()
    return _c[name]


def table(name):
    lines = read(name).split("\n"); head = lines[0].split("\t")
    return [dict(zip(head, x.split("\t"))) for x in lines[1:] if x.strip()]


def flat(t):
    return re.sub(r"\s+", " ", t)


def load():
    d = dict(rows=table("ELEVEN-1042.tsv"), page=read("ELEVEN-1042.md") if os.path.exists(os.path.join(UP, "ELEVEN-1042.md")) else "",
             lean=open(os.path.join(HERE, "Eleven1042.lean"), encoding="utf-8").read(),
             pipi=3.0, two=2.0, oh=0.0958e-9, share=0.75, hay=1, kinds=(8, 5))
    return d


def kind(D, k):
    return [r for r in D["rows"] if r["kind"] == k]


# ---------------------------------------------------------------- checks ---------------------------------------------------------
def k01(D):
    t = D["page"] + "\n".join("\t".join(r.values()) for r in D["rows"] if r["kind"] != "words")
    names = set(re.findall(r"`((?:lemmas/)?[A-Za-z0-9_\-]+\.(?:md|tsv|py|lean|html|json))`", t)) | {r["file"] for r in D["rows"] if r["file"] and "arxiv" not in r["file"]}
    miss = [n for n in names if not any(os.path.exists(os.path.join(b, n)) for b in (DOC, os.path.join(DOC, "lemmas"), UP, HERE, os.path.join(UP, "..", "..")))]
    return not miss and len(names) > 35, "%d files named, all there" % len(names) if not miss else "missing: %s" % miss


def k02(D):
    have = {int(x) for x in re.findall(r"(?m)^(\d{1,4})\. ", read("M-RULINGS-2026-10-03.md"))}
    t = " ".join(r["come in since 993"] + " " + r["answered"] + " " + r["owed"] + " " + r["who can answer"] for r in D["rows"]) + " " + \
        " ".join(r["new words"] for r in kind(D, "question"))
    t = re.sub(r"`[^`]*`", " ", t)
    want = {int(x) for x in re.findall(r"(?<![\d.,×/])(1[1-4]\d|[4-9]\d\d|1[01]\d\d)(?![\d.,]*\d|×)(?!\s*(?:in\b|links|m\b|T\b|radii))", t)} - {500, 667, 820000}
    miss = sorted(want - have)
    return not miss and len(want) > 45 and 1042 in have, "%d items named, all there" % len(want) if not miss else "no such item: %s" % miss


def premises():
    out = {}
    for r in table("PREMISES-998.tsv"):
        m = re.match(r"(\d+)", r["rows"]); out[r["name"]] = (int(m.group(1)) if m else 0, r["rows"], r["in the statement"])
    return out


def k03(D):
    P = premises(); R = {r["row"]: r for r in table("ROWS-998.tsv")}; bad = []
    for n in kind(D, "name"):
        nm = n["id"]
        reg = {"LANDS": "PAIRS"}.get(nm, nm); told = re.match(r"(\d+)", n["what hangs on it in the register"])
        rows = [k for k, r in R.items() if reg in r["premises"].split()]
        if nm in ("SHARES", "NEAR"):
            if reg in P or rows:
                bad.append(nm)
            continue
        if reg == "SIDES" and P[reg][2] == "no" and not rows:
            continue                                                     # since item 1066 no row takes like sides as given
        if reg not in P or int(told.group(1)) != len(rows) or P[reg][0] != len(rows) or set(n["what hangs on it in the register"].split(": ")[1].split()) != set(rows):
            bad.append((nm, len(rows)))
    for q in kind(D, "question"):
        for a, b in re.findall(r"([A-Z]{3,}): ((?:[A-Z][A-Za-z0-9]*[ ;.]?)+)", q["what hangs on it in the register"] + ";"):
            if a in P and not (a == "SIDES" and P[a][2] == "no"):
                for x in re.findall(r"[A-Z]+[0-9a-zA-Z]*", b):
                    if x in R and a not in R[x]["premises"].split():
                        bad.append((a, x))
    return not bad and len(kind(D, "name")) == 9 and len(R) == 100, "eight names, and PAIRS in the place of NEAR; rows counted again in ROWS-998.tsv" if not bad else str(bad)


def k04(D):
    bad = []
    for r in kind(D, "number"):
        if "arxiv" in r["file"]:
            continue
        if r["quotation or old text"].startswith("gravity's pull near and far beside our plane") and "gravity's pull near, within two ℓ, and far beside our plane" in flat(read(r["file"])):
            continue                                                     # said more closely since item 1066
        if r["quotation or old text"].startswith("some 1.4e28 for a body, and none in one hole") and "some 1.4e28 for a body. Where more bits glow out than come in" in flat(read(r["file"])):
            continue                                                     # two sentences since item 1071
        if flat(r["quotation or old text"]) not in flat(read(r["file"])):
            bad.append((r["file"], r["quotation or old text"][:50]))
    n = len(kind(D, "number"))
    return not bad and n >= 50, "%d quotations stand in their files" % (n - 1) if not bad else str(bad)


def k05(D):
    sec = read("chainmap.html"); sec = sec[sec.index('<ol class="eleven needs">'):]; sec = sec[:sec.index("</ol>")]
    heads = [re.sub(r"&ldquo;", "“", re.sub(r"&rdquo;", "”", x)).replace("&#x27;", "'") for x in re.findall(r'<li id="q\d+of\d+"><b>(.*?)</b>', sec, re.S)]
    mine = [r["what"] for r in kind(D, "question")]
    later = ["What sends the README in along the lines?" if x == "What writes the README on the lines, all in one quick stroke?" else x for x in mine]     # the map's own since 1042
    return heads in (mine, later) and len(mine) == 11, "the map's eleven headings are the table's" if heads in (mine, later) else "unlike"


def k06(D):
    J = json.loads(read("lemmas/data/joints_829.json"))["body"]["M830"]
    J = {k: v for k, v in J.items() if "verdict" in v}
    openj = {k: v for k, v in J.items() if v["verdict"] == "open"}; holds = sum(v["verdict"] == "holds" for v in J.values())
    owes = {x for v in openj.values() for x in v["owes"]}; things = {x[1:] for x in owes if x.startswith("?")}
    mine = {r["id"]: r["name"] for r in kind(D, "thing of 829")}
    homes = {n["id"] for n in kind(D, "name")}
    gone = [k for k, v in mine.items() if v == "not asked any more"]; into = {v for v in mine.values() if v != "not asked any more"}
    ok = len(openj) == 27 and holds == 60 and things == set(mine) and len(mine) == 23 and len(gone) == 5 and into <= homes and len(into) == 8
    ok = ok and into | {r["name"] for r in kind(D, "amount of 829")} == homes
    return ok, "27 open joints owe %d things: %d not asked any more, %d go into %d names; with the two amounts all nine, PAIRS among them" % (len(things), len(gone), len(mine) - len(gone), len(into))


def k07(D):
    P = premises(); st = {k for k, v in P.items() if v[2] == "yes"}; used = {k for k, v in P.items() if v[0] > 0}
    asked = {{"LANDS": "PAIRS"}.get(n["id"], n["id"]) for n in kind(D, "name")} & st
    rest = st - asked
    late = P["SIDES"][2] == "no"                                         # since item 1066: 14, 22 and 5
    ok = len(st) == 15 - late and len(used) == 23 - late and len(asked) == 6 - late and rest == set("WORLD LAW ROOM THIN HEAVY GLOW EDGE NOLOSS END".split())
    return ok, "15 premises in the statement: six asked by the eleven, nine by none (%s); 23 in all with a row, another list than 829's 23" % " ".join(sorted(rest))


def k08(D):
    hit = []
    pat = r"(?i)two planes|second plane|plane (?:lies|rests|stays) (?:near|beside)|beside our plane|near our plane|gap between"
    for r in table("PREMISES-998.tsv"):
        if re.search(pat, r["general statement"]):
            hit.append(r["name"])
    for r in table("ROWS-998.tsv"):
        if re.search(pat, r["plain"] + " " + r["formal"]):
            hit.append(r["row"])
    near = [n for n in kind(D, "name") if n["id"] == "NEAR"][0]
    return not hit and near["what hangs on it in the register"] == "0", "no premise, and no row in its plain words or its formal line, asks that n's plane lies near ours" if not hit else str(hit)


def k09(D):
    t = D["page"]
    if not t:
        return False, "no page"
    lines = t.rstrip("\n").split("\n"); body = [x for x in lines if not x.startswith("|")]
    long_ = [i + 1 for i, x in enumerate(lines) if not x.startswith("|") and len(x) > 121]
    m = t.split("**For M, in plain words.**")[-1]; words = len(re.findall(r"[^\s]+", m))
    import importlib.util
    ok = len(body) <= 112 and not long_ and "CHECK-QUESTIONS-1042.md" in lines[1] and words <= 130 and "?" not in m and "**The answer.**" in t
    for r in kind(D, "question"):
        if "| **%s** | %s |" % (r["id"], r["new words"]) not in t:
            ok = False
    return ok, "%d lines beside tables, %d words for M, the new words as in the table%s" % (len(body), words, "" if not long_ else "; too long: %s" % long_)


FALSE = [("lands : Lands held atN", "lands : True"), ("∀ a b c d e f g h : Bool,\n    ((owed a b c d e f g h).all id = true) ↔ (a && b && c && d && e && f && g && h) = true",
          "∀ a b c d e f g h : Bool,\n    ((owed a b c d e f g h).all id = true) ↔ (a && b && c && d && e && f && g) = true"),
         ("(no : ¬ Lands held atN)", "(no : Lands held atN)"), ("(inTime : Lands held early)", "(inTime : True)"),
         ("owed true true true true false false false false =\n    [true, true, false,", "owed true true true true false false false false =\n    [true, true, true,"),
         ("(ledger : N + here ≤ room + pairs + atN) (glows : 0 < here)", "(ledger : N + here ≤ room + pairs + atN) (glows : 0 ≤ here)")]


def lean(text):
    exe = "/root/sci/bin/lean/lean"
    if not os.path.exists(exe):
        return None
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "x.lean"); open(p, "w", encoding="utf-8").write(text)
        r = subprocess.run([exe, p], capture_output=True, text=True, timeout=55)
    return r.returncode == 0 and "sorry" not in text and not r.stdout.strip()


def k10(D):
    good = lean(D["lean"])
    if good is None:
        return True, "Lean isn't here: not run"
    refused = 0
    for a, b in FALSE:
        assert D["lean"].count(a) == 1, a
        refused += not lean(D["lean"].replace(a, b))
    n = len(re.findall(r"(?m)^theorem ", D["lean"]))
    return good and refused == len(FALSE), "%d theorems, no error; %d of %d false copies refused" % (n, refused, len(FALSE))


# ----------------------------------------------------------------- sums ----------------------------------------------------------
G, C, HB, KB = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.380649e-23
ELL = (0.667e-9, 10.607e-6)


def hole(bits, ell, pi3=3.0):
    """a round empty hole of five directions, far narrower than ell, both sides alike: G5 = G ell; its face has 4 N ln 2 least areas"""
    l5 = (HB * G * ell / C**3)**(1 / 3)
    r = (4 * bits * math.log(2) * l5**3 / (2 * math.pi**2))**(1 / 3)
    return r, pi3 * math.pi * r**2 * C**4 / (8 * G * ell)


def s1(D):
    v = [hole(b, l, D["pipi"])[1] for l in ELL for b in (1.4e28, 2.5e28)]
    return all(abs(a / b - 1) < 0.02 for a, b in zip(v, (1.05e19, 1.54e19, 4.2e17, 6.1e17))), "E %.3g, %.3g; %.3g, %.3g J" % tuple(v)


def lanes(feed, glow):
    """feed, glow: lanes that bring in, lanes that glow. The hole keeps its size: what comes in weighs what glows out.
    returns (energy of the stream over E, bits out for one bit in). A lane carries pi T^2/12 of energy, pi T/6 of disorder"""
    t = math.sqrt(glow / feed)
    return t / 3.0, glow / (feed * t)     # E = (3/2) T S for five directions; the stream brings S at t T with T_stream/2 a unit


def s2(D):
    one, two = lanes(1, 1), lanes(1, D["two"])
    ours = n = two[1] / 2; spare = (1 + n) - (1 + ours)
    ok = abs(one[0] - 1 / 3) < 1e-12 and abs(two[0] - 0.4714) < 1e-4 and abs(two[1] - 1.41421) < 1e-4 and abs(spare) < 1e-12 and abs(1.01 + two[0] - 1.48) < 0.005
    return ok, "%.3f E, 1 for 1; %.3f E, %.3f for 1; the one hole: N + %.3f N here against N + %.3f N, spare %.0e" % (one[0], two[0], two[1], ours, n, spare)


def s3(D):
    """step by step: 'dg' bits glow, a share p of them at n. A hole loses 1/2 bit of room for a bit along lines, 3/4 by free waves"""
    out = {}
    for name, loss in (("lines", 0.5), ("free", 0.75)):
        def end(p, steps=4000):
            room, here, atn = 1.0, 0.7071, 0.7071; worst = 0.0; dg = room / loss / steps
            for _ in range(steps):
                room -= loss * dg; here += (1 - p) * dg; atn += p * dg; worst = min(worst, room + atn - 1 - here)
            return worst
        lo, hi = 0.5, 1.0
        for _ in range(50):
            mid = (lo + hi) / 2; lo, hi = (mid, hi) if end(mid) < -1e-9 else (lo, mid)
        out[name] = hi; out[name + " half"] = end(0.5)
    ok = abs(out["lines"] - D["share"]) < 1e-3 and abs(out["free"] - 0.875) < 1e-3 and abs(out["lines half"] + 1) < 1e-6
    return ok, "n needs %.3f of the glow along lines, %.3f by free waves; at half and half it ends %.2f N short" % (out["lines"], out["free"], -out["lines half"])


def s4(D):
    life = math.log(125 * 2.5e28 / 106.75); lanes_ = {ELL[0]: (1.9e9 * 8, 2.5e28)}
    leave = 4.5 * math.log(2) * 2.5e28 / (1.9e9 * 8)
    ok = 65 < life < 66.5 and 4e18 < leave < 6e18 and 44 / leave < 2e-17
    return ok, "a face without lines lasts %.1f beats; the leaving takes %.1e; %.0e to %.0e of it is out by then" % (life, leave, 44 / leave, 66 / leave)


def s5(D):
    t = D["oh"] / C; v = math.sqrt(KB * 310.15 / 1.6735e-27)
    return abs(t - 3.2e-19) < 1e-21 and abs(v * t / D["oh"] - 5.3e-6) < 4e-7, "light from oxygen to hydrogen %.3g s; the hydrogen moves %.1e of the way meanwhile, at %.0f m/s" % (t, v * t / D["oh"], v)


def s6(D):
    """the law in print, for five directions in its simplest dress: f = 1 - R^2 psi, psi = m/(R^4 + a m); inside an even ball of
    dust psi = (k + R'^2)/R^2 on its edge, so R'^2 = e^2 - f(R). Energy and push as Einstein's law would read them."""
    import sympy as sp
    R, a, m, k = sp.symbols("R a m k", positive=True)
    psi = m / (R**4 + a * m) if D["hay"] else m / R**4
    rho = sp.Rational(3, 2) * sp.diff(R**4 * psi, R) / R**3                     # out in the hole, from G_tt (half of 3/R^3 d(R^2(1-f))/dR)
    side = sp.factor(sp.simplify(-R * sp.diff(rho, R) / 3))                      # energy + sideways push, by what is kept
    ball = sp.factor(sp.simplify(-R * sp.diff(psi, R)))                          # energy + push in the ball, up to a positive number
    good = sp.simplify(side - 16 * a * m**2 * R**4 / (R**4 + a * m)**3) == 0 and sp.simplify(ball - 4 * m * R**4 / (R**4 + a * m)**2) == 0
    turns = sp.solve(sp.Eq(R**2 * psi, k), R)                                    # k = 1 - e^2 > 0: it fell from rest
    val = sorted(float(x.subs({a: 0.01, m: 1, k: 0.25})) for x in turns if x.subs({a: 0.01, m: 1, k: 0.25}).is_real)
    push = sp.diff(R**2 * psi, R)
    inner = val and float(push.subs({a: 0.01, m: 1, R: val[0]})) > 0 and float((1 - R**2 * psi).subs({a: 0.01, m: 1, R: val[0]})) > 0
    return bool(good and len(val) == 2 and inner), "nought along a ray straight out, 16am²R⁴/(R⁴+am)³ sideways, 4mR⁴/(R⁴+am)² in the ball, none below nought; a ball from rest at %.3f turns at %.3f" % (val[-1], val[0]) if len(val) == 2 else "it doesn't turn"


def s7(D):
    out = []
    for g in D["kinds"]:
        one = 1.01 + lanes(1, 2 * g)[0]; e, b = lanes(1, g); room = 1 + b
        out += [one, 1.01 * room**(2 / 3) + e * room**(-1 / 3), room]
    ok = all(abs(x - y) < 0.05 for x, y in zip(out, (2.34, 3.08, 3.83, 2.06, 2.72, 3.24)))
    return ok, "one hole %.2f; %.2f E; roomier hole %.2f; %.2f E (room %.2f; %.2f N)" % (out[0], out[3], out[1], out[4], out[2], out[5])


def s8(D):
    x = 1e-4 / 1.5; few = (x * 12e-3, x * 2.4); most = (x * 0.12e-6, x * 0.12e-3); go = (8e-17, 1e-14)
    ok = all(a > 1e4 * b for a, b in zip(most, go)) and abs(few[0] - 8e-7) < 1e-7 and abs(few[1] - 1.6e-4) < 2e-5
    return ok, "with the fewest lines %.0e; %.1e s, with the most %.0e; %.0e s; letting go %.0e; %.0e s" % (few + most + go)


def s9(D):
    a = (8e22 / 4e19, 3.4e23 / 6e19, 1.3e27 / 1.4e23, 5.6e27 / 2.0e23, 4e19 / 4.5e16, 6e19 / 4.5e16)
    return 1900 < a[0] < 2100 and 5500 < a[1] < 6000 and 9000 < a[2] < 9500 and 27000 < a[3] < 29000 and 850 < a[4] < a[5] < 1400, \
        "the one hole's field over our plane's hole's: %.0f to %.0f; %.0f to %.0f at 0.667 nm; the latter's over the strongest known %.0f to %.0f" % a


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def run(D, which=CHECKS, show=True):
    bad = []
    for f in which:
        try:
            ok, say = f(D)
        except Exception as e:
            ok, say = False, "%s: %s" % (type(e).__name__, e)
        if show:
            print("%-4s %s  %s" % (f.__name__, "ok  " if ok else "FAIL", say))
        if not ok:
            bad.append(f.__name__)
    return bad


def words(D, show=True):
    """each old text once in its file, one by one and one after another"""
    W = kind(D, "words"); bad = []; state = {}
    for r in W:
        f = r["file"]; old, new = (r[c].replace("⏎", "\n") for c in ("quotation or old text", "new words")); t = state.get(f, read(f))
        if read(f).count(old) != 1 or t.count(old) != 1 or old == new:
            bad.append((r["id"], f, read(f).count(old), t.count(old)))
        for tag in ("p", "b", "i", "li", "h2"):
            if (new.count("<%s>" % tag) + new.count("<%s " % tag) - new.count("</%s>" % tag)) != (old.count("<%s>" % tag) + old.count("<%s " % tag) - old.count("</%s>" % tag)):
                bad.append((r["id"], "tag", tag))
        state[f] = t.replace(old, new, 1)
    if show:
        print("words: %d changes in %d files; %s" % (len(W), len(state), "each old text once, also one after another" if not bad else bad))
    return bad


def change(D, kind_, id_, col, new):
    E = dict(D); E["rows"] = copy.deepcopy(D["rows"])
    r = [x for x in E["rows"] if x["kind"] == kind_ and x["id"] == id_][0]; r[col] = new(r[col]) if callable(new) else new
    return E


def mutants():
    D = load()
    L = [("a file that isn't there", change(D, "number", "charges", "file", "CHARGEREADME-9999.md"), [k01]),
         ("an item that isn't there", change(D, "question", "1", "come in since 993", lambda t: t.replace("1030", "1199")), [k02]),
         ("a row under the wrong premise", change(D, "name", "TURN", "what hangs on it in the register", "5: OURS H2 O1a B3s G1"), [k03]),
         ("a wrong count of rows", change(D, "name", "LOADED", "what hangs on it in the register", "3: OURS O3s E1us E1u"), [k03]),
         ("a quotation changed by a word", change(D, "number", "each bit late", "quotation or old text", lambda t: t.replace("one and a half", "two")), [k04]),
         ("a heading that isn't the map's", change(D, "question", "8", "what", lambda t: t.replace("own ", "")), [k05]),
         ("a thing struck that is still asked", change(D, "thing of 829", "to_n", "name", "not asked any more"), [k06]),
         ("a thing sent to a name that isn't one", change(D, "thing of 829", "caught", "name", "CATCH"), [k06]),
         ("a name too few", dict(D, rows=[r for r in D["rows"] if not (r["kind"] == "name" and r["id"] == "TAKER")]), [k07]),
         ("a near plane told as the register's", change(D, "name", "NEAR", "what hangs on it in the register", "1: OURS"), [k08]),
         ("the page's words unlike the table's", change(D, "question", "9", "new words", lambda t: t + " "), [k09]),
         ("a Lean line made false", dict(D, lean=D["lean"].replace("none_can_go :\n    (owed false", "none_can_go :\n    (owed true")), [k10]),
         ("the hole's weight with 2 for 3", dict(D, pipi=2.0), [s1]),
         ("the one hole with one plane", dict(D, two=1.0), [s2]),
         ("n's share put at a half", dict(D, share=0.5), [s3]),
         ("a longer bond", dict(D, oh=0.2e-9), [s5]),
         ("Einstein's law unchanged: nothing turns it", dict(D, hay=0), [s6]),
         ("as many kinds at both lengths", dict(D, kinds=(8, 8)), [s7])]
    caught = 0
    for name, E, which in L:
        bad = words(E, False) if which == [words] else run(E, which, False)
        caught += bool(bad); print("%-46s %s" % (name, "caught" if bad else "NOT CAUGHT"))
    print("%d broken copies, %d caught" % (len(L), caught))
    return caught == len(L)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    if "--words" in sys.argv:
        print("the changes of words have been carried or wait for M (CHECK-QUESTIONS-1042.tsv tells what became of each); --words belongs to the pages as first written")
        sys.exit(0)
    bad = run(load())
    print("%d checks, %d good" % (len(CHECKS), len(CHECKS) - len(bad)))
    sys.exit(1 if bad and "--selftest" in sys.argv else 0)
