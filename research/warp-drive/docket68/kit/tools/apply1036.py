import re,sys,csv,textwrap
D='/home/user/Claude-Method-Works/research/warp-drive/docket68/'; rd=lambda p:open(D+p,encoding='utf8',newline='').read(); u=lambda s:s.replace('⏎','\n').replace('⇥','\t')
pat=lambda o:r'\s+(?:> ?)?'.join(re.escape(w) for w in u(o).split())
T={};bad=0;done=[]
def rep(f,a,b,w,who):
    global bad
    if f not in T: T[f]=rd(f)
    head=T[f]; tail=''
    if f=='WARPTHEOREM.md': i=head.index('## The theorem as it stands (item 331)'); head,tail=head[:i],head[i:]
    k=len(re.findall(pat(a),head))
    if k!=1: bad+=1; print('BAD',k,f,w,'|',a[:90]); return
    T[f]=re.sub(pat(a),lambda _:u(b),head)+tail; done.append((f,a,b,who))
files={'WORDS-1033-R.tsv':None,'CHECK-CANSHARE-1030.tsv':None,'WORDS-1027.tsv':None,'WORDS-1028.tsv':None}
W=rd('WARPTHEOREM.md'); W=W[:W.index('## The theorem as it stands (item 331)')]
quant=("two small weights that come to share","two small weights that come to be tied as a pair; print still argues over what that would show of gravity's own waves, which B7 takes")
extra=[]
for F in files:
    raw=rd(F); q=csv.QUOTE_MINIMAL if F=='WORDS-1028.tsv' else csv.QUOTE_NONE
    R=list(csv.reader(raw.splitlines(),delimiter='\t',quoting=q)); files[F]=(R,q)
    for r in R[1:]:
        if r[-1]!='waits for M' or 'only with the new statement' in r[4]: continue
        n=(F,r[0]); a,b=r[2],r[3]
        if F=='CHECK-CANSHARE-1030.tsv' and r[0]=='22': r[3]=b=quant[1]
        if F=='WORDS-1027.tsv' and r[0]=='48': r[-1]='carried (1036) with row 22 of CHECK-CANSHARE-1030.tsv'; continue
        if F=='WORDS-1027.tsv' and r[0]=='49': r[3]=b=quant[1]
        if 'light is two of 106.75' in b: b=r[3]=b.replace('light is two of 106.75; the rest gluons','light is two of their 106.75 ways to swing; the rest are gluons')
        rep(r[1],a,b,n,F+' '+r[0]); r[-1]='carried (1036)'
        # the same words in the theorem's own page
        if F!='WORDS-1033-R.tsv' and r[1]!='WARPTHEOREM.md' and not (F=='CHECK-CANSHARE-1030.tsv' and r[0]=='22') and len(re.findall(pat(a),W))==1:
            rep('WARPTHEOREM.md',a,b,n,'the same'); extra.append([F,r[0]])
# lines over the record's width: rewrap their paragraph
def wrap(f):
    old=set(rd(f).split('\n')); L=T[f].split('\n'); out=[]; i=0
    while i<len(L):
        l=L[i]
        if not l.strip() or l.startswith(('|','#','```')): out.append(l); i+=1; continue
        j=i; q=l.startswith('>')
        while j<len(L) and L[j].strip() and not L[j].startswith(('|','#','```')) and L[j].startswith('>')==q and not (j>i and re.match(r'(- |\d+\. |\*\*Under|\*\*Hyp)',L[j])): j+=1
        b=L[i:j]
        if any(len(x)>121 and x not in old for x in b):
            if q:
                c=' '.join(x[1:].strip() for x in b); b=['> '+x for x in textwrap.wrap(c,118,break_long_words=False,break_on_hyphens=False)]
            else:
                m=re.match(r'(- |\d+\. )',b[0]); ind=' '*len(m[1]) if m else ''
                b=textwrap.wrap(' '.join(x.strip() for x in b),120,subsequent_indent=ind,break_long_words=False,break_on_hyphens=False)
        out+=b; i=j
    T[f]='\n'.join(out)
for f in T:
    if f.endswith('.md'): wrap(f)
print(len(done),'bad',bad,sorted(T),'also in WARPTHEOREM',extra)
for f in T:
    if f.endswith('.md'): print(f,[(k+1,len(x)) for k,x in enumerate(T[f].split('\n')) if len(x)>121 and not x.startswith('|') and x not in set(rd(f).split('\n'))])
if bad: sys.exit(1)
if '--write' in sys.argv:
    for f,t in T.items(): open(D+f,'w',encoding='utf8',newline='').write(t)
    import io
    for F,(R,q) in files.items():
        if q==csv.QUOTE_NONE: t='\n'.join('\t'.join(r) for r in R)+'\n'
        else:
            o=io.StringIO(); csv.writer(o,delimiter='\t',quoting=q,lineterminator='\n').writerows(R); t=o.getvalue()
        open(D+F,'w',encoding='utf8',newline='').write(t)
    print('written')
