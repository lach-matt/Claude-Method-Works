import sys, re, subprocess
sys.dont_write_bytecode = True
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
sys.path.insert(0, P)
import assemble as A
numbered, labels, probs = A.number(A.load())
res = {}
for fname, lines in numbered:
    res[fname] = [A.REF_RX.sub(lambda m: labels.get(m.group(1)+":"+m.group(2), m.group(0)), l) for l in lines]
src = dict(A.load())
# changed line ranges (HEAD numbering)
ranges = {
 "36-s17-null-infinity.md": [(431, 434)],
 "45-s26-exterior.md": [(611, 615), (845, 849), (1337, 1339)],
 "40-s21-parameters.md": [(756, 760)],
}
bad = re.compile(r"^(\+ |- |\* |> |#|=|\|)")
for f, rr in ranges.items():
    for a, b in rr:
        for i in range(a, b+1):
            s = src[f][i-1]; r = res[f][i-1]
            print(f"{f[:2]}:{i} src={len(s):3d} res={len(r):3d} start_ok={not bad.match(s)} bs={'\\\\' in s}")
# whole-file maxima for the three chapters
for f in ranges:
    ms = max((len(l), i+1) for i, l in enumerate(src[f]))
    mr = max((len(l), i+1) for i, l in enumerate(res[f]))
    nbs = sum(1 for l in src[f] if "\\" in l)
    print(f, "max src", ms, "max res", mr, "backslash lines", nbs)
# print resolved text of the changed lines
for f, rr in ranges.items():
    for a, b in rr:
        print("----", f, a, b)
        for i in range(a, b+1):
            print(res[f][i-1])
