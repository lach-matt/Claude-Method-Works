#!/usr/bin/env python3
"""Fill, wrap and check the new texts; extract the old texts; apply to scratch copies; write the markdown blocks.
Usage: python3 gen.py EPSK EPSP NBAR [KB0 JSTAR LSTAR] [--set main|fallback] [--out FILE]"""
import sys, re, os, shutil, subprocess, importlib
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vals
READER = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
W = 121
BAD_START = re.compile(r"^(\+ |- |\* |> |#|=|\|)")
LABEL = re.compile(r"^(    .*?)\s+(\{#eq:[a-z0-9\-]+\})$")

REF = re.compile(r"\[\[([a-z]+):([a-z0-9][a-z0-9_\-]*)\]\]")
LABELS = {}
LAST_BLOCKS = []
def meas(t):
    """Width of a line before and after the labels resolve (one character of margin per label)."""
    if not LABELS: return len(t)
    res = REF.sub(lambda m: LABELS.get(m.group(1) + ":" + m.group(2), m.group(0)) + " ", t)
    return max(len(t), len(res))

def wrap_par(text):
    ind = len(text) - len(text.lstrip(" "))
    if ind:
        return [" " * ind + x for x in wrap_par_(text[ind:], W - ind)]
    return wrap_par_(text, W)

def wrap_par_(text, W):
    words = text.split(" ")
    lines, cur = [], ""
    for i, w in enumerate(words):
        cand = (cur + " " + w) if cur else w
        if meas(cand) <= W:
            cur = cand
            continue
        # break before w; avoid a line starting with a markdown marker
        rest = " ".join(words[i:])
        if (BAD_START.match(rest) or rest.startswith("− ")) and " " in cur:
            # move the last word of cur down
            head, last = cur.rsplit(" ", 1)
            lines.append(head); cur = last + " " + w
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines

def fill(t, v):
    def rep(m):
        k = m.group(1)
        if k not in v or v[k] is None: raise KeyError(k)
        return str(v[k])
    return re.sub(r"<<([A-Za-z0-9_]+)>>", rep, t)

def render(tmpl, v):
    out = []
    for ln in fill(tmpl.strip("\n"), v).split("\n"):
        if ln.startswith("    "):
            m = LABEL.match(ln)
            if m:
                body, lab = m.group(1).rstrip(), m.group(2)
                pad = max(4, 105 - len(body) - len(lab))
                if len(body) + pad + len(lab) > W: pad = max(1, W - len(body) - len(lab))
                while pad > 1 and meas(body + " " * pad + lab) > W: pad -= 1
                ln = body + " " * pad + lab
            out.append(ln)
        elif not ln.strip():
            out.append("")
        else:
            out.extend(wrap_par(ln))
    return out

def checks(lines, where):
    errs = []
    for i, ln in enumerate(lines):
        if meas(ln) > W: errs.append("%s: line %d has %d characters (resolved)" % (where, i + 1, meas(ln)))
        prev = lines[i - 1] if i else "x"
        if i and prev.strip() and BAD_START.match(ln) and not ln.startswith("#"):
            errs.append("%s: line %d starts with a marker: %s" % (where, i + 1, ln[:40]))
        if re.search(r"\{#([A-Za-z]+):[^}]*[A-Z]", ln): errs.append("%s: uppercase label" % where)
        if "<<" in ln or ">>" in ln: errs.append("%s: unfilled placeholder" % where)
    return errs

def old_text(f, a, b):
    L = open(os.path.join(READER, f), encoding="utf-8").read().split("\n")
    return L[a - 1:b]

def occurs_once(f, old):
    L = open(os.path.join(READER, f), encoding="utf-8").read().split("\n")
    n = len(old); hits = [i for i in range(len(L) - n + 1) if L[i:i + n] == old]
    return len(hits) == 1

