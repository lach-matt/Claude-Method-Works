#!/usr/bin/env python3
"""check_f_c.py -- second reading of part C of the rows written twice, of the statement, and of the whole (item 998, F).

  c01 the table: 33 rows in order and OURS, verdicts, a mended sentence for each mend, none for a carry
  c02 where the README is: what the hole, the glow and both tell, for a law that loses nothing and stirs (Page's sum)
  c03 what gets out by the white face, as light and as gravity's own waves, for five counts of a body's README; its life
  c04 the floors: 0.292 by the plane alone, 0.287 with the bulk's own waves; 1.359 and 1.208 in four directions
  c05 a flash and its band: 28.5 beats, 14 bits; the small hole it makes first; the middle bare or not, by how light grows
  c06 what 1.01 leaves to spare; what the flash can tell; what the glow costs; the swing of a write
  c07 one letter, two sums: the four-way hole's weight over the lightest hole's; the roomier holes' price
  c08 even swing, mean and spread: the price by a search, and that a least energy is flat at its own mean and spread
  c09 words of the mended sentences: length, sentences, words barred, letters told
  c10 the whole: counts, laws told twice, the bridge's rows, hidden premises
  c11 the premises' table against the three parts and OURS
  c12 the statement: the opening word for word, five sentences, each premise used, each row's premises covered
  c13 Lean runs clean; the page's form and the numbers it quotes
Run: check_f_c.py --selftest | --mutants      (stdlib; under a minute)
"""
import collections, math, os, re, subprocess, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.dirname(H); LEAN = "/root/sci/bin/lean/lean"
D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
PI, LN2 = math.pi, math.log(2); G5K, G4K = 106.75, 108.75; T5, T4 = 1 / (2 * PI), 1 / (8 * PI)
E5 = 3 * LN2 / (4 * PI)                                    # weight of the lightest hole for each bit, in hbar c / r
Z5 = sum(k**-5 for k in range(1, 3000))
BULK = 5 * 2 * PI**2 / (2 * PI)**4 * 24 * Z5 * 4 * PI / 3 * 8      # gravity's five ways, a face two radii wide, times T^5
PLANE = PI**2 / 30 * 4 * PI                                 # one way of light along a plane, times T^4
OURS = "WORLD LAW ROOM THERE SIDES THIN MATTER LOADED HEAVY TURN NPLANE".split()
BRIDGED = ("H2tu O2 O3gs Z1ts Z2rs Z3bs B2ts M1s FARs G0s SETTLEs E4rs I2 Z1q B1 B5a B5pu B5px B5b MB "
           "O1a M1P2xs E2us E2xs B5cs B5c").split()
ONE_LAW = [g.split() for g in ("H2txs H2tx|O1bs O1b|O1cs O1c|O3gs O3g|O3 SETTLE SETTLEa|Z1ts Z1t Z2rs Z2r|Z3bs Z3b|G1 G3|"
    "B5a B5cs B5c|B5pu B5px B5b|E2us E2u E2xs E2x|E4rs E4r|E1us E1u|E1xs E1x|I3s I3|M1s M1 B2ts|M1P2xs M1P2x|FARs FAR|"
    "FACE2s FACE2|WRITEs WRITE|CLOSEs CLOSE|R1 R2").split("|")]
BARRED = ["position 2", "dial", "device", "Cauchy", "21/57", "WORLD", "hold through", "holding through", "proved", "theorem"]

def read(p): return open(p, encoding="utf-8").read()
def table(p): return [l.split("\t") for l in read(p).rstrip("\n").split("\n")]
def flat(t): return re.sub(r"\s+", " ", t)
def near(a, b, e): return abs(a - b) <= e * abs(b)
class D: pass
def load():
    d = D(); d.tab = table(H + "/CHECK-F-C.tsv"); d.prem = table(H + "/PREMISES-F2.tsv"); d.state = read(H + "/STATEMENT-F2.md")
    d.page = read(H + "/CHECK-F-C.md"); d.lean = read(H + "/CheckRowsC.lean"); d.parts = []
    for X in "ABC": d.parts += table(F + "/%s/ROWS-F-%s.tsv" % (X, X))[1:]
    d.order = [r[0] for r in table(F + "/C/ROWS-F-C.tsv")[1:]]; d.old = table(F + "/PREMISES-F.tsv"); d.k = {}; d.out = {}
    return d
