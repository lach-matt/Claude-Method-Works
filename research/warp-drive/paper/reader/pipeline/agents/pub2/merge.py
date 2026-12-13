#!/usr/bin/env python3
"""Scratch merge of P-UB1's texts and P-UB2's main set on a git archive of HEAD; run lint and assemble there.
Usage (from mkproof): merge.merge(my_blocks) -> (report dict, labels map)."""
import os, re, sys, shutil, subprocess, importlib
REPO = "/home/user/Claude-Method-Works"
READER_REL = "research/warp-drive/paper/reader"
HERE = os.path.dirname(os.path.abspath(__file__))
PUB1 = os.path.join(REPO, READER_REL, "proofs/P-UB1.md")

def pub1_blocks():
    L = open(PUB1, encoding="utf-8").read().split("\n")
    out, i = [], 0
    hd = re.compile(r"^### (T\d+)\. .*, ([0-9a-z\-]+\.md) lines (\d+)–(\d+)$")
    while i < len(L):
        m = hd.match(L[i])
        if not m:
            i += 1; continue
        key, f = m.group(1), "chapters/" + m.group(2)
        j = L.index("```old", i); k = L.index("```", j + 1)
        old = L[j + 1:k]
        j2 = L.index("```new", k); k2 = j2 + 1
        while L[k2] != "```": k2 += 1
        new = L[j2 + 1:k2]
        out.append(dict(key=key, file=f, old=old, new=new))
        i = k2 + 1
    return out

def locate(lines, old):
    n = len(old); hits = [i for i in range(len(lines) - n + 1) if lines[i:i + n] == old]
    return hits

def merge(mine, tag="merge", ref="HEAD"):
    d = os.path.join(HERE, "scratch-" + tag)
    if os.path.isdir(d): shutil.rmtree(d)
    os.makedirs(d)
    a = subprocess.run("git -C %s archive %s %s | tar -x -C %s" % (REPO, ref, READER_REL, d), shell=True)
    assert a.returncode == 0
    root = os.path.join(d, READER_REL)
    head = subprocess.run(["git", "-C", REPO, "rev-parse", "--short", ref], capture_output=True, text=True).stdout.strip()
    blocks = pub1_blocks() + mine
    errs, by_file = [], {}
    for b in blocks:
        p = os.path.join(root, b['file'])
        L = open(p, encoding="utf-8").read().split("\n")
        h = locate(L, b['old'])
        if len(h) != 1: errs.append("%s: old text found %d times in %s" % (b['key'], len(h), b['file'])); continue
        by_file.setdefault(b['file'], []).append((h[0], h[0] + len(b['old']), b['new'], b['key']))
    for f, es in by_file.items():
        es.sort()
        for x, y in zip(es, es[1:]):
            if y[0] < x[1]: errs.append("overlap %s %s in %s" % (x[3], y[3], f))
        p = os.path.join(root, f); L = open(p, encoding="utf-8").read().split("\n")
        for s0, e0, new, key in sorted(es, reverse=True):
            L[s0:e0] = new
        open(p, "w", encoding="utf-8").write("\n".join(L))
    def run(*cmd):
        r = subprocess.run([sys.executable, "-I"] + list(cmd), cwd=root, capture_output=True, text=True)
        return (r.stdout + r.stderr).strip()
    rep = dict(head=head, n_pub1=len(pub1_blocks()), n_mine=len(mine), errs=errs)
    rep['lint_chapters'] = run("lint.py", "--chapters").split("\n")[-1]
    rep['assemble_check'] = run("assemble.py", "--check").split("\n")[-1]
    rep['assemble'] = run("assemble.py").split("\n")[-1]
    lp = run("lint.py", "--paper").split("\n")
    rep['lint_paper'] = lp[-1]; rep['lint_paper_hits'] = [x for x in lp[:-1] if x.strip()][:40]
    sys.path.insert(0, root)
    if "assemble" in sys.modules: del sys.modules["assemble"]
    import assemble
    numbered, labels, _ = assemble.number(assemble.load())
    sys.path.remove(root)
    return rep, labels, root
