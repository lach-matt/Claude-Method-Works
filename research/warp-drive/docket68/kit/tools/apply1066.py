import re,sys,csv
src=open('/tmp/claude-0/s/274122499401/scratchpad/apply1036.py',encoding='utf8').read()
exec(src[:src.index("files={'WORDS-1033-R.tsv'")])
u=lambda s:s.replace('⏎','\n').replace('¦','\t').replace('⇥','\t')
Z=[['n','file','old','new','kind','why','became']]; marks={}
def tab(f): return {r[0]:r for r in csv.reader(rd(f).splitlines(),delimiter='\t',quoting=csv.QUOTE_NONE)}
L={k:tab(k) for k in ('CHECK-HOME-1061.tsv','CHECK-RELATIVITY-1047.tsv','CHECK-HOLES-1051.tsv','CHECK-GIVENS-1044.tsv','CHECK-QUESTIONS-1042.tsv','CHECK-KEEPER-1042.tsv','CHECK-ELLOBSERVER-1063.tsv','CHECK-SIDES-1053.tsv','CHECK-SHORTGRAV-1049.tsv')}
def head(f):
    if f not in T: T[f]=rd(f)
    t=T[f]; return t[:t.index('## The theorem as it stands (item 331)')] if f=='WARPTHEOREM.md' else t
def put(f,a,b,who,why,n=1):
    "every place of the old words in that file (the record part of WARPTHEOREM.md left alone)"
    global bad
    t=head(f); tail=T[f][len(t):]
    if b=='' : p=re.escape(u(a)+'\n')
    elif '\t' in u(a): p=re.escape(u(a))
    else: p=pat(a)
    k=len(re.findall(p,t))
    if k!=n: bad+=1; print('BAD',k,n,f,who,'|',a[:100]); return
    T[f]=re.sub(p,lambda _:u(b),t)+tail
    Z.append([str(len(Z)),f,a.replace('\n','⏎'),b.replace('\n','⏎'),'register',who+('; '+why if why else ''),'carried (1066)'])
def both(f,a,b,who,why='',n=1):
    put(f,a,b,who,why,n)
    if f in('ROWS-998.tsv','PREMISES-998.tsv','STATEMENT-998.md') and '\t' not in u(a):
        k=len(re.findall(pat(a),head('WARPTHEOREM.md')))
        if k: put('WARPTHEOREM.md',a,b,who,'the same in the theorem\'s own page',k)
def mark(F,n,w): marks.setdefault(F,{})[str(n)]=w
C='carried (1066)'
F='CHECK-GIVENS-1044.tsv'
def cutend(x):                                                        # the same change, told no longer than it has to be
    for z in (' what the hole then holds',' what that hole holds',' what the'):
        if x.endswith(z): return x[:-len(z)]
    return x
for n in (32,33,34,35):
    r=L[F][str(n)]; a,b=cutend(r[2]),cutend(r[3])
    if n==32: a,b='Where n held '+a,'Where n held '+b
    put(r[1],a,b,F+' %d'%n,''); mark(F,n,C)
mark(F,41,'taken over by rows 22 to 65 of CHECK-HOME-1061.tsv (1066)')
for n in range(42,49): mark(F,n,'not taken: the statement keeps its pairs (1066)')
F='CHECK-QUESTIONS-1042.tsv'
for n in (32,33,34,35): r=L[F][str(n)]; put(r[1],r[2],r[3],F+' %d'%n,''); mark(F,n,C)
F='CHECK-RELATIVITY-1047.tsv'
for n in range(62,75): r=L[F][str(n)]; both(r[1],r[3],r[4],F+' %d'%n); mark(F,n,C)
F='CHECK-HOLES-1051.tsv'
for n in (72,73,74): r=L[F][str(n)]; put(r[1],r[4],r[5],F+' %d'%n,''); mark(F,n,C)
mark(F,75,C+', a new line'); mark(F,77,C+', as a note beside GATHER'); mark(F,78,'carried (1066) with row 34 of CHECK-GIVENS-1044.tsv')
F='CHECK-HOME-1061.tsv'
for n in range(22,66):
    r=L[F][str(n)]
    if r[1]=='ROWS-998.md': mark(F,n,'not carried: the page that M saw at 1018 is kept as it was sent'); continue
    gone='the line goes' in r[4]
    a,b=r[3],('' if gone else r[4])
    if n==24: b=b.replace('0: on second roads only: G1 G3','0: on second roads only: OURS O3s G1 G3')
    put(r[1],a,b,F+' %d'%n,'the line goes' if gone else '',2 if 'stands 2 times' in r[5] else 1); mark(F,n,C)
