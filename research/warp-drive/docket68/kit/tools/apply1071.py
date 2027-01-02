import re,sys,csv,os
S='/tmp/claude-0/s/274122499401/scratchpad/'
src=open(S+'apply1036.py',encoding='utf8').read(); exec(src[:src.index("files={'WORDS-1033-R.tsv'")])
A=open(S+'r1066/apply1066.py',encoding='utf8').read(); exec(A[A.index("u=lambda s"):A.index("marks={}")+len("marks={}")])
def tab(f): return {r[0]:r for r in csv.reader(rd(f).splitlines(),delimiter='\t',quoting=csv.QUOTE_NONE)}
exec(A[A.index("def head(f):"):A.index("def both(f")].replace('carried (1066)','carried (1071)'))
def mark(F,n,w): marks.setdefault(F,{})[str(n)]=w
C='carried (1071)'
I='CHECK-INTURN-1067.tsv'; G='CHECK-GRIP-1068.tsv'; L='CHECK-LONGHOLE-1067.tsv'; X='CHECK-EXPERIMENT-1043.tsv'
ti,tg,tl,tx=tab(I),tab(G),tab(L),tab(X)
html_=[]                                                             # the map's share goes with the map's own step
def go(F,t,n,a=3,b=4,f=1):
    r=t[str(n)]
    if r[f]=='chainmap.html': html_.append((F,n)); mark(F,n,C); return
    put(r[f],r[a],r[b],F+' %d'%n,''); mark(F,n,C)
for n in (25,26): go(G,tg,n)
for n in (1,2,3,5,6,7,8,9,10,11,12,13,14,15,16): go(I,ti,n)
go(L,tl,14)
# B3s: t is counted from the flash, and the round inside has its own ground now
put('ROWS-998.tsv','(∀ t ≥ 26β, inside(H,t) = Ȳ) ∧','(∀ t ≥ 26β after the flash, inside(H,t) = Ȳ) ∧','the board, beside them','from when t is counted')
for f in ('ROWS-998.tsv','WARPTHEOREM.md'): put(f,'rows_f_B.py (n03); inside: row O1bs;',"rows_f_B.py (n03); inside: row O1bs, and round from some 26 beats on, by numbers: check_inturn_1067.py (c04, c09);",'the board, beside them','TURN no longer says round, so B3s shows it itself')
go(X,tx,36,2,3); mark(X,37,C)
# the board, beside them
own='the board, beside them'
put('STATEMENT-998.md','1040 and 1041 and 1066' if False else '1040, 1041 and 1066 (`WORDS-1066.tsv`), each on M\'s yes.','1040, 1041, 1066 (`WORDS-1066.tsv`) and 1071 (`WORDS-1071.tsv`), each on M\'s yes.',own,'')
put('STATEMENT-998.md','and what at 1066 in part 7.','what at 1066 in part 7, and what at 1071 in part 8.',own,'')
put('WARPTHEOREM.md','1040, 1041 and 1066 (those items name the lists)','1040, 1041, 1066 and 1071 (those items name the lists)',own,'')
put('TABLE-998.md','*[2027-01-01, its first edition.]*','*[2027-01-01, its first edition; since 2027-01-02 its second, for one slip on line t9 (1043, 1071).]*',own,'by the table\'s own rule')
put('TABLE-998.md','t8, t9, k2). A slip found later makes a new edition; the row stays.*','t8, t9, k2). A slip found later makes a new edition; the row stays. The second edition (1071) tells both hands where a sulphur of two arms is joined to an oxygen, a sulphur or a selenium of two: there the turn has a ridge of 7 to 9 kT. No body\'s count moves.*',own,'')
i=src.index('# lines over the record'); j=src.index("print(len(done),'bad'"); exec(src[i:j])
T['STATEMENT-998.md']=T['STATEMENT-998.md'].rstrip('\n')+"""
## 8. What changed at 1071, on M's yes
| before | now | why |
|---|---|---|
| «no row gives that», and no word of what it asks | it asks two things, each a yes or no for every observer: our side ends as the README is in; the hole and n's plane meet and stay together till all is out | the one claim left of four open questions (1042, 1067); what would do it is known by law, and isn't named, so that no other way is shut out (`CHECK-GRIP-1068.md`) |
| TURN: «turns round …, the inside is round and goes as one» | «turns round as one …», without «round» | that the inside is round follows, from some 26 beats after the flash on, and B3s says so; before that it's false (`CHECK-INTURN-1067.md`) |
| PAIRS: the pairs alone | the pairs, and room in the hole for whatever more glows out than comes in | pairs take the README's share and not the rest; with few kinds of charge the hole has to grow, which 162 doesn't have and 940 allows (`CHECK-INTURN-1067.md`) |
| TWOENDS: «asks two ends held apart» | with how much, 1.6e35; 2.5e32 N; loose ends fall together again | `CHECK-LONGHOLE-1067.md` |
| table of joins, t9: a turn at O or S that bears only H isn't told | but it is where a sulphur is joined to O, S or Se of two arms | two hands had one list (`CHECK-EXPERIMENT-1043.md`, k13) |
"""
# the one line of the program
P='lemmas/table_998.py'; r=tx['37']; T[P]=rd(P); k=T[P].count(r[2]); assert k==1,k
T[P]=T[P].replace(r[2],r[3]); Z.append([str(len(Z)),P,r[2],r[3],'register',X+' 37',C])
print(len(Z)-1,'changes; bad',bad,sorted(T)); print('map:',html_)
for f in T:
    if f.endswith('.md'): print(f,'long',[(k+1,len(x)) for k,x in enumerate(T[f].split('\n')) if len(x)>121 and not x.startswith('|') and x not in set(rd(f).split('\n'))])
if bad: sys.exit(1)
out=D if '--write' in sys.argv else S+'r1071/out/'
os.makedirs(out+'lemmas',exist_ok=True)
for f,t in T.items(): open(out+f,'w',encoding='utf8',newline='').write(t)
for F,m in marks.items():
    R=[l.split('\t') for l in rd(F).rstrip('\n').split('\n')]
    for r in R:
        if r[0] in m: assert 'proposal' in r[-1],r; r[-1]=m[r[0]]
    open(out+F,'w',encoding='utf8',newline='').write('\n'.join('\t'.join(r) for r in R)+'\n')
open(out+'WORDS-1071.tsv','w',encoding='utf8',newline='').write('\n'.join('\t'.join(r) for r in Z)+'\n'); print('written to',out)
