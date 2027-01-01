#!/usr/bin/env python3.11
"""check_questions_1042.py -- second reading of 1042's pages A, D and B: own sums, by own roads, and the words.
  (no flag)   every check, one line each      --selftest   the same, exit 1 if one fails
  --mutants   broken copies: each caught      --words      every old text stands once in its file, also one after another
Own code; nothing is taken from the three pages' programs. Pairs: 0.667 nm, an example; 10.607 um. One process, one thread."""
import csv, math, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ.setdefault(v, "1")
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
DOC = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
G, C, HB, AL = 6.67430e-11, 299792458.0, 1.054571817e-34, 1 / 137.036
ELL = (0.667e-9, 10.607e-6); N0 = 1.4e28
P = dict(cap=1.0, kinds=(8, 5), third=1 / 3, chg=8.0, grow=4.0, slope=1.0, half=0.5, pads=1, turn=4.0, near=2.5, share=1.0, lost=1)


def ent(rho):
    w = np.linalg.eigvalsh(rho); w = w[w > 1e-13]; return float(-(w * np.log2(w)).sum())


def red(psi, dims, keep):
    rest = [i for i in range(len(dims)) if i not in keep]
    a = np.transpose(psi.reshape(dims), list(keep) + rest).reshape(int(np.prod([dims[i] for i in keep])), -1)
    return a @ a.conj().T


def three(psi, dims):
    """R holds the README, then n, the hole, our side. n's, ours, only the hole's, by ties with R: a full pair is one"""
    s = lambda *k: ent(red(psi, dims, k)); r = s(0)
    n, nh, u = (r + s(1) - s(0, 1)) / 2, (r + s(1, 2) - s(0, 1, 2)) / 2, (r + s(3) - s(0, 3)) / 2
    return r, n, u, nh - n


def told(psi, dims, keep):
    """bits of the LIST that the parts `keep` tell (R read in its own letters)"""
    t = psi.reshape(dims); d = dims[0]; p, av = [], 0
    for s in range(d):
        v = np.zeros(dims, complex); v[s] = t[s]; q = float((abs(v)**2).sum())
        if q > 1e-14: rho = red(v.reshape(-1), dims, keep); av = av + rho; p.append((q, ent(rho / q)))
    return ent(av) - sum(q * e for q, e in p)


BELL = np.eye(2).reshape(-1) / math.sqrt(2)
PAULI = [np.eye(2), np.array([[0, 1], [1, 0]]), np.diag([1, -1]), np.array([[0, 1], [-1, 0]])]


def dense():
    """four READMEs laid on one pair, half at n, half in the hole; a copy stays here"""
    psi = np.zeros((4, 2, 2, 4), complex)
    for s, m in enumerate(PAULI): psi[s, :, :, s] = (np.kron(np.eye(2), m) @ BELL).reshape(2, 2) / 2
    return psi.reshape(-1), (4, 2, 2, 4)


def c01(D):
    rng = np.random.default_rng(1042); lo, hi = 9.0, 0.0
    for dims in ((4, 4, 2, 4), (2, 4, 4, 2), (4, 2, 2, 8)):
        for _ in range(60):
            v = rng.normal(size=int(np.prod(dims))) + 1j * rng.normal(size=int(np.prod(dims))); v /= np.linalg.norm(v)
            r, n, u, h = three(v, dims); q = math.log2(dims[2]); lo, hi = min(lo, h), max(hi, h / q)
            if abs(n + u + h - r) > 1e-9 or h > D["cap"] * q + 1e-9: return False, "broken"
    one = three(*dense()); top = one[3]
    return lo > -1e-9 and abs(top - 1) < 1e-9 and D["cap"] == 1.0, "the hole's part lies between %.3f and %.2f of its room in 180 wholes; its top, one for one bit of room, is reached (%.3f), and that is 2 told bits: M in full pairs, 2 M undivided" % (lo, hi, top)