F='CHECK-ELLOBSERVER-1063.tsv'
for n in (13,14,15,16): r=L[F][str(n)]; both(r[1],r[3],r[4],F+' %d'%n); mark(F,n,C)
mark(F,17,'not carried: that line stands in the part kept as the record (until 1017)')
F='CHECK-KEEPER-1042.tsv'
for n in (24,25): r=L[F][str(n)]; both(r[1],r[2],r[3],F+' %d'%n); mark(F,n,C)
for n in (26,27): mark(F,n,C+', a new line')
for n in range(40,49): mark('CHECK-SIDES-1053.tsv',n,'taken over by rows 22 to 65 of CHECK-HOME-1061.tsv (1066)')
mark('CHECK-SHORTGRAV-1049.tsv',29,'taken over by row 24 of CHECK-HOME-1061.tsv (1066)')
# what the board brings into line beside them
own='the board, beside them'
both('PREMISES-998.tsv','GATHER¦Something gathers','GATHER¦Something gathers',own,'unchanged') if False else None
g=next(l for l in T['PREMISES-998.tsv'].split('\n') if l.startswith('GATHER\t')); assert g.endswith('\ta source')
note='a source. Light isn\'t asked for: anything will do that is all within the hole\'s width at once. Left to itself it gets there just if, grain by grain, distance times sideways speed is under the hole\'s width times light\'s speed, and it doesn\'t push itself apart (1051)'
put('PREMISES-998.tsv','1: SOURCEs¦yes¦a source','1: SOURCEs¦yes¦'+note,own,'GATHER: CHECK-HOLES-1051.tsv 77')
put('WARPTHEOREM.md','| 1: SOURCEs | yes | a source |','| 1: SOURCEs | yes | '+note+' |',own,'the same in the theorem\'s own page')
tight="TIGHT¦In and out bends so tightly, and our plane is so thin and its two sides so alike (SIDES), that the bulk's bend by itself holds a hole with room for N bits on our plane while it is written: (w/l_P)² + 2.4 ℓ/l_P ≤ 0.069 N, with w the root mean square depth of our plane's weight.¦0: on second roads only: OURS O3s¦no¦gravity's pull: one that bends at anything over 12 nm shuts it out; weighed closer than that, with our plane's thickness, it can be shown"
k=L['CHECK-KEEPER-1042.tsv']['27'][3].replace(' ¦ ','¦')
two="TWOENDS¦The README's hole begins as one of the two ends of one object; the other end lies on position n's plane. Between the two lie as many pairs as PAIRS asks. If both ends are in one sky, the same lines run in at the one and out at the other.¦0: on second roads only: R5 OURS O3s¦no¦nothing in sight: a pair torn out asks a pull 1e7; 6e9 times over what our plane bears; a long hole that parts asks two ends held apart"
last=T['PREMISES-998.tsv'].rstrip('\n').split('\n')[-1]; assert last.startswith('STEADY\t')
put('PREMISES-998.tsv',last.replace('\t','¦'),last.replace('\t','¦')+'⏎'+tight+'⏎'+k+'⏎'+two,own,'three second roads get a name: CHECK-KEEPER-1042.tsv 26, 27, CHECK-HOLES-1051.tsv 75; TIGHT names SIDES, which it needs')
put('WARPTHEOREM.md','**The premises.** Thirteen more are used on second roads alone: SIDES, BEND, BELL,','**The premises.** Sixteen more are used on second roads alone: SIDES, TIGHT, THREAD, TWOENDS, BEND, BELL,',own,'the count with the three')
how='**How it stands (1044, 1045).** The trip is computed and theorized until the device is built and tested or outside institutions bring the data. If the theorem\'s named givens hold, the object stands at position n, where n shares its README. The givens have support, not proof.'
put('STATEMENT-998.md','## 1. One line in front, and the opening','## 1. How it stands, one line in front, and the opening⏎'+how+'⏎',own,'CHECK-GIVENS-1044.md, 5')
put('WARPTHEOREM.md','*README: the definition of a thing, written as a list of bits.',how+'⏎⏎*README: the definition of a thing, written as a list of bits.',own,'the same in the theorem\'s own page')
put('STATEMENT-998.md',"1036,⏎1040 and 1041, each on M's yes.","1036, 1040, 1041 and 1066 (`WORDS-1066.tsv`), each on M's yes.",own,'')
put('STATEMENT-998.md','and what changed at 1040 in part 6.','what changed at 1040 in part 6, and what at 1066 in part 7.',own,'')
put('WARPTHEOREM.md','1040 and 1041 (those items name the lists)','1040, 1041 and 1066 (those items name the lists)',own,'')
for f in T:
    if f.endswith('.md'): pass
