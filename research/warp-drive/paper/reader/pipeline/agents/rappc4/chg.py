import difflib, re, sys
a=open(sys.argv[1],encoding='utf-8').read().split('\n'); b=open(sys.argv[2],encoding='utf-8').read().split('\n')
P=[i for i,l in enumerate(b) if l.startswith('### Placement')][0]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
added=[]
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag in('replace','insert'): added+=list(range(j1,j2))
print('added/changed lines',len(added),'before Placement',sum(1 for j in added if j<P))
print('hunks',[(t,i1+1,i2,j1+1,j2) for t,i1,i2,j1,j2 in sm.get_opcodes() if t!='equal'])
for j in added:
    l=b[j]
    if len(l)>120: print('LONG',j+1,len(l))
    s=l.lstrip(' ')
    if re.match(r'(\+ |- |\* |> |#|=|\|)',s) and j>0 and b[j-1].strip()!='': print('START?',j+1,repr(l[:70]))
# long lines in a (HEAD) for comparison
print('HEAD lines>121',len([l for l in a if len(l)>121]),'new',len([l for l in b if len(l)>121]))
