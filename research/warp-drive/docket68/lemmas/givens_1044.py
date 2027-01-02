#!/usr/bin/env python3
"""givens_1044.py: the sums, counts and quotations of GIVENS-1044.md (items 1044, 1045). Amounts only; no list is read anywhere.
Own code. SI units; N bits; a hole is r wide and weighs E. Five directions, G5 = G ell.
exact: g01 to g03, g05, g07, g08, g12   run: g09   computed: g04, g10, g11, g13   estimate: g06   words: g14 to g16
python3.11 -B givens_1044.py --selftest | --mutants | --lean | --words"""
import math, os, re, subprocess, sys
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ.setdefault(v, "1")
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, "..")
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
LEAN = "/root/sci/bin/lean/lean"
G, c, hb, mu0, L2, PI = 6.6743e-11, 299792458.0, 1.054571817e-34, 4e-7 * math.pi, math.log(2), math.pi
LP2, ELLS, BODY = hb * G / c**3, (0.667e-9, 10.607e-6), 2.5e28
near = lambda a, b, t=.02: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
flat = lambda t: " ".join(t.split())
def read(p): return open(p, encoding="utf8", errors="replace").read()
def rows(p): return [l.split("\t") for l in read(p).rstrip("\n").split("\n")]
PAGE = lambda: read(os.path.join(UP, "GIVENS-1044.md"))
TSV = lambda: rows(os.path.join(UP, "GIVENS-1044.tsv"))[1:]
def reg():
    R = {r[0]: (set(r[3].split()) - {"–"}, r[4]) for r in rows(os.path.join(D68, "ROWS-998.tsv"))[1:]}
    P = {r[0]: r for r in rows(os.path.join(D68, "PREMISES-998.tsv"))[1:]}
    return R, P
def hole(N, ell):
    r = (4 * N * L2 * LP2 * ell / (2 * PI**2)) ** (1 / 3)
    return r, 3 * PI * c**4 * r * r / (8 * G * ell)
push = lambda ell: 3 * c**4 / (4 * PI * G * ell**2)                       # our plane's push, like sides

def g01(m=0):
    """the register: 100 rows, 61 stand, 30 on named givens, 1 theorized, 8 names; 35 givens, 15 of them in the statement (38 and 14 since item 1066, when SIDES
    went out of the rows and three second roads got a name); each given's count of rows"""
    R, P = reg(); k = [sum(v[1] == s for v in R.values()) for s in ("stands", "on named premises", "computed and theorized", "a name")]
    S = [p for p in P if P[p][3] == "yes"]; n = {p: sum(p in v[0] for v in R.values()) + (m if p == "LAW" else 0) for p in P}
    told = all(n[p] == int(P[p][2].split(":")[0]) for p in P); page = PAGE()
    on_page = all(re.search(r"\| \*\*%s;\*\* %d \|" % (p, n[p]), page) for p in S)
    late = P["SIDES"][3] == "no"
    return k == [61, 30, 1, 8] and (len(P), len(S)) == ((38, 14) if late else (35, 15)) and told and on_page, "%s, %d givens, %d in the statement" % (k, len(P), len(S))

def g02(m=0):
    """rows by steps of section 7; 19 of 31 leaning rows on the hole's outside alone, 22 with LOADED, SIDES, THIN"""
    R, _ = reg(); lean = {r: v[0] for r, v in R.items() if v[0]}; on = lambda s: {r for r, v in lean.items() if v & set(s.split())}
    a = [len(on(s)) for s in ("GATHER PAIRS", "GLOW ROOM EDGE", "LAW", "THERE SIDES THIN HEAVY", "END NOLOSS", "TURN", "LOADED GATHER TAKER PAIRS")]
    out = set("LAW WORLD ROOM GLOW EDGE NOLOSS END THERE CUT".split()) - ({"CUT"} if m else set())
    b = [sum(v <= out for v in lean.values()), sum(v <= out | {"LOADED", "SIDES", "THIN"} for v in lean.values())]
    page = PAGE(); steps = [int(x) for x in re.findall(r"^\| [1-7]\. [^|]*\| (\d+)", page, re.M)]
    clash = not any({"GATHER", "PAIRS"} <= v for v in lean.values())
    return a == steps == [2, 23, 22, 8, 9, 5, 6] and b == [19, 22] and len(lean) == 31 and clash, "steps %s; %s of %d" % (a, b, len(lean))