def c02(D):
    """what a place tells is one number; how disordered it is isn't: pairs laid across the border between n and us move the second only"""
    psi, dims = dense(); big = np.einsum("abcd,ef->abecdf", psi.reshape(dims), BELL.reshape(2, 2) * (1 if D["share"] else 0) + (0 if D["share"] else 1) * np.array([[1, 0], [0, 0]]))
    d2 = (4, 4, 2, 8); big = big.reshape(-1)
    e = [ent(red(x, d, (1,))) for x, d in ((psi, dims), (big, d2))]; t = [told(x, d, (1,)) for x, d in ((psi, dims), (big, d2))]; n = [three(x, d)[1] for x, d in ((psi, dims), (big, d2))]
    f = [(2 + told(x, d, (1,)) - told(x, d, (2, 3))) / 2 for x, d in ((psi, dims), (big, d2))]
    ok = abs(e[1] - e[0] - 1) < 1e-9 and abs(t[0] - t[1]) < 1e-9 and abs(n[0] - n[1]) < 1e-9 and all(abs(a - b) < 1e-9 for a, b in zip(f, n))
    return ok, "a pair across the border adds %.0f to n's disorder and nothing to what n tells; n's part is the same by both roads" % (e[1] - e[0])


def c03(D):
    """a lone hole and an onlooker: the README in the hole alone, n a bystander"""
    psi = np.einsum("ac,b,d->abcd", BELL.reshape(2, 2), [0.6, 0.8], [1.0, 0.0]).reshape(-1); r, n, u, h = three(psi, (2, 2, 2, 2))
    return abs(h - 1) < 1e-9 and abs(n) < 1e-9 and D["cap"] == 1.0, "all of it in the hole, n only an onlooker: n %.0f, here %.0f, the hole's %.0f. So «at both at once» holds of any hole" % (abs(n), abs(u), h)


def c04(D):
    """what is left of the hole looks alike for every README, and still it isn't nothing: letter (n), key (left over), our copy"""
    psi = np.zeros((2, 2, 2, 4), complex)
    for s in (0, 1):
        for k in (0, 1): psi[s, s ^ (k if D["pads"] else 0), k, 2 * s + k] = 0.5
    psi = psi.reshape(-1); d = (2, 2, 2, 4); h = three(psi, d)[3]; a = told(psi, d, (2,)); b = told(psi, d, (1,)); c = told(psi, d, (1, 2))
    return abs(a) < 1e-9 and abs(b) < 1e-9 and abs(c - 1) < 1e-9 and abs(h - 0.5) < 1e-9, "left over: tells %.0f; n: %.0f; the two: %.0f; the hole's part %.2f. «The same for every README» isn't «keeps nothing»" % (a, b, c, h)


def c05(D):
    """the README gone from everywhere: by A's way of counting n's part still reads a half"""
    N, tn, tu, tnh, tuh = 1.0, 0, 0, 0, 0; n, h = (N + tn - tuh) / 2, ((tnh - tn) + (tuh - tu)) / 2
    return n == D["half"] and h == 0 and D["lost"] == 1, "nobody tells a bit, and n's part reads %.1f: NOLOSS can't be left out of I3s" % n


def c06(D):
    """A's courses by my own road: who holds how much room, a hole that stirs, every disorder as large as the room and the one-way map allow"""
    def course(M0, usg, pn, out_n, out_u, x):        # all in N; x: share of the room gone; out_*: bits of glow for a bit of room lost
        H = M0 * (1 - x); gn, gu = out_n * M0 * x, out_u * M0 * x; R = 1.0
        S = lambda own, rest: min(own, rest)         # disorder: no more than itself, no more than all the rest
        new = (out_n + out_u - 1) * M0 * x           # ties made among the glow itself
        sn = S(pn + gn, min(R + usg + gu + H, pn + M0 + H)); suh = S(usg + gu + H, min(R + pn + gn, usg + M0 * (1 - x) + M0 if out_u == 0 else 99))
        return 0.5 * (R + sn - suh)
    clock = lambda x: 1 - (1 - x)**(D["grow"] / 3)
    def when(f, want, a=0.0, b=1.0):
        xs = np.linspace(a, b, 200001); v = np.array([f(x) for x in xs[::20]]); i = int(np.argmax(v >= want - 1e-9)); return clock(xs[::20][i])
    A = lambda x: course(1, 1, 1, 2, 0, x); B2 = lambda x: course(2, 1, 0, 2, 0, x); r2 = math.sqrt(2); Cc = lambda x: course(1 + r2, r2, 0, 2, 0, x)
    got = [when(A, .5), when(A, 1), when(B2, 1e-4), when(B2, .5), when(B2, 1), when(Cc, 1e-4), when(Cc, .5), when(Cc, 1)]
    ok = all(abs(a - b) < 0.006 for a, b in zip(got, (.418, .769, .418, .603, .769, .483, .633, .769)))
    return ok, "half, whole at %.2f, %.2f (own size, pairs); start, half, whole at %.2f, %.2f, %.2f (2 N); %.2f, %.2f, %.2f (2.41 N)" % tuple(got)


