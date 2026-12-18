# Second reader, RR39: every bracketed integer [n] in lines 1-1845 of chapter 49, with the expression before it
# (across line breaks), compared with its value at T = 100. Linear forms aT, aT + b, aT - b only; others are listed.
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else \
    '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/71-explicit-constants.md'
lines = open(P, encoding='utf-8').read().split('\n')[:1845]
txt = '\n'.join(lines)
n_all = n_lin = 0
for m in re.finditer(r'\[(\d[\d,]*)\]', txt):
    n_all += 1
    v = int(m.group(1).replace(',', ''))
    pre = txt[max(0, m.start() - 40):m.start()]
    lm = re.search(r'(\d*)T(?:\s*([+−-])\s*(\d+))?\s*$', pre)
    ln = txt[:m.start()].count('\n') + 1
    if not lm:
        print('line %d: no linear form before [%s]: ...%r' % (ln, m.group(1), pre[-30:]))
        continue
    n_lin += 1
    a = int(lm.group(1) or 1)
    b = int(lm.group(3) or 0) * (-1 if lm.group(2) in ('−', '-') else 1)
    if 100 * a + b != v:
        print('line %d: %s [%s] but %d at T = 100' % (ln, lm.group(0).strip(), m.group(1), 100 * a + b))
print('brackets:', n_all, ' after a linear form:', n_lin)
