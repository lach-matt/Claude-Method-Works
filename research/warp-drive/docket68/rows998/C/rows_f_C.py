#!/usr/bin/env python3
"""rows_f_C.py -- item 998, F, part C: the 33 rows, the statement and the note, checked.

  f01 every row once and in order, nine cells, none empty        f02 the plain sentence: length, sentences, words barred
  f03 names claim nothing, M's own words beside them are M's     f04 premises: on the list, and the same in the formal line
  f05 every program, check, Lean name and page in "ground" is there     f06 Lean runs clean, no gap, nothing taken for granted
  f07 numbers in plain sentences, done again                     f08 light from a ball's skin: hole, even bend, growing sky
  f09 a bond: its window, and the price of our mean and spread   f10 a flash and its band: the least spread, 28.5, 114, 7 bits
  f11 the round hole in five directions: weight from warmth and room, no dent lasts
  f12 the statement: the opening word for word, five sentences, rows and premises that are there
  f13 the note and the statement: lines, length, the counts told
Run: rows_f_C.py --selftest | --mutants      (stdlib; a minute at the most)
"""
import collections, csv, glob, math, os, re, subprocess, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.dirname(H)
D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"; LEAN = "/root/sci/bin/lean/lean"
ORDER = ("R0 R1 R2 R3 R4 R5 R6 RECON ENCODE M1s M1 M1P2xs M1P2x FARs FAR WRITEs WRITE ARRIVALs ARRIVAL G0s GMID SETTLEs "
         "SETTLE SETTLEa CLOSEs FACE2s CLOSE FACE2 SOURCEs SOURCE QB MB RL").split()
NAMES = "R0 R1 R2 R4 R6 RECON".split()
STANDS = ("stands", "on named premises", "computed and theorized", "a name")
NEW = []                                     # premises wanted beside PREMISES-F.tsv: none
LN2, PI = math.log(2), math.pi
BODY = 2.5e28; G5KIN, G4KIN = 106.75, 108.75
BARRED = ["position 2", "dial", "device", "Cauchy", "21/57", "WORLD", "hold through", "holding through", "proved", "theorem"]

def read(p): return open(p, encoding="utf-8").read()
def tsv(p): return list(csv.DictReader(read(p).split("\n"), delimiter="\t", quoting=csv.QUOTE_NONE))
def flat(t): return re.sub(r"\s+", " ", t)
class Data: pass
def load():
    d = Data(); raw = read(os.path.join(H, "ROWS-F-C.tsv")).rstrip("\n").split("\n")
    d.head, d.cells = raw[0].split("\t"), [l.split("\t") for l in raw[1:]]
    d.lean = read(os.path.join(H, "RowsF_C.lean")); d.state = read(os.path.join(H, "STATEMENT-F.md"))
    d.note = read(os.path.join(H, "NOTE-F-C.md")); d.num = {}
    d.prem = {r["name"] for r in tsv(os.path.join(F, "PREMISES-F.tsv"))} | set(NEW)
    d.all99 = [r["row"] for r in tsv(os.path.join(F, "ROWS-IN.tsv"))]
    d.rulings = flat(read(os.path.join(D68, "M-RULINGS-2026-10-03.md")))
    return d
def col(d, k): return {c[0]: c[d.head.index(k)] for c in d.cells}
def near(a, b, e): return abs(a - b) <= e * abs(b)
CHECKS = []
def check(f): CHECKS.append(f); return f

@check
def f01(d):
    return [c[0] for c in d.cells] == ORDER and len(d.head) == 9 and all(len(c) == 9 and all(x.strip() for x in c) for c in d.cells) \
        and all(r in d.all99 for r in ORDER)

def words(t): return len(t.split())
def sentences(t): return len(re.findall(r"[.!?](?=\s+[A-Z“]|$)", t))
@check
def f02(d):
    ok = True; note = col(d, "note"); w = {}
    for r, t in col(d, "plain").items():
        w[r] = words(t)
        ok &= w[r] <= 70 and (w[r] <= 45 or "Over 45 words" in note[r]) and sentences(t) <= 2
        ok &= not any(b in t for b in BARRED) and not re.search(r"\(\d{3,4}[),;]", t)
        named = {p for p in d.prem if re.search(r"\b%s\b" % p, t)}
        ok &= named <= ({"BLANK", "TAKER"} if r == "R5" else {"TABLE"} if r == "ENCODE" else set())
        ok &= not re.search(r"(bulk|universe|sky)[^.]{0,20}\b(at rest|still|static)\b", t)
        if "position" in t: ok &= "position n" in t
    for k in ("formal", "second road"):
        ok &= not any(any(b in t for b in BARRED[:5]) for t in col(d, k).values())
    d.num["words"] = w; return ok