CHECKS = []
def check(f): CHECKS.append(f); return f

@check
def c01(d):
    rows = d.tab[1:]; ok = [r[0] for r in rows] == d.order + ["OURS"] and len(d.order) == 33 and all(len(r) == 7 for r in d.tab)
    n = collections.Counter(r[1] for r in rows); d.out["verdicts"] = dict(n)
    for r in rows:
        ok &= r[1] in ("carry", "mend", "falls", "new") and bool(r[6].strip())
        ok &= bool(r[2]) == (r[1] != "carry") and not (r[1] == "carry" and (r[3] or r[4] or r[5]))
    return ok and "%d carry, %d want" % (n["carry"], n["mend"]) in d.page and sorted(r[0] for r in rows if r[6].startswith("★")) == ["MB", "SOURCE"]

H_ = [0.]
def har(n):
    if n < 4000:
        while len(H_) <= n: H_.append(H_[-1] + 1 / len(H_))
        return H_[n]
    return math.log(n) + .5772156649015329 + 1 / (2 * n) - 1 / (12 * n * n)
def page(a, b):                                             # mean missing knowledge of the part a of a whole a*b, in bits
    m, n = min(a, b), max(a, b); return (har(m * n) - har(n) - (m - 1) / (2 * n)) / LN2
def tell(N, M, G):
    """README of N bits in a hole of M bits' room, G bits glowed out: told by the hole, by the glow; the half measure of both"""
    h, g, q = 2**M, 2**G, 2**N; a, b = page(h, g * q), page(g, h * q); s = page(h, g)
    return a - s, b - s, (N + a - b) / 2, (N + b - a) / 2
