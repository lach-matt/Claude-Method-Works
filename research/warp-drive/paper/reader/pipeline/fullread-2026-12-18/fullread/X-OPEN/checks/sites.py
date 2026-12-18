"""List the S_A sites of Chapters 51-53 in base: which patch renames each set site, and every S_A left as the
function, with context. Writes X-OPEN/checks/sites.tsv and prints Markdown tables for the report."""
import json, os, re
X = '/tmp/claude-0/s/973586964190/scratchpad/fullread/X-OPEN'
BASE = os.path.join(X, 'base')
CH = {'81-class-system.md': 'Ch 51', '82-vlasov.md': 'Ch 52', '83-localised-data.md': 'Ch 53'}
SA = re.compile(r'(?<![A-Za-z])S_A(?![A-Za-z0-9^♮])')
VAR = re.compile(r'(?<![A-Za-z])S(?:′_A|_in|_out|_𝔨)(?![A-Za-z0-9])')
# patch id of each base line, read from the generator's notes ("<file> line N", "lines N-M", "8x line N")
where = {}
for ln in open(os.path.join(X, 'checks', 'patch-notes.tsv'), encoding='utf-8').read().split('\n')[1:]:
    if not ln: continue
    pid, f, note = ln.split('\t')
    m = re.search(r'lines? (\d+)(?:-(\d+))?', note)
    if m and pid != 'XOPEN-1' and int(pid.split('-')[1]) > 4:
        a = int(m.group(1)); e = int(m.group(2) or a)
        for n in range(a, e + 1): where[(f, n, '(variant)' in note)] = pid
rows = []
for f in CH:
    b = open(os.path.join(BASE, f), encoding='utf-8').read().split('\n')
    for n, l in enumerate(b, 1):
        for m in list(SA.finditer(l)) + (list(VAR.finditer(l)) if f != '83-localised-data.md' else []):
            pid = where.get((f, n, m.group(0) != 'S_A'), '')
            kind = 'set' if pid else 'function'
            a, e = max(0, m.start() - 45), min(len(l), m.end() + 45)
            rows.append((CH[f], f, n, m.group(0), kind, pid, l[a:e].strip()))
with open(os.path.join(X, 'checks', 'sites.tsv'), 'w', encoding='utf-8') as g:
    g.write('chapter\tfile\tbase_line\ttoken\tmeaning\tpatch\tcontext\n')
    for r in rows: g.write('\t'.join(map(str, r)) + '\n')
sets = [r for r in rows if r[4] == 'set']; fns = [r for r in rows if r[4] == 'function']
print('set occurrences renamed: %d (S_A %d, variants %d); S_A left as the function: %d' % (
    len(sets), sum(1 for r in sets if r[3] == 'S_A'), sum(1 for r in sets if r[3] != 'S_A'), len(fns)))
print('\n| Patch | Chapter (file) | Base line | Token | Context |\n|---|---|---|---|---|')
for r in sets:
    print('| %s | %s (%s) | %d | %s | %s |' % (r[5], r[0], r[1][:2], r[2], r[3], r[6].replace('|', '∣')))
print('\n| Chapter (file) | Base line | Context |\n|---|---|---|')
for r in fns:
    print('| %s (%s) | %d | %s |' % (r[0], r[1][:2], r[2], r[6].replace('|', '∣')))
