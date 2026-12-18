"""Wrap a source file into the chapter's form: paragraphs (one source line each) greedily to <= W characters (len of str),
never breaking so that a continuation line starts with a forbidden token; display lines (4 leading spaces) and headings
kept; '@@' at the start of a display line pads its label '{#...}' to end at column 118. Lists '- ' and 'N. ' (any indent)
continue with the bullet's indent plus its width. Crosswalk rows (4 spaces then a label then a tab) are kept."""
import sys, re
W = 120
BAD = ('+ ', '- ', '* ', '> ', '#', '=', '|')
def bad(w, last):
    return (w in ('+', '-', '*', '>') and not last) or w[:1] in ('#', '=', '|')
def wrap(text, first_prefix, cont_prefix):
    words = text.split(' ')
    lines = []; k = 0; first = True
    while k < len(words):
        pre = first_prefix if first else cont_prefix
        cur = pre + words[k]; e = k + 1
        while e < len(words) and len(cur + ' ' + words[e]) <= W:
            cur += ' ' + words[e]; e += 1
        # never let the next line start with a forbidden token: break earlier
        while e < len(words) and bad(words[e], e == len(words) - 1) and e - 1 > k:
            e -= 1
        if e < len(words) and bad(words[e], e == len(words) - 1):
            raise SystemExit('cannot fix start: ' + ' '.join(words[k:e + 2]))
        lines.append(pre + ' '.join(words[k:e])); k = e; first = False
    return lines
out = []
for raw in open(sys.argv[1], encoding='utf-8').read().split('\n'):
    if raw.startswith('!!'):
        out.append(raw[2:]); continue
    if raw.startswith('@@'):
        body = raw[2:]
        m = re.search(r'\s*(\{#[^}]*\})$', body)
        lab = m.group(1); lhs = body[:m.start()].rstrip()
        pad = 118 - len(lhs) - len(lab)
        out.append(lhs + ' ' * max(pad, 2) + lab); continue
    if raw.startswith('    ') or raw.startswith('#') or raw.strip() == '' or raw.startswith('\t'):
        out.append(raw); continue
    m = re.match(r'^(\s*)(- |\d+\. )', raw)
    if m:
        ind = m.group(1); bul = m.group(2)
        out += wrap(raw[len(ind) + len(bul):], ind + bul, ind + ' ' * len(bul)); continue
    out += wrap(raw, '', '')
sys.stdout.write('\n'.join(out))