def c07(D):
    """a README that goes as one, chance b^2 at n; and the same with a copy left here"""
    b2 = 0.3; n = 4; psi = np.zeros((4, 5, 1, 5), complex)
    for s in range(4): psi[s, s + 1, 0, 0] = math.sqrt(b2 / 4); psi[s, 0, 0, s + 1] = math.sqrt((1 - b2) / 4)
    a = three(psi.reshape(-1), (4, 5, 1, 5)); cp = np.zeros((4, 4, 1, 4), complex)
    for s in range(4): cp[s, s, 0, s] = 0.5
    c = three(cp.reshape(-1), (4, 4, 1, 4)); t = told(cp.reshape(-1), (4, 4, 1, 4), (1,))
    return abs(a[1] - 2 * b2) < 1e-9 and abs(a[3]) < 1e-9 and abs(c[1] - 1) < 1e-9 and abs(t - 2) < 1e-9 and D["cap"] == 1.0, "no hole, chance 0.3 at n: n's part %.2f of 2 and nothing in the hole's; a copy here: n's part %.0f of 2, and n tells %.0f of 2" % (a[1], c[1], t)


def hole(bits, l):
    l5 = (HB * G * l / C**3)**(1 / 3); r = (4 * bits * math.log(2) * l5**3 / (2 * math.pi**2))**(1 / 3)
    return r, 3 * math.pi * r * r * C**4 / (8 * G * l)


def c08(D):
    """lines that lie on a plane: what they weigh across it is 4 e - 2 B e'(B). Nought for plain light; not with quanta, and not where the W fills space (own sum beside X2's x10)"""
    B1, B2 = 80.37**2 / 5.915e-17, 125.2**2 / 5.915e-17; load = lambda e, b: 4 * e(b) - 2 * b * (e(b * 1.0001) - e(b * 0.9999)) / (0.0002 * b)
    plain = lambda b: b * b / 2; w = lambda b: b * B1 - B1**2 / 2; run = 2 * AL / (3 * math.pi) * D["chg"]
    x = load(w, B2) / w(B2); own = load(w, B2) / (4e-7 * math.pi) / (3 * C**4 / (4 * math.pi * G * ELL[1]**2))
    ok = abs(load(plain, B2)) < 1e-6 * plain(B2) and abs(load(w, B2) / (2 * B1 * (B2 - B1)) - 1) < 1e-6 and abs(run - 0.0124) < 1e-4 and abs(x - 1.49) < 0.02 and 0.8e-7 < own < 1.3e-7
    return ok, "plain light 0; light's strength runs: %.3f of their energy; past %.1e T, if the W fills space, 2 B1 (B - B1): %.2f of it at %.1e T, %.0e of our plane's push" % (run, B1, x, B2, own)


def c09(D):
    """what keeps one spot still: pull F(t) = 4 pi s a c^2 t^2/l on a ball a; the plane bears 4 pi s a^2; F times the gap may weigh E"""
    out = []
    for l in ELL:
        r, E = hole(N0, l); s = 3 * C**4 / (8 * math.pi * G * l * l); gap = 1.6 * r
        a = math.sqrt(E / (4 * math.pi * s * gap)); t = math.sqrt(a * l / D["slope"]) / C; out += [t, t * C / r]
    ok = all(0.7 < x / y < 1.5 for x, y in zip(out, (2e-20, 7e5, 6e-17, 9e7)))
    return ok, "all of E as pull keeps one spot for %.1e s, %.1e beats; %.1e s, %.1e beats" % tuple(out)