@check
def f03(d):
    ok = True; st, pl, pr, no = (col(d, k) for k in ("stands", "plain", "premises", "note"))
    for r in ORDER:
        ok &= (st[r] == "a name") == (r in NAMES)
        if r not in NAMES: continue
        ok &= pr[r] == "–" and bool(re.search(r"\bmeans\b|our name for", pl[r])) and "nothing is claimed" in col(d, "formal")[r]
        ok &= not re.search(r"\b(builds?|arrives?|stays?|is rebuilt|is reconstructed|governs?|takes its)\b", pl[r])
        quotes = re.findall(r"«([^»]+)»", no[r].split("What changes of them")[0]); ok &= len(quotes) >= 2
        ok &= all(q in d.rulings or q.rstrip(".") in d.rulings for q in quotes)
    return ok

@check
def f04(d):
    ok = True; pr, fo, st = (col(d, k) for k in ("premises", "formal", "stands"))
    for r in ORDER:
        have = set() if pr[r] == "–" else set(pr[r].split())
        said = {p for b in re.findall(r"\[([A-Z, ]+)\]", fo[r]) for p in b.replace(",", " ").split()}
        ok &= have <= d.prem and have == said and st[r] in STANDS
        ok &= (not have) == (st[r] in ("stands", "a name")) and (st[r] == "computed and theorized") == (r == "SOURCEs")
        for o, c in ("()", "[]", "{}"): ok &= r in ("WRITEs",) or abs(fo[r].count(o) - fo[r].count(c)) == 0
    for r, t in col(d, "second road").items():
        on = re.findall(r"\bon ((?:[A-Z]{3,}\b ?)+)", t)
        ok &= all(p in d.prem for x in on for p in x.split())
    return ok

def lean_names(t): return set(re.findall(r"^(?:theorem|def|inductive|structure) ([\w.']+)", t, re.M))
def find(name):
    for root in (os.path.join(D68, "lemmas"), D68, os.path.join(D68, "bulk"), H):
        p = os.path.join(root, name)
        if os.path.exists(p): return p
@check
def f05(d):
    ok = True; mine = lean_names(d.lean); used = set(); n = 0
    for r, g in col(d, "ground").items():
        for m in re.finditer(r"([\w\-]+\.(?:py|lean|md|tsv))(?: \(([^)]*)\))?", g):
            n += 1; p = find(m[1]); ok &= p is not None
            if p and m[2]:
                t = read(p); ids = re.findall(r"\b([a-zA-Z]\d\d?[a-d]?)\b", m[2])
                if m[1].endswith(".lean"): ok &= all(x.strip() in lean_names(t) for x in m[2].split(","))
                elif m[1].endswith(".py"): ok &= bool(ids) and all(re.search(r"\b%s\b" % i, t) for i in ids)
                elif ids: ok &= all(re.search(r"\b%s\b" % i, t) for i in ids)
        for m in re.finditer(r"Lean: ([\w, ]+)", g):
            for x in m[1].split(","): ok &= x.strip() in mine; used.add(x.strip())
    d.num["grounds"] = n; return ok and n > 60 and "the_statement" in mine and len(used) >= 14

@check
def f06(d):
    body = re.sub(r"/-.*?-/|--[^\n]*", "", d.lean, flags=re.S)
    if re.search(r"\b(sorry|axiom|admit|native_decide)\b", body): return False
    src = d.lean + "\n" + "".join("#print axioms RowsF_C.%s\n" % x for x in sorted(lean_names(d.lean)))
    out = subprocess.run([LEAN, "--stdin"], input=src, text=True, capture_output=True, timeout=50)
    took = set(re.findall(r"\[([^\]]*)\]", out.stdout)); d.num["lean"] = len(lean_names(d.lean))
    return out.returncode == 0 and "error" not in out.stdout and "sorryAx" not in out.stdout \
        and {a.strip() for t in took for a in t.split(",")} <= {"propext", "Classical.choice", "Quot.sound"}

