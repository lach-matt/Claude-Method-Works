import json,re,sys
W='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pg24b_work/'
SRC='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/33-s14-constraint-damping.md'
OUT='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-G24b.md'
E=json.load(open(W+'edits.json'))
src=open(SRC,encoding='utf-8').read()
d={e[0]:e for e in E}
t41n=d['T41'][3].split('\n')
A_old="""and then h small to absorb ‖Aω‖². Then [Hin26a, (5.47)], with WF′(F) ⊂ Ell(𝓛_h) and [[prop:np-10-65-a]] (e), gives
[Hin26a, (5.48)], and finitely many iterations in h^(1/2) give [Hin26a, (5.33)], with δ := 𝔛⁻¹."""
A_new_lines=["and then h small to absorb ‖Aω‖². Let B_0, B_R, E and F be quantisations of b_0, b_R, e and f, and",
"B̃_0 ∈ Ψ_(3b,ħ) elliptic on a neighbourhood of supp a in which A is microsupported. The pairing, the symbol"]+t41n[2:]
A_new='\n'.join(A_new_lines)
o="Ell(𝓛_h), [[prop:iv5-1-2]] gives |⟨Fω, ω⟩|"; assert A_new.count(o)==1
A_new=A_new.replace(o,"Ell(𝓛_h), [[prop:np-10-65-a]] (e) gives |⟨Fω, ω⟩|")
assert max(len(l) for l in A_new.split('\n'))<=121
out=["## 5. Placement\n",
"This part and the crosswalk rows are instructions for merging; they are not chapter text. Each old text is quoted",
"exactly between the fences, and each new text replaces it as a whole, with the line breaks shown. The line numbers are",
"those of the chapter at HEAD (md5 147ca162…) and serve only to find the place. The texts are listed in the order of",
"their place in the chapter; they are pairwise disjoint and may be applied in any order. Equation labels are",
"right-aligned so that no line exceeds 121 characters, also after the labels resolve.\n"]
spans=sorted((src.index(o),i,t,o,n) for i,t,o,n in E)
for s,i,t,o,n in spans:
    l0=src[:s].count('\n')+1; l1=l0+o.count('\n')
    out.append(f"### {i}. {t} (lines {l0}–{l1})\n")
    out.append(f"Old ({o.count(chr(10))+1} lines):\n")
    out.append("```text\n"+o+"\n```\n")
    out.append(f"New ({n.count(chr(10))+1} lines):\n")
    out.append("```text\n"+n+"\n```\n")
    if i=='T41':
        out.append("Variant A of T41, to be used instead of T41 when P-G1's text C33-11 is merged first, as it will be. Its old text is")
        out.append("the end of the new text of C33-11, from its second-to-last line, without the quotation marks of P-G1:\n")
        out.append("```text\n"+A_old+"\n```\n")
        out.append("New:\n")
        out.append("```text\n"+A_new+"\n```\n")
    if i=='T34':
        out.append("P-G1 C33-20 inserts a paragraph before the old text of T34, which T34 replaces. If both are merged, insert the")
        out.append("paragraph of C33-20 before the new text of T34, that is, before its first line, \"This gives, by the proof of")
        out.append("[[prop:iv5-3-1]] (1), …\".\n")
placement='\n'.join(out)+'\n'
head=open(W+'head.md',encoding='utf-8').read(); body=open(W+'body.md',encoding='utf-8').read()
t1=open(W+'tail1.md',encoding='utf-8').read(); t2=open(W+'tail2.md',encoding='utf-8').read()
pre=head+body+placement+t1+t2
# crosswalk rows with pinned sources
lines=pre.split('\n')
rows=[]
for r in open(W+'rows.tsv',encoding='utf-8').read().rstrip('\n').split('\n'):
    lab,src0,name,note=r.split('\t')
    tag='{#'+lab+'}'
    N=next(k for k,l in enumerate(lines,1) if tag in l)
    rows.append('\t'.join([lab,f'paper/reader/proofs/P-G24b.md@PENDING:{N}',name,note]))
open(W+'rows_pinned.tsv','w',encoding='utf-8').write('\n'.join(rows)+'\n')
t3=open(W+'tail3.md',encoding='utf-8').read()
a=t3.index('```text\n')+len('```text\n'); b=t3.index('```',a)
t3=t3[:a]+'\n'.join(rows)+'\n'+t3[b:]
open(OUT,'w',encoding='utf-8').write(pre+t3)
print('written', len((pre+t3).split('\n')))
