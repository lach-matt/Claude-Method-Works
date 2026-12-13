import os, re, sys, importlib.util
SP = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(SP), "padm-src3", "research/warp-drive/paper/reader/chapters")
DST = os.path.join(os.path.dirname(SP), "padm", "chapters")
spec = importlib.util.spec_from_file_location("texts", os.path.join(SP, "texts.py"))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
src_lines = {}
def lines(f):
    if f not in src_lines:
        src_lines[f] = open(os.path.join(SRC, f), encoding="utf-8").read().split("\n")
    return src_lines[f]
olds = {}
bad = 0
for key, f, a, b, pre, new, title in T.ITEMS:
    L = lines(f)
    old = "\n".join(L[a-1:b])
    if not old.startswith(pre):
        print("PREFIX MISMATCH", key, repr(old[:80])); bad += 1
    full = "\n".join(L)
    c = full.count(old)
    if c != 1:
        print("OLD NOT UNIQUE", key, c); bad += 1
    olds[key] = old
# apply to destination copies (fresh from SRC)
by_file = {}
for key, f, a, b, pre, new, title in T.ITEMS:
    by_file.setdefault(f, []).append((key, new))
for f, reps in by_file.items():
    text = open(os.path.join(DST, f), encoding="utf-8").read()
    for key, new in reps:
        old = olds[key]
        if text.count(old) != 1:
            print("APPLY: old not unique after earlier edits", key, text.count(old)); bad += 1
        text = text.replace(old, new, 1)
    open(os.path.join(DST, f), "w", encoding="utf-8").write(text)
# width check of new texts, with labels resolved to long names
def resolved(s):
    s = re.sub(r"\{#[a-z]+:[a-z0-9\-]+\}", "", s)
    s = re.sub(r"\[\[eq:[a-z0-9\-]+\]\]", "(49.999)", s)
    s = re.sub(r"\[\[ch:[a-z0-9\-]+\]\]", "Chapter 49", s)
    s = re.sub(r"\[\[sec:[a-z0-9\-]+\]\]", "Section 49.999", s)
    s = re.sub(r"\[\[[a-z]+:[a-z0-9\-]+\]\]", "Proposition 49.999", s)
    return s
for key, f, a, b, pre, new, title in T.ITEMS:
    for i, ln in enumerate(new.split("\n")):
        if len(ln) > 121: print("WIDTH src", key, i, len(ln)); bad += 1
        if len(resolved(ln)) > 121: print("WIDTH resolved", key, i, len(resolved(ln)), ln[:60]); bad += 1
        if i > 0 and re.match(r"(\+ |- |\* |> |#|=|\|)", ln): print("BAD START", key, i, ln[:40]); bad += 1
        if "\\" in ln: print("BACKSLASH", key, i); bad += 1
print("items", len(T.ITEMS), "problems", bad)
import json
json.dump(olds, open(os.path.join(SP, "olds.json"), "w"), ensure_ascii=False, indent=0)
