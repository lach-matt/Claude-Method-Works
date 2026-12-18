# Second reader, batch I (adapted from batch A's script): check a unit's patch list and apply it to a temporary copy of the paper.
#
#   python3 r2a_patchcheck.py NAME PATCHES.json [PATCHES.json ...]
#
# For each patch: the file (a leading "chapters/" is accepted), the old text occurs exactly once in the original
# file and exactly once when the patch is applied in list order; every line of the patched file that the patch
# changed is at most 120 characters; every [[kind:key]] in the new text is defined by a {#kind:key} in the chapters
# (or exported by the outline); the new text matches none of the guard's forbidden patterns. Then the patches are
# applied to a copy (chapters, assemble.py, lint.py, OUTLINE.md, STYLE.md) under R2-I/tmp/NAME, and the copy's own
# assemble.py --check and lint.py --chapters are run there and compared with the same runs on an unpatched copy.
# Never touches the paper itself.
import json, os, re, shutil, subprocess, sys, importlib.util

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
TMP = '/tmp/claude-0/s/973586964190/scratchpad/fullread/R2-I/tmp'
COPY = ['assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md']


def make_copy(dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(dst)
    shutil.copytree(os.path.join(P, 'chapters'), os.path.join(dst, 'chapters'))
    for f in COPY:
        if os.path.exists(os.path.join(P, f)):
            shutil.copy2(os.path.join(P, f), dst)


def run_tools(d):
    out = {}
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    for args in (['assemble.py', '--check'], ['lint.py', '--chapters']):
        r = subprocess.run([sys.executable, '-I', os.path.join(d, args[0]), args[1]], cwd=d, env=env,
                           capture_output=True, text=True, timeout=900)
        out[' '.join(args)] = (r.returncode, r.stdout.strip().split('\n'))
    return out


def main():
    name, files = sys.argv[1], sys.argv[2:]
    patches = []
    for f in files:
        patches += json.load(open(f, encoding='utf-8'))
    spec = importlib.util.spec_from_file_location('lintmod', os.path.join(P, 'lint.py'))
    lint = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lint)
    chap = os.path.join(P, 'chapters')
    alltext = ''.join(open(os.path.join(chap, f), encoding='utf-8').read() for f in sorted(os.listdir(chap))
                      if f.endswith('.md'))
    defs = {m.group(1) + ':' + m.group(2) for m in lint.DEF_RX.finditer(alltext)}
    op = os.path.join(P, 'OUTLINE.md')
    if os.path.exists(op):
        defs |= {m.group(1) + ':' + m.group(2) for m in lint.DEF_RX.finditer(open(op, encoding='utf-8').read())}
    orig, cur = {}, {}
    bad = 0
    for p in patches:
        fn = p['file'][len('chapters/'):] if p['file'].startswith('chapters/') else p['file']
        if fn not in orig:
            orig[fn] = open(os.path.join(chap, fn), encoding='utf-8').read()
            cur[fn] = orig[fn]
        n0 = orig[fn].count(p['old'])
        n1 = cur[fn].count(p['old'])
        if n1 == 1:
            i = cur[fn].index(p['old'])
            cur[fn] = cur[fn][:i] + p['new'] + cur[fn][i + len(p['old']):]
        refs = ['%s:%s' % m.groups() for m in lint.REF_RX.finditer(p['new']) if m.group(1) != 'C']
        unres = [r for r in refs if r not in defs]
        hits = sorted({why for rx, why in lint.RX for ln in p['new'].split('\n') if rx.search(lint.URL.sub('', ln))})
        ok = n0 == 1 and n1 == 1 and not unres and not hits
        bad += not ok
        print('%-12s %-26s occ_orig=%d occ_at_apply=%d labels=%s unresolved=%s guard=%s  %s'
              % (p['id'], fn, n0, n1, len(refs), unres, hits, 'OK' if ok else 'BAD'))
    for fn in cur:
        old_lines = set(orig[fn].split('\n'))
        changed = [ln for ln in cur[fn].split('\n') if ln not in old_lines]
        long = [(len(ln), ln[:60]) for ln in changed if len(ln) > 120]
        bad += bool(long)
        print('%s: %d changed line(s), longest %d, over 120: %s'
              % (fn, len(changed), max([len(x) for x in changed] or [0]), long))
        for ln in changed:
            print('    | ' + ln)
    base, pat = os.path.join(TMP, 'base'), os.path.join(TMP, name)
    make_copy(base)
    make_copy(pat)
    for fn in cur:
        open(os.path.join(pat, 'chapters', fn), 'w', encoding='utf-8').write(cur[fn])
    rb, rp = run_tools(base), run_tools(pat)
    for k in rb:
        print('%s: unpatched exit %d, last line: %s' % (k, rb[k][0], rb[k][1][-1]))
        print('%s: patched   exit %d, last line: %s' % (k, rp[k][0], rp[k][1][-1]))
        new = [x for x in rp[k][1] if x not in set(rb[k][1])]
        gone = [x for x in rb[k][1] if x not in set(rp[k][1])]
        print('    lines only in patched run: %s' % new)
        print('    lines only in unpatched run: %s' % gone)
        bad += bool([x for x in new if 'PROBLEM' in x or '[' in x])
    print('%s: %d patch(es), %s' % (name, len(patches), 'ALL OK' if not bad else '%d problem(s)' % bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
