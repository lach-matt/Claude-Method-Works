import sys, re, importlib.util, os, glob
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
sys.path.insert(0, R)
spec = importlib.util.spec_from_file_location("assemble", os.path.join(R, "assemble.py"))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
num, labels, probs = A.number(A.load())
specl = importlib.util.spec_from_file_location("lint", os.path.join(R, "lint.py"))
L = importlib.util.module_from_spec(specl); specl.loader.exec_module(L)
NEWLABELS = {"lem:s22-c-roots": "Lemma 33.11", "lem:is-gap-z": "Lemma 63.99", "rem:is-gap-z": "Remark 63.100"}
REF = re.compile(r"\[\[(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):([a-z0-9][a-z0-9_\-]*)\]\]")
WRAP = re.compile(r"^(\+ |- |\* |> |#|=|\|)")
chap = {f: open(f, encoding="utf-8").read() for f in glob.glob(R + "/chapters/*.md")}
text = open(sys.argv[1], encoding="utf-8").read()
# all labels referenced anywhere in report
for m in REF.finditer(text):
    k = m.group(1)+":"+m.group(2)
    if k not in labels and k not in NEWLABELS: print("UNDEFINED label in report:", k)
blocks = re.findall(r"```(old|new)\n(.*?)```", text, re.S)
bad = 0
for kind, body in blocks:
    body = body.rstrip("\n")
    if kind == "old":
        hits = [f for f, t in chap.items() if body in t]
        cnt = sum(t.count(body) for t in chap.values())
        if cnt != 1: print("OLD block found", cnt, "times:", body[:80]); bad += 1
        continue
    lines = body.split("\n")
    in_obs = False
    for i, ln in enumerate(lines):
        res = REF.sub(lambda m: labels.get(m.group(1)+":"+m.group(2), NEWLABELS.get(m.group(1)+":"+m.group(2), "??")), ln)
        if "??" in res: print("UNDEF in new:", ln[:80]); bad += 1
        if len(ln) > 121 or len(res) > 121: print("LONG", len(ln), len(res), ln[:70]); bad += 1
        prev = lines[i-1] if i > 0 else "x"
        if prev.strip() and WRAP.match(ln): print("WRAPSTART:", ln[:60]); bad += 1
        if L.OBS_START.match(ln): in_obs = True
        elif not ln.strip(): in_obs = False
        probe = L.URL.sub("", ln)
        for rx, why in L.RX:
            mm = (L.OBS_NARROW if in_obs and why == "no-code ruling" else rx).search(probe)
            if mm: print("LINT", why, "|", ln[:90]); bad += 1
print("blocks:", len(blocks), "problems:", bad)