def g03(m=0):
    """one rule for all: a given's letter is that of its weakest claim; the page's table has the same letters as the claims in the .tsv"""
    L = {}
    for r in TSV():
        if r[1] == "claim": L.setdefault(r[0], []).append(r[2])
    if m: L["ROOM"].append("D")
    weak, best = {g: max(v) for g, v in L.items()}, {g: min(v) for g, v in L.items()}; page = PAGE()
    ok = all(re.search(r"^\| \*\*%s;\*\*.*\| \*\*%s;\*\* %s \|" % (g, weak[g], best[g]), page, re.M) for g in L)
    n = [sorted(g for g in weak if weak[g] == x) for x in "ABCDE"]
    return ok and len(L) == 15 and [len(x) for x in n] == [0, 0, 4, 10, 1], "; ".join("%s: %s" % z for z in zip("ABCDE", (" ".join(x) or "-" for x in n)))

def g04(m=0):
    """a slant of the two sides: if it took under a tenth of the sky's growth at 1 MeV it was under 5e-19; 8e-15 of the bend, and it has faded as 1/size^4 since (its
    share in the growth as 1/size^8)"""
    H = 1.66 * math.sqrt(10.75) * 1e-6 / 1.2209e19 / 6.582e-25 * math.sqrt(.1); then = [H * l / c for l in ELLS]
    now = [x * (2.35e-4 / 1e6) ** (4 - m) for x in then]
    return near(then[0], 4.8e-19) and near(then[1], 7.6e-15) and now[0] < 2e-57 and now[1] < 3e-53, "then %.1e; %.1e, now %.1e; %.1e" % (*then, *now)

def g05(m=0):
    """a plane made by one field: bends on its two sides, by the slope of the field's own function W. W odd, law even: alike; W with a constant put in: unlike, and the
    law V = W'^2/8 - W^2/3 then differs at the two places of rest. Solved in steps across the plane"""
    def sides(w0):
        W = lambda f: f - f**3 / 3 + w0; V = lambda f: (1 - f * f) ** 2 / 8 - W(f) ** 2 / 3
        f, y, h, bend = 0.0, 0.0, 1e-3, []
        for s in (1, -1):
            f = 0.0
            for _ in range(20000): k = s * (1 - f * f) / 2; g = f + h / 2 * k; f += h * s * (1 - g * g) / 2
            bend.append(-W(f) / 3 * s)
        return bend, V(1.0) - V(-1.0)
    (a, b), dv = sides(.1 * m); (p, q), dw = sides(.1)
    return near(a, b, 1e-9) and a < 0 and abs(dv) < 1e-12 and not near(p, q, .1) and abs(dw) > 1e-2, "odd: %.4f and %.4f, law apart by %.0e; else %.3f and %.3f, by %.2f" % (a, b, dv, p, q, dw)

def g06(m=0):
    """how alike the sides have to be: the pull of unlike sides M a/ell (record, BEND-887) against the most that lines and bend draw back, 4 pi push r^2 max(K x - 4/15 x^3),
    K = 4/5 e + pi/8 r/ell. At 0.667 nm with no line the record's own 1 part in 7e11 comes out"""
    def need(ell, B):
        r, E = hole(BODY, ell); e = B * B / (2 * mu0) / push(ell); K = .8 * e + PI / 8 * r / ell; x = np.linspace(0, 4 * math.sqrt(K), 100001)
        return 1 / (2 * 4 * PI * (K * x - 4 / 15 * x**3).max() * push(ell) * r * r / (E / ell)) * (1 if not m else 30)
    bare, a, b, d = need(ELLS[0], 0), need(ELLS[0], 2.4e23), need(ELLS[1], 7.5e19), need(ELLS[1], 1.1e20)
    cube = need(ELLS[1], 1e21) / need(ELLS[1], 2e21)
    return near(bare, 7.45e11) and near(a, 7e11, .05) and near(b, 4.5e11, .05) and near(d, 1.4e11, .05) and near(cube, 8, .01), "1 in %.1e bare, %.1e; %.1e to %.1e with lines; twice the lines: %.2f times looser" % (bare, a, d, b, cube)