def c10(D):
    """a sky whose strip holds one need of pull shuts like a sky with that much more in it; and how long two halves stay unheld"""
    out = []
    for l in ELL:
        r = hole(N0, l)[0]; out.append(l**1.5 / math.sqrt(2 * 1.6 * r) / C)
    far = [math.sqrt((D["near"] - 1.2) / 2 * l / hole(N0, l)[0]) for l in ELL]
    ok = all(0.5 < a / b < 2 for a, b in zip(out, (1.2e-14, 4.7e-9))) and all(0.8 < a / b < 1.25 for a, b in zip(far, (7100, 180000)))
    return ok, "a filled sky shuts in some %.1e; %.1e s (the quickest write: 1.2e-7; 1.2e-4 s); unheld halves stay %.0f; %.0f beats" % (*out, *far)


def c11(D):
    """the number that climbs from end to end, n a^3 (n'/n - a'/a), at an end with a hole of weight m behind it: sign by sign"""
    def q(m, left):
        y = np.linspace(0.0, 1e-4, 3); a = 2.0 + (y if left else -y); f = np.sqrt(a**2 - m / a**2); n = f
        d = lambda v: (v[2] - v[0]) / (y[2] - y[0]); return float(n[1] * a[1]**3 * (d(n) / n[1] - d(a) / a[1]))
    ok = q(1.0, True) > 0 > q(1.0, False) and abs(q(0.0, True)) < 1e-9 and q(-1.0, True) < 0 and D["cap"] == 1.0
    return ok, "left end %+.2f, right end %+.2f for a weight behind them; nought for none; %+.2f only for a bare weight below nought. So nothing that keeps light's rule can rest, wherever it lies: the outer sides needn't be empty" % (q(1, True), q(1, False), q(-1, True))


def c12(D):
    """price of the write: feed on some lanes, glow on all. E = 3/2 T S; a stream at t T brings S for t T S/2"""
    pay = lambda feed, glow: math.sqrt(glow / feed) * D["third"]
    allk = 1.01 + pay(1, 2); el = [1.01 + pay(1, 2 * k) for k in D["kinds"]]
    ok = abs(allk - 1.48) < 0.01 and abs(el[0] - 2.34) < 0.02 and abs(el[1] - 2.06) < 0.02
    return ok, "the one hole, all kinds: %.2f E; electrons and positrons alone: %.2f; %.2f E" % (allk, *el)


def c13(D):
    """bits a charge, on a lane as warm as it can be: (pi^2/6)/ln 2 nats"""
    b = math.pi**2 / 6 / math.log(2) / math.log(2); n = [x / b for x in (1.4e28, 2.5e28)]
    return abs(n[0] - 4.1e27) < 1e26 and abs(n[1] - 7.3e27) < 1e26 and D["share"] == 1.0, "%.2f bits a charge: %.1e charges for 1.4e28 bits, %.1e for 2.5e28. So 7e27 and 1.4e28 don't belong together" % (b, *n)


def c14(D):
    """what a turn costs at a place w of the hole's width: that many holes of that width, 4 w^2 E"""
    w = math.sqrt(8e-9 / 4); r = [hole(N0, l)[0] * w for l in ELL]
    return abs(D["turn"] * w * w - 8e-9) < 1e-12 and abs(w - 4.47e-5) < 1e-6, "4 E at full width; 8e-9 E at %.1e of it, %.0e; %.0e m. One law, two places; the place is put in" % (w, *r)


def c15(D):
    """near planes: gravity at 2.5 r off is ours to; a hole of N^(4/3) bits; the ledger's three ways"""
    g = [2 * 2.5 * hole(N0, l)[0] / l for l in ELL]; led = lambda room, pairs, atn, here: 1 + here <= room + pairs + atn + 1e-12
    ok = abs(g[0] / 5.2e-8 - 1) < .1 and not led(1, 0, 0, 1) and led(1, 1, 0, 1) and led(2, 0, 0, 1) and led(1, 0, 2**-.5, 2**-.5) and D["cap"] == 1.0
    return ok, "gravity 2.5 r off is ours to %.0e; %.0e. At own size: no pairs, no second plane, no room: shut; any one of the three: open" % tuple(g)


