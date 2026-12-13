#!/usr/bin/env python3
"""citecheck.py -- mechanical citation audit of the reader's edition (PUB-REF task 1).

Reads chapters/*.md read-only. Writes nothing; prints a report.
  python3 citecheck.py CHAPTER_DIR [--locators OUT.tsv] [--uses OUT.tsv]
"""
import os, re, sys
from collections import defaultdict, Counter

d = sys.argv[1]
REF = "98-references.md"
loc_out = sys.argv[sys.argv.index("--locators") + 1] if "--locators" in sys.argv else None
use_out = sys.argv[sys.argv.index("--uses") + 1] if "--uses" in sys.argv else None

# ---- entries -------------------------------------------------------------------------------------------
ENTRY_RX = re.compile(r"^- \[([^\]]+)\]")
defs = defaultdict(list)
longlines = []
for i, ln in enumerate(open(os.path.join(d, REF), encoding="utf-8").read().split("\n"), 1):
    m = ENTRY_RX.match(ln)
    if m:
        defs[m.group(1)].append(i)
    if len(ln) > 121:
        longlines.append((i, len(ln)))
keys = set(defs)

# ---- citations -----------------------------------------------------------------------------------------
# a key-like token: author-year shape (Hin23c, dHUV15, Hö90, IEEE19) or any defined key (BGP, DLMF, RS1)
KEYLIKE = re.compile(r"^d?[A-Z][A-Za-zÀ-ÿ]{0,7}\d{2}[a-z]?$")
BR = re.compile(r"(?<!\[)\[([^\[\]]{1,400})\](?!\(|\])")    # single brackets (may wrap a line), not [[..]] or [txt](url)


def is_key(tok):
    return tok in keys or bool(KEYLIKE.match(tok))


uses = defaultdict(list)        # key -> [(file, line, full bracket)]
locators = []                   # (file, line, key, locator, bracket)
unresolved = []                 # (file, line, token, bracket)
suspicious = []                 # bracket with key-like token not at start etc.
files = sorted(f for f in os.listdir(d) if f.endswith(".md"))
for f in files:
    raw = open(os.path.join(d, f), encoding="utf-8").read()
    if f == REF:
        # an entry's own label is a definition, not a use: blank it (same length) and scan the rest
        raw = re.sub(r"(?m)^- \[[^\]]+\]", lambda m: " " * len(m.group(0)), raw)
    fences = [m.start() for m in re.finditer(r"(?m)^\s*```", raw)]
    in_code = False
    for m in BR.finditer(raw):
            i = raw.count("\n", 0, m.start()) + 1
            in_code = sum(1 for p in fences if p < m.start()) % 2 == 1
            body = re.sub(r"\s*\n\s*", " ", m.group(1))
            parts = [p.strip() for p in body.split(";")]
            first = re.split(r"[,\s]", parts[0], maxsplit=1)[0]
            if not is_key(first):
                # key-like token anywhere inside? record as suspicious only if it is a defined key
                toks = re.findall(r"[A-Za-zÀ-ÿ]+\d{2}[a-z]?|\b(?:BGP|DLMF|RS1)\b", body)
                if any(t in keys for t in toks):
                    suspicious.append((f, i, body))
                continue
            cur = None
            for p in parts:
                toks = [t.strip() for t in p.split(",")]
                j = 0
                while j < len(toks) and is_key(toks[j]):
                    k = toks[j]
                    cur = k
                    if k in keys:
                        uses[k].append((f, i, body))
                    else:
                        unresolved.append((f, i, k, body))
                    j += 1
                loc = ", ".join(toks[j:]).strip()
                if loc and cur:
                    locators.append((f, i, cur, loc, body))
            if in_code:
                suspicious.append((f, i, "(inside code block) " + body))

# ---- report --------------------------------------------------------------------------------------------
print("entries:", sum(len(v) for v in defs.values()), " distinct keys:", len(keys))
dup = {k: v for k, v in defs.items() if len(v) > 1}
print("keys defined twice:", len(dup), dup if dup else "")
print("bibliography lines > 121 chars:", longlines if longlines else "none")
ntot = sum(len(v) for v in uses.values())
print("citation occurrences resolved:", ntot, " in", len({(a, b) for v in uses.values() for a, b, _ in v}),
      "lines")
print("unresolved key-like tokens:", len(unresolved))
for u in unresolved:
    print("  UNRESOLVED %s:%d  %s   in [%s]" % u)
never = sorted(k for k in keys if not any(f != REF for f, _, _ in uses[k]))
print("entries never cited in a chapter:", len(never), never)
onlyref = sorted(k for k in keys if uses[k] and all(f == REF for f, _, _ in uses[k]))
print("keys used only inside 98-references.md:", onlyref)
print("suspicious brackets (defined key not in leading position, or in code):", len(suspicious))
for s in suspicious:
    print("  %s:%d  [%s]" % s)
print("\nper-key use counts (chapters only):")
c = Counter({k: sum(1 for f, _, _ in uses[k] if f != REF) for k in keys})
for k, n in sorted(c.items(), key=lambda x: (-x[1], x[0])):
    fl = sorted({f for f, _, _ in uses[k] if f != REF})
    print("  %-8s %4d  %s" % (k, n, " ".join(fl)))
print("\ncitations with a locator:", len(locators), " distinct (key, locator):",
      len({(k, l) for _, _, k, l, _ in locators}))
if loc_out:
    with open(loc_out, "w", encoding="utf-8") as o:
        o.write("file\tline\tkey\tlocator\tbracket\n")
        for r in locators:
            o.write("%s\t%d\t%s\t%s\t%s\n" % r)
if use_out:
    with open(use_out, "w", encoding="utf-8") as o:
        o.write("key\tfile\tline\tbracket\n")
        for k in sorted(uses):
            for f, i, b in uses[k]:
                o.write("%s\t%s\t%d\t%s\n" % (k, f, i, b))
