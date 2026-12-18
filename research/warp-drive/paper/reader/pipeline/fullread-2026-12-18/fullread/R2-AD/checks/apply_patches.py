# Second reader, batch AD: validate a unit's patch file and apply it to a temporary copy of the reader's edition.
# Run: python3 apply_patches.py PATCHES.json [PATCHES.json ...]
# For each patch: the old text occurs exactly once in its file; every line of the new text, and every full line of the
# patched file around it, is at most 120 characters; the new text passes the edition's forbidden-pattern scan; every
# [[label]] in the new text is defined in some chapter. Then all patches of all files given are applied to a copy of
# chapters/ (with OUTLINE.md, STYLE.md and the two tools) and the edition's own assemble --check and lint --chapters run
# on the copy, and on an unpatched copy for comparison. Nothing is written under the edition's directory.
import json, os, re, shutil, subprocess, sys, tempfile

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
DEF_RX = re.compile(r"\{#(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):([a-z0-9][a-z0-9_\-]*)\}")
REF_RX = re.compile(r"\[\[(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part|C):([a-z0-9][a-z0-9_\-]*)\]\]")


def make_copy(root):
    os.makedirs(os.path.join(root, 'chapters'))
    for f in os.listdir(os.path.join(P, 'chapters')):
        if f.endswith('.md'):
            shutil.copy2(os.path.join(P, 'chapters', f), os.path.join(root, 'chapters', f))
    for f in ('OUTLINE.md', 'STYLE.md', 'assemble.py', 'lint.py'):
        shutil.copy2(os.path.join(P, f), os.path.join(root, f))


def run_tools(root, tag):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    for args in (['assemble.py', '--check'], ['lint.py', '--chapters']):
        p = subprocess.run([sys.executable, '-I', os.path.join(root, args[0])] + args[1:], cwd=root, env=env,
                           capture_output=True, text=True)
        out = (p.stdout + p.stderr).strip().split('\n')
        print('  [%s] %s -> exit %d; %s' % (tag, ' '.join(args), p.returncode, out[-1]))
        for ln in out[:-1]:
            print('      ', ln)


def main(paths):
    patches = []
    for pth in paths:
        patches += json.load(open(pth, encoding='utf-8'))
    defs = set()
    for f in os.listdir(os.path.join(P, 'chapters')):
        if f.endswith('.md'):
            defs |= {m.group(1) + ':' + m.group(2) for m in DEF_RX.finditer(open(os.path.join(P, 'chapters', f),
                                                                                    encoding='utf-8').read())}
    sys.path.insert(0, P)
    import lint  # the edition's own forbidden-pattern scan (read only)
    ok = True
    texts = {}
    for p in patches:
        fn = os.path.join(P, p['file'])
        txt = texts.setdefault(p['file'], open(fn, encoding='utf-8').read())
        c = open(fn, encoding='utf-8').read().count(p['old'])
        i = txt.find(p['old'])
        s = txt.rfind('\n', 0, i) + 1
        e = txt.find('\n', i + len(p['old']))
        full = txt[s:i] + p['new'] + txt[i + len(p['old']):e]
        lens = [len(x) for x in full.split('\n')]
        newl = max(len(x) for x in p['new'].split('\n'))
        hits = lint.scan_text('patch', full, assembled=False)
        refs = [m.group(1) + ':' + m.group(2) for m in REF_RX.finditer(p['new'])]
        bad = [x for x in refs if x not in defs]
        good = c == 1 and max(lens) <= 120 and not hits and not bad
        ok = ok and good
        print('%-14s %-32s once:%s  max new line %d, max patched line %d  lint hits %d  refs %s  -> %s'
              % (p['id'], p['file'], c, newl, max(lens), len(hits), refs or '-', 'OK' if good else 'FAIL'))
        for h in hits:
            print('      lint:', h)
        txt2 = txt.replace(p['old'], p['new'], 1)
        texts[p['file']] = txt2
    tmp = tempfile.mkdtemp(prefix='r2ad-', dir='/tmp/claude-0/s/973586964190/scratchpad/fullread/R2-AD')
    base, pat = os.path.join(tmp, 'base'), os.path.join(tmp, 'patched')
    make_copy(base); make_copy(pat)
    for fname, t in texts.items():
        open(os.path.join(pat, fname), 'w', encoding='utf-8').write(t)
    run_tools(base, 'unpatched copy')
    run_tools(pat, 'patched copy')
    for fname in texts:
        d = subprocess.run(['diff', os.path.join(base, fname), os.path.join(pat, fname)], capture_output=True,
                           text=True).stdout
        print('  diff', fname, ':', d.count('\n< '), 'line(s) out,', d.count('\n> ') + d.startswith('> '), 'in')
    shutil.rmtree(tmp)
    print('all patches valid:', ok)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
