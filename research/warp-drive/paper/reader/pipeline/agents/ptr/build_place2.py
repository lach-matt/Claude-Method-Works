import sys,re
sys.path.insert(0,'/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/ptr')
from wrap import wrap_text2
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/ptr'; HEADC='8d583306'
exec(open(S+'/items2.py').read())
P='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-TR.md'
s=open(P).read()
body=s[:s.index('### Placement')]
def fpath(c,base): return (S+'/ub/chapters/%s.md' if base=='ub' else S+'/headch/%s.md')%CH[c]
def lineno(f,blk):
    t='\n'+open(f).read(); assert t.count('\n'+blk+'\n')==1,(f,blk[:50]); i=t.index('\n'+blk+'\n'); return t[:i].count('\n')+1
def rng(f,blk):
    a=lineno(f,blk); n=blk.count('\n'); return ('line %d'%a) if n==0 else 'lines %d–%d'%(a,a+n)
def blk(x): return '\n'+x+'\n'
H='### The first constants of the linear theory {#sec:ec-linear}'
out=[]
W=out.append
W(wrap_text2('''### Placement

Each item names the place, the old text and the new text. Old and new texts are given as the lines of the chapter source, with the chapter's indentation, each preceded by a line ending "Old:" or "New:". The texts in chapter 71 (items 1–4 and 8) are given against that chapter as the proof files P-UB1 and P-UB2 leave it: those files replace its texts at items 2 and 4 and the statements this section cites ([[prop:uc-dependence]], [[lem:is-z3]], [[lem:is-gap-z]], [[cor:is-lower]], the new [[prop:is-lambda]], [[thm:is-gap]] and [[prop:is-count]]), and this section is to be merged after them. Items 5–7 are given against the chapters at %s, which those files do not change at these places. Each old text occurs exactly once in its chapter in the form stated, and line numbers, which serve only to find the place, are those of that form.''' % HEADC))
W('')
W(wrap_text2('''*1. Where the section goes.* The section above, from its heading through the paragraph after [[prop:tr-mu-small]], is inserted in [[ch:explicit-constants]] immediately before the heading of [[sec:ec-linear]], "The first constants of the linear theory" (line %d of chapter 71 after P-UB1 and P-UB2), that is after [[rem:uc-data-order-limits]], the last statement of [[sec:uc-data-order]], with one blank line before and one after. It defines sec:tr, def:tr-exceptional, thm:tr-transfer, rem:tr-scope, sec:tr-split, lem:tr-split, eq:tr-split, eq:tr-dh, eq:tr-gb, eq:tr-aj, sec:tr-roots, lem:tr-c-v, eq:tr-vslope, lem:tr-small, lem:tr-large, lem:tr-slopes, sec:tr-inputs, prop:tr-eps, prop:tr-inputs, sec:tr-lambda, def:tr-excess, lem:tr-z3, prop:tr-lambda, sec:tr-proof, sec:tr-exceptional, prop:tr-measure, prop:tr-fail and prop:tr-mu-small, none of which is defined elsewhere. Its two tables are of the size of those of [[lem:ec-gauge-gap]] and [[prop:gap-sums]] and stay in the text. It uses [[lem:ec-lb-ind]], [[lem:ec-lb-rounds]], [[thm:ec-lb-proved]] and the results of P-UB1 and P-UB2 named above, which stand earlier in the chapter, and [[prop:s14-scalar-every-h]], [[prop:t49-simple]] and [[cor:t49-right]] of [[ch:s14]]. No number already printed in any chapter changes.''' % lineno(S+'/ub/chapters/71-explicit-constants.md',H)))
W('')
heads={'2':'[[ch:explicit-constants]], its opening paragraph, after the sentence on the computational point','3':'[[rem:ec-point-outside]], the end of its last sentence','4':'[[rem:ec-lb-unbounded]], its last two lines','5':'[[ch:theorems]], the list of further results, the item on the constants','6':'[[ch:scope]], [[sec:scope-constants]], the sentence on the computational point','7':'[[ch:s14]], [[rem:s14-eps-ind-scope]], the sentence on what changes for h ∈ 𝖧','8':'[[rem:uc-data-order-limits]], the clause on d'}
for k in ['2','3','4','5','6','7','8']:
    c,base,o,n=I[k]
    f=fpath(c,base)
    form='chapter 71 after P-UB1 and P-UB2' if base=='ub' else 'the chapter at %s'%HEADC
    note=''
    if k=='4': note=' The old text is that of P-UB2.'
    if k=='3' or k=='8': note=' P-UB1 and P-UB2 leave these lines as they are at %s.'%HEADC
    W(wrap_text2('*%s. %s (%s of %s).*%s Old:'%(k,heads[k],rng(f,o),form,note)))
    W(blk(o)); W('New:'); W(blk(n))
W(wrap_text2('''*9. Unchanged.* [[def:ec-point]], [[thm:uc-integer]], [[prop:uc-dependence]] and every statement at the computational point keep their texts and numbers; [[cor:s14-eps-ind-point]] stands, h = 10⁻⁶ being the point at which the enclosures of [[ch:s14]] are made; [[lem:ec-lb-ind]], [[thm:ec-lb-proved]], [[cor:is-lower]] and their consequences stand, and [[prop:tr-eps]], [[prop:tr-fail]] and [[prop:tr-mu-small]] use them. No result of the new section is used outside [[ch:explicit-constants]].'''))
W('')
open(P,'w').write(body+'\n'.join(out))
print('ok')
