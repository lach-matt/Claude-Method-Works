import json, sys, re
sys.path.insert(0,'/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/tools')
from wrapx import wrap as _w
def wrap(t,**k): return _w(t,**k).replace('~',' ')
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
c=json.load(open(S+'compose3.json'))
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
def blockitem(head, pairs):
    out.append(wrap(head)); out.append('')
    for lab,txt in pairs:
        out.append(lab); out.append(''); out.append(txt); out.append('')
out.append('### Placement'); out.append('')
para("Each item names the place, the old text and the new text. Old and new texts are given as the lines of the chapter "
"source, unindented except where the chapter indents them, each preceded by a line ending \"Old:\" or \"New:\". The old "
"texts are quoted from the chapter sources at the current head, into which the sections of Tiers 1 and 2 and the section "
"on null shells are merged ([[sec:loc-cone-proof]], [[sec:civp-large]] and [[sec:loc-shells]], with the texts of their "
"placements); every old text occurs there exactly once, as whole lines. Line numbers are those of the current chapter "
"sources and serve only to find the place. Where the text at a site was written by the null-shell placement (items 3, 7 "
"and 10), the new text keeps that wording verbatim and adds only what this section adds.")
para("*1. Where the section goes.* The section above, from its heading through [[rem:loc-axis-scope]], is inserted in "
"[[ch:localised-data]] as a new section between the Tier 2 section and the section on null shells: immediately after the "
"last line of [[rem:civp-large-beyond]], which ends the Tier 2 section with \"not explicit and no estimate of the solution "
"is given.\" (line 2407), and immediately before the heading \"###~Null~shells~along~the~leaves~{#sec:loc-shells}\" (line "
"2409), with one blank line before and one after. Its heading is of the level of [[sec:civp-large]] and its four "
"subsections of the level below. It defines "+deflist+", none of which is defined elsewhere. Numbers are resolved at "
"assembly.")
def item(head,old,news):
    out.append(wrap(head+' Old:')); out.append('')
    out.append(old); out.append('')
    for lab,t in news:
        out.append(lab); out.append(''); out.append(t); out.append('')
item("*2. [[ch:localised-data]], the opening paragraph, its last two lines on the cones (lines %d–%d).* A sentence on "
     "this section is added before the sentence on Σ_τ0."%(c['o2'][0],c['o2'][0]+1), c['o2'][1], [('New:',c['n2'])])
item("*3. [[ch:localised-data]], the paragraph after [[rem:loc-cone-scope]] on the developments of these cone data "
     "(lines 702–721), first its lines %d–%d.* A sentence on this section is inserted after the sentence that ends with "
     "\"([[lem:loc-cone-strips]] (c))\", and the next sentence names its data, which are no longer the only ones the "
     "paragraph speaks of."%(c['o3a'][0],c['o3a'][0]+1), c['o3a'][1], [('New:',c['n3a'])])
item("*3, continued: its last five lines (lines %d–%d), as the null-shell placement wrote them.* The data that the "
     "chapter does not develop are now those that differ from the background's near an axis without being near the "
     "background's; the rest of the sentence, with its exception for null shells, is unchanged."%(c['o3b'][0],c['o3b'][0]+4),
     c['o3b'][1], [('New:',c['n3b'])])
item("*4. [[rem:loc-cone-scope]] (ii), its last two sentences (lines %d–%d).* Such data are developed near the background's "
     "by [[thm:loc-axis]], and the statement that no domain-of-dependence statement with null boundaries near an axis is "
     "proved no longer holds for double-null rectangles ([[lem:loc-axis-dependence]]). (iii), which begins on the next "
     "line, is unchanged."%(c['o4'][0],c['o4'][0]+4),
     c['o4'][1], [('New:',c['n4'])])
