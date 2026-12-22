import json, sys, re
sys.path.insert(0,'/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/tools')
from wrapx import wrap as _w
def wrap(t,**k): return _w(t,**k).replace('~',' ')
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
c=json.load(open(S+'compose.json'))
P=R+'proofs/P-CIVP3.md'
src=open(P,encoding='utf-8').read()
body=src.split('\n### Placement')[0].rstrip('\n')
BL=body.split('\n')
labels=[]
for i,l in enumerate(BL):
    for m in re.finditer(r'\{#([a-z]+:[a-z0-9-]+)\}',l): labels.append((i+1,m.group(1)))
deflist=', '.join(l for _,l in labels[:-1])+' and '+labels[-1][1]
out=[]
def para(t): out.append(wrap(t)); out.append('')
def raw(t): out.append(t); out.append('')
out.append('### Placement'); out.append('')
para("Each item names the place, the old text and the new text. Old and new texts are given as the lines of the chapter "
"source, unindented except where the chapter indents them, each preceded by a line ending \"Old:\" or \"New:\". Line "
"numbers are those of the chapter sources at the current head and serve only to find the place; every old text below "
"occurs there exactly once, as whole lines. Items 2, 3, 9 and 10 change sites that the placements of the sections of "
"[[thm:loc-cone-development]] (Tier 1) and of [[thm:civp-large]] (Tier 2) also change; their new texts are merged "
"texts, each replacing at its site Tier 1's item (3, 4, 6 and 7 of its placement) together with the corresponding item "
"of Tier 2, which Tier 1's items already absorb, so that every site is changed once. Their old texts are the chapter "
"sources at the current head; where Tier 1's item has already been applied, the old text is that item's new text. "
"Items 4 to 7 change the texts of the Tier 1 and Tier 2 sections and apply once those are inserted; their old texts are "
"quoted from those sections as they now stand.")
items=[]
para("*1. Where the section goes.* The section above, from its heading through [[rem:loc-axis-scope]], is inserted in "
"[[ch:localised-data]] as a new section immediately after the Tier 2 section, which ends with [[rem:civp-large-beyond]] "
"and itself follows [[sec:loc-cone-proof]], that is before the heading of [[sec:loc-kid]] (line 602 at the current "
"head), with one blank line before and one after. Its heading is of the level of [[sec:loc-cone-proof]] and its four "
"subsections of the level below. It defines "+deflist+", none of which is defined elsewhere. Numbers are resolved at "
"assembly.")
def item(head, old, new, newlabel='New:'):
    out.append(wrap(head+' Old:')); out.append('')
    out.append(old); out.append(''); out.append(newlabel); out.append(''); out.append(new); out.append('')
item("*2. [[ch:localised-data]], its opening paragraph (lines %d–%d; replaces Tier 1's item 3 and Tier 2's item 2).*"%(c['o2'][0],c['o2'][0]+1),
     c['o2'][1], c['n2'])
item("*3. [[ch:localised-data]], the paragraph after [[prop:loc-cones]] (lines %d–%d; replaces Tier 1's item 4 and Tier 2's item 3).*"%(c['o3'][0],c['o3'][0]+7),
     c['o3'][1], c['n3'], 'New (after Block A of Tier 1, as in its item 4):')
item("*4. [[rem:loc-cone-scope]] (ii), in the text of Tier 1's Block A.* Its last two sentences, on the "
     "axes, are rewritten: such data are developed near the background's by [[thm:loc-axis]], and the statement that "
     "no domain-of-dependence statement with null boundaries near an axis is proved is no longer true for double-null "
     "rectangles ([[lem:loc-axis-dependence]]).", c['o4'][1], c['n4'])
item("*5. [[rem:loc-cone-scope]] (iv), in the text of Tier 1's Block A.*", c['o4b'][1], c['n4b'])
item("*6. [[rem:loc-cone-local-scope]], its last sentence, in the text of Tier 1's Block B.*", c['o5'][1], c['n5'])
para("*7. [[rem:civp-large-domain]], in the text of the Tier 2 section.* After its last sentence, which ends \"bounded or "
"measure-valued.\", the sentence \"Cone data near the background's that differ from it at the axes are developed on the "
"whole rectangle by [[thm:loc-axis]].\" is appended to the same paragraph, the lines being rewrapped. The old text of "
"this item is not quoted, as that remark is being revised in the Tier 2 round; the sentence is to follow whatever its "
"last sentence then is.")
item("*8. [[ch:class-system]], [[lem:class-leaf-differences]], the definition of the leaves (lines %d–%d).* The "
     "formula of step (1) of [[lem:class-planar-shear]] holds n(u) and the trace of K_Σ over TΣ_L, the tangent plane of "
     "the leaf, which for a state whose p_A is not closed is not defined before the leaf is; the clause reads it with "
     "p_A(n) and with a plane fixed by p_A, as [[eq:loc-axis-hl]] does, and changes no statement or proof of that "
     "chapter: on a solution with p_A the differential of a phase the two readings agree."%(c['o7'][0],c['o7'][0]+3),
     c['o7'][1], c['n7'])
