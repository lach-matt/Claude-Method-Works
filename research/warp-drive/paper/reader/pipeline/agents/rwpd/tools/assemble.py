import re, textwrap
D='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpd/'
s=open(D+'review_draft.md').read()
for k, f in [('VERDICT','review_verdict.md'),('CHECKS','review_checks.md'),('FINDINGS','review_findings.md'),('LAUNCHER','review_launcher.md'),('FILES','review_files.md')]:
    t=open(D+f).read().rstrip('\n'); assert s.count('@@%s@@' % k)==1; s=s.replace('@@%s@@' % k, t)
assert '@@' not in s
L=s.split('\n'); blocks=[]; i=0
item=re.compile(r'^(\s*)(- |\d+\. )')
while i < len(L):
    l=L[i]
    if not l.strip() or l.startswith('#') or l.startswith('|') or l.startswith('```'):
        blocks.append(('raw',[l])); i+=1; continue
    m=item.match(l)
    if m:
        ind=len(m.group(1)); cont=ind+len(m.group(2)); b=[l]; i+=1
        while i < len(L) and L[i].strip() and not item.match(L[i]) and len(L[i])-len(L[i].lstrip()) >= cont and not L[i].startswith('#'):
            b.append(L[i]); i+=1
        blocks.append(('item',b,m.group(1)+m.group(2),' '*cont)); continue
    b=[l]; i+=1
    while i < len(L) and L[i].strip() and not item.match(L[i]) and not L[i].startswith('#') and not L[i].startswith('|'):
        b.append(L[i]); i+=1
    blocks.append(('para',b))
out=[]
for bl in blocks:
    if bl[0]=='raw' or max(len(x) for x in bl[1]) <= 120:
        out.extend(bl[1]); continue
    if bl[0]=='item':
        first, cont = bl[2], bl[3]
        text=' '.join([bl[1][0][len(first):].strip()]+[x.strip() for x in bl[1][1:]])
        out.extend(textwrap.wrap(text, width=120, initial_indent=first, subsequent_indent=cont, break_long_words=False, break_on_hyphens=False))
    else:
        text=' '.join(x.strip() for x in bl[1])
        out.extend(textwrap.wrap(text, width=120, break_long_words=False, break_on_hyphens=False))
s='\n'.join(out)
open(D+'R-WP-D.md','w').write(s+'\n')
print('max line', max(len(l) for l in out), 'lines', len(out))
