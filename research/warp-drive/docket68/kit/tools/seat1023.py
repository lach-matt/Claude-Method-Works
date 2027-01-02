import re,os,sys
S='/tmp/claude-0/s/274122499401/scratchpad/r1013/check/'; D='/home/user/Claude-Method-Works/research/warp-drive/docket68/'
dry='--dry' in sys.argv
rd=lambda p:open(p,encoding='utf8').read()
q=lambda s:s.replace('⏎','\n').replace('⇥','\t')
pat=lambda o:r'\s+(?:> ?)?'.join(re.escape(w) for w in q(o).split())
new={}; rec={}; bad=0
def one(t,a,b,who):
    global bad
    f=re.findall(pat(a),t)
    if len(f)!=1: bad+=1; print('BAD',len(f),who,'|',a[:100]); return t
    return re.sub(pat(a),lambda _:q(b),t)
def page(src,names):
    for n in names: new[n]=rd(S+src+n)
page('Q/mended/',['POSITRON-1023.md','POSITRON-1023.tsv','lemmas/positron_1023.py','lemmas/Positron1023.lean'])
page('Q/',['CHECK-POSITRON-1023.md','lemmas/check_positron.py','lemmas/CheckPositron.lean'])
page('C/mended/',['CHAIN-1024.md','CHAIN-1024.tsv','lemmas/chain_1024.py','lemmas/Chain1024.lean'])
page('C/',['CHECK-CHAIN-1024.md','lemmas/check_chain.py','lemmas/CheckChain1024.lean'])
def carry(tab,out,rows,held):
    R=[l.split('\t') for l in rd(S+tab).rstrip('\n').split('\n')]; O=[R[0]+['became']]
    for r in R[1:]:
        k=int(r[0]); f=r[1]; d=held(k,r)
        if k in rows:
            if f not in rec: rec[f]=rd(D+f)
            rec[f]=one(rec[f],r[2],r[3],f+' '+r[0]); d='carried'
        O.append(r+[d])
    new[out]='\n'.join('\t'.join(r) for r in O)+'\n'
carry('Q/WORDS-1023.tsv','WORDS-1023.tsv',(31,32,33,35,36),lambda k,r:'dropped' if 'not backed' in r[4] else 'told in the note under the item' if k==34 else 'for the next step of the map' if k==37 else 'worked into the page')
carry('C/WORDS-1024.tsv','WORDS-1024.tsv',(58,59,60,61),lambda k,r:'for the next step of the map' if r[4]=='map' else 'waits for M')
def sec(n,to,stop):
    t=new[n]; m=re.search(r'^## (?:\d+\. )?Words to change[^\n]*\n.*?(?=^%s)'%stop,t,re.S|re.M); assert m,n; new[n]=t.replace(m[0],to)
sec('POSITRON-1023.md','## Words changed\nAll of them stand in `WORDS-1023.tsv`, with what became of each. The register keeps its words.\n\n',r'\*Least sure')
sec('CHAIN-1024.md','## Words to change\nOne clean list, `WORDS-1024.tsv`, with what became of each: the register\'s, and the map\'s with them, wait for M\'s yes.\n\n',r'\*\*For M, in plain')
for n,a,b in (
 ('CHAIN-1024.md','`LIGHTWORDS-1024.tsv`.','`WORDS-1024.tsv`.'),
 ('CHECK-CHAIN-1024.md','(`work/START.txt`, `work/presums.out`)','(not seated)'),
 ('CHECK-CHAIN-1024.md','Mended copies, all clean: `mended/`.','What is seated is the mended page with its program and Lean, all clean.'),
 ('CHECK-CHAIN-1024.md','*In the page:* worked in, `mended/`.','*In the page:* worked in.'),
 ('CHECK-CHAIN-1024.md','*Least sure:* 0.25 (my run alone; the bulk\'s own waves, 2 in 100, by rays);','*Least sure:* 0.25 (my run alone; the bulk\'s own waves, 2 in 100, by rays; *the board ran it again with a program of its own, `lemmas/glow_1024.py`: 0.2521 and 0.4026 of E for all known kinds on the plane, 0.248 with the bulk\'s by rays*);'),
 ('CHECK-POSITRON-1023.md','(`work/START.txt`, `work/presums.out`)','(not seated)'),
 ('CHECK-POSITRON-1023.md','Mended copies: `mended/`; every change','What is seated is the mended page with its program and Lean; every change'),
): new[n]=one(new[n],a,b,n)
off='''def words():
    print("the changes of words have been carried (%s); --words belongs to the page as first written")
    return %s


def words_first():
'''
for n,w in (('lemmas/positron_1023.py','WORDS-1023.tsv'),('lemmas/check_positron.py','WORDS-1023.tsv'),('lemmas/chain_1024.py','WORDS-1024.tsv'),('lemmas/check_chain.py','WORDS-1024.tsv')):
    assert new[n].count('def words():\n')==1,n; new[n]=new[n].replace('def words():\n',off%(w,'0' if 'chain' in n else 'True'))
g=rd('/tmp/claude-0/s/274122499401/scratchpad/r1031/glow.py')
g='"""glow_1024.py -- the board\'s own run for CHECK-CHAIN-1024.md, 2: how quickly free waves can bring N bits into a small round\nhole that keeps its size, wave by wave and not by rays (five directions, every known kind on the plane, no lines on its edge)."""\n'+g.replace('# own run: what a small round hole (five directions) gives off along our plane, wave by wave. ','# ')
g=g.replace("    for nw in (28,44):","    for nw in (28,):")
g+='''        ok=abs(np.log(2)/S-0.2521)<2e-4 and abs(out['spin1'][0]/ray-0.6883)<2e-3 and abs(out['spin0'][1]*T/out['spin0'][0]-1.8109)<2e-3
        print('ok' if ok else 'FAIL'); sys.exit(0 if ok else 1)
'''
new['lemmas/glow_1024.py']=g
E1='lines and a slow write'
rec['EMLINES-1020.md']=one(rd(D+'EMLINES-1020.md'),'| the write, by free waves | 91 s | 198 s | 2,300 s | 4,990 s |','| the write, by free waves *[1023, 1024: with lines on, this slow a write would glow away 4,600 to 6,800; 590 to 850 E; as charge along them it takes 10 to 14 ms; 2 to 2.8 s and a third of E]* | 91 s | 198 s | 2,300 s | 4,990 s |','em')
print('bad',bad,'new',len(new),'record',sorted(rec))
for n in new:
    if os.path.exists(D+n): print('TAKEN',n); bad+=1
if bad: sys.exit(1)
if not dry:
    for n,t in new.items(): open(D+n,'w',encoding='utf8').write(t)
    for n,t in rec.items(): open(D+n,'w',encoding='utf8').write(t)