item("*5. [[rem:loc-cone-scope]] (iv) (lines %d–%d).*"%(c['o5'][0],c['o5'][0]+2), c['o5'][1], [('New:',c['n5'])])
item("*6. [[rem:loc-cone-local-scope]], its last sentence (lines %d–%d).*"%(c['o6'][0],c['o6'][0]+2), c['o6'][1],
     [('New:',c['n6'])])
item("*7. [[rem:civp-large-domain]], its last sentence, as the null-shell placement wrote it (lines %d–%d).* One "
     "sentence is appended."%(c['o7'][0],c['o7'][0]+4), c['o7'][1], [('New:',c['n7'])])
item("*8. [[ch:class-system]], [[lem:class-leaf-differences]], the definition of the leaves (lines %d–%d).* The formula "
     "of step (1) of [[lem:class-planar-shear]] holds n(u) and the trace of K_Σ over TΣ_L, the tangent plane of the leaf, "
     "which for a state whose p_A is not closed is not defined before the leaf is; the clause reads it with p_A(n) and "
     "with a plane fixed by p_A, as [[eq:loc-axis-hl]] does, and changes no statement or proof of that chapter: on a "
     "solution with p_A the differential of a phase the two readings agree. The placement of the Tier 4 section (its "
     "item 2) changes the same lines for the same reason; this text contains its clause, the γ3-orthogonal complement of "
     "the spatial part of p_A in place of TΣ_L, and one copy is kept."%(c['o8'][0],c['o8'][0]+3), c['o8'][1],
     [('New:',c['n8'])])
item("*9. [[ch:theorems]], the bullet \"More families\" (lines %d–%d).* The two kinds of data are listed "
     "separately."%(c['o9'][0],c['o9'][0]+5), c['o9'][1], [('New:',c['n9'])])
item("*10. [[ch:scope]], the paragraph on localised data, its last seven lines (lines %d–%d), as the null-shell "
     "placement wrote them.* A sentence on this section is inserted before the sentence on the developments that are not "
     "established, which is narrowed accordingly; the sentence on null shells is unchanged."%(c['o10'][0],c['o10'][0]+6),
     c['o10'][1], [('New:',c['n10'])])
para("*11. Unchanged.* [[ch:introduction]] needs no change: its text on [[part:further]] names \"localised data, their "
"development from two null cones\", which covers this section. [[ch:ten-l5]] and the sentences of [[ch:scope]] on the "
"characteristic problem at 10 l5 stand: that problem is vacuum and not near an explicit background, its data are C³, and "
"the uniqueness it needs, (F2) of [[lem:tl5-continuation]], is uniqueness in the double-null gauge for solutions on "
"regions D_s, which [[lem:loc-axis-dependence]] does not give, as it compares two solutions in one wave gauge, and "
"[[lem:loc-axis-unique]] gives only near the background. [[ch:two-dusts]] is unchanged.")
para("*12. Appendix A and the references.* No new entry: the proofs use no published result beyond those already stated "
"in [[app:standard-results]]. The extension operator of [[lem:loc-axis-unique]] is that of [[thm:std-ly-extension]] (i), "
"used in one variable, and the Borel sums of [[lem:loc-axis-constraints]] (c) are those of [[lem:loc-cone-borel]]. No "
"reference is added.")
rw=json.load(open(S+'rewrap.json'))
item("*13. [[ch:localised-data]], the proof of [[prop:bg-slice]], its paragraph *The packet*, a rewrap only (lines %d–%d).* "
     "The section adds numbered statements to the chapter, so the numbers of its later labels grow; with them the line "
     "that cites [[prop:bg-rays]] reaches 122 characters after assembly. The words are unchanged; the new lines are at "
     "most 121 characters also with every label of the chapter numbered with three digits after the point."
     %(rw['line'],rw['line']+rw['old'].count('\n')), rw['old'], [('New:',rw['new'])])
