#!/usr/bin/env python3
"""Scratch merge HEAD + P-UB1 + P-UB2 + P-TR (reviewer's own script, R2-P-TR)."""
import re, sys, os, shutil

S = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(S, "tree/research/warp-drive/paper/reader")
OUT = os.path.join(S, "merged")
REPO = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"


def fenced_blocks(path, start=None, stop=None):
    """Parse '### <id>. ..., <file> lines a–b' headings with ```old / ```new fences."""
    lines = open(path, encoding="utf-8").read().split("\n")
    blocks, cur, i = [], None, 0
    hx = re.compile(r"^### ([A-Z][0-9a-z]*)\. .*?, ([0-9a-z\-]+\.md) lines")
    while i < len(lines):
        ln = lines[i]
        if start is not None and i + 1 < start:
            i += 1; continue
        if stop is not None and i + 1 > stop:
            break
        m = hx.match(ln)
        if m:
            cur = {"id": m.group(1), "file": m.group(2), "line": i + 1}
            blocks.append(cur)
        if ln in ("```old", "```new"):
            kind = ln[3:]
            j = i + 1
            body = []
            while lines[j] != "```":
                body.append(lines[j]); j += 1
            cur[kind] = body
            i = j + 1
            continue
        i += 1
    return blocks


def occurrences(text_lines, old):
    n = len(old)
    return [k for k in range(len(text_lines) - n + 1) if text_lines[k:k + n] == old]


def apply(files, f, old, new, tag, log):
    tl = files[f]
    occ = occurrences(tl, old)
    log.append("%s %s: old occurs %d time(s)%s" % (tag, f, len(occ), (" at line %d" % (occ[0] + 1)) if occ else ""))
    if len(occ) != 1:
        raise SystemExit("FAIL " + log[-1])
    k = occ[0]
    files[f] = tl[:k] + new + tl[k + len(old):]
    return k + 1


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(SRC, OUT)
    chd = os.path.join(OUT, "chapters")
    files = {f: open(os.path.join(chd, f), encoding="utf-8").read().split("\n") for f in os.listdir(chd)
             if f.endswith(".md")}
    log = []
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    ub1 = fenced_blocks(os.path.join(SRC, "proofs/P-UB1.md"))
    ub2 = fenced_blocks(os.path.join(SRC, "proofs/P-UB2.md"), start=246, stop=1666)
    # check every old text against HEAD first
    head = {f: list(v) for f, v in files.items()}
    for b in ub1 + ub2:
        occ = occurrences(head[b["file"]], b["old"])
        log.append("HEAD-check %s %s: %d" % (b["id"], b["file"], len(occ)))
        if len(occ) != 1:
            raise SystemExit("FAIL " + log[-1])
    for b in ub1:
        apply(files, b["file"], b["old"], b["new"], "UB1-" + b["id"], log)
    for b in ub2:
        apply(files, b["file"], b["old"], b["new"], "UB2-" + b["id"], log)
    log.append("UB1 blocks %d, UB2 blocks %d" % (len(ub1), len(ub2)))
    with open(os.path.join(S, "ub_merged_71.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(files["71-explicit-constants.md"]))
    if stage != "ub":
        tr = open(os.path.join(SRC, "proofs/P-TR.md"), encoding="utf-8").read().split("\n")
        L = lambda a, b: tr[a - 1:b]
        C71, C3, C90, C33 = ("71-explicit-constants.md", "03-theorems.md", "90-scope.md",
                             "33-s14-constraint-damping.md")
        # items 3, 8 must occur once at HEAD as well
        for tag, f, o in [("TR-3", C71, L(739, 740)), ("TR-8", C71, L(810, 810)), ("TR-5", C3, L(767, 767)),
                          ("TR-6", C90, L(779, 779)), ("TR-7", C33, L(793, 795))]:
            occ = occurrences(head[f], o)
            log.append("HEAD-check %s: %d" % (tag, len(occ)))
            if len(occ) != 1:
                raise SystemExit("FAIL " + log[-1])
        items = [("TR-2", C71, L(725, 725), L(729, 734)),
                 ("TR-3", C71, L(739, 740), L(744, 750)),
                 ("TR-4", C71, L(755, 756), L(760, 763)),
                 ("TR-5", C3, L(767, 767), L(771, 774)),
                 ("TR-6", C90, L(779, 779), L(783, 788)),
                 ("TR-7", C33, L(793, 795), L(799, 805)),
                 ("TR-8", C71, L(810, 810), L(814, 815))]
        for tag, f, o, n in items:
            apply(files, f, o, n, tag, log)
        # item 1: insert lines 1-696 before the heading of sec:ec-linear, one blank before and after
        sec = L(1, 696)
        assert sec[-1].strip() != "" and tr[696] == "" and tr[697].startswith("### Placement")
        tl = files[C71]
        hk = [k for k, ln in enumerate(tl) if ln.endswith("{#sec:ec-linear}")]
        assert len(hk) == 1, hk
        k = hk[0]
        log.append("TR-1: sec:ec-linear heading at line %d: %r; preceding: %r" % (k + 1, tl[k], tl[k - 2:k]))
        # tl[k-1] should be blank
        assert tl[k - 1] == ""
        files[C71] = tl[:k] + sec + [""] + tl[k:]
    for f, v in files.items():
        with open(os.path.join(chd, f), "w", encoding="utf-8") as fh:
            fh.write("\n".join(v))
    print("\n".join(log))


main()
