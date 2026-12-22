# Second reader, batch D: check a unit's patch lists and apply them to a temporary copy of the paper.
#
#   python3 -I r2d_patchcheck.py NAME PATCHES.json [PATCHES.json ...]
#
# For each patch, in list order: the file (a leading "chapters/" is accepted); the old text occurs exactly once in the
# original file and exactly once in the file as patched so far; every line of the patched file touched by the patch is
# at most 120 characters (whole lines, not only the new string); every [[kind:key]] in the new text is defined by a
# {#kind:key} somewhere in the chapters; the new text contains no backtick, no ".py", ".md", ".json", ".tsv" file
# name and no "def "/"import " code.  Then the patches are applied to a copy of chapters/, assemble.py, lint.py,
# OUTLINE.md and STYLE.md under R2-D/tmp/NAME, and the copy's own "assemble.py --check" and "lint.py --chapters" are
# run there, beside the same runs on an unpatched copy.  The paper itself is never written.
import json, os, re, shutil, subprocess, sys

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
TMP = '/tmp/claude-0/s/973586964190/scratchpad/fullread/R2-D/tmp'
COPY = ['assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md']
REF = re.compile(r'\[\[([a-zA-Z]+):([a-z0-9][a-z0-9_\-]*)\]\]')
DEF = re.compile(r'\{#([a-z]+):([a-z0-9\-]+)\}')
BAD = [re.compile(r'`'), re.compile(r'\b[\w\-]+\.(py|md|json|tsv|txt)\b'), re.compile(r'\b(def|import) \w')]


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
                           capture_output=True, text=True, timeout=1200)
        out[' '.join(args)] = (r.returncode, (r.stdout + r.stderr).strip().split('\n'))
    return out


def main():
    name, files = sys.argv[1], sys.argv[2:]
    patches = []
    for f in files:
        patches += json.load(open(f, encoding='utf-8'))
    chap = os.path.join(P, 'chapters')
    alltext = ''.join(open(os.path.join(chap, f), encoding='utf-8').read() for f in sorted(os.listdir(chap))
                      if f.endswith('.md'))
    defs = {m.group(1) + ':' + m.group(2) for m in DEF.finditer(alltext)}
    orig, cur = {}, {}
    bad = 0
    for p in patches:
        fn = p['file'][len('chapters/'):] if p['file'].startswith('chapters/') else p['file']
        if fn not in orig:
            orig[fn] = open(os.path.join(chap, fn), encoding='utf-8').read()
            cur[fn] = orig[fn]
        n0, n1 = orig[fn].count(p['old']), cur[fn].count(p['old'])
        t = cur[fn]
        long = []
        if n1 == 1:
            i = t.index(p['old'])
            a = t.rfind('\n', 0, i) + 1
            j = i + len(p['old'])
            b = t.find('\n', j)
            b = len(t) if b < 0 else b
            seg = t[a:i] + p['new'] + t[j:b]
            long = [len(x) for x in seg.split('\n') if len(x) > 120]
            cur[fn] = t[:i] + p['new'] + t[j:]
        refs = [m.group(1) + ':' + m.group(2) for m in REF.finditer(p['new'])]
        unres = [r for r in refs if r not in defs]
        badtxt = [rx.pattern for rx in BAD if rx.search(p['new'])]
        ok = n0 == 1 and n1 == 1 and not long and not unres and not badtxt
        bad += not ok
        print(f"{p.get('id', '?'):12} {fn:24} occ(orig)={n0} occ(seq)={n1} long={long} refs={refs} "
              f"unresolved={unres} forbidden={badtxt} {'OK' if ok else 'BAD'}")
    print(f'{len(patches)} patches, {bad} bad')
    base = os.path.join(TMP, name + '-base')
    work = os.path.join(TMP, name)
    make_copy(base)
    make_copy(work)
    for fn, t in cur.items():
        open(os.path.join(work, 'chapters', fn), 'w', encoding='utf-8').write(t)
    rb, rw = run_tools(base), run_tools(work)
    for k in rb:
        print(f'--- {k}: unpatched exit {rb[k][0]}, patched exit {rw[k][0]}')
        sb, sw = set(rb[k][1]), set(rw[k][1])
        for x in rw[k][1][-6:]:
            print('   patched:', x[:200])
        new = [x for x in rw[k][1] if x not in sb]
        gone = [x for x in rb[k][1] if x not in sw]
        print(f'   lines only in the patched run: {len(new)}; only in the unpatched run: {len(gone)}')
        for x in new[:20]:
            print('   + ', x[:200])
        for x in gone[:20]:
            print('   - ', x[:200])
    shutil.rmtree(base)
    print('patched copy kept at', work)
    sys.exit(1 if bad else 0)


main()