def run(argv, labels=None):
    LABELS.clear()
    if labels: LABELS.update(labels)
    args = [a for a in argv if not a.startswith("--")]
    which = "main"
    if "--set" in argv: which = argv[argv.index("--set") + 1]; args.remove(which)
    out = argv[argv.index("--out") + 1] if "--out" in argv else os.path.join(HERE, "blocks-%s.md" % which)
    if out in args: args.remove(out)
    epsK, epsP, NL = F(args[0]), F(args[1]), int(args[2])
    kb0, Js, ls = (int(x) for x in args[3:6]) if len(args) >= 6 else (3, 15000015, 50)
    v = vals.values(epsK, epsP, NL, kb0, Js, ls)
    r = v['_r']
    v['62NL'] = vals.com(62 * NL)
    v['KB0P1'] = vals.com(kb0 + 1)
    v['DB0M'] = v['DB0'].split('·')[0]; v['U8M'] = v['U8'].split('·')[0]
    v['RESTD'] = vals.dec(int(v['DACC'].replace(",", "")) - int(v['ALC'].replace(",", "")), 3)
    mod = importlib.import_module("blocks_main" if which == "main" else "blocks_fallback")
    blocks = mod.MAIN if which == "main" else mod.FALLBACK
    extra = []
    if which != "main":
        import blocks_main
        skip = {"M1", "M2", "M3", "M4", "M5", "M12", "M26a", "M26b", "O1", "O2", "O3", "O4"}
        extra = [b for b in blocks_main.MAIN if b['key'] not in skip]
    errs, md = [], []
    scratch = os.path.join(HERE, "scratch-" + which)
    if os.path.isdir(scratch): shutil.rmtree(scratch)
    shutil.copytree(os.path.join(READER, "chapters"), os.path.join(scratch, "chapters"))
    for fn in ("lint.py", "OUTLINE.md"): shutil.copy(os.path.join(READER, fn), scratch)
    edits = {}
    LAST_BLOCKS.clear()
    for blk in blocks:
        old = old_text(blk['file'], blk['a'], blk['b'])
        if not occurs_once(blk['file'], old): errs.append("%s: old text not unique" % blk['key'])
        new = render(blk['new'], v)
        errs += checks(new, blk['key'])
        edits.setdefault(blk['file'], []).append((blk['a'], blk['b'], new))
        LAST_BLOCKS.append(dict(key=blk['key'], file=blk['file'], old=old, new=new))
        md.append("### %s. %s, %s lines %d–%d\n" % (blk['key'], blk['note'], blk['file'].split("/")[-1],
                                                     blk['a'], blk['b']))
        md.append("Old (%d lines):\n\n```old\n%s\n```\n" % (len(old), "\n".join(old)))
        md.append("New (%d lines):\n\n```new\n%s\n```\n" % (len(new), "\n".join(new)))
    for blk in extra:
        edits.setdefault(blk['file'], []).append((blk['a'], blk['b'], render(blk['new'], v)))
    for f, es in edits.items():
        spans = sorted((a, b) for a, b, _ in es)
        for (a1, b1), (a2, b2) in zip(spans, spans[1:]):
            if a2 <= b1: errs.append("%s: overlapping blocks at %d-%d and %d-%d" % (f, a1, b1, a2, b2))
        p = os.path.join(scratch, f); L = open(p, encoding="utf-8").read().split("\n")
        for a, b, new in sorted(es, key=lambda e: -e[0]):
            L[a - 1:b] = new
        open(p, "w", encoding="utf-8").write("\n".join(L))
    open(out, "w", encoding="utf-8").write("\n".join(md))
    lint = subprocess.run([sys.executable, "-I", os.path.join(scratch, "lint.py"), "--chapters"], cwd=scratch,
                          capture_output=True, text=True)
    return v, errs, lint.stdout, out

if __name__ == "__main__":
    v, errs, lint, out = run(sys.argv[1:])
    print("\n".join(errs) or "no errors")
    print(lint[-3000:])
    print("wrote", out)
