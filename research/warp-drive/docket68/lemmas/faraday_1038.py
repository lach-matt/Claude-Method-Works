#!/usr/bin/env python3
"""Item 1038, helper A: sums on Faraday's own numbers, and a check of every quotation against the opened texts.
--selftest  --mutants  --quotes [DIR of texts]  --words  (no option: print the sums). One process, one thread."""
import sys, os, re, csv, math
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
mu0 = 4e-7 * math.pi; c = 299792458.0; h = 6.62607015e-34; e = 1.602176634e-19; me = 9.1093837e-31
hb = h / 2 / math.pi; al = 1 / 137.035999; g = 9.81; inch = 0.0254; lb = 0.45359237; oz = lb / 16; ft = 0.3048
P = dict(turn10=9.5, turns=30, seen=1.0, whole=6.9, h1=5.94, h2=5.89, joint=11.06, D=8.36, E=8.78, DE=16.3, pull_oz=19.0,
         odd=1.0, chi_bi=1.66e-4, rho_bi=9780.0, eh=2.0, verdet=6.0 * 3.8, lift_ft=165.0, fall_ft=36.0, cu=5.8e7, sign=1.0,
         pow2=2, ehmass=me, cseven=1.0)

def f01(p):  # inside against outside: smallest swing that he'd have seen / what one part alone would give
    return p["seen"] / (p["turn10"] * p["turns"] / 10)
def f02(p):  # broken magnet: share of the count kept in each half; the two halves together; two whole bars together
    return p["h1"] / p["whole"], p["h2"] / p["whole"], p["joint"] / (p["h1"] + p["h2"]), p["DE"] / (p["D"] + p["E"])
def f03(p):  # a bar that lifts its like end to end: pull = B^2 A / 2 mu0 ; lines of h/e through it
    F = p["pull_oz"] * oz * g; A = 1.0 * 0.4 * inch ** 2
    B = (2 * mu0 * F / A) ** (1 / p["pow2"]); return B, B * A, B * A / (h / e)
def sheet(x, y, z, a):  # field of an even square sheet of pole, side a, in the plane z=0, strength 1 (B jumps by 1)
    def F(u, v): return math.atan2(u * v, z * math.sqrt(u * u + v * v + z * z))
    bx = by = bz = 0.0
    for su, u in ((1, x + a / 2), (-1, x - a / 2)):
        for sv, v in ((1, y + a / 2), (-1, y - a / 2)):
            s = su * sv; r = math.sqrt(u * u + v * v + z * z); bz += s * F(u, v)
            bx -= s * math.log(v + r); by -= s * math.log(u + r)
    return bx / 4 / math.pi, by / 4 / math.pi, bz / 4 / math.pi
def room(p, x, y, z, like=True, faces=6):  # cube of side 1, one pole on each face
    a = 1.0; B = [0.0, 0.0, 0.0]; q = (x, y, z)
    for ax in range(3):
        if faces == 2 and ax != 2: continue
        for s in (1, -1):
            i, j = [k for k in range(3) if k != ax]; d = s * q[ax] + a / 2  # way from this face
            b = sheet(q[i], q[j], d, a); w = (p["odd"] if ax == 0 and s == 1 else 1.0) if (like or s == 1) else -1.0 * p["sign"]
            B[i] += w * b[0]; B[j] += w * b[1]; B[ax] += w * s * b[2]
    return B
def f04(p):
    n = lambda B: math.sqrt(sum(b * b for b in B)); u = (0.6, 0.48, 0.64)
    c0 = n(room(p, 1e-9, 1e-9, 1e-9)); a1 = n(room(p, *[0.05 * k for k in u])); a2 = n(room(p, *[0.1 * k for k in u]))
    lone = abs(sheet(0, 0, 0.02, 1.0)[2]); opp = n(room(p, 1e-9, 1e-9, 1e-9, like=False, faces=2))
    return c0, math.log(a2 / a1, 2), a2 / lone, opp