item("*9. [[ch:theorems]], the bullet \"More families\" (line %d; replaces Tier 1's item 6).*"%c['o8'][0], c['o8'][1], c['n8'])
item("*10. [[ch:scope]], the paragraph on localised data, its last line (line %d; replaces Tier 1's item 7, which "
     "absorbs the second pair of Tier 2's item 4).*"%c['o9'][0], c['o9'][1], c['n9'])
para("*11. Unchanged.* [[ch:introduction]] needs no change beyond Tier 1's item 5, whose words \"their development from "
"two null cones\" cover this section. [[ch:ten-l5]] and the sentences of [[ch:scope]] on the characteristic problem at 10 "
"l5 stand: that problem is vacuum and not near an explicit background, its data are C³, and the uniqueness it needs, "
"(F2) of [[lem:tl5-continuation]], is uniqueness in the double-null gauge for solutions on regions D_s, which "
"[[lem:loc-axis-dependence]] does not give, as it compares two solutions in one wave gauge, and [[lem:loc-axis-unique]] "
"gives it only near the background. [[ch:two-dusts]] is unchanged.")
para("*12. Appendix A and the references.* No new entry: the proofs use no published result beyond those already stated "
"in [[app:standard-results]]. The extension operator of [[lem:loc-axis-unique]] is that of [[thm:std-ly-extension]] (i), "
"used in one variable, and the Borel sums of [[lem:loc-axis-constraints]] (c) are those of [[lem:loc-cone-extension]]. "
"No reference is added.")
para("*13. Without the Tier 2 section.* If the Tier 2 section is not merged, the section above goes immediately after "
"[[sec:loc-cone-proof]]; the sentence \"Off the axes, [[thm:civp-large]] needs no smallness.\" of [[rem:loc-axis-scope]] "
"(i) is dropped; item 7 is void; and in the new texts of items 2, 3, 9 and 10 the clauses that cite [[thm:civp-large]] or "
"[[def:civp-large-data]] are dropped as in Tier 1's item 11.")
# crosswalk
out.append('### Crosswalk rows'); out.append('')
para("New rows for the crosswalk table of [[ch:localised-data]], one per label, in chapter order, each given as its four "
"fields (label; source; source_name; note), to be written with tab separators, after the rows of the Tier 2 section and "
"before the row of sec:loc-kid. The second field is \"paper/reader/proofs/P-CIVP3.md@PENDING:N\", N the line of the label "
"in this file, to be replaced by the line in the merged chapter.")
notes={
'sec:loc-axis':("section","new: Tier 3 of the scoping report, Route B: the faces are leaves of both families, Rendall's reduction to the Cauchy theory of ch:class-system with the non-local closure at the axes"),
'thm:loc-axis':("Theorem (Development of cone data through the axes)","k ≥ 9, m_0 = 6k + 18, m_1 = 12k + 42; existence on Q1 × S³, estimate in C^(k−4), uniqueness in the double-null gauge among nearby solutions, localisation; proved at the end of sec:loc-axis-reduced"),
'sec:loc-axis-data':("subsection","fields smooth through the axes"),
'def:loc-axis-data':("Definition (Fields smooth through the axes)","ln Ω, γ, b as tensors on S³; cone data through the axes; C^r norms with ∇̊"),
'lem:loc-axis-constraints':("Lemma (The constraints through the axes)","Y, γ̂, W in tensorial form; constraints as linear ODEs smooth through the axes; extension beyond u_1, v_1 by Borel sums"),
'eq:loc-axis-cone':("display","the constraint components E(∂_v, ∂_v) and E(∂_v, X)"),
'lem:loc-axis-jets':("Lemma (The formal solution through the axes)","transverse jets as tensors on S³; the derivatives across N_o and N_i solve linear ODEs with coefficients smooth through the axes; Ĝ, Û and Δ"),
'eq:loc-axis-principal':("display","principal parts of the transverse equations"),
'sec:loc-axis-leaves':("subsection","leaves in a chart; H_L[V] with the plane fixed by p_A"),
'eq:loc-axis-hl':("display","H_L[V]; the reading of H_L[Θ_A] of lem:class-leaf-differences"),
'lem:loc-axis-leaf':("Lemma (The sections of the cones are leaves)","Lemma A of the scoping report: criterion for a hypersurface to be a leaf, in the chart; spheres are leaves of both families of Ů and Û for every time increasing in u and v"),
'lem:loc-axis-shear':("Lemma (The planar shear on unions of arcs of leaves)","lem:class-leaf-differences (b) leaf by leaf, on any set closed under arcs of the first state's leaves, constant independent of the set"),
'eq:loc-axis-shear':("display","the leaf-wise L² bound"),
'sec:loc-axis-reduced':("subsection","the chart adapted to Q1, the regions, the closure at the axes"),
'eq:loc-axis-time':("display","the time τ adapted to Q1 and the chart (τ, y)"),
'eq:loc-axis-region':("display","the region 𝒰^♯ and the slice-triangles 𝔗(s)"),
'eq:loc-axis-closure':("display","the closure of the Raychaudhuri equation for both families, no cut-off at the axes"),
'lem:loc-axis-system':("Lemma (The modified system through the axes)","(F1)–(F3) on 𝒟_ρ; the non-local residual of Û is local, Û's leaves being the coordinate spheres"),
'lem:loc-axis-energy':("Lemma (Energy with a non-local term)","lem:loc-cone-energy with a term bounded in L² on each slice"),
'lem:loc-axis-cauchy':("Lemma (The Cauchy problem through the axes)","thm:class-kato (a) on the whole interval, smallness keeping the solution in 𝒟_ρ"),
'lem:loc-axis-past':("Lemma (The past of the edges)","U = Û to the past of the cones; the sections of the cones are leaves of U"),
'lem:loc-axis-propagation':("Lemma (The constraints on the slice-triangle)","constraints propagate on 𝔗(s*) ⊃ Q1, the axes included, by the leaf-wise bound"),
'lem:loc-axis-gauge':("Lemma (The double-null gauge through the axes)","Ψ = (u_out, u_in, ω′), the form eq:loc-double-null with fields smooth through the axes"),
'lem:loc-axis-dependence':("Lemma (Dependence on the past faces of a double-null rectangle)","Lemma R of the scoping report: no smallness; time t = u + v, chart x = e^(v − μu) ω, continuity in t, localised comparison state"),
'lem:loc-axis-unique':("Lemma (Uniqueness in the double-null gauge)","extension of g′ by thm:std-ly-extension in one variable, wave map relative to Ĝ, then lem:loc-axis-dependence; k ≥ 9 for s = k − 5 > 3"),
'lem:loc-axis-angle':("Lemma (Localisation near an axis)","ϑ_a′ ≤ π/4 (ϑ_b′ ≥ π/4) so that one axis only is met; face conormal dϑ + C_* e^(τ_1/2) dτ_1 for every δ′"),
'sec:loc-axis-example':("subsection","the background of sec:bg-data on [0, 7.2] × [0, 4.5]"),
'lem:loc-axis-rectangle':("Lemma (The background on the crossing rectangle)","[0, 7.2] × [0, 4.5] ⊂ G, R ≥ 1.5, R_v > 0; |R_u(7.2, 0)| ≤ 0.84778, R_v(7.2, 0) ≥ 0.18713, R(7.2, 3) ≥ 2.0613, f > 0.15 through the shell"),
'cor:loc-axis-cones':("Corollary (Cone data reaching the axes for the background of sec:bg-data)","shell and packet perturbed at once, densities on either cone, the axes included"),
'rem:loc-axis-constants':("Remark (What the constants depend on)","the three places where smallness enters"),
'rem:loc-axis-scope':("Remark (What thm:loc-axis does not give)","large data at the axes; further families (Tier 5); regularity"),
}
rows=[]
for n,(ln,lab) in enumerate(labels,1):
    nm,nt=notes[lab]
    t="Row %d. %s; paper/reader/proofs/P-CIVP3.md@PENDING:%d; proof P-CIVP3, %s; %s."%(n,lab,ln,nm,nt)
    out.append(wrap(t))
    rows.append('\t'.join([lab,'paper/reader/proofs/P-CIVP3.md@PENDING:%d'%ln,'proof P-CIVP3, '+nm,nt]))
