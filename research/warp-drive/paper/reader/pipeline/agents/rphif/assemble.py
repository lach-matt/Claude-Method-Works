"""R-PHI-F: fill the review draft's placeholders from fill/*.txt and write the review."""
import re, sys, os
D = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(D, 'R-PHI-F.draft.md')).read()
for name in re.findall(r'\{\{(\w+)\}\}', t):
    p = os.path.join(D, 'fill', name + '.txt')
    t = t.replace('{{%s}}' % name, open(p).read().rstrip('\n'))
# second pass: placeholders inside fills
for name in re.findall(r'\{\{(\w+)\}\}', t):
    p = os.path.join(D, 'fill', name + '.txt')
    t = t.replace('{{%s}}' % name, open(p).read().rstrip('\n'))
left = re.findall(r'\{\{\w+\}\}', t)
assert not left, left
import textwrap
def wrap_block(b):
    ls = b.split('\n')
    if any(l.startswith('|') or l.startswith('#') or l.startswith('```') for l in ls) or max(len(l) for l in ls) <= 120:
        return b
    if ls[0].startswith('- ') or re.match(r'^\d+\. ', ls[0]):
        items = re.split(r'\n(?=- |\d+\. )', b)
        out = []
        for it in items:
            one = ' '.join(l.strip() for l in it.split('\n'))
            ind = '   ' if re.match(r'^\d+\. ', one) else '  '
            out.append(textwrap.fill(one, 120, subsequent_indent=ind, break_on_hyphens=False, break_long_words=False))
        return '\n'.join(out)
    return textwrap.fill(' '.join(l.strip() for l in ls), 120, break_on_hyphens=False, break_long_words=False)
t = '\n\n'.join(wrap_block(b) for b in re.split(r'\n\n+', t)).rstrip('\n') + '\n'
long_ = [l for l in t.split('\n') if len(l) > 120 and not l.startswith('|')]
print('long lines left:', len(long_))
open(sys.argv[1], 'w').write(t)
print('written', sys.argv[1], len(t.splitlines()), 'lines')
