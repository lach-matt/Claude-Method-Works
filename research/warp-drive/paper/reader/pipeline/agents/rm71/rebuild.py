import re, sys, hashlib
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rm71/'
src=open(S+'src.md',encoding='utf-8').read().split('\n')
old=open(S+'old71.md',encoding='utf-8').read()
new=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/71-explicit-constants.md',encoding='utf-8').read()
def L(a,b): return '\n'.join(src[a-1:b])
def rx(p): return r'\s+'.join(re.escape(w) for w in p.split())
def norm(s): return ' '.join(s.split())
# quoted phrases from the Placement section, joined over its line wraps
def q(a,b):
    return norm(' '.join(src[a-1:b]))
ranges=[
 ('1','[[thm:ii-g-2-1]] is applied in the proof of','([[thm:loss-d]]).',319,325,None),
 ('2','[[def:ec-accounted-loss]], and d_NM the loss with which','d = d_acc, [[thm:ii-g-2-1]] is applied at the regularity N_NM = 21d_NM + 6, d_NM ≥ d_acc, and:',330,334,4),
 ('3','the index sets. At the computational point [[thm:uc-integer]] evaluates','at most one below 3.30029 × 10⁵¹.',339,341,2),
 ('4','([[eq:ii-g-2-5]]). *d_NM ≥ d_acc.* Hypothesis (iii)','is one of the three whose largest is d_NM. By',346,349,3),
 ('5','d_NM with which [[thm:iii-k-3-2]] applies [[thm:ii-g-2-1]] (d ≥ d_acc, [[thm:loss-d]]), and let the Nash–Moser',None,354,355,1),
 ('6','through the charge max(2, d_BG). For d_NM, and so for N_NM,','so that d_NM equals it ([[thm:uc-integer]]). Given ε_K, the explicit part',362,365,3),
 ('7a','loss of the map Φ of [[thm:iii-j-2-4]], which governs the two other components of d_NM ([[lem:uc-phi-loss]]). Memberships',None,370,370,1),
 ('7b','and d_NM are at most an integer D_acc < 1.57157·10⁵⁰, the largest single-step loss being below 6.4368·10³⁵','against the lower bound 1.2497·10²⁴; [[rem:uc-missing]] states what the bound rests on. Throughout',376,378,2),
 ('8b','[[lem:ii-g-4-1]], are at most d_Φ + 8 = 62N_Λ + 10, and d_NM = max(d_R, d_FM, d_Ψ), with d_R ≥ d_acc the accounted loss',None,384,384,1),
 ('8c','[[prop:iii-j3-5-4]] follows the proof of [[thm:iii-j-2-4]] step by step; so d_Ψ ≤ d_Φ + 8 as well. d_NM is the largest','21d_NM + 6 is the regularity of',389,391,3),
 ('11a','    d_acc ≤ D_acc,     d_NM = d_R ≤ D_NM := D_acc,',None,402,402,1),
 ('11b','The two other components of d_NM satisfy d_FM, d_Ψ ≤ 1,038,326,399,999,948. At a level β ∈ (3, α],',None,407,408,1),
 ('11c','c_* < C_*. As d_R ≥ d_acc ≥ 3R > 1.2497·10²⁴','d_FM and d_Ψ are [[lem:uc-lambda]] (d). N_NM = 21d_NM + 6 by [[thm:loss-d]]. The statements at the levels above 3 are',413,415,3),
 ('12','K < 1.22077·10¹⁴ ([[rem:ec-upper-point]]), instead of by M_c C_*,','constructions produce are bounded in this paper only by k̄(λ).',420,422,3),
 ('13','products ([[def:uc-choice]], [[def:cs-choices]]), d_acc and d_NM are at most','most one below 3.30029 × 10⁵¹ ([[thm:uc-integer]]). That parameter point lies outside the set on which [[thm:settling]]',428,430,2),
 ('14','the logarithmic orders that the level steps produce, which this paper bounds only by k̄(λ) ([[rem:cs-sharpness]]).',None,435,438,1),
]
inline=[
 ('8a','(The loss of Φ and the two other components of d_NM.)','(The loss of Φ and the losses of the other two results.)'),
 ('9','(ii) d_NM = max(d_R, d_FM, d_Ψ) with','(ii) d_NM ≥ max(d_R, d_FM, d_Ψ) with'),
 ('10a','If d_R > 62N_Λ + 10, then d_NM = d_R.','If d_R > 62N_Λ + 10, then d_R = max(d_R, d_FM, d_Ψ).'),
 ('10b','d_NM = max(d_R, d_FM, d_Ψ) with d_FM, d_Ψ ≤ 62N_Λ + 10.','d_FM, d_Ψ ≤ 62N_Λ + 10.'),
]
txt=old
spans=[]
for name,st,en,a,b,nl in ranges:
    ms=list(re.finditer(rx(st),txt))
    if name=='11a':
        ms=[m for m in re.finditer(r'(?m)^.*\{#eq:uc-integer\}$',txt)]
    assert len(ms)==1,(name,len(ms))
    s=ms[0].start()
    if name=='11a':
        e=ms[0].end()
    elif en is None:
        e=ms[0].end()
    else:
        me=re.compile(rx(en)).search(txt,ms[0].end())
        cnt=len(re.findall(rx(en),txt))
        e=me.end()
        if cnt>1: print(name,'end phrase occurs',cnt,'times; first after start at offset',me.start())
    # extend to line boundaries? check
    ls = s==0 or txt[s-1]=='\n'
    le = e==len(txt) or txt[e]=='\n'
    nlines=txt[s:e].count('\n')+1
    print(name,'line-start',ls,'line-end',le,'old lines',nlines,'expected',nl, 'old line no', txt[:s].count('\n')+1)
    newtext=L(a,b)
    if name=='11a': newtext=src[401]
    txt=txt[:s]+newtext+txt[e:]
for name,o,n in inline:
    c=len(re.findall(rx(o),txt))
    assert c==1,(name,c)
    m=re.search(rx(o),txt)
    assert '\n' not in m.group(0),(name,'spans lines')
    txt=txt[:m.start()]+n+txt[m.end():]
    print(name,'inline ok, line',txt[:m.start()].count('\n')+1)
# insert part one after rem:cs-sharpness's last line, before sec:ec-linear heading
h='### The first constants of the linear theory {#sec:ec-linear}'
i=txt.index(h)
assert txt[i-2:i]=='\n\n'
txt=txt[:i]+L(1,301)+'\n\n'+txt[i:]
print('rebuilt == actual:',txt==new)
if txt!=new:
    a=txt.split('\n'); b=new.split('\n')
    import difflib
    for l in difflib.unified_diff(a,b,lineterm='',n=1): print(l)