def g07(m=0):
    """far pull and near pull for sides unlike by a: 1 + 3 a^2, and the record's 4(1 - t + t^2)/(1 + t)^2 is the same number with a = (1 - t)/(1 + t)"""
    t = np.linspace(0, 1, 101); a = (1 - t) / (1 + t); q = 4 * (1 - t + t * t) / (1 + t) ** 2
    return np.allclose(q, 1 + (3 + m) * a * a) and near(q[50], 4 / 3), "alike 1, half as steep %.3f, one side gone %.0f" % (q[50], q[0])

def g08(m=0):
    """the ledger of 1030 with pairs that come in late, beside the README: README and glow want 2 N less what the hole had from the start. Borne by the halves, N is enough. Flash: room 1.01^1.5 N; room for 2 N costs 1.6 E"""
    fits = lambda N, late, first, room: N + (late + N) <= room + first + late * (1 + m)
    own = 1.01 ** 1.5; none = not any(fits(1., k, 1.4e-7, own) for k in np.linspace(0, 50, 501)); start = fits(1., 0, 1., own); two = all(fits(1., k, 0, 2.) for k in (0, 1, 7)); borne = all(1. + k <= own + k for k in (.5, 1., 7.))
    return none and start and two and borne and near(own, 1.015) and near(1.01 * 2 ** (2 / 3), 1.6), "own size, late pairs beside it never, borne by them yes; from the start yes; room 2 N yes, for %.2f E" % (1.01 * 2 ** (2 / 3))

def told(N, kind, rng):
    """a stirred hole of N two-way bits; each step one comes in, all is stirred, one goes out. What the hole and n's halves tell of a README of N bits"""
    d = 2**N; U = []
    for _ in range(2 * N):
        q, R = np.linalg.qr(rng.normal(size=(2 * d, 2 * d)) + 1j * rng.normal(size=(2 * d, 2 * d))); U.append(q * (np.diag(R) / abs(np.diag(R))))
    def S(w): w = w[w > 1e-14]; return float(-(w * np.log2(w)).sum())
    def out(x, u): a, b, g = x.shape; return np.transpose((u @ x.reshape(a, -1)).reshape(2, d, b, g), (1, 2, 3, 0)).reshape(d, b, 2 * g)
    mix, given = 0, 0
    for s in range(2**N):
        i = 0
        if kind == "start": x = (np.eye(d, dtype=complex) / math.sqrt(d)).reshape(d, d, 1)
        else: x = np.zeros((d, 1, 1), complex); x[0] = 1
        for _ in range(N if kind == "late" else 0):
            a, b, g = x.shape; y = np.zeros((2, d, b, 2, g), complex); y[0, :, :, 0] = y[1, :, :, 1] = x / math.sqrt(2); x = out(y.reshape(2 * d, 2 * b, g), U[i]); i += 1
        for k in range(N):
            if kind == "borne":
                a, b, g = x.shape; y = np.zeros((2, d, b, 2, g), complex); f = (s >> k) & 1; y[f, :, :, 0] = y[1 - f, :, :, 1] = x / math.sqrt(2); x = out(y.reshape(2 * d, 2 * b, g), U[i]); i += 1; continue
            y = np.zeros((2,) + x.shape, complex); y[(s >> k) & 1] = x; x = out(y.reshape((2 * d,) + x.shape[1:]), U[i]); i += 1
        w = x.reshape(x.shape[0] * x.shape[1], -1); given += S(np.linalg.svd(w, compute_uv=False) ** 2) / 2**N; mix = mix + w @ w.conj().T / 2**N
    return S(np.linalg.eigvalsh(mix)) - given

