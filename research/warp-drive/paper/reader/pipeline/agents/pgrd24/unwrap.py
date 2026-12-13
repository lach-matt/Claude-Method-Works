import re, sys
BUL = re.compile(r'^(\s*)(- |\d+\. )')
L = open(sys.argv[1]).read().split('\n'); out = []
for ln in L:
    if out and ln.strip() and not ln.startswith('###') and not BUL.match(ln) and out[-1].strip() and not out[-1].startswith('###'):
        m = BUL.match(out[-1]); ind = len(m.group(0)) if m else 0
        # find the item the last line belongs to
        if (ind and ln.startswith(' ' * ind) and not ln[ind:ind+1].isspace()) or (not ind and not ln.startswith(' ') and not out[-1].startswith(' ')):
            out[-1] = out[-1] + ' ' + ln.strip(); continue
    out.append(ln)
open(sys.argv[2], 'w').write('\n'.join(out))