out.append('### Crosswalk rows'); out.append('')
para("New rows for the crosswalk table of [[ch:localised-data]], one per label, in chapter order, after the row of "
"rem:civp-large-beyond and before the row of sec:loc-shells. Each row is given as one line with its four "
"fields separated by tab characters (label, source, source_name, note). The source is "
"\"paper/reader/proofs/P-CIVP3.md@PENDING:N\", N the line of the label in this file and PENDING to be replaced by the "
"commit at which this file is merged, as in the rows of the Tier 1 and Tier 2 sections.")
notes={
'sec:loc-axis':("section heading","new: Tier 3 of the scoping report, Route B: the faces are leaves of both families; Rendall's reduction to the Cauchy theory of ch:class-system with the non-local closure at the axes"),
'thm:loc-axis':("Theorem (Development of cone data through the axes)","k ≥ 9, m_0 = 6k + 18, m_1 = 12k + 42; existence on Q1 × S³ for any round background on a rectangle with a margin, estimate in C^(k−4), uniqueness in the double-null gauge among nearby solutions, localisation; proved at the end of sec:loc-axis-reduced"),
'sec:loc-axis-data':("subsection","fields smooth through the axes"),
'def:loc-axis-data':("Definition (Fields smooth through the axes)","ln Ω, γ, b as tensors on S³, the metric a smooth field of Lorentzian forms; cone data through the axes; C^r norms with ∇̊"),
'lem:loc-axis-constraints':("Lemma (The constraints through the axes)","Y, γ̂, W in tensorial form; constraints as linear ODEs smooth through the axes; extension beyond u_1, v_1 by Borel sums, equal to the background's where the data are"),
'eq:loc-axis-cone':("display","the constraint components E(∂_v, ∂_v) and E(∂_v, X)"),
'lem:loc-axis-jets':("Lemma (The formal solution through the axes)","transverse jets as tensors on S³; the derivatives across N_o and N_i solve linear ODEs with coefficients smooth through the axes, decoupled by (Ψ1) and (Ψ3); Ĝ, Û and Δ"),
'eq:loc-axis-principal':("display","principal parts of the transverse equations; checked by computer algebra in the review (private)"),
'sec:loc-axis-leaves':("subsection","leaves in a chart; H_L[V] with the plane fixed by p_A"),
'eq:loc-axis-hl':("display","H_L[V]; the reading of H_L[Θ_A] of lem:class-leaf-differences"),
'lem:loc-axis-leaf':("Lemma (The sections of the cones are leaves)","Lemma A of the scoping report: criterion for a hypersurface annihilated by p_A to be a leaf, in the chart; the spheres are leaves of both families of Ů and Û for every time increasing in u and v"),
'lem:loc-axis-shear':("Lemma (The planar shear on unions of arcs of leaves)","lem:class-leaf-differences (b) leaf by leaf, on any set closed under arcs of the first state's leaves, the constant independent of the set"),
'eq:loc-axis-shear':("display","the leaf-wise L² bound"),
'sec:loc-axis-reduced':("subsection","the chart adapted to Q1, the regions, the closure at the axes"),
'eq:loc-axis-time':("display","the time τ adapted to Q1 and the chart (τ, y)"),
'eq:loc-axis-region':("display","the region 𝒰^♯ and the slice-triangles 𝔗(s)"),
'eq:loc-axis-closure':("display","the closure of the Raychaudhuri equation for both families, no cut-off at the axes"),
'lem:loc-axis-system':("Lemma (The modified system through the axes)","(F1)–(F3) on 𝒟_ρ; the non-local residual of Û is local, Û's leaves being the coordinate spheres"),
'lem:loc-axis-energy':("Lemma (Energy with a non-local term)","lem:loc-cone-energy with a term bounded in L² on each slice and without transversality of the faces"),
'lem:loc-axis-cauchy':("Lemma (The Cauchy problem through the axes)","thm:class-kato (a) on the whole interval, smallness keeping the solution in 𝒟_ρ"),
'lem:loc-axis-past':("Lemma (The past of the edges)","U = Û to the past of the cones; the sections of the cones are leaves of U"),
'lem:loc-axis-propagation':("Lemma (The constraints on the slice-triangle)","constraints propagate on 𝔗(s*) ⊃ Q1, the axes included, by the leaf-wise bound"),
'lem:loc-axis-gauge':("Lemma (The double-null gauge through the axes)","Ψ = (u_out, u_in, ω′), the form eq:loc-double-null with fields smooth through the axes"),
'lem:loc-axis-dependence':("Lemma (Dependence on the past faces of a double-null rectangle)","Lemma R of the scoping report: no smallness; time t = ũ + ṽ, chart x = e^(ṽ − μũ) ω̃, continuity in t, a comparison state localised by Taylor's formula on the convex set where the two agree"),
'lem:loc-axis-unique':("Lemma (Uniqueness in the double-null gauge)","extension of g′ by thm:std-ly-extension in one variable, wave map relative to Ĝ, then lem:loc-axis-dependence; k ≥ 9 for s = k − 5 > 3"),
'lem:loc-axis-angle':("Lemma (Localisation near an axis)","ϑ_a′ ≤ π/4 (ϑ_b′ ≥ π/4) so that one axis only is met; face conormal dϑ + C_* e^(τ_1/2) dτ_1 for every δ′"),
'sec:loc-axis-example':("subsection","the background of sec:bg-data on [0, 7.2] × [0, v_1], from lem:civp-large-rectangle (a)"),
'cor:loc-axis-cones':("Corollary (Cone data reaching the axes for the background of sec:bg-data)","every v_1 > 0; with v_1 = 4.5 the shell and the packet perturbed at once, densities on either cone, the axes included"),
'rem:loc-axis-constants':("Remark (What the constants depend on)","the four places where smallness enters in the existence proof, and the wave map of the uniqueness"),
'rem:loc-axis-scope':("Remark (What thm:loc-axis does not give)","large data at the axes; further families (Tier 5); regularity"),
}
rows=[]
for ln,lab in labels:
    nm,nt=notes[lab]
    rows.append('\t'.join([lab,'paper/reader/proofs/P-CIVP3.md@PENDING:%d'%ln,'proof P-CIVP3, '+nm,nt]))