def g09(m=0):
    """second way for g08: whole states of a hole that stirs, READMEs of 2, 3, 4 bits in a hole of just that room"""
    r = {k: [told(N, k, np.random.default_rng(0)) for N in (2, 3, 4)] for k in ("start", "borne", "late", "none")}
    if m: r["borne"] = r["late"]
    ok = all(near(a, b, .05) for a, b in zip(r["start"], (1.5, 2.4, 3.3))) and all(near(a, b, .08) for a, b in zip(r["late"], (.7, .9, 1.0))) and all(near(a, b, .05) for a, b in zip(r["borne"], (1.4, 2.3, 3.2))) and max(r["none"]) < .9 and r["late"][2] < r["start"][2] / 3
    return ok, "; ".join("%s %s" % (k, " ".join("%.2f" % x for x in v)) for k, v in r.items())

def g10(m=0):
    """what a flash no wider than the hole can bring: loose light of the hole's weight, 5.1e-8 N; all 106.75 known kinds 1.4e-7 N, at both ell alike. For 1.4e28 bits 1.6e-7, for 1e17 1e-4 (as the fourth root of N)"""
    f = []
    for ell in ELLS:
        r, E = hole(BODY, ell)
        for g in (2, 106.75): T = (E / (4 / 3 * PI * r**3) / (PI**2 / 30 * g / (hb * c) ** 3)) ** .25; f.append(4 / 3 * E / T / L2 / BODY * (1 + m))
    up = lambda N: f[1] * (BODY / N) ** .25; return near(up(1.4e28), 1.6e-7) and near(up(1e17), 9.8e-5) and near(f[0], 5.1e-8) and near(f[1], 1.38e-7) and near(f[0], f[2], 1e-6) and near(f[1], f[3], 1e-6), "%.2e; %.2e of N" % (f[0], f[1])

def g11(m=0):
    """fed along lines with halves of pairs, x times as warm as itself, a growing hole gains 2/(1 + x) pairs net for each bit of room: always short of full. Followed in steps. Room 1.015 N asks x under 1.06 (2 N <= 1.015 N (1 + 2/(1 + x)))"""
    def run(x):
        M, net, dt = 1e-3, 0., 1e-4
        while M < 1: T = M ** (-1 / 3); g = dt * M ** (1 / 3); M += g * T * (x * x - 1 + 2 * m * (1 - x)); net += g * 2 * T * (x - 1)
        return net / M
    a = [run(x) for x in (1.1, 2, 5)]
    return all(near(y, 2 / (1 + x), .01) and y < 1 for y, x in zip(a, (1.1, 2, 5))) and near(2 / (2 / 1.015 - 1) - 1, 1.061, .002), "net pairs over room at 1.1, 2, 5 times its warmth: %.3f %.3f %.3f" % tuple(a)

def g12(m=0):
    """END: at 2.91 least lengths, 72^(1/4), where the record lets Einstein's law stop, the face has room for 176 bits; of a body's README 1 part in 8e25"""
    M = 2 * PI**2 * 72 ** (.75 + m) / (4 * L2)
    return near(M, 176, .001) and near(1.4e28 / M, 8e25, .01), "%.1f bits" % M

def g13(m=0):
    """THIN: a body's hole over 4e-20 m, 200; 5,400 times; a README of 1e17 bits makes a hole narrower than that at both ell"""
    w = [hole(BODY * (1 + 9 * m), l)[0] / 4e-20 for l in ELLS]; s = [hole(1e17, l)[0] for l in ELLS]
    return near(w[0], 212) and near(w[1], 5340) and max(s) < 4e-20, "%.0f; %.0f times; 1e17 bits: %.1e; %.1e m" % (*w, *s)

def source(s):
    return os.path.join(D68, s)

def g14(m=0):
    """every quoted text of the .tsv that comes from the record stands in its file, white space aside (print was opened then and isn't kept here)"""
    bad, n, T = [], 0, {}
    for r in TSV():
        if r[4] and not r[3].startswith("arXiv"):
            n += 1; T.setdefault(r[3], flat(read(source(r[3])))); q = flat(r[4]) + ("x" if m and n == 7 else "")
            if q not in T[r[3]]: bad.append((r[0], r[3]))
    return not bad and n >= 55, "%d quotations in %d files%s" % (n, len(T), "; missing %s" % bad if bad else "")