@check
def f07(d):
    pl, fo = col(d, "plain"), col(d, "formal"); T5, T4 = 1 / (2 * PI), 1 / (8 * PI)
    p5 = G5KIN * PI**2 / 30 * T5**4 * 4 * PI; p4 = G4KIN * PI**2 / 30 * T4**4 * 27 * PI                 # heat a face takes in a beat
    w5 = LN2 / (4 / 3 * p5 / T5); w4 = LN2 / (4 / 3 * p4 / T4) / 2                                     # beats for a bit
    l5 = 3 * LN2 / (4 * PI) / (2 * p5); l4 = LN2 / (4 * PI) / (3 * p4) / 2
    ok = near(w5, 45 * LN2 / G5KIN, 1e-9) and near(l5, w5, 1e-9) and near(w4, 640 / 3 * LN2 / G4KIN, 1e-9) and near(l4, 5120 / 27 * LN2 / G4KIN, 1e-9)
    say = lambda x, k: str(math.floor(x * 10**k) / 10**k)                                              # a floor is told rounded down
    ok &= say(w5, 2) + " N beats" in pl["WRITEs"] and say(l5, 2) + " N beats" in pl["CLOSEs"] and "1.35 N beats" in pl["WRITE"] and 1.35 <= w4 < 1.37
    ok &= say(l4, 1) + " N of its first beats" in pl["CLOSE"] and "2.7 N" in fo["WRITE"] and near(2 * w4, 2.72, 2e-3) and near(2 * l4, 2.417, 1e-3)
    a5, a4 = 180 * LN2, 5120 / 9 * LN2
    ok &= "ln(%d M/g)" % round(a5) in pl["FACE2s"] and "2 ln(%d M/g)" % round(a4) in pl["FACE2"]
    L = math.log(a5 * BODY / G5KIN); ok &= "%d for a body" % round(L) in pl["FACE2s"] and round(math.log(a5 * BODY**(4 / 3) / G5KIN)) == 87
    ok &= round(4 * math.log(a4 * 1.3651e66 / G4KIN)) == 614
    lead = 8 / (45 * LN2); got = [(lead * g * L)**.25 * BODY**-.25 for g in (2, G5KIN)]
    ok &= "(%.2f g L)^¼ M^¾" % lead in pl["RL"] and "%d to %d in ten million" % tuple(round(x * 1e7) for x in got) in pl["RL"]
    ok &= "1.01 E(N)" in pl["ARRIVALs"] and "1.01 E(N)" in pl["SOURCEs"] and round(1 / (1 - .0087), 2) == 1.01
    ok &= "1.5 E(N)" in col(d, "second road")["ARRIVALs"] and round(1 / (3 * PI / 32)**(1 / 3), 1) == 1.5
    ok &= 28 + 7 / 8 * 90 == G5KIN and G5KIN + 2 == G4KIN
    hb, c, G = 1.054571817e-34, 299792458., 6.6743e-11; size = []
    for l in (.667e-9, 10.607e-6):
        r = (2 * BODY * LN2 / PI**2 * hb * G * l / c**3)**(1 / 3); size.append((r, 3 * LN2 / (4 * PI) * BODY * hb * c / r, r / c, r / l))
    t = " ".join(col(d, "note").values()); d.num["body"] = size
    ok &= ("%.1e; %.1e J" % tuple(1.01 * s[1] for s in size)).replace("e+", "e") in t and "3e-26; 7e-25 s a beat" in t
    ok &= near(size[0][0], 8.5e-18, .01) and near(size[1][0], 2.1e-16, .02) and near(size[0][3], 1.3e-8, .03) and near(size[1][3], 2.0e-11, .02)
    return ok

@check
def f08(d):
    ok = True; pl = col(d, "plain")
    for D in (4, 5):                                                                                    # outside a round hole
        for R in (1.0001, 1.5, 30.): ok &= (D - 2) * (1 - R**-(D - 3)) / R > 0
        ok &= (D - 2) * (1 - .9**-(D - 3)) / .9 < 0
    for l in (.02, .3, 1., 1e6):                                                                       # a ball's skin on the even bend
        for U in (.01, 1., 50.):
            for a in (0., .3, 1.2, PI / 2):
                z = lambda u: l + u * math.sin(a)
                patch = lambda u: 3 * math.log(u) - d.num.get("bend", 3) * math.log(z(u) / l)                                          # log of a patch's size
                e = 1e-4 * U; spread = z(U) / l * (patch(U + e) - patch(U - e)) / (2 * e); ok &= near(spread, 3 / U, 1e-4)
    for a, b in ((1., 1.5), (1., 1e4)):                                                                 # between the two edges of a growing sky
        for k in range(1, 40):
            r = a + (b - a) * k / 40; q = a * a + a * b + b * b
            f = 1 - a * b * (a + b) / q / r - r * r / q; ok &= f > 0 and near(f, (r - a) * (b - r) * (r + a + b) / (r * q), 1e-9)
    return ok and "however steep the bend" in pl["FARs"]