def f05(p): return mu0 * p["rho_bi"] * g / p["chi_bi"]  # B dB/dz that bears bismuth, T^2/m
def f06(p, along):  # light's wave b(1,0,0)|E, on resting lines B0; the two numbers of the field that any law can use
    import sympy as s
    b, B0, t, ph, C = s.symbols("b B0 t phi C", positive=True)
    k = s.Matrix([0, 0, 1]); ca, sa = s.cos(ph), s.sin(ph)
    Ew = s.Matrix([b * ca, b * sa, 0]) * C; Bw = k.cross(Ew) / C * p["cseven"]
    N = s.Matrix([0, 0, B0]) if along else s.Matrix([B0, 0, 0])
    B = Bw + N; F = s.simplify((B.dot(B) - Ew.dot(Ew) / C ** 2) / 2); G = s.simplify(Ew.dot(B) / C)
    return s.simplify(F - B0 ** 2 / 2), G
def f07(p, B=2.5):  # lag between the two planes across lines: 3 A B^2, A = 2 al^2 lam^3/(45 mu0 m c^2)
    lam = hb / (p["ehmass"] * c); return 3 * p["eh"] * al ** 2 * lam ** 3 / (45 * mu0 * p["ehmass"] * c * c) * B ** 2
def f09(p, turning):  # light in heavy glass (turns 6.0 times as much as water, Faraday 2215; water 3.8 rad/T/m): M = V lambda I / (2 pi c) x (share right-handed less share left-handed)
    I = 1000 * (12 / 0.7) ** 2; M = p["verdet"] * 5.5e-7 * I / (2 * math.pi * c) * turning
    return I, mu0 * M
def f10(p):
    H = p["lift_ft"] * ft; W = 1016.05 * g * 100 * ft
    return W, W / c ** 2, g * H / c ** 2, 290 * g * H / c ** 2, me * g / e
def f11(p):  # falling coil and copper core: fineness, good to a factor 100
    turns = 350 * 12 / (math.pi * 1.5); pitch = math.sqrt(4 * 0.5 / turns) * inch; d = 0.8 * pitch
    R = 350 * ft / (p["cu"] * math.pi / 4 * d * d); m = math.pi / 4 * (0.75 * inch) ** 2 * 7 * inch * 8960
    H = p["fall_ft"] * ft; T = math.sqrt(2 * H / g); loop = 3 * ft * 1 * inch * 5e-5 / T  # volts that he did see
    return turns, R, m * g * H, loop, loop ** 2 / (3 * R) * T / (m * g * H)
def f12(p):  # a copper plate, two pounds, 3/4 inch: how long it holds lines: across the thickness; across a cube as wide
    d = 0.75 * inch; a = math.sqrt(2 * lb / 8960 / d)
    return mu0 * p["cu"] * d * d / math.pi ** 2, mu0 * p["cu"] * a * a / (3 * math.pi ** 2)
def f13(p):  # wire turned once round a small magnet from axis to equator, three courses; then loop + inner wire
    def B(r, z):  # dipole, moment 1, mu0/4pi = 1
        R = math.hypot(r, z); return 3 * r * z / R ** 5, (3 * z * z - R * R) / R ** 5
    def emf(path, n=4000):  # integral of (w x r) x B . dl = w r (Br' ...) : w r (B_z dr - B_r dz)
        s = 0.0
        for i in range(n):
            r1, z1 = path(i / n); r2, z2 = path((i + 1) / n); r, z = (r1 + r2) / 2, (z1 + z2) / 2
            br, bz = B(r, z); s += r * (bz * (r2 - r1) - br * (z2 - z1))
        return s
    near = emf(lambda t: (math.sin(t * math.pi / 2), math.cos(t * math.pi / 2)))
    far = emf(lambda t: ((1 + 9 * math.sin(math.pi * t)) * math.sin(t * math.pi / 2),
                         (1 + 9 * math.sin(math.pi * t)) * math.cos(t * math.pi / 2)))
    bent = emf(lambda t: ((1 + 2 * t * (1 - t)) * math.sin(t * math.pi / 2), (1 + 5 * t * (1 - t)) * math.cos(t * math.pi / 2)))
    flux = 1.0 * p["sign"]  # lines through the half ball / 2 pi (exact: r A_phi = 1 at the equator)
    return near, far, bent, flux
