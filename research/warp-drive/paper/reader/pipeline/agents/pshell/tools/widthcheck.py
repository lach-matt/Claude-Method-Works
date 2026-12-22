import re, sys
text = open(sys.argv[1], encoding='utf-8').read()
stop = sys.argv[2] if len(sys.argv) > 2 else None
lines = text.split('\n')
REP = {'thm': 'Proposition 83.123', 'lem': 'Proposition 83.123', 'prop': 'Proposition 83.123', 'cor': 'Proposition 83.123',
       'def': 'Proposition 83.123', 'rem': 'Proposition 83.123', 'eq': '(83.123)', 'sec': 'Section 83.123',
       'ch': 'Chapter 83', 'app': 'Appendix A', 'part': 'Part III'}
bad = 0
for i, ln in enumerate(lines, 1):
    if stop and ln.startswith(stop):
        break
    r = re.sub(r'\[\[(thm|lem|prop|cor|def|rem|eq|sec|ch|app|part):[a-z0-9\-]+\]\]', lambda m: REP[m.group(1)], ln)
    r = re.sub(r'\*\*(Theorem|Lemma|Proposition|Corollary|Definition|Remark) \{#[a-z]+:[a-z0-9\-]+\}\*\*', lambda m: '**' + m.group(1) + ' 83.123**', r)
    r = re.sub(r'\s*\{#eq:[a-z0-9\-]+\}\s*$', ' (83.123)', r) if '{#eq:' in r else r
    r = re.sub(r'\s*\{#sec:[a-z0-9\-]+\}', '', r)
    if len(ln) > 121 or len(r) > 121:
        bad += 1
        print(i, len(ln), len(r), ln[:90])
    if re.match(r'^(\+ |- |\* |> |#|=|\|)', ln) and i > 1 and lines[i-2].strip() and not ln.startswith('#'):
        print('WRAP', i, ln[:80])
    if '\\' in ln:
        print('BACKSLASH', i)
print('long lines:', bad)
