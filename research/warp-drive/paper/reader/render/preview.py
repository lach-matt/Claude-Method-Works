#!/usr/bin/env python3
"""preview.py -- the live preview of the reader's edition: chapters/*.md -> one HTML fragment per chapter.

    python3 render/preview.py OUT STATE [--now 2026-12-13T04:40Z]
    python3 render/preview.py --selftest

No PDF and no whole-paper render: each chapter is numbered and resolved exactly as assemble.py numbers PAPER.md
(its own number() is called on all chapters, so every label carries the number the PDF will print), escaped as
build_html.py escapes it, and passed to pandoc on its own, and only when its text changed (pandoc's output is cached
by the md5 of its input under STATE/pandoc/). Cross-references become links, and every label an anchor.

Every top-level block of a chapter is compared with the version last published (STATE/chapters.json): a block keeps
the time it last changed, a changed block keeps its previous text for 14 days, and a removed block leaves a marker for
14 days. OUT receives index.html (copied from preview.html beside this file), manifest.json, labels.json and
c/<key>.json; only files whose content changed are rewritten, and their published paths are printed as a JSON list
on the last line of stdout, so an update republishes only those. Reads chapters/ only; writes only OUT and STATE.
"""
import datetime, difflib, hashlib, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
READER = os.path.dirname(HERE)
sys.path.insert(0, READER)
import assemble  # noqa: E402

KEEP_DAYS = 14
A0, A1, RS, N0, N1 = '', '', '', '', ''   # private-use tokens, never in the source
LABEL_DEF = re.compile(r'\{#([a-z]+):([a-z0-9\-]+)\}')
RES_KINDS = 'Theorem|Lemma|Proposition|Corollary|Definition|Remark'


# ---- 1. anchors before numbering, numbers wrapped after it -----------------------------------------------------
def inject(lines):
    out = []
    for ln in lines:
        if assemble.PART_RX.match(ln) or assemble.APP_RX.match(ln) or assemble.CH_RX.match(ln) \
                or assemble.SUB_RX.match(ln) or assemble.SEC_RX.match(ln):
            m = re.search(r'\s*\{#([a-z]+):([a-z0-9\-]+)\}\s*$', ln)
            if m:   # inside the captured title, so the heading regexes still match
                ln = ln[:m.start()] + A0 + 'A' + m.group(1) + ':' + m.group(2) + A1 + ln[m.start():]
            out.append(ln)
            continue
        ln = assemble.RES_RX.sub(lambda mm: A0 + 'A' + mm.group(2) + ':' + mm.group(3) + A1 + mm.group(0), ln)
        # the label's leading blanks move behind the anchor, so EQ_RX still swallows them as before
        ln = re.sub(r'(\s*)(\{#eq:([a-z0-9\-]+)\}\s*)$', lambda mm: A0 + 'Aeq:' + mm.group(3) + A1 + mm.group(1)
                    + mm.group(2), ln)
        out.append(ln)
    return out


HEAD_NUM = re.compile(r'^(#{1,4} (?:Part |Appendix )?)([0-9A-Z]+(?:\.[0-9]+)*)(\.?\s)')


def wrap_numbers(raw, numbered):
    out = []
    for a, b in zip(raw, numbered):
        if a != b:
            if b.startswith('#'):
                b = HEAD_NUM.sub(lambda m: m.group(1) + N0 + m.group(2) + N1 + m.group(3), b, count=1)
            b = re.sub(A1 + r'(\*\*(?:' + RES_KINDS + r') )([0-9A-Z]+\.[0-9]+)(\*\*)',
                       lambda m: A1 + m.group(1) + N0 + m.group(2) + N1 + m.group(3), b)
            b = re.sub(r'(' + A0 + r'Aeq:[a-z0-9\-]+' + A1 + r'\s*)\(([0-9A-Z]+\.[0-9]+)\)\s*$',
                       lambda m: m.group(1) + '(' + N0 + m.group(2) + N1 + ')', b)
        out.append(b)
    return out


def resolve(lines, labels, bad):
    def ref(mm):
        kind, key = mm.group(1), mm.group(2)
        if kind == 'C':
            return 'Computation ' + key       # none is cited today; left unlinked
        k = kind + ':' + key
        if k not in labels:
            bad.append(k)
            return '[[%s]]' % k
        return A0 + 'R' + k + RS + labels[k] + A1
    return [assemble.REF_RX.sub(ref, ln) for ln in lines]