def f16():  # stiff bar 12 x 1 x 0.05 inch: field that its own ends throw back at the equator, share of M; whole, half
    q = lambda L: 2 * (1 * 0.05) / (4 * math.pi * (L / 2) ** 2)
    return 1 - q(12), 1 - q(6)

def checks(p):
    o = []; ok = lambda n, b: o.append((n, bool(b))); near = lambda a, b, t: abs(a - b) <= t * abs(b)
    ok("f01 inside = outside to 1 in 28.5", near(f01(p), 1 / 28.5, .01))
    a = f02(p); ok("f02 halves keep 0.861, 0.854", near(a[0], .861, .002) and near(a[1], .854, .002))
    ok("f02 together 0.935; bars 0.951", near(a[2], .935, .002) and near(a[3], .951, .002))
    B, fl, n = f03(p); ok("f03 0.227 T, 1.4e10 lines", near(B, .227, .01) and near(n, 1.42e10, .02))
    c0, k, q, opp = f04(p); ok("f04 nought at the centre", c0 < 1e-7); ok("f04 grows as third power", near(k, 3, .03))
    ok("f04 a hundredth and less near it", q < .02); ok("f04 opposite poles: not nought", opp > .1)
    ok("f05 bismuth 727 T2/m", near(f05(p), 726, .01))
    a, b = f06(p, True), f06(p, False); ok("f06 along: both numbers unchanged", a[0] == 0 and a[1] == 0)
    ok("f06 across: changed", b[0] != 0 and b[1] != 0)
    ok("f07 2.5e-23 at 2.5 T", near(f07(p), 2.5e-23, .03))
    ok("f09 light with no turning sense: nought", f09(p, 0)[1] == 0); ok("f09 turning: 2.5e-15 T", near(f09(p, 1)[1], 2.46e-15, .05))
    W, m, s, t, E = f10(p); ok("f10 3.04e5 J, 3.4e-12 kg", near(W, 3.04e5, .01) and near(m, 3.38e-12, .01))
    ok("f10 5.5e-15; 1.6e-12 K; 5.6e-11 V/m", near(s, 5.49e-15, .01) and near(t, 1.59e-12, .01) and near(E, 5.58e-11, .01))
    a = f11(p); ok("f11 890 turns, 49 J, 1e-16 to 1e-12", near(a[0], 891, .01) and near(a[2], 49, .02) and 1e-16 < a[4] < 1e-12)
    a = f12(p); ok("f12 3 to 15 ms", 2e-3 < a[0] < 4e-3 and 1e-2 < a[1] < 2e-2)
    a = f13(p); ok("f13 three courses alike, = the lines", all(near(x, a[3], .002) for x in a[:3]))
    ok("f16 a stiff half has 0.999", min(f16()) > .999)
    return o
MUT = dict(turn10=7.0, turns=10, whole=5.0, h1=3.4, joint=6.0, DE=8.5, pull_oz=190.0, pow2=1, odd=0.8, chi_bi=1.66e-5,
           rho_bi=1000.0, eh=7.0, verdet=250.0, lift_ft=1650.0, fall_ft=360.0, cu=5.8e6, sign=-1.0, cseven=1.1, ehmass=2 * me)
ALIAS = {"V1": ["v1"], "V2": ["v2a", "v2b"], "V3": ["v3", "v3b", "s28", "s29", "s24"], "L2": ["life2"], "D4": ["d4"],
         "DP": ["preview"], "CP": ["chemphys"]}
def squash(t):
    t = t.replace("\u00ad", "").replace("\ufb01", "fi").replace("\ufb02", "fl"); t = re.sub(r"-\s*\n\s*", "", t)
    return re.sub(r"[^a-z]", "", t.lower())
def placed(raw, n, q):  # does q stand between the mark of paragraph n and that of a later one?
    marks = [(m.start(), int(m.group(1))) for m in re.finditer(r"(?m)^[^\w\n]*(\d{1,5})[*\u2020]?\s*[.,]\s", raw)]
    for i, (a, k) in enumerate(marks):
        if k != n: continue
        b = next((x for x, j in marks[i + 1:] if n < j <= n + 3), len(raw))
        if q in squash(raw[a:b]) and b - a < 30000: return True
    return False