def g15(m=0):
    """the .tsv has for each of the fifteen: support, something against, the edge, outside data, a desk line, a next piece; the eight others a support"""
    have = {}
    for r in TSV(): have.setdefault(r[0], set()).add(r[1])
    R, P = reg(); S = [p for p in P if P[p][3] == "yes"]; O = [p for p in P if P[p][3] != "yes" and not P[p][2].startswith("0")]
    want = {"claim", "support", "against", "edges", "outside data", "desk, later", "next piece of mathematics"} | ({"chance"} if m else set())
    return all(want <= have[g] for g in S) and all("support" in have[g] for g in O) and len(O) == 8, "%d and %d" % (len(S), len(O))

def words(page):
    L = page.rstrip("\n").split("\n"); text = [l for l in L if not l.startswith("|")]; end = page.split("**For M, in plain words.**")
    return dict(lines=len(text) <= 150, width=max(map(len, text)) <= 121, title=L[1].startswith("Second reader: `CHECK-GIVENS-1044.md`"), answer="**The answer.**" in page,
                order=page.index("What goes against it") < page.index("## 1."), last=len(end) == 2 and len(end[1].split()) <= 120 and "?" not in end[1] and L[-1].strip() != "",
                sentence="computed and theorized until the device is built and tested or outside institutions" in flat(page))

def g16(m=0):
    """the page's form, as first laid down; what became of its changes of words stands in CHECK-GIVENS-1044.tsv"""
    w = words(PAGE() + ("And so on, is it?" if m else "")); return all(w.values()), "all" if all(w.values()) else "fails: %s" % [k for k in w if not w[k]]

CHECKS = [v for k, v in sorted(globals().items()) if re.fullmatch(r"g\d\d", k)]
def selftest():
    bad = 0
    for f in CHECKS: ok, say = f(); bad += not ok; print("%s %s  %s" % ("ok  " if ok else "FAIL", f.__name__, say))
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad
def lean(text=None):
    p = os.path.join(HERE, "Givens1044.lean"); t = read(p) if text is None else text
    if text is not None: p = os.path.join(__import__("tempfile").gettempdir(), "w_broken_%d.lean" % os.getpid()); open(p, "w", encoding="utf8").write(t)
    r = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55); good = r.returncode == 0 and "error" not in r.stdout and not re.search(r"\bsorry\b|\baxiom\b", t); return good
BROKEN = (("2 * N ≤ room + first := by omega", "2 * N + 1 ≤ room + first := by omega"), ("↔ (N ≤ room + first)", "↔ (2 * N ≤ room + first)"), ("(few : 10 * first ≤ N)", "(few : first ≤ N)"),
          ("(even v).symm", "rfl"), ("held ≤ room := by omega", "held + 1 ≤ room := by omega"), ("atN = 0 := by omega", "atN = 1 := by omega"),
          ("(one : L1 = L2) : k1 = k2", "(one : L1 ≤ L2) : k1 = k2"))
def mutants():
    bad = 0
    for f in CHECKS:
        try: ok = f(1)[0]
        except Exception: ok = False
        bad += ok; print("%s %s" % ("NOT caught" if ok else "caught", f.__name__))
    t = read(os.path.join(HERE, "Givens1044.lean"))
    for a, b in BROKEN:
        assert t.count(a) == 1, a
        ok = lean(t.replace(a, b)); bad += ok; print("%s Lean: %s" % ("NOT caught" if ok else "caught", b[:60]))
    print("%d broken copies, %d not caught" % (len(CHECKS) + len(BROKEN), bad)); return bad
if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]; rc = 0
    if "--selftest" in a: rc += selftest()
    if "--mutants" in a: rc += mutants()
    if "--lean" in a: ok = lean(); print("Lean", "clean" if ok else "FAILS"); rc += not ok
    if "--words" in a: w = words(PAGE()); print(w); rc += not all(w.values())
    sys.exit(bool(rc))
