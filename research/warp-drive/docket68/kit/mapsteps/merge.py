# python3.11 merge.py [--write] : all second-read rows onto both maps, in the order that was tried
import sys,re,os
S='/tmp/claude-0/s/274122499401/scratchpad/r1074/'; D='/home/user/Claude-Method-Works/research/warp-drive/docket68/'
T={f:open(D+f,encoding='utf8').read() for f in ('chainmap.html','bulkmap.html')}; bad=0; n=0; ALL=[]
SKIP={('B1','74'),('B1','75')}
for who,name in (('B1','ROWS2.tsv'),('B4','ROWS2.tsv'),('B2','ROWS2.tsv'),('B5','ROWS2.tsv'),('B5','AFTER.tsv'),('B3','ROWS2.tsv')):
    for l in open(S+who+'/'+name,encoding='utf8').read().rstrip('\n').split('\n')[1:]:
        r=l.split('\t')
        if len(r)<7: bad+=1; print('COLUMNS',who,r[0],len(r)); continue
        ALL.append([who+('a' if name=='AFTER.tsv' else '')]+r[:7])
        if r[2]=='no change' or (who,r[0]) in SKIP: continue
        f=r[1]; a,b=r[4].replace('⏎','\n'),r[5].replace('⏎','\n'); k=T[f].count(a)
        if k!=1: bad+=1; print('BAD',who,name,r[0],k,a[:110].replace('\n','⏎')); continue
        T[f]=T[f].replace(a,b); n+=1
w=lambda s:len(re.sub(r'<[^>]+>',' ',re.sub(r'<details class="(?:was-note|more)".*?</details>','',re.sub(r'<script.*?</script>','',s,flags=re.S),flags=re.S)).split())
print(n,'rows in;',bad,'bad; words in the open:',{f:w(t) for f,t in T.items()},{f:len(t.encode()) for f,t in T.items()})
out=D if '--write' in sys.argv and not bad else S+'merged/'
os.makedirs(S+'merged',exist_ok=True)
for f,t in T.items(): open(out+f,'w',encoding='utf8').write(t)
open(S+'merged/ALL.tsv','w',encoding='utf8').write('who\tn\tfile\tkind\tweight\told\tnew\twhy\n'+'\n'.join('\t'.join(r) for r in ALL)+'\n'); print('written to',out)