def quotes(d):
    rows = list(csv.DictReader(open(os.path.join(HERE, "FARADAY-1038.tsv")), delimiter="\t", quoting=csv.QUOTE_NONE)); T = {}
    def src(o):
        if "no. 14986" in o: return "V1"
        if "vol. 2, archive.org exp" in o: return "V2"
        if "Life and" in o: return "L2"
        if "Diary vol. 4" in o: return "D4"
        if "preview" in o: return "DP"
        return "CP" if "Chemistry" in o else "V3"
    bad = 0; loose = 0; out = 0
    for r in rows:
        q = squash(r["Faraday's words"]); hit = None; best = 0
        for f in ALIAS[src(r["opened in"])]:
            if f not in T: T[f] = squash(open(os.path.join(d, f + ".txt"), encoding="utf-8", errors="replace").read())
            if q in T[f]: hit = hit or f
        m = re.search(r"(\d+)$", r["paragraph"])
        if hit and m and not re.match(r"p\.|letter|12 March", r["paragraph"]):
            fs = [f for f in ALIAS[src(r["opened in"])] if q in T[f]]
            if not any(placed(open(os.path.join(d, f + ".txt"), encoding="utf-8", errors="replace").read(), int(m.group(1)), q) for f in fs):
                print(f"  {r['nr']:>3} {r['paragraph']}: words found, place in the paragraph not shown"); out += 1
        if not hit:  # the scan's own misreadings: seed on pieces, then count letters that differ
            import difflib
            for f in ALIAS[src(r["opened in"])]:
                for i in range(0, max(1, len(q) - 12), 6):
                    j = T[f].find(q[i:i + 12])
                    while j >= 0:
                        w = T[f][max(0, j - i - 3): j - i + len(q) + 3]; m = difflib.SequenceMatcher(None, q, w, autojunk=False)
                        s = sum(b.size for b in m.get_matching_blocks()) / len(q)
                        if s > best: best = s; hit = f
                        j = T[f].find(q[i:i + 12], j + 1)
            loose += 1; print(f"  {r['nr']:>3} {r['paragraph']}: {best:.3f} of the letters in {hit}")
            if best < .96: bad += 1; print("     NOT FOUND:", r["Faraday's words"])
    print(f"{len(rows)} quotations, {len(rows) - loose} letter for letter, {loose} but for the scan's misreadings, {bad} not found, {out} to be placed by eye"); return bad
def main():
    a = sys.argv[1:]
    if "--selftest" in a:
        o = checks(P); [print("ok  " if b else "FAIL", n) for n, b in o]; print(sum(b for _, b in o), "of", len(o)); return not all(b for _, b in o)
    if "--mutants" in a:
        k = 0
        for n, v in MUT.items():
            try: dead = not all(b for _, b in checks({**P, n: v}))
            except Exception: dead = True
            k += dead; print("caught" if dead else "MISSED", n, v)
        print(k, "of", len(MUT), "caught"); return k != len(MUT)
    if "--quotes" in a:
        i = a.index("--quotes"); return quotes(a[i + 1] if len(a) > i + 1 else os.path.join(HERE, "work", "src")) > 0
    if "--words" in a:
        L = open(os.path.join(HERE, "FARADAY-1038.md")).read().split("\n"); b = 0
        lng = [i + 1 for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
        m = re.search(r"\*\*For M, in plain words\.\*\*(.*)", "\n".join(L), re.S); w = len(m.group(1).split()) if m else 999
        n = len([x for x in L if not x.startswith("|")])
        print("lines", len(L), "without tables", n, "too long", lng, "words for M", w); return bool(lng) or w > 130 or n > 110
    for n in ("f01", "f02", "f03", "f04", "f05", "f07", "f10", "f11", "f12", "f13"): print(n, globals()[n](P))
    print("f06 along", f06(P, True), "across", f06(P, False)); print("f09 plain", f09(P, 0), "turning", f09(P, 1)); print("f16", f16())
if __name__ == "__main__": sys.exit(int(bool(main())))
