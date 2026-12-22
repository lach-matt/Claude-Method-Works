import sys, re, importlib.util, os
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
sys.path.insert(0, R)
spec = importlib.util.spec_from_file_location("assemble", os.path.join(R, "assemble.py"))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
num, labels, probs = A.number(A.load())
REF = re.compile(r"\[\[(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):([a-z0-9][a-z0-9_\-]*)\]\]")
WRAP = re.compile(r"^(\+ |- |\* |> |#|=|\|)")
text = open(sys.argv[1], encoding="utf-8").read().split("\n")
inblock = False
bad = 0
for i, ln in enumerate(text, 1):
    if ln.startswith("```"):
        inblock = not inblock; continue
    if not inblock: continue
    res = REF.sub(lambda m: labels.get(m.group(1)+":"+m.group(2), "??UNDEF??"), ln)
    if "??UNDEF??" in res: print(i, "UNDEFINED LABEL:", ln[:90]); bad += 1
    if len(ln) > 121 or len(res) > 121: print(i, "LONG", len(ln), len(res), ln[:60]); bad += 1
    if WRAP.match(ln.lstrip(" ")) and not ln.startswith("OLD") and not ln.startswith("NEW"): print(i, "WRAPSTART:", ln[:60]); bad += 1
    if re.search(r"\[\[[a-z]+:[^\]]*[A-Z][^\]]*\]\]", ln): print(i, "UPPERCASE LABEL", ln[:80]); bad += 1
print("problems:", bad)
