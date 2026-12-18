"""R-CX check 4: the house rules on a patch list, with negative controls.

For every entry of the list: 'old' occurs exactly once in the unpatched repository chapter (and, for a chapter the
merge first replaces by a whole-file copy, in that copy too); every new line has at most 120 characters; no new line
after the first starts with '|', '=', '-', '+', '*', '>', '#' or 'N.'; the new text passes the forbidden patterns of
the edition's guard (imported read-only from the paper directory); every [[kind:key]] it cites is defined in the
merged chapters; and a replacement at a line start ends at a line end, so no line is joined to its neighbour.
Then each rule is shown to fire on a planted copy (negative controls).
Usage: python3 check_patches.py LIST.json [MERGED_CHAPTER_DIR]
"""
import json, os, re, sys, copy, importlib.util
sys.dont_write_bytecode = True   # importing the guard must never write a cache beside it in the repository
S = '/tmp/claude-0/s/973586964190/scratchpad'
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
WHOLE = [S + '/pubaudit/front-c', S + '/pubaudit/ref-r']
spec = importlib.util.spec_from_file_location('lint_ro', P + '/lint.py')
lint = importlib.util.module_from_spec(spec); spec.loader.exec_module(lint)
BAD = re.compile(r'^(\||=|-|\+|\*|>|#|\d+\.)')
REF = re.compile(r'\[\[(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):([a-z0-9][a-z0-9\-]*)\]\]')

def defined_labels(d):
    labs = set()
    for f in os.listdir(d):
        if f.endswith('.md'):
            labs |= {m.group(1) + ':' + m.group(2) for m in lint.DEF_RX.finditer(open(os.path.join(d, f)).read())}
    return labs

def problems(entries, labels):
    out = []
    for p in entries:
        f = os.path.basename(p['file'])
        srcs = [os.path.join(P, 'chapters', f)] + [os.path.join(w, f) for w in WHOLE if os.path.exists(os.path.join(w, f))]
        for src in srcs:
            n = open(src, encoding='utf-8').read().count(p['old'])
            if n != 1:
                out.append((p['id'], 'old occurs %d times in %s' % (n, src)))
        t = open(srcs[-1], encoding='utf-8').read()
        i = t.find(p['old'])
        if i >= 0:
            # a replacement that starts (ends) a line must start (end) one again, and not with a space
            starts_line = i == 0 or t[i - 1] == '\n'
            ends_line = i + len(p['old']) == len(t) or t[i + len(p['old'])] == '\n'
            if starts_line and p['new'][:1] in (' ', '\n'):
                out.append((p['id'], 'new text opens a line with a space or a blank line'))
            if ends_line and p['new'][-1:] in (' ', '\n') and p['old'][-1:] not in (' ', '\n'):
                out.append((p['id'], 'new text ends a line with a space or newline'))
        nl = p['new'].split('\n')
        for k, l in enumerate(nl):
            if len(l) > 120:
                out.append((p['id'], 'new line %d has %d characters' % (k, len(l))))
            if k > 0 and BAD.match(l):
                out.append((p['id'], 'new line %d starts with a marker: %r' % (k, l[:20])))
            for rx, why in lint.RX:
                if rx.search(lint.URL.sub('', l)):
                    out.append((p['id'], 'guard: %s on line %d' % (why, k)))
        for m in REF.finditer(p['new']):
            if m.group(1) + ':' + m.group(2) not in labels:
                out.append((p['id'], 'undefined label ' + m.group(0)))
    return out

if __name__ == '__main__':
    lst = json.load(open(sys.argv[1]))
    merged = sys.argv[2] if len(sys.argv) > 2 else S + '/fullread/R-CX/base'
    labels = defined_labels(merged)
    fails = 0
    pr = problems(lst, labels)
    for x in pr:
        print('PROBLEM', *x)
    print(('PASS' if not pr else 'FAIL') + ' %d entries, house rules' % len(lst)); fails += bool(pr)
    # negative controls: each must produce at least one problem
    def planted(mut):
        l2 = copy.deepcopy(lst); mut(l2); return problems(l2, labels)
    ctrls = {
        'a line of 121 characters': lambda l: l[0].__setitem__('new', l[0]['new'] + '\n' + 'x' * 121),
        'a wrapped line starting with "="': lambda l: l[0].__setitem__('new', l[0]['new'] + '\n= 2'),
        'a wrapped line starting with "3."': lambda l: l[0].__setitem__('new', l[0]['new'] + '\n3. and so on'),
        'a file name': lambda l: l[0].__setitem__('new', l[0]['new'].replace('Gronwall', 'Gronwall (see notes.md)')),
        'a program word': lambda l: l[0].__setitem__('new', l[0]['new'].replace('Gronwall', 'Gronwall, checked by a script,')),
        'an undefined label': lambda l: l[0].__setitem__('new', l[0]['new'].replace('[[lem:class-volterra]]', '[[lem:class-nonesuch]]')),
        'an old string that does not occur': lambda l: l[1].__setitem__('old', l[1]['old'] + ' and more'),
        'an old string that occurs twice': lambda l: l[1].__setitem__('old', 'the'),
    }
    for name, mut in ctrls.items():
        ok = bool(planted(mut))
        print(('PASS' if ok else 'FAIL') + ' negative control fires: ' + name); fails += not ok
    print('%d checks failed' % fails)
    sys.exit(1 if fails else 0)
