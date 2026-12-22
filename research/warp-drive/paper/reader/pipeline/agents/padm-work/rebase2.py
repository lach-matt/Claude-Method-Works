import importlib.util, os, sys
SP = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("texts", os.path.join(SP, "texts.py"))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
A = SP + "/../padm-src/research/warp-drive/paper/reader/chapters/"
B = SP + "/../padm-src2/research/warp-drive/paper/reader/chapters/"
for key, f, a, b, pre, new, title in T.ITEMS:
    old = "\n".join(open(A+f).read().split("\n")[a-1:b])
    ok = old.startswith(pre)
    cur = open(B+f).read(); c = cur.count(old)
    if c == 1:
        k = cur.index(old); na = cur[:k].count("\n")+1; nb = na+old.count("\n")
        print(key, "ok" if ok else "NOPREFIX", f"{a}-{b}", f"{na}-{nb}")
    else:
        print(key, "ok" if ok else "NOPREFIX", f"{a}-{b}", f"FOUND{c}")