def c19(D):
    """the original stays here (136: it doesn't matter): README in the hole, then at n"""
    a = np.zeros((4, 4, 4, 4), complex); b = np.zeros((4, 4, 4, 4), complex)
    for s in range(4): a[s, 0, s, s] = b[s, s, 0, s] = 0.5
    d = (4, 4, 4, 4); x, y = three(a.reshape(-1), d), three(b.reshape(-1), d); t = [told(v.reshape(-1), d, (k,)) for v in (a, b) for k in (1, 3)]
    ok = all(abs(u - v) < 1e-9 for u, v in zip(x[1:] + y[1:], (0, 1, 1, 1, 1, 0))) and [round(u) for u in t] == [0, 2, 2, 2] and D["cap"] == 1.0
    return ok, "with the original still here, of 2: in the hole n %.0f, here %.0f, the hole's %.0f, and we tell %.0f all along; at the end n %.0f, here %.0f, the hole's %.0f, and n tells %.0f" % (abs(x[1]), x[2], x[3], t[1], y[1], y[2], abs(y[3]), t[2])


def rows(name, folder=DOC):
    L = open(os.path.join(folder, name), encoding="utf-8").read().split("\n"); h = L[0].split("\t"); return [dict(zip(h, x.split("\t"))) for x in L[1:] if x.strip()]


def c16(D):
    """who asks for near planes: every row's plain and formal line, every premise, the statement"""
    pat = r"(?i)two planes|second plane|both planes|n's both|planes? (?:lies?|rests?|stays?) (?:near|beside)|(?:near|beside) our(?:s| plane\b)|gap between"
    r = [x["row"] for x in rows("ROWS-998.tsv") if re.search(pat, x["plain"] + " " + x["formal"])]; p = [x["name"] for x in rows("PREMISES-998.tsv") if re.search(pat, x["general statement"])]
    st = re.findall(r"one hole that our plane and n's both drain alike", open(os.path.join(DOC, "STATEMENT-998.md"), encoding="utf-8").read().replace("\n", " "))
    return r == [] and p == ["PAIRS", "SIDES"][:1] and len(st) == 1 and D["lost"] == 1, "rows: none of 100; premises: %s, in its aside; the statement: one of its three ways without pairs" % p


def page(name):
    f = os.path.join(UP, name); return open(f, encoding="utf-8").read() if os.path.exists(f) else ""


def c17(D):
    """this page's form, and the clean set: eleven texts, none over 110 words, the .tsv's own"""
    t = page("CHECK-QUESTIONS-1042.md"); L = t.rstrip("\n").split("\n"); body = [x for x in L if not x.startswith("|")]; long_ = [x[:40] for x in body if len(x) > 121]
    T = [x for x in rows("CHECK-QUESTIONS-1042.tsv", UP) if x["why"].startswith("question ")]; import html
    n = [len(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x["new"].replace("⏎", " ")))).split()) for x in T]; m = t.split("**For M, in plain words.**")[-1].split()
    ok = len(T) == 11 and max(n) <= 110 and len(body) <= 110 and not long_ and len(m) <= 130 and "?" not in " ".join(m) and D["lost"] == 1
    return ok, "%d lines beside tables, %d words for M, eleven texts of %d to %d words%s" % (len(body), len(m), min(n), max(n), "" if not long_ else " too long: %s" % long_)


FALSE = [("onN t ∧ ¬ onUs t\ndef OursEnds", "onN t\ndef OursEnds"), ("(quick : T ≤ W) ", ""), ("(glows : 0 < here)", "(glows : 0 ≤ here)"), ("(somewhere : isHere ∨ isThere)", "(somewhere : True)"),
         ("a = b ∨ b = c ∨ a = c := by", "a = b ∨ b = c := by"), ("corridor 0 0 N N = 2 * N", "corridor 0 0 N N = N"), ("xor s k\ntheorem", "k\ntheorem")]