out.extend(rows); out.append('')
para("Changed rows. In the crosswalk table of [[ch:class-system]], the row of lem:class-leaf-differences appends to its "
"source field \"; paper/reader/proofs/P-CIVP3.md@PENDING:XLINES\", the lines of item 8 above, to its source_name field \"; "
"proof P-CIVP3, Placement 8\", and to its note \"; H_L[Θ_A] read with p_A(n) and the γ3-orthogonal complement of the "
"spatial part of p_A, a plane fixed by p_A (eq:loc-axis-hl)\". In the table of [[ch:localised-data]] the rows of "
"rem:loc-cone-scope, rem:loc-cone-local-scope and rem:civp-large-domain append to their notes \"; (ii) and (iv) amended "
"by proof P-CIVP3, Placement 4 and 5\", \"; last sentence amended by proof P-CIVP3, Placement 6\" and \"; a sentence on "
"thm:loc-axis appended by proof P-CIVP3, Placement 7\".")
text=body+'\n\n'+'\n'.join(out).rstrip('\n')+'\n'
TL=text.split('\n')
a=[i for i,l in enumerate(TL) if l.startswith('*8. [[ch:class-system]]')][0]
b=[i for i,l in enumerate(TL) if l.startswith('*9. [[ch:theorems]]')][0]
while not TL[b-1].strip(): b-=1
text=text.replace('XLINES','%d-%d'%(a+1,b))
open(P,'w',encoding='utf-8').write(text)
open(S+'pcivp3-crosswalk.tsv','w',encoding='utf-8').write('\n'.join(rows)+'\n')
bad=[(i+1,len(l)) for i,l in enumerate(text.split('\n')) if len(l)>121 and '\t' not in l]
print('long',bad)