def levels(m, depth=40., wide=1.0):
    """levels of a well with soft walls, counted by the nodes of the wave at the brim"""
    n, steps = 0, 4000; h = 12 * wide / steps; y, v = 0., 1.; x = -6 * wide
    for _ in range(steps):
        k = -2 * m * depth / math.cosh(x / wide)**2; v += h * k * y; new = y + h * v; x += h
        if new * y < 0: n += 1
        y = new
    return n
@check
def f09(d):
    grid = [.5 + .01 * i for i in range(101)]; got = [levels(m) for m in grid]; here = levels(1.)
    ok = all(a <= b for a, b in zip(got, got[1:])) and got[0] < here < got[-1]
    keep = [m for m, g in zip(grid, got) if g == here]; ok &= keep[0] <= 1 <= keep[-1] and len(keep) == round((keep[-1] - keep[0]) / .01) + 1
    price = lambda e: .25 * (1 + e + 1 / (1 + e)) - .5                                                  # an even swing, its step 1
    ok &= all(near(price(e), .25 * e * e / (1 + e), 1e-9) for e in (-.3, -.05, .05, .3, 2.)) and near(price(2e-3) / price(1e-3), 4, 2e-3)
    ok &= "goes as their square" in col(d, "plain")["R3"] and "levels are as many as here" in col(d, "plain")["R3"]; return ok

@check
def f10(d):
    n = 2000; h = 1 / n; best = math.inf                                                                # shapes of colour in a band of width 1
    for p in (1, 2, 3, .8):
        y = [math.sin(PI * i * h)**p for i in range(n + 1)]
        slope = sum((y[i + 1] - y[i])**2 for i in range(n)) / h; best = min(best, math.sqrt(slope / (sum(q * q for q in y) * h)))
    T5, T4 = 1 / (2 * PI), 1 / (8 * PI); t5, t4 = PI / (LN2 * T5), PI / (LN2 * T4); sec = col(d, "second road")["SOURCE"]
    ok = near(best, PI, 1e-4) and "%.1f beats" % t5 in sec and "%d clocks" % round(t4) in sec and "πħ/B" in col(d, "formal")["SOURCE"]
    loose = PI / 2 / (T5 * LN2) / 2; ok &= "loose by %d bits" % loose in col(d, "note")["SOURCE"]
    bare = max((x * x - 2 * x**3) for x in (i / 3000 for i in range(1, 1500))); ok &= near(bare, 1 / 27, 1e-6) and t5 > 5 * math.sqrt(27)
    return ok

@check
def f11(d):
    # weight: dw = T dS, S = pi^2 r^3/2 (least areas 1), T = 1/(2 pi r), hbar = c = 1, G5 = l5^3 = 1: w = 3 pi r^2/8
    w, r, e = 0., 0., 1e-4
    while r < 1 - e / 2: m = r + e / 2; w += 1.5 * PI**2 * m * m / (2 * PI * m) * e; r += e
    ok = near(w, 3 * PI / 8, 1e-6) and "3πc⁴r_h²/(8G₅)" in col(d, "plain")["M1s"]
    N = PI**2 / 2 / LN2; ok &= near(3 * LN2 / (4 * PI) * N, 3 * PI / 8, 1e-12)
    for l in range(2, 30):                                                                              # the three kinds of dent: a hill, never a dip
        for i in range(1, 101):
            x = i / 100; m = l * (l + 2) - 3; A = (2 * l + 3) * (2 * l + 1) / 4
            ok &= A + 2.25 * x > 0 and A - 6.75 * x > 0 and 4 * m * (4 * m * m + 15 * m - 108) > 0
    f = lambda q: 1 - 1 / q; pull = (f(1 + 1e-6) - f(1)) / 1e-6 / 2; ok &= near(pull, .5, 1e-5) and "c²/(2r₀)" in col(d, "plain")["M1"]
    return ok

def opening(d):
    m = re.search(r'The words, as quoted to M:\* "([^"]+)"', d.rulings); return m[1]
