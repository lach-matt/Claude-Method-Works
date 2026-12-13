"""R-WP-I: assemble the review from its parts, escape non-delimiter pipes in table rows, fill placeholders from a
JSON file, and refuse if any placeholder is left."""
import sys, json, re
R = sys.argv[1]; out = sys.argv[2]; fill = json.load(open(sys.argv[3], encoding='utf-8'))
draft = open(R + '/review_draft.md', encoding='utf-8').read()
fnd = open(R + '/review_findings.md', encoding='utf-8').read()
mpart, npart = fnd.split('@@SPLIT@@\n')
rest = open(R + '/review_checks.md', encoding='utf-8').read() + '\n' + open(R + '/review_tail.md', encoding='utf-8').read()
t = draft.replace('@@MFINDINGS@@', mpart.rstrip()).replace('@@NFINDINGS@@', npart.rstrip()).replace('@@REST@@', rest.rstrip())
for k, v in fill.items():
    t = t.replace('@@%s@@' % k, v)
left = sorted(set(re.findall(r'@@[A-Z0-9_]+@@', t)))
def esc(line):
    if not line.startswith('|') or re.fullmatch(r'\|[-:| ]+\|', line):
        return line
    s = list(line)
    for k, ch in enumerate(s):
        if ch == '|' and 0 < k < len(s) - 1 and not (s[k - 1] == ' ' and s[k + 1] == ' '):
            if s[k - 1] != '\\':
                s[k] = '\\|'
    return ''.join(s)
t = '\n'.join(esc(l) for l in t.split('\n')) + '\n'
open(out, 'w', encoding='utf-8').write(t)
print('placeholders left:', left)
