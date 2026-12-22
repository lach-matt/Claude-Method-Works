import os
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/ptr'
exec(open(S+'/items.py').read())
P='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-TR.md'
s=open(P).read()
body=s[:s.index('### Placement')]
def lineno(f,blk):
    t='\n'+open(f).read(); i=t.index('\n'+blk+'\n'); return t[:i].count('\n')+1
def rng(f,blk):
    a=lineno(f,blk); n=blk.count('\n')
    return ('line %d'%a) if n==0 else 'lines %d–%d'%(a,a+n)
def hf(c): return S+'/h_%s.md'%CH[c]
def bf(c):
    f=S+'/b_%s.md'%CH[c]
    return f if os.path.exists(f) else hf(c)
setA="""(h, 1/100, 1/100) is *admissible* if, for some γ_(Υ,H) > 0, the damping value h, the parameter γ_(Υ,H) of the horizon
modification and the gauge values e_Υ = γ_Υ = 1/100 meet the conditions that [[thm:vi-c-2-1]] places on them, so that
[[thm:settling]] is proved there."""
setB="""(h, 1/100, 1/100) is *admissible* if (h, γ_(Υ,H), 1/100, 1/100) is an admissible point of the damping and gauge
parameters ([[def:vi-c-admissible]]) for some γ_(Υ,H) > 0, so that [[thm:settling]] is proved there
([[thm:vi-c-adm-holds]])."""
scA="""not decide whether there is one: the conditions on h include properties of □^C_b that [[thm:iii-e-1-1]] asserts and
that this paper proves only for h below thresholds whose existence is proved and whose values are not determined, and
the conditions on the gauge values include those that [[rem:ec-point-outside]] records as not decided at
(γ_Υ, e_Υ) = (1/100, 1/100). The two other restrictions, h ≥ h_m and h ∉ 𝖩, are those under which the proof at"""
scB="""not decide whether there is one: the conditions of [[def:vi-c-admissible]] that [[rem:ec-point-outside]] lists as not
decided at the computational point are not decided at any such h either, those on □^C_b being proved only for h below
thresholds whose existence is proved and whose values are not determined, and the one on □^Υ_b not involving h. The
two other restrictions, h ≥ h_m and h ∉ 𝖩, are those under which the proof at"""
for o in (setA,scA):
    assert ('\n'+body).count('\n'+o+'\n')==1, o[:60]
def blk(x): return '\n'+x+'\n'
out=[]
W=out.append
W("""### Placement

Each item names the place, the old text and the new text. Old and new texts are given as the lines of the chapter
source, with the chapter's indentation, each preceded by a line ending "Old:" or "New:". The proof file P-ADM, under
review, is to be merged first, and its items 32, 33, 43, 50 and 52 change the places of items 2, 3, 5, 6 and 8 here.
Where the texts differ, an item gives form A, against the chapters at fb87f2fc, and form B, against the chapters after
P-ADM, with that file's new texts as they stand when this is written; the old texts of form B are to be checked
against P-ADM as merged. Each old text occurs exactly once in its chapter in each form. Line numbers serve only to find
the place: those of form A are the lines at fb87f2fc, those of form B the lines after every item of P-ADM in the same
chapter has been applied.

*1. Where the section goes.* The section above, from its heading through the paragraph after [[prop:tr-fail]], is
inserted in [[ch:explicit-constants]] immediately before the heading of [[sec:ec-linear]], "The first constants of the
linear theory" (line %d in form A, %d in form B), that is after [[rem:uc-data-order-limits]], the last statement of
[[sec:uc-data-order]], with one blank line before and one after. It defines sec:tr, def:tr-exceptional,
thm:tr-transfer, rem:tr-scope, sec:tr-split, lem:tr-split, eq:tr-split, eq:tr-dh, eq:tr-gb, eq:tr-aj, sec:tr-roots,
lem:tr-c-v, eq:tr-vslope, lem:tr-small, lem:tr-large, lem:tr-slopes, sec:tr-inputs, prop:tr-eps, prop:tr-inputs,
sec:tr-proof, sec:tr-exceptional, prop:tr-measure and prop:tr-fail, none of which is defined elsewhere. Its two tables
are of the size of those of [[lem:ec-gauge-gap]] and [[prop:gap-sums]] and stay in the text. It uses
[[lem:ec-lb-ind]], [[lem:ec-lb-rounds]] and [[thm:ec-lb-proved]], which stand earlier in the chapter, and
[[prop:s14-scalar-every-h]] and [[prop:t49-simple]] of [[ch:s14]]. No number already printed in any chapter changes.
In form A the section is inserted as it stands. In form B two of its sentences change (item 1b).
""" % (lineno(hf('71'),'### The first constants of the linear theory {#sec:ec-linear}'),
       lineno(bf('71'),'### The first constants of the linear theory {#sec:ec-linear}')))