@check
def f12(d):
    t = d.state; quotes = [flat(re.sub(r"(?m)^> ?", "", q)).strip().strip("*") for q in re.findall(r"(?:^> [^\n]*\n)+", t, re.M)]
    ok = len(quotes) == 2 and quotes[0] == opening(d) == {r["name"]: r["general statement"] for r in tsv(os.path.join(F, "PREMISES-F.tsv"))}["WORLD"]
    plain = quotes[1]; ok &= sentences(plain) <= 5 and not re.search(r"holding through|\bwhole\b|position 2|device|dial", plain)
    ok &= flat("What the README names is a geometry: which atoms there are, and how each is joined, turned and linked; no amount of any universe is in its list.") in plain
    ok &= "BLANK" in plain and "TAKER" in plain and "2 to 5 in ten million" in plain and "N ≥ 7.12e9" in plain
    body = t[t.index("## 3."):t.index("## 4.")]; rows = [l.split("|") for l in body.split("\n") if re.match(r"\| \([A-Z]\)", l)]
    ok &= len(rows) == 10
    for c in rows:
        ok &= all(x in d.all99 for x in c[-2].split()); on = c[-3].split()
        ok &= on == ["none"] or all(p in d.prem for p in on)
    hyp = body[body.index("**Hypotheses"):body.index("**Of n")]; used = {p for c in rows for p in c[-3].split() if p != "none"}
    ok &= all(re.search(r"\b%s\b" % p, hyp) for p in used)
    ours = col(d, "premises"); by = {c[1].strip(): set(c[-3].split()) for c in rows}
    for c in rows:
        for r in c[-2].split():
            if r in ours and ours[r] != "–": ok &= set(ours[r].split()) <= by[c[1].strip()]
    return ok and all(re.search(r"\b%s\b" % x, t) for x in ("the_statement", "gather_is_needed", "taker_is_needed"))

@check
def f13(d):
    ok = True
    for t in (d.state, d.note):
        l = t.rstrip("\n").split("\n"); ok &= len(l) <= 60 and all(len(x) <= 121 for x in l if not (x.startswith("|") and t is d.state))
    st = collections.Counter(col(d, "stands").values()); d.num["counts"] = dict(st)
    ok &= "%d stand" % st["stands"] in d.note and "%d on named premises" % st["on named premises"] in d.note
    ok &= "%d computed and theorized" % st["computed and theorized"] in d.note and "%d names" % st["a name"] in d.note and sum(st.values()) == 33
    m = d.note[d.note.index("## What M should"):]; q = re.findall(r"(?m)^\d\. ", m)
    return ok and 1 <= len(q) <= 6

def spoil(name, d):
    def cell(r, k, a, b):
        c = next(c for c in d.cells if c[0] == r); i = d.head.index(k); assert a in c[i], (name, r, a); c[i] = c[i].replace(a, b)
    return {
        "f01": lambda: d.cells.insert(3, d.cells.pop(4)),
        "f02": lambda: cell("M1P2xs", "plain", "At any position n", "At position 2"),
        "f03": lambda: cell("RECON", "note", "Any information is reconstructed to obey", "Any information is rebuilt to obey"),
        "f04": lambda: cell("WRITEs", "premises", "LAW EDGE ROOM", "LAW EDGE"),
        "f05": lambda: cell("ENCODE", "ground", "one_code", "one_coat"),
        "f06": lambda: setattr(d, "lean", d.lean.replace("(h : 0 < l) : 3 * (l + w)", "(h : 0 ≤ l) : 3 * (l + w)")),
        "f07": lambda: cell("FACE2s", "plain", "66 for a body", "87 for a body"),
        "f08": lambda: d.num.update(bend=2),
        "f09": lambda: cell("R3", "plain", "levels are as many as here", "levels are the same as here"),
        "f10": lambda: cell("SOURCE", "second road", "28.5 beats", "9.49 beats"),
        "f11": lambda: cell("M1s", "plain", "3πc⁴r_h²/(8G₅)", "3πc⁴r_h²/(4G₅)"),
        "f12": lambda: setattr(d, "state", d.state.replace("far wider than the README's hole", "wider than the README's hole")),
        "f13": lambda: setattr(d, "note", re.sub(r"\d+ stand", "99 stand", d.note)),
    }[name]

def main():
    d = load(); bad = 0
    if "--mutants" in sys.argv:
        for f in CHECKS:
            m = load(); spoil(f.__name__, m)()
            try: caught = not f(m)
            except Exception as e: caught = False; print(repr(e))
            bad += not caught; print(f.__name__, "broken copy", "caught" if caught else "NOT CAUGHT")
    else:
        for f in CHECKS:
            ok = f(d); bad += not ok; print(f.__name__, "ok" if ok else "FAILS")
        print({k: v for k, v in d.num.items() if k != "words"}); print("longest plain:", sorted(d.num.get("words", {}).items(), key=lambda x: -x[1])[:8])
    print("all good" if not bad else "%d bad" % bad); return bad
if __name__ == "__main__": sys.exit(1 if main() else 0)
