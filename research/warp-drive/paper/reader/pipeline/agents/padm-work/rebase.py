import subprocess, importlib.util, os, sys
SP = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("texts", os.path.join(SP, "texts.py"))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
REF = sys.argv[1]
base = "research/warp-drive/paper/reader/chapters/"
def show(rev, f):
    return subprocess.run(["git", "-C", "/home/user/Claude-Method-Works", "show", f"{rev}:{base}{f}"], capture_output=True, text=True).stdout
for key, f, a, b, pre, new, title in T.ITEMS:
    old_l = show(REF, f).split("\n")
    old = "\n".join(old_l[a-1:b])
    ok = old.startswith(pre)
    cur = show("HEAD", f)
    c = cur.count(old)
    if c == 1:
        k = cur.index(old); na = cur[:k].count("\n") + 1; nb = na + old.count("\n")
        print(key, "prefix" if ok else "NOPREFIX", f"{a}-{b} -> {na}-{nb}")
    else:
        print(key, "prefix" if ok else "NOPREFIX", f"{a}-{b} -> FOUND {c}")