W("""*1b. The section, form B only.* In the paragraph *Setting*, the last three lines. Old:
%s
New:
%s
In [[rem:tr-scope]], its second to fifth lines. Old:
%s
New:
%s""" % (blk(setA),blk(setB),blk(scA),blk(scB)))
heads={
'2':'[[ch:explicit-constants]], its opening paragraph',
'3':'[[rem:ec-point-outside]], the end of its last sentence',
'4':'[[rem:ec-lb-unbounded]], its last two lines',
'5':'[[ch:theorems]], the list of further results, the item on the constants',
'6':'[[ch:scope]], [[sec:scope-constants]], the sentence on the computational point',
'7':'[[ch:s14]], [[rem:s14-eps-ind-scope]], the sentence on what changes for h ∈ 𝖧',
'8':'[[rem:uc-data-order-limits]], the clause on d',
}
after={'2':'item 32','3':'item 33 (Part C of that file)','5':'item 50','6':'item 52','8':'item 43'}
for k in ['2','3','4','5','6','7','8']:
    c,oa,na,ob,nb=I[k]
    if ob is None:
        note={'4':' The old text is the two lines that follow P-ADM\'s item 41, unchanged by it, so the item is the same in both forms.',
              '7':' P-ADM does not change these lines, so the item is the same in both forms.'}[k]
        W("""*%s. %s (%s in form A, %s in form B).*%s Old:
%s
New:
%s""" % (k,heads[k],rng(hf(c),oa),rng(bf(c),oa),note,blk(oa),blk(na)))
    else:
        W("""*%s. %s.* Form A (%s). Old:
%s
New:
%s
Form B, after %s of P-ADM (%s). Old:
%s
New:
%s""" % (k,heads[k],rng(hf(c),oa),blk(oa),blk(na),after[k],rng(bf(c),ob),blk(ob),blk(nb)))
W("""*9. Unchanged.* [[def:ec-point]], [[thm:uc-integer]] and every statement at the computational point keep their texts
and numbers; [[cor:s14-eps-ind-point]] stands, h = 10⁻⁶ being the point at which the enclosures of [[ch:s14]] are made;
[[lem:ec-lb-ind]], [[thm:ec-lb-proved]] and their consequences stand, and [[prop:tr-eps]] and [[prop:tr-fail]] use
them. No result of the new section is used outside [[ch:explicit-constants]]. P-ADM's items 41 and 44 and its
suggested texts for [[ch:s14]] do not overlap any item here.
""")
place='\n'.join(out)
new=body+place
open(P,'w').write(new)
print('written; placement lines',place.count('\n'))

# post-process: wrap over-long prose lines in the placement section
import re
s=open(P).read()
i=s.index('### Placement')
head,tail=s[:i],s[i:]
L=tail.split('\n'); out=[]
bad=re.compile(r'^(\+ |- |\* |> |#|=|\|)')
for l in L:
    if len(l)<=120: out.append(l); continue
    words=l.split(' '); cur=''
    for w in words:
        if cur and len(cur)+1+len(w)>120:
            out.append(cur); cur=w
        else:
            cur=w if not cur else cur+' '+w
    out.append(cur)
for a,b in zip(out,out[1:]):
    assert not (a.strip() and bad.match(b)), b
open(P,'w').write(head+'\n'.join(out))
