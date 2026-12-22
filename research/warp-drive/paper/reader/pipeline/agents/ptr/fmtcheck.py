import re,sys
KW={'thm':'Theorem','lem':'Lemma','prop':'Proposition','cor':'Corollary','def':'Definition','rem':'Remark'}
def resolve(m):
    k=m.group(1)
    if k in KW: return KW[k]+' 99.999'
    if k=='eq': return '(99.999)'
    if k=='sec': return 'Section 99.99.99'
    if k=='ch': return 'Chapter 99'
    if k=='app': return 'Appendix Z'
    return m.group(0)
bad=0
lines=open(sys.argv[1]).read().split('\n')
for n,l in enumerate(lines,1):
    r=re.sub(r'\[\[([a-z]+):([a-z0-9\-]+)\]\]',resolve,l)
    if len(l)>121: print(n,'raw',len(l)); bad+=1
    if len(r)>121: print(n,'resolved',len(r)); bad+=1
    prev=lines[n-2] if n>1 else ''
    if prev.strip() and re.match(r'^(\+ |- |\* |> |#|=|\|)',l) and not re.match(r'^#{1,6} ',l):
        if not (l.startswith('|') and prev.startswith('|')):
            print(n,'wrap-start',l[:40]); bad+=1
    if '\\' in l: print(n,'backslash'); bad+=1
    for m in re.finditer(r'\{#([A-Za-z]+):([^}]*)\}',l):
        if m.group(2)!=m.group(2).lower(): print(n,'uppercase label'); bad+=1
print('issues',bad)