@check
def c02(d):
    one = [tell(n, n, d.k.get("glow", n)) for n in (10, 40, 100)]; lines = tell(100, 100, 141); roomy = tell(100, 241, 141); early = tell(100, 100, 71)
    d.out["one for one: hole, glow, halves"] = [round(x, 2) for x in one[-1]]; d.out["1.41 for one"] = [round(x, 2) for x in lines]
    ok = all(0 <= t[0] < 1 and 0 <= t[1] < 1 and near(t[2], n / 2, .01) and near(t[2] + t[3], n, 1e-9) for t, n in zip(one, (10, 40, 100)))
    ok &= lines[0] < .01 and near(lines[1], 41, .01) and near(lines[2] / 100, .295, .02) and near(lines[3] / 100, .705, .02)
    ok &= roomy[0] > 99 and early[0] < 30                   # room 2.41 N: the hole tells all; room N, glow half way: a part
    # one bit, one pair, by hand: each side alone the same mix for both READMEs, the two wholes at right angles
    r = math.sqrt(.5); psi = {0: [[r, 0], [0, r]], 1: [[0, r], [r, 0]]}   # psi[s][glow][hole]
    mix = lambda p, side: [[sum((p[k][i] * p[k][j]) if side else (p[i][k] * p[j][k]) for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    ok &= all(mix(psi[0], s) == mix(psi[1], s) for s in (0, 1)) and abs(sum(psi[0][i][j] * psi[1][i][j] for i in (0, 1) for j in (0, 1))) < 1e-12
    return ok

def life(N): return math.log(180 * LN2 * N / G5K)
def by_light(N, g, L): return 4 / 3 * (PLANE * g * L)**.25 * (E5 * N)**.75 / LN2 / N     # the most disorder that energy can have
@check
def c03(d):
    ok = True; res = {}
    for N in (5e27, 1.1e28, 1.3e28, 1.5e28, 2.5e28):
        L = life(N); lo, hi = by_light(N, 2, L), by_light(N, G5K, L); w = 1.25 * (BULK * L)**.2 * (E5 * N)**.8 / LN2 / N
        ok &= near(hi, (8 * G5K * L / (45 * LN2))**.25 * N**-.25, 1e-9) and hi < d.k.get("top", 1e-6) and 4e-6 < w < 6.5e-6; res[N] = ("%.1f" % L, "%.1e" % lo, "%.1e" % hi, "%.1e" % w)
    d.out["life, light 2, light all, gravity"] = res; row = {r[0]: r for r in d.tab}
    return ok and 64.7 < life(1.1e28) < life(1.5e28) < 65.05 and "some 65" in row["FACE2s"][2] and "under a millionth" in row["RL"][2] and round(8 / (45 * LN2), 2) == .26

@check
def c04(d):
    out = 4 / 3 * G5K * PLANE * T5**3; bulk = 5 / 4 * BULK * T5**4; w, w2 = LN2 / out, LN2 / (out + (bulk if not d.k.get("nobulk") else 0))
    p, pb = G5K * PLANE * T5**4, BULK * T5**5; l, l2 = E5 / (2 * p), E5 / (2 * (p + pb)); d.out["floors"] = [round(x, 4) for x in (w, w2, l, l2)]
    ok = near(w, 45 * LN2 / G5K, 1e-9) and w > .29 > w2 > .28 and l > .29 > l2 > .28 and near(w2, 45 * LN2 / (G5K + 1.9), 1e-3) and near(l2, 45 * LN2 / (G5K + 2.0), 1e-3)
    f = lambda k: k * LN2 / G4K; ok &= 1.35 <= f(640 / 3) < 1.37 and 1.2 <= f(5120 / 27) < 1.21; row = {r[0]: r for r in d.tab}
    return ok and all("0.28 N beats" in row[r][2] for r in ("WRITEs", "CLOSEs")) and "1.35 N beats" in row["WRITE"][2] and all("by free waves" in row[r][2] for r in ("WRITEs", "WRITE", "CLOSEs", "CLOSE"))

@check
def c05(d):
    bit = T5 * LN2; n = 4000; y = [math.sin(PI * i / n) for i in range(n + 1)]                        # the least spread of a shape held in a width 1
    s = math.sqrt(sum((b - a)**2 for a, b in zip(y, y[1:])) * n / (sum(q * q for q in y) / n)); long = s / bit; loose = s / d.k.get("window", 2) / bit
    d.out["flash: beats, bits, seed"] = (round(long, 2), round(loose, 1), round(2 / long, 3)); ok = near(s, PI, 1e-5) and near(long, 28.48, 1e-3) and near(loose, 14.24, 1e-3)
    ok &= near(2 / long, .07, .01)                         # light within r makes a hole of r once r^2 <= (2 r/long): r = 2/long
    bare = lambda k: any(2 * x**3 - x * x + k <= 0 for x in (i / 2000 for i in range(1, 1001))); ok &= bare(1 / 28) and not bare(1 / 26)   # power grows evenly
    even = all((v / 2)**2 < v for v in (10.**-j for j in range(1, 12))); return ok and even          # even power: no ray from the start can get ahead of the face

@check
def c06(d):
    kept = 1 - .0087; spare = (d.k.get("light", 1.01) * kept)**1.5 - 1; d.out["spare"] = round(spare, 5); ok = near(spare, .0018, .03) and spare * 1.3e28 > 1e25
    ok &= (1.01 * kept * .996)**1.5 < 1 < (1.02 * kept * .996)**1.5                                  # 4 in 1,000 come back: 1.01 is short, 1.02 isn't
    ok &= near(by_light(1.3e28, 2, 2) * 1.3e28 / 1.3e28**.75 * 1.01**.75, 1.01, .01)                 # a flash of two beats tells N^3/4
    per_beat = 1 / (E5 / (2 * G5K * PLANE * T5**4)); ok &= near(per_beat, 3.42, .01); five = 2.7e8 / math.sqrt(2.74e15); ok &= near(five, 5.2, .02) and near(five / math.sqrt(1.3e28), 4.5e-14, .02)
    return ok

HB, C, G = 1.054571817e-34, 299792458., 6.6743e-11
@check
def c07(d):
    r = []
    for N, l in ((2.5e28, .667e-9), (2.5e28, 10.607e-6), (1.3e28, 10.607e-6)):
        rh = (2 * N * LN2 / PI**2 * HB * G * l / C**3)**(1 / 3); r.append(C * C * math.sqrt(N * LN2 * HB * C / (4 * PI * G)) / (E5 * N * HB * C / rh))
    d.out["four-way over lightest"] = ["%.1e" % x for x in r]; ok = near(r[0], 4.7e3, .02) and near(r[1], 1.19e5, .02); m = 1 + 2**d.k.get("half", .5)
    ok &= near(m, 2.414, 1e-3) and near(m**(2 / 3), 1.8, .001) and 1.7e6 < (1.1e28)**(2 / 9) < (2.5e28)**(2 / 9) < 2.05e6 and near(math.sqrt(2) * 1.4e28, 2.0e28, .011)
    return ok

@check
def c08(d):
    n, L = 1201, 7.; h = 2 * L / (n - 1); xs = [-L + i * h for i in range(n)]
    def ground(V):                                         # lowest state of -y''/2 + V y: start broad, cool down by solving (H - e) y' = y
        y = [math.exp(-x * x / 2) for x in xs]; e = -.5
        for turn in range(12):
            c, z = [0.] * n, [0.] * n; o = -.5 / h**2
            for i, x in enumerate(xs):
                m = 1 / h**2 + V(x) - e - (o * c[i - 1] if i else 0); c[i] = o / m; z[i] = (y[i] - (o * z[i - 1] if i else 0)) / m
            for i in range(n - 2, -1, -1): z[i] -= c[i] * z[i + 1]
            s = math.sqrt(sum(q * q for q in z) * h); y = [q / s for q in z]
            if turn == 7: e = energy(y, V, 0, 1) - 1e-3
        return y
    def energy(y, V, off, wide):                           # the same state moved by off and stretched by wide
        k = sum((b - a)**2 for a, b in zip(y, y[1:])) / h / 2; return k / wide**2 + sum(q * q * V(wide * x + off) for q, x in zip(y, xs)) * h
    even = lambda x: x * x / 2; y = ground(even); base = energy(y, even, 0, 1); ok = near(base, .5, 1e-3)
    want = lambda e: .25 * e * e / (1 + e) * d.k.get("price", 1)
    for e in (-.3, .2, 1.): ok &= near(energy(y, even, 0, math.sqrt(1 + e)) - base, want(e), .01)    # and no state with that spread is cheaper: w >= (v + 1/(4v))/2, v the spread^2
    for v in (.35, .6, 1.): ok &= near((v + 1 / (4 * v)) / 2 - .5, .25 * (2 * v - 1)**2 / (2 * v), 1e-9)
    bond = lambda x: 6 * (1 - math.exp(-.35 * (x + 1)))**2; y = ground(bond); base = energy(y, bond, 0, 1); cost = []   # a lopsided bond
    for s in (.08, .04): cost.append(energy(y, bond, s, math.sqrt(1 + s)) - base)
    d.out["a real bond: cost at 0.08, 0.04, ratio"] = ["%.2e" % c for c in cost] + [round(cost[0] / cost[1], 2)]
    return ok and cost[1] > 0 and near(cost[0] / cost[1], 4, .1)

@check
def c09(d):
    ok = True; w = {}
    for r in d.tab[1:]:
        t = r[2]
        if not t: continue
        w[r[0]] = len(t.split()); ok &= w[r[0]] <= 70 and len(re.findall(r"[.!?](?=\s+[A-Z“]|$)", t)) <= 3 and not any(b in t for b in BARRED)
        ok &= not re.search(r"(bulk|universe|sky)[^.]{0,20}\b(at rest|still|static)\b", t) and "\t" not in t
        for a, b in ("()", "{}"): ok &= r[3].count(a) == r[3].count(b)
        for o in r[3].split("[")[1:]:
            if re.match(r"[A-Z]{3}", o): ok &= set(re.split(r"[, ]+", o.split("]")[0])) <= {p[0] for p in d.prem}
    d.out["longest"] = sorted(w.items(), key=lambda x: -x[1])[:5]; names = [r for r in d.tab[1:] if r[0] in ("R1", "R4")]
    return ok and all("nothing is claimed" in r[3] and re.search(r"\bmeans\b|our name for", r[2]) for r in names)

@check
def c10(d):
    st = {r[0]: r[4] for r in d.parts}; n = collections.Counter(st.values()); ok = len(st) == 99 and n == {"stands": 58, "on named premises": 32, "computed and theorized": 1, "a name": 8}
    groups = ONE_LAW + d.k.get("more", []); allr = [x for g in groups for x in g]; ok &= len(allr) == len(set(allr)) and set(allr) <= set(st) and all(len({st[x] for x in g}) == 1 for g in groups)
    left = collections.Counter(n); [left.update({st[g[0]]: 1 - len(g)}) for g in groups]; d.out["laws"] = dict(left)
    ok &= sum(left.values()) == 69 and [left[k] for k in ("stands", "on named premises", "computed and theorized", "a name")] == [39, 22, 1, 7]
    ok &= len(BRIDGED) == 26 == len(set(BRIDGED)) and all(st[r] == "stands" for r in BRIDGED) and all(" ".join(g) in flat(d.page) for g in groups)
    hid = []
    for r in d.parts:
        said = {x for b in re.findall(r"\[([A-Z, ]+)\]", r[2]) for x in re.split(r"[, ]+", b) if x}; have = set() if r[3] == "–" else set(r[3].split())
        if said - have: hid.append(r[0]); ok &= said - have == {"WORLD"}
    d.out["WORLD hidden"] = hid; return ok and sorted(hid) == sorted("B3s B3 B7 E1us E1u".split())

@check
def c11(d):
    use = collections.defaultdict(set)
    for r in d.parts:
        for p in ([] if r[3] == "–" else r[3].split()): use[p].add(r[0])
    for p in OURS: use[p].add("OURS")
    use["WORLD"] |= set("B3s B3 B7 E1us E1u".split()); allr = {r[0] for r in d.parts} | {"OURS"}; ok = d.prem[0] == ["name", "general statement", "rows", "what would settle it"]
    tab = {r[0]: r for r in d.prem[1:]}; ok &= set(tab) == {r[0] for r in d.old[1:]} | {"PAIRS"} and all(len(r) == 4 and all(c.strip() for c in r) for r in d.prem)
    for n, r in tab.items():
        if n in use: ok &= r[2].startswith("%d: " % len(use[n])) and set(re.findall(r"[A-Za-z0-9']+", r[2].split(": ", 1)[1])) & allr == use[n]
        else: ok &= r[2].startswith("0: ") or n == "TABLE"
    none = [n for n in tab if n not in use and n not in ("TABLE", "PAIRS")]; d.out["premises used, idle"] = (len(use), len(none)); t = flat(d.page)
    return ok and "22 under first roads" in t and len(use) == 22 and len(none) == 16 and "Sixteen are under none" in t and all(
        "%s %d" % (n, len(use[n])) in t for n in "ROOM WORLD EDGE TURN NOLOSS SIDES WEIGHT NPLANE".split()) and "LAW %d rows" % len(use["LAW"]) in t

@check
def c12(d):
    t = d.state; q = [flat(re.sub(r"(?m)^> ?", "", x)).strip().strip("*") for x in re.findall(r"(?:^> [^\n]*\n)+", t, re.M)]
    m = re.search(r'The words, as quoted to M:\* "([^"]+)"', flat(read(D68 + "/M-RULINGS-2026-10-03.md")))[1]; ok = len(q) == 2 and q[0] == m
    ok &= len(re.findall(r"[.!?](?=\s+[A-Z]|$)", q[1])) == 5 and len(q[1].split()) <= 190 and not re.search(r"\bwhole\b|position 2|device|holding|one open step|exactly", q[1])
    named = {"GATHER", "LOADED", "TAKER"}; ok &= set(re.findall(r"\(([A-Z]+)\)", q[1])) == named; b = t[t.index("## 3."):t.index("## 4.")]
    rows = [l.split("|") for l in b.split("\n") if re.match(r"\| \([A-Z]\)", l)]; hyp = flat(b[b.index("**Hypotheses"):b.index("| | clause")]); known = {p[0] for p in d.prem}
    said = {w for w in re.findall(r"\b[A-Z]{3,}\b", hyp) if w in known}; used = {p for c in rows for p in c[-3].split() if p != "none"}; d.out["statement's premises"] = sorted(said)
    ok &= said == used and len(said) == 13 and not said & {"TWO", "CUT", "BLANK", "WEIGHT", "MATTER"}
    pr = {r[0]: set() if r[3] == "–" else set(r[3].split()) for r in d.parts}; pr["R5"] = {"TAKER"}        # its first half, without BLANK (Lean: the_statement)
    for c in rows:
        for x in c[-2].split(): ok &= x in pr and pr[x] <= set(c[-3].split())
    return ok

@check
def c13(d):
    names = re.findall(r"^theorem ([\w']+)", d.lean, re.M); src = d.lean + "\n" + "".join("#print axioms CheckRowsC.%s\n" % n for n in names)
    o = subprocess.run([LEAN, "--stdin"], input=src, text=True, capture_output=True, timeout=50); ok = o.returncode == 0 and "error" not in o.stdout and "sorryAx" not in o.stdout
    ok &= not re.search(r"\b(sorry|axiom|admit|native_decide)\b", re.sub(r"/-.*?-/|--[^\n]*", "", d.lean, flags=re.S)) and "%d\ntheorems" % len(names) in d.page.replace(" theorems", "\ntheorems")
    for t in (d.page, d.state): ok &= all(len(x) <= 121 for x in t.split("\n") if not x.startswith("|"))
    for n in re.findall(r"`(\w+)`", d.state[d.state.index("**Joined"):d.state.index("## 4.")]): ok &= n in names
    L = d.page.rstrip("\n").split("\n"); ok &= len(L) <= 100; at = [d.page.find(h) for h in ("**The verdict.**", "## What falls", "## The bridge", "## The whole", "## The list for M", "## Least sure", "**For M, in plain words.**")]
    ok &= -1 not in at and at == sorted(at); w = len(d.page.split("**For M, in plain words.**")[1].split()); d.out["lines, words for M"] = (len(L), w)
    return ok and w <= 120 and 1 <= len(re.findall(r"(?m)^\d+\. ", d.page[at[4]:at[5]])) <= 12

def spoil(n, d):
    def cell(t, row, i, a, b):
        r = next(r for r in t if r[0] == row); assert a in r[i], (n, row, a); r[i] = r[i].replace(a, b)
    def text(k, a, b): assert a in getattr(d, k), (n, a); setattr(d, k, getattr(d, k).replace(a, b, 1))
    {"c01": lambda: cell(d.tab, "R0", 1, "carry", "mend"), "c02": lambda: d.k.update(glow=6), "c03": lambda: d.k.update(top=5e-7), "c04": lambda: d.k.update(nobulk=1),
     "c05": lambda: d.k.update(window=4), "c06": lambda: d.k.update(light=1.008), "c07": lambda: d.k.update(half=1), "c08": lambda: d.k.update(price=2),
     "c09": lambda: cell(d.tab, "RL", 2, "In a quiet sky", "In a quiet sky at position 2"), "c10": lambda: d.k.update(more=[["RL", "QB"]]), "c11": lambda: cell(d.prem, "EDGE", 2, "WRITEs", "QB"),
     "c12": lambda: text("state", "SIDES, THIN, LOADED", "SIDES, LOADED"), "c13": lambda: text("lean", "(own : M = N)", "(own : N ≤ M)")}[n]()

def main():
    bad = 0
    if "--mutants" in sys.argv:
        for f in CHECKS:
            d = load(); spoil(f.__name__, d)
            try: caught = not f(d)
            except Exception as e: caught = False; print(repr(e))
            bad += not caught; print(f.__name__, "broken copy", "caught" if caught else "NOT CAUGHT")
    else:
        d = load()
        for f in CHECKS: ok = f(d); bad += not ok; print(f.__name__, "ok" if ok else "FAILS")
        for k, v in d.out.items(): print("  ", k, v)
    print("all good" if not bad else "%d bad" % bad); return bad
if __name__ == "__main__": sys.exit(1 if main() else 0)
