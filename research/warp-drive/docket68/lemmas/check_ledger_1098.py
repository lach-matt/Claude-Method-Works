# Checks STALE-LEDGER-1098.tsv: each quote has to stand in the lines that its row cites.
# Run: python3.11 -B check_ledger_1098.py   (exit 1 on any miss; at the end broken copies have to be caught)
import hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..") + os.sep
REC = "M-RULINGS-2026-10-03.md"
HEAD = ["#", "Stood", "Made stale by", "What stands now", "M's ruling touched", "Evidence", "Mark"]
MARKS = ("M'S WORD", "M'S YES TO THE BOARD'S WORDS", "ONLY THE BOARD", "NO RULING OF M'S GIVES WAY")
CLOSED = ("693", "696", "762", "1076")
NAMES = {"c857d09db23e6822", "60965168ce762e94", "053ea4804ef1bb33", "e12ce8285efc67c6", "c9ad8f2cc1294afa",
         "5a5110ebe1544b31", "09cf980b5ff304ac", "5d72436256ada538", "7d3194f79e645c42", "c70eca6b0f88f44d"}
cache = {}
def lines(f):
    if f not in cache: cache[f] = open(D + f, encoding="utf-8").read().split("\n")
    return cache[f]
def norm(s): return re.sub(r"\s+", " ", re.sub(r"[*`]", "", s)).strip()
def closed_ranges():
    L, at = lines(REC), [(i, m[1]) for i, l in enumerate(lines(REC), 1) for m in [re.match(r"(\d+)\. \*\*", l)] if m]
    return [(a, (at[k + 1][0] - 1 if k + 1 < len(at) else len(L)), n) for k, (a, n) in enumerate(at) if n in CLOSED]
BAN = closed_ranges()
def where(piece):
    L = lines(REC)
    for i in range(len(L)):
        if piece in norm(" ".join(L[i:i + 6])) and piece not in norm(" ".join(L[i + 1:i + 7])): return i + 1
def quotes(s):
    out, d, st = [], 0, 0
    for i, c in enumerate(s):
        if c == "«":
            if d == 0: st = i + 1
            d += 1
        elif c == "»":
            d -= 1
            if d < 0: raise ValueError("bad guillemets")
            if d == 0: out.append(s[st:i])
    if d: raise ValueError("open guillemets")
    return out
def check_row(c, rid, find=False):
    bad, n = [], 0
    if len(c) != 7: return ["%d columns" % len(c)], 0
    if c[0] != rid: bad.append("number " + c[0])
    if any(not x.strip() for x in c): bad.append("empty cell")
    for part in c[6].split("; "):
        if not any(re.fullmatch(re.escape(m) + r"( \(.+\))?", part) for m in MARKS): bad.append("mark " + part)
    for w in re.findall(r"[A-Za-z]+", " ".join(c)):
        if hashlib.sha256(w.lower().encode()).hexdigest()[:16] in NAMES: bad.append("a name")
    body = " ".join(c[1:5])
    for x in CLOSED:
        if re.search(r"(?<![\d.,])%s(?![\d])" % x, body): bad.append("closed item " + x)
    if re.search(r"see T\d|TELL-M", body): bad.append("pointer into a list")
    text = []
    for p in (x.strip() for x in c[5].split(";")):
        m = re.fullmatch(r"(?:(\S+):)?(\d+)(?:-(\d+))?", p)
        if not m: bad.append("evidence " + p); continue
        f, a = m[1] or REC, int(m[2]); b = int(m[3] or a)
        try: L = lines(f)
        except OSError: bad.append("no page " + f); continue
        if not 1 <= a <= b <= len(L): bad.append("range " + p); continue
        if f == REC:
            for x, y, k in BAN:
                if a <= y and b >= x: bad.append("cites closed item " + k)
        text.append(norm(" ".join(L[a - 1:b])))
    text = " ¶ ".join(text)
    try: qs = [q for x in c[1:5] for q in quotes(x)]
    except ValueError as e: return bad + [str(e)], n
    for q in qs:
        n += 1
        for piece in norm(q).split("…"):
            piece = piece.strip(" .,;:")
            if piece and piece not in text:
                w = where(piece) if find else None; bad.append(
                    "quote not there: " + piece[:70] + (" (now at line %d)" % w if w else ""))
    return bad, n
def main():
    src = open(os.path.join(HERE, "..", "STALE-LEDGER-1098.tsv"), encoding="utf-8").read()
    T = [l.split("\t") for l in src.rstrip("\n").split("\n")]
    faults = [] if T[0] == HEAD else ["head"]; nq = 0; good = []
    for i, c in enumerate(T[1:], 41):
        b, n = check_row(c, "S%d" % i, True); nq += n
        faults += ["S%d: %s" % (i, x) for x in b]
        if not b and n: good.append((c, "S%d" % i))
    for f in faults: print(f)
    caught = tried = 0
    for c, rid in good:                                   # broken copies
        k = next(k for k in range(1, 5) if "«" in c[k]); q = quotes(c[k])[0]
        w = max(re.findall(r"\w+", q), key=len); copies = []
        x = list(c); x[k] = x[k].replace("«" + q, "«" + q.replace(w, w + "zq", 1), 1); copies.append(x)
        x = list(c); x[5] = "1-3"; copies.append(x)
        x = list(c); x[6] = "M'S"; copies.append(x)
        copies.append(c[:6]); x = list(c); x[0] = "S0"; copies.append(x)
        x = list(c); x[5] += "; %d" % BAN[-1][0]; copies.append(x)
        for x in copies: tried += 1; caught += bool(check_row(x, rid)[0])
    print("%d rows, %d quotes, %d faults; broken copies caught %d of %d" % (len(T) - 1, nq, len(faults), caught, tried))
    return 1 if faults or caught != tried else 0
if __name__ == "__main__": sys.exit(main())