# ---- 2. the escape of build_html.py (kept identical; that file runs at import, so it is mirrored here) ----------
def escape(lines):
    def ind(s): return len(s) - len(s.lstrip(' '))
    code = [False] * len(lines)
    for i, l in enumerate(lines):
        if not l.strip() or ind(l) < 4:
            continue
        j = i - 1
        if j < 0 or not lines[j].strip() or code[j]:
            code[i] = True
    for i, l in enumerate(lines):
        if not l.strip():
            a = i - 1
            while a >= 0 and not lines[a].strip(): a -= 1
            b = i + 1
            while b < len(lines) and not lines[b].strip(): b += 1
            if a >= 0 and b < len(lines) and code[a] and code[b]:
                code[i] = True
    out, in_span = [], 0
    for i, l in enumerate(lines):
        if code[i]:
            out.append(l); continue
        res, k = [], 0
        if not in_span and re.match(r'^\s*\+ ', l):
            p = l.index('+'); res.append(l[:p] + '\\+'); k = p + 1
        while k < len(l):
            c = l[k]
            if c == '`':
                run = len(re.match(r'`+', l[k:]).group(0))
                if in_span == 0: in_span = run
                elif in_span == run: in_span = 0
                res.append('`' * run); k += run; continue
            if not in_span:
                if c in '_[':
                    res.append('\\' + c); k += 1; continue
                if c == '*' and 0 < k and (l[k-1] == '_' or (
                        k < len(l) - 1 and l[k-1].isalnum() and l[k+1].isalnum())):
                    res.append('\\*'); k += 1; continue
            res.append(c); k += 1
        out.append(''.join(res))
    return '\n'.join(out)


def pandoc(text, cache):
    h = hashlib.md5(text.encode()).hexdigest()
    p = os.path.join(cache, h + '.html')
    if os.path.exists(p):
        return open(p, encoding='utf-8').read(), False
    body = subprocess.run(['nice', '-n', '19', 'pandoc', '-f', 'gfm-raw_html-emoji-autolink_bare_uris-gfm_auto_identifiers', '-t', 'html5',
                           '--wrap=none'], input=text, capture_output=True, text=True, check=True).stdout
    open(p, 'w', encoding='utf-8').write(body)
    return body, True


def finish(body):
    body = re.sub(A0 + r'A([a-z]+):([a-z0-9\-]+)' + A1, r'<a id="\1-\2" class="anc"></a>', body)
    body = re.sub(A0 + r'R([a-z]+):([a-z0-9\-]+)' + RS + '(.*?)' + A1,
                  r'<a class="ref" href="#\1-\2" data-k="\1:\2">\3</a>', body)
    body = re.sub(N0 + '(.*?)' + N1, r'<span class="n">\1</span>', body)
    assert not re.search('[-]', body), 'a token survived pandoc'
    return body


# ---- 3. top-level blocks, compared with the last published version ----------------------------------------------
VOID = {'br', 'hr', 'img', 'wbr', 'col', 'input', 'meta', 'link', 'source'}
TAG = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>')


def blocks(body):
    out, depth, start = [], 0, None
    for m in TAG.finditer(body):
        close, name, selfc = m.group(1), m.group(2).lower(), m.group(3)
        if not close and depth == 0:
            start = m.start()
        if close:
            depth -= 1
        elif name not in VOID and not selfc:
            depth += 1
        if depth == 0 and start is not None:
            out.append(body[start:m.end()]); start = None
    assert depth == 0 and start is None, 'unbalanced fragment'
    return out


def norm(b):   # renumbering alone is not a change: numbers and reference texts are dropped
    b = re.sub(r'<span class="n">.*?</span>', '<span class="n"></span>', b)
    b = re.sub(r'(<a class="ref"[^>]*>).*?</a>', r'\1</a>', b)
    return hashlib.md5(b.encode()).hexdigest()[:16]


