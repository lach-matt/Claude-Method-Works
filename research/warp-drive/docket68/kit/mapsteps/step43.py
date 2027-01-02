# python3.11 -B step43.py [--write] : on top of merge.py's result (merged/), the lines for items 1073 to 1082
# run merge.py first (without --write). Without --write the result goes to step43out/, with it to docket68.
import re, sys, os, html
S = '/tmp/claude-0/s/274122499401/scratchpad/'
D = '/home/user/Claude-Method-Works/research/warp-drive/docket68/'
M = S + 'r1074/merged/'
rd = lambda p: open(p, encoding='utf8').read()
q = lambda s: s.replace("'", "&#x27;")
T = {f: rd(M + f) for f in ('chainmap.html', 'bulkmap.html')}
bad = 0
C = 'chainmap.html'
B = 'bulkmap.html'
LAST = 1082


def c(a, b, f=C, n=1):
    global bad
    if f == C:
        a, b = q(a), q(b)
    p = re.compile(r'\s+'.join(re.escape(w) for w in a.split()))
    k = len(p.findall(T[f]))
    if k != n:
        bad += 1
        print('BAD', k, f, a[:110])
        return
    T[f] = p.sub(lambda _: b, T[f])


def before(mark, new, f=C, after_from=None):
    """put new just before the first mark that follows after_from"""
    global bad
    t = T[f]
    i = 0
    if after_from is not None:
        if t.count(after_from) != 1:
            bad += 1
            print('BAD anchor', t.count(after_from), after_from[:90])
            return
        i = t.index(after_from)
    j = t.find(mark, i)
    if j < 0:
        bad += 1
        print('BAD mark', mark[:90])
        return
    T[f] = t[:j] + new + t[j:]


exec(rd(S + 'r1074/texts43.py'))

# 1 the header, and the fold of rulings
c('rulings through item 1072', 'rulings through item %d' % LAST)
c('every section audited and rebuilt at 994</div>',
  'every section audited and rebuilt at 994, read again and mended at 1074</div>')
c('the end of a magnetic line, noted for the device (1072)</p></details>',
  'the end of a magnetic line, noted for the device (1072); ' + FOLD + '</p></details>')

# 2 where it stands
c('Where it stands, at item 1072', 'Where it stands, at item %d' % LAST)
t = T[C]
i = t.index('<p><b>Owed next:</b></p>')
j = t.index('<p><b>Done since 1013, each read by a second helper.</b>', i)
assert 0 < j - i < 1500, j - i
once = ''.join('<li>%s</li>\n' % r['li'] for r in RES if not r['checked'])
T[C] = t[:i] + q(LEFT + ('<p><b>Worked once since 1072, and with a second reader now, so it may still change:</b>'
                         '</p>\n<ul>\n' + once + '</ul>\n' if once else '') + OWED) + t[j:]
for r in RES:
    if r['checked']:
        before('</ul>', q('<li>%s</li>\n' % r['li']), after_from=q('<h4>%s</h4>' % r['group']))

# 3 item by item
c('What each item did, 549 to 1072', 'What each item did, 549 to %d' % LAST)
c('The list is in twenty-four parts.', 'The list is in twenty-five parts.')
a = '<details class="list" open><summary>Its 6 items</summary>'
assert T[C].count(a) == 1
T[C] = T[C].replace(a, '<details class="list"><summary>Its 6 items</summary>')
t = T[C]
i = t.index('<h3 id="since1067">')
j = t.index('</details>', i) + len('</details>')
rows = '\n'.join('<tr><td class="n">%d</td><td>%s</td></tr>' % (n, x) for n, x in ROWS)
assert [n for n, _ in ROWS] == list(range(1073, LAST + 1))
T[C] = t[:j] + q("""
    <h3 id="since1073">1073–%d · Two sums, what is left, and four things you said</h3>
    <p>%s</p>
    <details class="list" open><summary>Its %d items</summary>
      <div class="tw"><table class="since">
      <thead><tr><th>item</th><th>what it did, and its instrument</th></tr></thead>
      <tbody>%s</tbody>
    </table></div>
    </details>""" % (LAST, SINCEHEAD, len(ROWS), rows)) + t[j:]

# 4 sentences of the second readers for places of the maps; a word of ours mended
own = {'now': LAST, 'since': LAST}


def part_of(t, pos):
    for m in re.finditer(r'<(section|article)\b[^>]*?\bid="(\w+)" data-item="(\d+)" data-checked="(\d+)"', t):
        if m.start() <= pos < t.index('</%s>' % m.group(1), m.end()):
            return m.group(2)


for f, a, b, item in EXTRA:
    if f == C:
        a, b = q(a), q(b)
    if T[f].count(a) != 1:
        bad += 1
        print('BAD extra', T[f].count(a), a[:90])
        continue
    if f == C:
        k = part_of(T[f], T[f].index(a))
        own[k] = max(own.get(k, 1074), item)
    T[f] = T[f].replace(a, b)
a = 'of empty space for nothing'
assert T[C].count(a) == 2, T[C].count(a)
T[C] = T[C].replace(a, 'of bare space for nothing')
c(BULKPAGES[0], BULKPAGES[1], B)
print('parts with an item of their own', own)

# 5 every part: the item that last changed it, and the item it was read against
AUD = '<p class="src">Read again and mended at the audit of both maps (1074).</p>\n'
t = T[C]
out = []
pos = 0
seen = []
for m in re.finditer(r'<(section|article)\b[^>]*?\bid="(\w+)" data-item="(\d+)" data-checked="(\d+)"', t):
    k = m.group(2)
    item = own.get(k, 1074)
    end = t.index('</%s>' % m.group(1), m.end())
    head = re.sub(r'data-item="\d+" data-checked="\d+"', 'data-item="%d" data-checked="%d"' % (item, LAST), m.group(0))
    body = t[m.end():end]
    if k not in ('now', 'since'):
        if m.group(1) == 'article':
            cut = body.rindex('</div>')
            body = body[:cut] + AUD + body[cut:]
        else:
            body = body.rstrip(' ') + '  ' + AUD + '  '
    out.append(t[pos:m.start()] + head + body)
    pos = end
    seen.append(k)
T[C] = ''.join(out) + t[pos:]
assert len(seen) == 25, seen

print('bad', bad, {f: len(x.encode()) for f, x in T.items()})
out = D if '--write' in sys.argv else S + 'r1074/step43out/'
if bad and '--write' in sys.argv:
    sys.exit(1)
os.makedirs(S + 'r1074/step43out', exist_ok=True)
for f, x in T.items():
    open(out + f, 'w', encoding='utf8').write(x)
print('written to', out)