out.append('')
para("Changed row of the crosswalk table of [[ch:class-system]]: lem:class-leaf-differences keeps its label, source and "
"source_name fields and appends to its source field \"; paper/reader/proofs/P-CIVP3.md:XLINES\", the lines of item 8 of "
"the placement above, to its source_name field \"; proof P-CIVP3, Placement 8\", and to its note \"; H_L[Θ_A] read "
"with p_A(n) and the γ3-orthogonal complement of the spatial part of p_A, a plane fixed by p_A (eq:loc-axis-hl)\". The "
"rows of rem:loc-cone-scope, rem:loc-cone-local-scope and rem:civp-large-domain append to their notes \"; amended by "
"proof P-CIVP3, Placement 4 and 5\", \"; amended by proof P-CIVP3, Placement 6\" and \"; amended by proof P-CIVP3, "
"Placement 7\" respectively.")
text=body+'\n\n'+'\n'.join(out).rstrip('\n')+'\n'
TL=text.split('\n')
a=[i for i,l in enumerate(TL) if l.startswith('*8. [[ch:class-system]]')][0]
b=[i for i,l in enumerate(TL) if l.startswith('*9. [[ch:theorems]]')][0]
while not TL[b-1].strip(): b-=1
text=text.replace('XLINES','%d-%d'%(a+1,b))
open(P,'w',encoding='utf-8').write(text)
open(S+'pcivp3-crosswalk.tsv','w',encoding='utf-8').write('\n'.join(rows)+'\n')
bad=[(i+1,len(l)) for i,l in enumerate(text.split('\n')) if len(l)>121]
print('long',bad)