def compare(old, new_blocks, now, cutoff):
    """old: the chapter's last state or None. Returns (state entries, counts)."""
    newh = [norm(b) for b in new_blocks]
    if old is None:
        return [{'h': h, 't': None, 'b': b} for h, b in zip(newh, new_blocks)], {'added': 0, 'changed': 0, 'removed': 0}
    ob = [e for e in old if 'h' in e]
    keep_dels = {}   # deletion markers survive while fresh, after the block they followed
    last = None
    for e in old:
        if 'h' in e:
            last = e['h']
        elif e['t'] >= cutoff:
            keep_dels.setdefault(last, []).append(e)
    sm = difflib.SequenceMatcher(None, [e['h'] for e in ob], newh, autojunk=False)
    out, cnt = [], {'added': 0, 'changed': 0, 'removed': 0}
    def put_dels(h):
        out.extend(keep_dels.pop(h, []))
    put_dels(None)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            for k in range(i2 - i1):
                e = dict(ob[i1 + k]); e['b'] = new_blocks[j1 + k]
                if e.get('p') and (e['t'] or '') < cutoff:
                    e.pop('p')
                out.append(e); put_dels(e['h'])
            continue
        olds, news = ob[i1:i2], list(range(j1, j2))
        for k, j in enumerate(news):
            e = {'h': newh[j], 't': now, 'b': new_blocks[j]}
            if k < len(olds):
                e['p'] = olds[k]['b']; cnt['changed'] += 1
            else:
                cnt['added'] += 1
            out.append(e)
        for o in olds[len(news):]:
            out.append({'t': now, 'del': o['b']}); cnt['removed'] += 1
        for o in olds:
            put_dels(o['h'])
    for v in keep_dels.values():   # anchors gone: the markers go to the end rather than vanish early
        out.extend(v)
    return out, cnt


def fragment(entries, cutoff):
    parts = []
    for e in entries:
        if 'del' in e:
            parts.append('<div class="del" data-t="%s"><details><summary>Removed text</summary>%s</details></div>'
                         % (e['t'], e['del']))
        elif e['t'] is None:
            parts.append(e['b'])
        else:
            prev = ('<details class="prev"><summary>Previous text</summary>%s</details>' % e['p']) if e.get('p') else ''
            parts.append('<div class="chg" data-t="%s">%s%s</div>' % (e['t'], e['b'], prev))
    return '\n'.join(parts)


# ---- 4. the build ------------------------------------------------------------------------------------------------
def chapter_keys(chapters):
    keys, part, meta = [], None, []
    for fname, lines in chapters:
        key, title, num = None, None, ''
        for ln in lines:
            m = assemble.PART_RX.match(ln)
            if m:
                part = (m.group(1), m.group(2))
            m = assemble.CH_RX.match(ln) or assemble.APP_RX.match(ln)
            if m and key is None:
                key, title = m.group(2), m.group(1)
        if key is None:
            key = fname.split('-', 1)[1][:-3] if '-' in fname else fname[:-3]
            title = next((l[2:].strip() for l in lines if l.startswith('# ')), key)
        meta.append({'key': key, 'file': fname, 'title': title, 'part': part if key != 'front' else None})
    return meta


def write_if_changed(path, text, changed, rel):
    if os.path.exists(path) and open(path, encoding='utf-8').read() == text:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(text)
    changed.append(rel)


def git(*a):
    try:
        return subprocess.run(['git', '-C', READER] + list(a), capture_output=True, text=True).stdout.strip()
    except OSError:
        return ''


