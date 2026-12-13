R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
P=open(R+'proofs/P-T49.md',encoding='utf-8').read().split('\n')
def L(a,b): return '\n'.join(P[a-1:b])
def rd(f): return open(R+'chapters/'+f,encoding='utf-8').read()
def wr(f,t): open(R+'chapters/'+f,'w',encoding='utf-8').write(t)
items=[
 (4,'33-s14-constraint-damping.md',(532,534),(538,541)),
 (3,'33-s14-constraint-damping.md',(519,521),(525,528)),
 (5,'34-s15-linearised.md',(545,545),(549,551)),
 (6,'71-explicit-constants.md',(555,558),(562,566)),
 (7,'71-explicit-constants.md',(572,574),(578,582)),
 (9,'71-explicit-constants.md',(595,595),(599,599)),
 (10,'71-explicit-constants.md',(603,609),(613,617)),
]
for n,f,o,nw in items:
    t=rd(f); old=L(*o); new=L(*nw)
    # whole-line match: wrap in newlines
    k=('\n'+old+'\n')
    assert t.count(k)==1 and t.count(old)==1, (n, t.count(k))
    t=t.replace(k,'\n'+new+'\n'); wr(f,t); print('text',n,'applied in',f)
# text 1: append section after last line of ch33
f='33-s14-constraint-damping.md'; t=rd(f)
anchor='([[prop:t49-vector]]), and the point h = 10⁻⁶ itself lies outside 𝖹 ([[thm:t49-point]]).\n'
assert t.endswith(anchor) and t.count(anchor)==1
sec=L(1,332)
assert sec.startswith('### The exceptional sets') and sec.endswith('for h ∈ 𝖧.')
t=t+'\n'+sec+'\n'; wr(f,t); print('text 1 appended')
# text 2: tables
f='96-tables.md'; t=rd(f)
a='\n*Used in* [[lem:s14-vector-distance]].\n\n### The trace and determinant numerators on Tangherlini space {#sec:tab-s14-numerators}\n'
assert t.count(a)==1
tab=L(334,494)
assert tab.startswith('### Tables for the exceptional sets') and tab.endswith('*Used in* [[prop:t49-pairs]] and [[cor:t49-right]].')
t=t.replace(a,'\n*Used in* [[lem:s14-vector-distance]].\n\n'+tab+'\n\n### The trace and determinant numerators on Tangherlini space {#sec:tab-s14-numerators}\n')
wr(f,t); print('text 2 inserted')
