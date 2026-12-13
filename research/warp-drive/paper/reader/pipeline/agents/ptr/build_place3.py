import sys
sys.path.insert(0,'/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/ptr')
from wrap import wrap_text2
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/ptr'; HEADC='9d133b0c'
exec(open(S+'/items3.py').read())
P='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-TR.md'
s=open(P).read()
body=s[:s.index('### Placement')]
def fpath(c): return S+'/hd/chapters/%s.md'%CH[c]
def lineno(f,blk):
    t='\n'+open(f).read(); assert t.count('\n'+blk+'\n')==1,(f,blk[:50]); i=t.index('\n'+blk+'\n'); return t[:i].count('\n')+1
def rng(f,blk):
    a=lineno(f,blk); n=blk.count('\n'); return ('line %d'%a) if n==0 else 'lines %d–%d'%(a,a+n)
def blk(x): return '\n'+x+'\n'
H='### The first constants of the linear theory {#sec:ec-linear}'
out=[]; W=out.append
W('### Placement')
W('')
W(wrap_text2('''Each item names the place, the old text and the new text. Old and new texts are given as the lines of the chapter source, with the chapter's indentation, each preceded by a line ending "Old:" or "New:". All items are given against the chapters at HEAD %s, which are those of ebc73adf. Each old text occurs exactly once in its chapter, and line numbers, which serve only to find the place, are those of that form.''' % HEADC))
W('')
W(wrap_text2('''*1. Where the section goes.* The section above, from its heading through the paragraph after [[prop:tr-mu-small]], is inserted in [[ch:explicit-constants]] immediately before the heading of [[sec:ec-linear]], "The first constants of the linear theory" (line %d of chapter 71), that is after [[rem:uc-data-order-limits]], the last statement of [[sec:uc-data-order]], with one blank line before and one after. It defines sec:tr, def:tr-exceptional, thm:tr-transfer, rem:tr-scope, sec:tr-split, lem:tr-split, eq:tr-split, eq:tr-dh, eq:tr-gb, eq:tr-aj, sec:tr-roots, lem:tr-c-v, eq:tr-vslope, lem:tr-small, lem:tr-large, lem:tr-slopes, sec:tr-inputs, prop:tr-eps, prop:tr-inputs, sec:tr-lambda, def:tr-excess, lem:tr-z3, prop:tr-lambda, sec:tr-proof, sec:tr-exceptional, prop:tr-measure, prop:tr-fail and prop:tr-mu-small, none of which is defined elsewhere. Its two tables are of the size of those of [[lem:ec-gauge-gap]] and [[prop:gap-sums]] and stay in the text. It uses [[lem:ec-lb-ind]], [[lem:ec-lb-rounds]], [[thm:ec-lb-proved]], [[lem:is-z3]], [[lem:is-gap-z]], [[cor:is-lower]], [[prop:is-lambda]], [[thm:is-gap]], [[prop:is-count]] and [[prop:uc-dependence]], which stand earlier in the chapter, and [[prop:s14-scalar-every-h]], [[prop:np-10-54]], [[prop:t49-simple]] and [[cor:t49-right]] of [[ch:s14]]. No number already printed in any chapter changes.''' % lineno(fpath('71'),H)))
W('')
heads={'2':'[[ch:explicit-constants]], its opening paragraph, after the sentence on the computational point','3':'[[rem:ec-point-outside]], the end of its last sentence','4':'[[rem:ec-lb-unbounded]], its last two lines','5':'[[ch:theorems]], the list of further results, the item on the constants','6':'[[ch:scope]], [[sec:scope-constants]], the sentence on the computational point','7':'[[ch:s14]], [[rem:s14-eps-ind-scope]], the sentence on what changes for h ∈ 𝖧','8':'[[rem:uc-data-order-limits]], the clause on d'}
chn={'71':'chapter 71','03':'chapter 3','90':'chapter 90','33':'chapter 33'}
for k in ['2','3','4','5','6','7','8']:
    c,o,n=I[k]; f=fpath(c)
    W(wrap_text2('*%s. %s (%s of %s).* Old:'%(k,heads[k],rng(f,o),chn[c])))
    W(blk(o)); W('New:'); W(blk(n))
W(wrap_text2('''*9. Unchanged.* [[def:ec-point]], [[thm:uc-integer]], [[prop:uc-dependence]] and every statement at the computational point keep their texts and numbers; [[cor:s14-eps-ind-point]] stands, h = 10⁻⁶ being the point at which the enclosures of [[ch:s14]] are made; [[lem:ec-lb-ind]], [[thm:ec-lb-proved]], [[cor:is-lower]] and their consequences stand, and [[prop:tr-eps]], [[prop:tr-fail]] and [[prop:tr-mu-small]] use them. No result of the new section is used outside [[ch:explicit-constants]].'''))
W('')
open(P,'w').write(body+'\n'.join(out))
print('ok')
