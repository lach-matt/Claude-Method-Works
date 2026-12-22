import re, sys, textwrap
src, dst = sys.argv[1], sys.argv[2]
L = open(src).read().split('\n')
out = []; i = 0; W = 120
bul = re.compile(r'^(\s*)([-*+] |\d+\. )')
def cont_indent(l):
    m = bul.match(l)
    if m: return len(m.group(1)) + len(m.group(2))
    return len(l) - len(l.lstrip(' '))
fence = False
while i < len(L):
    l = L[i]
    if l.lstrip().startswith('```'):
        fence = not fence; out.append(l); i += 1; continue
    if fence:
        out.append(l); i += 1; continue
    if len(l) <= 121 or l.startswith('|') or l.lstrip().startswith('#') or l.startswith('```'):
        out.append(l); i += 1; continue
    ci = cont_indent(l); m = bul.match(l)
    first = l[:ci] if m else ' ' * ci
    text = l[ci:]
    j = i + 1
    while j < len(L) and L[j].strip() and not L[j].startswith('|') and not bul.match(L[j]) \
            and not L[j].lstrip().startswith('```') \
            and (len(L[j]) - len(L[j].lstrip(' '))) == ci and not L[j].lstrip().startswith('#'):
        text += ' ' + L[j].strip(); j += 1
    w = textwrap.wrap(text, width=W, initial_indent=first, subsequent_indent=' ' * ci,
                      break_long_words=False, break_on_hyphens=False)
    # avoid forbidden continuation starts
    k = 1
    while k < len(w):
        s = w[k].lstrip(' ')
        if re.match(r'([-*+>] |#|=|\|)', s):
            a, b = s.split(' ', 1) if ' ' in s else (s, '')
            w[k-1] = w[k-1] + ' ' + a; w[k] = ' ' * ci + b
            if not b: del w[k]; continue
        k += 1
    out.extend(w); i = j
open(dst, 'w').write('\n'.join(out))
bad = []; f = False
for n, x in enumerate(out):
    if x.lstrip().startswith('```'): f = not f; continue
    if not f and len(x) > 121 and not x.startswith('|') and not x.lstrip().startswith('#'): bad.append((n+1, len(x)))
print('lines', len(out), 'long prose', bad)
