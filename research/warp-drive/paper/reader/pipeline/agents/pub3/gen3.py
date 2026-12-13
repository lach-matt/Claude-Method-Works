"""Fill, wrap and check the new texts; apply them to a scratch copy of the base (HEAD + P-D0); run the checks."""
import sys, re, os, shutil, subprocess
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vals3, blocks3
BASE = os.path.join(HERE, 'base'); WORK = os.path.join(HERE, 'work')
import json
OLDS = json.load(open(os.path.join(HERE, 'olds.json'), encoding='utf-8'))
W = 121
BAD_START = re.compile(r"^(\+ |- |\* |> |#|=|\|)")
LABEL = re.compile(r"^(    .*?)\s+(\{#eq:[a-z0-9\-]+\})$")
REF = re.compile(r"\[\[([a-z]+):([a-z0-9][a-z0-9_\-]*)\]\]")
def get_labels():
    sys.path.insert(0, BASE); cwd = os.getcwd(); os.chdir(BASE)
    import assemble as a
    n, l, p = a.number(a.load()); os.chdir(cwd); sys.path.remove(BASE)
    return l
LABELS = get_labels()
def meas(t):
    res = REF.sub(lambda m: LABELS.get(m.group(1) + ":" + m.group(2), m.group(0)) + " ", t)
    return max(len(t), len(res))
NB = "\u00a0"
def wrap_par(text):
    ind = len(text) - len(text.lstrip(" "))
    text = text.replace(" × 10", NB + "×" + NB + "10")
    return [" " * ind + x.replace(NB, " ") for x in wrap_par0(text.strip(), ind)]
def wrap_par0(text, ind=0):
    W = globals()['W'] - ind
    words = text.strip().split(" ")
    lines, cur = [], ""
    for i, w in enumerate(words):
        cand = (cur + " " + w) if cur else w
        if meas(cand) <= W:
            cur = cand; continue
        rest = " ".join(words[i:])
        if (BAD_START.match(rest) or rest.startswith("− ")) and " " in cur:
            head, last = cur.rsplit(" ", 1); lines.append(head); cur = last + " " + w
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
        if len(ln) > W: errs.append("%s: line %d has %d characters" % (where, i + 1, len(ln)))
        prev = lines[i - 1] if i else "x"
        if i and prev.strip() and BAD_START.match(ln):
            errs.append("%s: line %d starts with a marker: %s" % (where, i + 1, ln[:40]))
        if re.search(r"\{#([A-Za-z]+):[^}]*[A-Z]", ln): errs.append("%s: uppercase label" % where)
        if "<<" in ln or ">>" in ln: errs.append("%s: unfilled placeholder" % where)
    return errs
def run(eK, eP, NL):
    v = vals3.values(eK, eP, NL)
    errs, out = [], []
    files = {}
    for blk in blocks3.BLOCKS:
        f = blk['file']
        if f not in files: files[f] = open(os.path.join(BASE, f), encoding='utf-8').read().split('\n')
        L = files[f]
        old = OLDS[blk['key']].split('\n')
        n = len(old)
        hits = [i for i in range(len(L) - n + 1) if L[i:i + n] == old]
        if len(hits) != 1: errs.append("%s: old text occurs %d times" % (blk['key'], len(hits))); continue
        blk = dict(blk, a=hits[0] + 1, b=hits[0] + n)
        if blk.get('subs'):
            new = list(old); cnt = 0
            for a_, b_ in blk['subs']:
                b_ = fill(b_, v)
                cnt = sum(x.count(a_) for x in new)
                if cnt == 0: errs.append("%s: substitution %s not found" % (blk['key'], a_))
                new = [x.replace(a_, b_) for x in new]
        else:
            new = render(blk['new'], v)
        errs += checks(new, blk['key'])
        out.append(dict(blk, old=old, newl=new))
    # overlaps
    for f in files:
        spans = sorted((b['a'], b['b'], b['key']) for b in out if b['file'] == f)
        for (a1, b1, k1), (a2, b2, k2) in zip(spans, spans[1:]):
            if a2 <= b1: errs.append("overlap %s %s" % (k1, k2))
    if os.path.isdir(WORK): shutil.rmtree(WORK)
    shutil.copytree(BASE, WORK)
    for f, L0 in files.items():
        L = list(L0)
        for b in sorted([b for b in out if b['file'] == f], key=lambda b: -b['a']):
            L[b['a'] - 1:b['b']] = b['newl']
        open(os.path.join(WORK, f), 'w', encoding='utf-8').write('\n'.join(L))
    return v, errs, out
if __name__ == "__main__":
    v, errs, out = run(F("1.4589e-10"), F("1.459e-10"), 3683190611)
    print("\n".join(errs) or "no errors")
    for cmd in (["lint.py", "--chapters"], ["assemble.py", "--check"]):
        r = subprocess.run([sys.executable, "-I", cmd[0]] + cmd[1:], cwd=WORK, capture_output=True, text=True)
        print(cmd, r.stdout[-1500:], r.stderr[-1500:])
    code = ("import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); "
            "f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\\n'.join(f),assembled=True)))")
    r = subprocess.run([sys.executable, "-c", code], cwd=WORK, capture_output=True, text=True)
    print('paper check:', r.stdout[-3000:], r.stderr[-1500:])
