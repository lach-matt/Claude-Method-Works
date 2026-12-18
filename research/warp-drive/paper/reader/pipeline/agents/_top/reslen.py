import sys
sys.path.insert(0, "/home/user/Claude-Method-Works/research/warp-drive/paper/reader")
import assemble as A
numbered, labels, problems = A.number(A.load())
want = sys.argv[1:]
for fname, lines in numbered:
    if want and not any(w in fname for w in want):
        continue
    for i, ln in enumerate(lines, 1):
        r = A.REF_RX.sub(lambda mm: labels.get(mm.group(1) + ":" + mm.group(2), "??"), ln)
        if len(r) > 121:
            print(fname, i, len(r), r[:60])
print("prop:iii-c-4-4 ->", labels.get("prop:iii-c-4-4"), "; lem:s19-inverse ->", labels.get("lem:s19-inverse"))
