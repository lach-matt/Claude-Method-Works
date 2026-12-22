"""Apply patch sets to fresh temporary copies of the reader's edition and report.

Usage: python3 apply_rr38.py OUTDIR PATCHFILE [PATCHFILE ...]
Copies assemble.py, lint.py, OUTLINE.md and chapters/ of P into OUTDIR (fresh), applies every patch of every
PATCHFILE in order (each old string must occur exactly once in the file as it then stands), checks new-line lengths,
file/code names in the new text, and that [[...]] references in the new text are defined somewhere in the chapters.
"""
import json, os, re, shutil, sys
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
out, pfs = sys.argv[1], sys.argv[2:]
if os.path.exists(out):
    shutil.rmtree(out)
os.makedirs(out)
for f in ("assemble.py", "lint.py", "OUTLINE.md"):
    shutil.copy(os.path.join(P, f), out)
shutil.copytree(os.path.join(P, "chapters"), os.path.join(out, "chapters"))
defs = set()
for f in os.listdir(os.path.join(out, "chapters")):
    t = open(os.path.join(out, "chapters", f), encoding="utf-8").read()
    defs |= {m.group(1) + ":" + m.group(2) for m in re.finditer(r"\{#([a-z]+):([a-z0-9][a-z0-9\-]*)\}", t)}
bad = 0
olds = []
for pf in pfs:
    for e in json.load(open(pf, encoding="utf-8")):
        fp = os.path.join(out, "chapters", e["file"])
        t = open(fp, encoding="utf-8").read()
        n = t.count(e["old"])
        orig = open(os.path.join(P, "chapters", e["file"]), encoding="utf-8").read()
        n0 = orig.count(e["old"])
        status = "ok" if n == 1 else "FAIL"
        if n != 1:
            bad += 1
        long = [len(l) for l in e["new"].split("\n") if len(l) > 120]
        names = re.findall(r"[A-Za-z0-9_\-]+\.(?:py|md|tsv|json|out|txt|sh)\b|`", e["new"])
        refs = re.findall(r"\[\[([a-z]+):([a-z0-9][a-z0-9_\-]*)\]\]", e["new"])
        undef = [k + ":" + v for k, v in refs if k != "C" and k + ":" + v not in defs]
        if long or names or undef:
            bad += 1
        print("%-12s %-28s count-now=%d count-in-P=%d %s long=%s names=%s undefined=%s" % (
            e["id"], e["file"], n, n0, status, long, names, undef))
        olds.append((e["id"], e["file"], e["old"]))
        if n == 1:
            open(fp, "w", encoding="utf-8").write(t.replace(e["old"], e["new"]))
# overlap of old strings within a file, measured in the original source
for i in range(len(olds)):
    for j in range(i + 1, len(olds)):
        a, b = olds[i], olds[j]
        if a[1] != b[1]:
            continue
        orig = open(os.path.join(P, "chapters", a[1]), encoding="utf-8").read()
        ia, ib = orig.find(a[2]), orig.find(b[2])
        if ia < 0 or ib < 0:
            continue
        if ia < ib + len(b[2]) and ib < ia + len(a[2]):
            print("OVERLAP in original:", a[0], b[0]); bad += 1
print("problems:", bad)
sys.exit(1 if bad else 0)
