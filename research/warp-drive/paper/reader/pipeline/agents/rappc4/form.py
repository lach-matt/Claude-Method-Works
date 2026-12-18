import re, sys, subprocess
fn=sys.argv[1]; base=sys.argv[2] if len(sys.argv)>2 else None
L=open(fn,encoding='utf-8').read().split('\n')
if L and L[-1]=='': L=L[:-1]
pl=[i for i,l in enumerate(L) if l.startswith('### Placement')]
P=pl[0]; print('lines',len(L),'Placement at',P+1)
txt='\n'.join(L); pre='\n'.join(L[:P])
print('pending markers file/pre:',len(re.findall(r'\[\[pending:',txt)),len(re.findall(r'\[\[pending:',pre)))
print('slots file/pre:',txt.count('⟨to be entered⟩'),pre.count('⟨to be entered⟩'))
# labels
lab={}
for i,l in enumerate(L[:P]):
    for m in re.finditer(r'\{#([^}]+)\}',l): lab[m.group(1)]=i+1
bad=[k for k in lab if k!=k.lower()]; print('labels pre',len(lab),'non-lowercase',bad)
alllab=[m.group(1) for l in L for m in re.finditer(r'\{#([^}]+)\}',l)]
print('labels all',len(alllab),'non-lowercase',[k for k in alllab if k!=k.lower()],'dups',len(alllab)-len(set(alllab)))
# crosswalk
cw=[(i+1,l) for i,l in enumerate(L) if re.search(r'@PENDING:\d+',l)]
mis=[]
for i,l in cw:
    f=l.split('\t'); f=[x.strip() for x in f]
    k=f[0]; n=int(re.search(r'@PENDING:(\d+)',l).group(1))
    if lab.get(k)!=n: mis.append((i,k,n,lab.get(k)))
print('crosswalk rows',len(cw),'mismatches',mis[:10])
print('labels with no crosswalk row',[k for k in lab if k not in {l.split('\t')[0].strip() for i,l in cw}][:20])
# lengths
long=[(i+1,len(l)) for i,l in enumerate(L) if len(l)>121]; print('lines >121',long)
# forbidden starts of wrapped lines: a line that continues a paragraph (previous line nonblank and not a fence)
fb=[]
infence=False
for i,l in enumerate(L):
    if l.startswith('```'): infence=not infence; continue
    if infence or i==0: continue
    prev=L[i-1]
    s=l.lstrip(' ')
    if prev.strip()=='' : continue
    if re.match(r'(\+ |- |\* |> |#|=|\|)',s):
        # list items at start of a bullet are OK only if line is an actual bullet: indentation 0 and prev is bullet/para? flag all for review
        fb.append((i+1,l[:60]))
print('candidate forbidden starts',len(fb)); [print('  ',x) for x in fb[:40]]