def build(out, state_dir, now):
    chapters = assemble.load()
    raw = [(f, inject(lines)) for f, lines in chapters]
    numbered, labels, problems = assemble.number(raw)
    if problems:
        sys.exit('assemble reports problems: %s' % problems[:5])
    meta = chapter_keys(chapters)
    os.makedirs(os.path.join(state_dir, 'pandoc'), exist_ok=True)
    sp = os.path.join(state_dir, 'chapters.json')
    state = json.load(open(sp, encoding='utf-8')) if os.path.exists(sp) else {}
    cutoff = (datetime.datetime.strptime(now, '%Y-%m-%dT%H:%MZ') - datetime.timedelta(days=KEEP_DAYS)
              ).strftime('%Y-%m-%dT%H:%MZ')
    changed, bad, newstate, upd, ran = [], [], {}, [], 0
    label_at = {}
    for (fname, rl), (_, nl), m in zip(raw, numbered, meta):
        for x in rl:
            for mm in LABEL_DEF.finditer(x):
                label_at[mm.group(1) + '-' + mm.group(2)] = m['key']
        lines = resolve(wrap_numbers(rl, nl), labels, bad)
        body, fresh = pandoc(escape(lines), os.path.join(state_dir, 'pandoc'))
        ran += fresh
        entries, cnt = compare(state.get(m['key']), blocks(finish(body)), now, cutoff)
        newstate[m['key']] = entries
        frag = fragment(entries, cutoff)
        m['bytes'] = len(frag.encode())
        if m['part']:
            m['part'] = {'title': m['part'][0], 'num': labels.get('part:' + m['part'][1], '').split(' ')[-1]}
        m['num'] = next((labels[k].split(' ', 1)[1] for k in ('ch:' + m['key'], 'app:' + m['key']) if k in labels), '')
        ts = [e['t'] for e in entries if e.get('t')]
        m['changed'] = max(ts) if ts else None
        m['md5'] = hashlib.md5(frag.encode()).hexdigest()
        if any(cnt.values()):
            upd.append(dict(key=m['key'], num=m['num'], title=m['title'], **cnt))
        write_if_changed(os.path.join(out, 'c', m['key'] + '.json'),
                         json.dumps({'key': m['key'], 'html': frag}, ensure_ascii=False), changed, 'c/%s.json' % m['key'])
    mp = os.path.join(out, 'manifest.json')
    old = json.load(open(mp, encoding='utf-8')) if os.path.exists(mp) else {}
    updates = old.get('updates', [])
    commit = git('rev-parse', '--short=8', 'HEAD')
    dirty = bool(git('status', '--porcelain', '--', 'chapters'))
    if upd or not old:
        updates.insert(0, {'t': now, 'commit': commit, 'dirty': dirty, 'first': not old, 'chapters': upd})
    title = next((l[2:].strip() for l in chapters[0][1] if l.startswith('# ')), 'The paper')
    man = {'title': title, 'built': now if (upd or not old) else old.get('built', now), 'commit': commit,
           'dirty': dirty, 'chapters': meta, 'updates': updates[:200], 'unresolved': sorted(set(bad))}
    write_if_changed(mp, json.dumps(man, ensure_ascii=False, indent=0), changed, 'manifest.json')
    write_if_changed(os.path.join(out, 'labels.json'), json.dumps(label_at, separators=(',', ':')), changed,
                     'labels.json')
    write_if_changed(os.path.join(out, 'index.html'), open(os.path.join(HERE, 'preview.html'), encoding='utf-8').read(),
                     changed, 'index.html')
    tmp = sp + '.tmp'
    json.dump(newstate, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False)
    os.replace(tmp, sp)
    print('chapters %d, pandoc runs %d, chapters changed %d, labels %d, unresolved %d'
          % (len(meta), ran, len(upd), len(labels), len(set(bad))), file=sys.stderr)
    print(json.dumps(changed))


def selftest():
    a = ['<p>one</p>', '<p>two <a class="ref" href="#x" data-k="thm:x">Theorem 1.1</a></p>', '<pre>3</pre>']
    assert blocks('\n'.join(a)) == a
    s0, c0 = compare(None, a, 'T1', 'T0')
    assert c0 == {'added': 0, 'changed': 0, 'removed': 0} and all(e['t'] is None for e in s0)
    b = ['<p>one</p>', '<p>two <a class="ref" href="#x" data-k="thm:x">Theorem 2.1</a></p>', '<pre>3!</pre>', '<p>4</p>']
    s1, c1 = compare(s0, b, 'T2', 'T0')
    assert c1 == {'added': 1, 'changed': 1, 'removed': 0}, c1          # renumbering is not a change
    assert [e['t'] for e in s1] == [None, None, 'T2', 'T2'] and s1[2]['p'] == '<pre>3</pre>'
    s2, c2 = compare(s1, ['<p>one</p>', '<pre>3!</pre>', '<p>4</p>'], 'T3', 'T0')
    assert c2 == {'added': 0, 'changed': 0, 'removed': 1} and 'del' in s2[1] and s2[2]['p'] == '<pre>3</pre>'
    s3, _ = compare(s2, ['<p>one</p>', '<pre>3!</pre>', '<p>4</p>'], 'T9', 'T5')   # markers expire at the cutoff
    assert not any('del' in e or 'p' in e for e in s3)
    x = inject(['**Lemma {#lem:a-b}** text', '    x = y  {#eq:e1}', '### Title {#sec:s}'])
    assert x[0].startswith(A0 + 'Alem:a-b' + A1 + '**Lemma') and x[1] == '    x = y' + A0 + 'Aeq:e1' + A1 + '  {#eq:e1}'
    assert assemble.EQ_RX.sub('    (1.1)', x[1]) == '    x = y' + A0 + 'Aeq:e1' + A1 + '    (1.1)'
    print('selftest: ok')


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        selftest(); sys.exit(0)
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    now = sys.argv[sys.argv.index('--now') + 1] if '--now' in sys.argv else \
        datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
    if '--now' in sys.argv:
        args.remove(now)
    build(args[0], args[1], now)