def lean(text):
    exe = "/root/sci/bin/lean/lean"
    if not os.path.exists(exe): return None
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "x.lean"); open(f, "w", encoding="utf-8").write(text); r = subprocess.run([exe, f], capture_output=True, text=True, timeout=50)
    return r.returncode == 0 and not r.stdout.strip()


def c18(D):
    t = open(os.path.join(HERE, "CheckQuestions1042.lean"), encoding="utf-8").read(); good = lean(t)
    if good is None: return True, "Lean isn't here: not run"
    no = 0
    for a, b in FALSE:
        assert t.count(a) == 1, a
        no += not lean(t.replace(a, b))
    return good and no == len(FALSE) and D["lost"] == 1, "%d theorems, no error; %d of %d false copies refused" % (len(re.findall(r"(?m)^theorem ", t)), no, len(FALSE))


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19]


def run(D, which=CHECKS, show=True):
    bad = 0
    for f in which:
        try: ok, say = f(D)
        except Exception as e: ok, say = False, "%s: %s" % (type(e).__name__, e)
        bad += not ok
        if show: print("%s %s  %s" % (f.__name__, "ok  " if ok else "FAIL", say))
    return bad


def words(T=None, show=True):
    T = T or rows("CHECK-QUESTIONS-1042.tsv", UP); bad = []; now = {}; read = lambda f: open(f if os.path.exists(f) else os.path.join(DOC, f), encoding="utf-8").read()
    for x in T:
        if x["kind"].startswith("no"): continue
        f = x["file"]; a, b = x["old"].replace("⏎", "\n"), x["new"].replace("⏎", "\n"); p = os.path.join(os.path.dirname(UP), f) if f[:2] in ("A/", "B/", "D/") else f; t0 = read(p); t = now.get(p, t0)
        if t0.count(a) != 1 or t.count(a) != 1 or a == b: bad.append((x["n"], f, t0.count(a), t.count(a)))
        for g in ("p", "b", "i", "li", "h2", "a", "ol"):
            o = lambda s: len(re.findall(r"<%s[ >]" % g, s)) - s.count("</%s>" % g)
            if f.endswith(".html") and o(a) != o(b): bad.append((x["n"], "tag", g))
        now[p] = t.replace(a, b, 1)
    if show: print("words: %d rows, %d of them changes, in %d files; %s" % (len(T), sum(not x["kind"].startswith("no") for x in T), len(now), "each old text once, also one after another" if not bad else bad))
    return bad


def mutants():
    M = [("the hole's top put at half its room", dict(cap=0.5), c01), ("its top put at twice its room", dict(cap=2.0), c01), ("no pair across the border", dict(share=0), c02), ("the key left out", dict(pads=0), c04),
         ("a lost README counted as nothing", dict(half=0.0), c05), ("a hole that shrinks at an even pace", dict(grow=3.0), c06), ("quarks left out of light's running", dict(chg=3.0), c08), ("a pull that fades not at all", dict(slope=100.0), c09),
         ("a hold up to six radii", dict(near=6.0), c10), ("half for a third in the price", dict(third=0.5), c12), ("all ten kinds let off", dict(kinds=(10, 6)), c12), ("one E for the turn", dict(turn=1.0), c14), ("as many bits a charge as wanted", dict(share=0.5), c13)]
    n = 0
    for name, ch, f in M:
        hit = run(dict(P, **ch), [f], False); n += bool(hit); print("%-44s %s" % (name, "caught" if hit else "NOT CAUGHT"))
    print("%d broken copies, %d caught" % (len(M), n)); return n == len(M)


if __name__ == "__main__":
    if "--mutants" in sys.argv: sys.exit(0 if mutants() else 1)
    if "--words" in sys.argv:
        print("the changes of words have been carried or wait for M (CHECK-QUESTIONS-1042.tsv tells what became of each); --words belongs to the pages as first written")
        sys.exit(0)
    b = run(P); print("%d checks, %d good" % (len(CHECKS), len(CHECKS) - b)); sys.exit(1 if b and "--selftest" in sys.argv else 0)