i=src.index('# lines over the record'); j=src.index("print(len(done),'bad'"); exec(src[i:j])
s=T['STATEMENT-998.md'].rstrip('\n')
T['STATEMENT-998.md']=s+"""
## 7. What changed at 1066, on M's yes
| before | now | why |
|---|---|---|
| fifteen givens, SIDES among them | fourteen; LOADED says how hard the lines have to hold | the hole only has to be drawn back harder than it is drawn off; quite unlike sides do, with some ten thousand times as many lines (1065, `CHECK-HOME-1061.md`) |
| pairs «with the hole» | pairs «with what brings the README in» | a hole made at one go begins nearly empty (1044, 1051) |
| «the hole that one flash makes» (OURS) | «by one flash of gamma rays or in any other way …» | no hole that anyone sees is known to come from a flash (1051) |
| clocks and rulers unsaid in nine rows and givens | said; «beforehand» is told for every observer; left and right, and the moment of a list, in `TABLE-998.md` | 1046, 1047 |
| «n's ℓ» in H2txs | «the length over which the bulk bends beside n» | ℓ is how deep gravity reaches from where one lives (942, 1063) |
| – | how it stands, in front | 1044, 1045 |
| – | TIGHT, THREAD, TWOENDS, on second roads only | 1042, 1051 |
"""
print(len(Z)-1,'changes; bad',bad,sorted(T))
for f in T:
    if f.endswith('.md'): print(f,'long',[(k+1,len(x)) for k,x in enumerate(T[f].split('\n')) if len(x)>121 and not x.startswith('|') and x not in set(rd(f).split('\n'))])
if bad: sys.exit(1)
out=D if '--write' in sys.argv else '/tmp/claude-0/s/274122499401/scratchpad/r1066/out/'
import os; os.makedirs(out,exist_ok=True)
for f,t in T.items(): open(out+f,'w',encoding='utf8',newline='').write(t)
for F,m in marks.items():
    R=[l.split('\t') for l in rd(F).rstrip('\n').split('\n')]
    for r in R:
        if r[0] in m: r[-1]=m[r[0]]
    open(out+F,'w',encoding='utf8',newline='').write('\n'.join('\t'.join(r) for r in R)+'\n')
open(out+'WORDS-1066.tsv','w',encoding='utf8',newline='').write('\n'.join('\t'.join(r) for r in Z)+'\n'); print('written to',out)
