"""Assemble G0x.md from its parts, re-wrapping prose paragraphs and bullets to 120 characters (headings and tables are
left as they are), and report any prose line still over 120."""
import os, re, textwrap
D = os.path.dirname(os.path.abspath(__file__))
parts = ['G0x_head.md', 'G0x_prog.md', 'G0x_chk.md', 'G0x_sep.md', 'G0x_0.md', 'G0x_1.md', 'G0x_2.md', 'G0x_3.md', 'G0x_4.md',
         'G0x_5.md', 'G0x_6.md', 'G0x_7.md', 'G0x_8.md']
W = 120
def isprose(l):
    t = l.lstrip()
    return bool(t) and not t.startswith('|') and not t.startswith('#') and t != '---' and not t.startswith('```')
def reflow(text):
    L = text.split('\n'); out = []; i = 0
    while i < len(L):
        l = L[i]
        if not isprose(l):
            out.append(l); i += 1; continue
        m = re.match(r'^(\s*)(- )?', l); ind = m.group(1); bul = m.group(2) or ''
        first = ind + bul; cont = ind + (' ' * len(bul))
        words = [l[len(first):].strip()]; i += 1
        while i < len(L):
            n = L[i]
            if not isprose(n): break
            mn = re.match(r'^(\s*)(- )?', n)
            if mn.group(2) is not None: break                     # a new bullet
            if bul == '' and mn.group(1) != ind: break
            if bul and len(mn.group(1)) < len(cont): break
            words.append(n.strip()); i += 1
        para = ' '.join(w for w in words if w)
        out.extend(textwrap.wrap(para, width=W, initial_indent=first, subsequent_indent=cont, break_long_words=False,
                                 break_on_hyphens=False) or [first.rstrip()])
    return '\n'.join(out)
chunks = []
for p in parts:
    t = open(os.path.join(D, p)).read().strip('\n')
    chunks.append(t if p == 'G0x_head.md' and False else reflow(t))
s = '\n\n'.join(chunks) + '\n'
s = s.replace('\n# ', '\n# ', 1)
open(os.path.join(D, 'G0x.md'), 'w').write(s)
bad = [(i + 1, len(l)) for i, l in enumerate(s.split('\n')) if len(l) > W and isprose(l)]
print('G0x.md', len(s.split('\n')), 'lines; long prose lines:', bad)
