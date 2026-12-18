import re, sys
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/civp2')
from reflow import reflow
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
P = R + 'proofs/P-CIVP2.md'
s = open(P, encoding='utf-8').read()
body, place = s.split('### Placement', 1)
def W(t): return '\n'.join(reflow(t.split()))
ch = {k: open(R + v, encoding='utf-8').read() for k, v in
      {'83': 'chapters/83-localised-data.md', '90': 'chapters/90-scope.md', '01': 'chapters/01-introduction.md',
       '03': 'chapters/03-theorems.md', '98': 'chapters/98-references.md', '95': 'chapters/95-standard-results.md'}.items()}
def lines(k, a, b):
    return '\n'.join(ch[k].split('\n')[a-1:b])
def once(k, t):
    assert ch[k].count(t) == 1, (k, t[:60], ch[k].count(t))
    return t
# appendix entries from the current file
app_a = re.search(r'(\*\*Theorem \{#thm:std-cctw-existence\}\*\*.*?)\n\n', place, re.S).group(1)
app_b = re.search(r'(\*\*Theorem \{#thm:std-cctw-strips\}\*\*.*?)\n\n', place, re.S).group(1)
a1 = ' '.join(app_a.split())
assert a1.count('× [0, b0] × Y. Consider') == 1
app_a = W(a1.replace('× [0, b0] × Y. Consider', '× [0, b0] × Y Consider'))
old83a = once('83', lines('83', 8, 9))
old83b = once('83', lines('83', 593, 600))
old90a = once('90', lines('90', 195, 196))
old90b = once('90', lines('90', 204, 204))
old01 = once('01', lines('01', 192, 193))
old03 = once('03', lines('03', 368, 368))
old98 = once('98', lines('98', 26, 28))
assert old83a.startswith('Three answers') and old83b.startswith('When these cone data') and old83b.endswith('development.')
assert old90a.startswith('The results on localised data') and old90b.startswith('small amplitude when')
assert old01.startswith('([[ch:class-system]])') and old03.startswith('  construction of that background')
assert old98.startswith('- [CCTW16]')
new83a = W("""Three answers are proved. On the null cones the constraints are ordinary differential equations along the generators,
and data localised in an angular band exist exactly ([[prop:loc-cones]]); when the band avoids the axes they have a
development in the double-null gauge on a neighbourhood of the two cones, with or without dust and without smallness,
equal to the background outside a slightly wider band and unique in the gauge among solutions that equal the background
near the axes, the neighbourhood depending on the data ([[thm:civp-large]]; for data near the background's on an
explicit neighbourhood, [[pending:civp-tier1-theorem]]). On Σ_τ0 the constraints split, after Rácz""")
assert new83a.endswith('after Rácz')
new83b = W("""When these cone data carry no dust, their vacuum development near the two cones exists by [CTG23, Theorem 1.1]
([[thm:std-ctg-neighbourhood]]): this is the case when v_1 < 3, so that 𝒞_out ∩ {v ≤ v_1} lies before the shell, the
dust densities are left zero there, and 𝒞_in is taken only on u < 5.7, before the packet; both cones then carry vacuum
data of Tangherlini's metric of mass 3/2 outside the band, and the two cones meet transversally in the corner sphere.
With or without dust, these cone data, completed on 𝒞_in in the gauge b = 0 ([[def:civp-large-data]]), among them, when
v_1 > 4.5, 𝒞_in is taken on u ≤ u_1 with u_1 > 7.2 and the background is defined on [0, u_1] × [0, v_1], every
perturbation of the shell on 𝒞_out ∩ {3 < v < 4.5} or of the packet on 𝒞_in ∩ {5.7 < u < 7.2} of any amplitude for which
e^ϕ stays positive and every density added in the band, have a development in the gauge [[eq:loc-double-null]] on a
neighbourhood {min(u, v) ≤ δ} of the two cones; it equals the background outside a slightly wider band and is unique in
the gauge among solutions that equal the background near the axes ([[thm:civp-large]]). The number δ depends on the
data; for data near the background's [[pending:civp-tier1-theorem]] gives an explicit neighbourhood and an estimate of
the solution. No development is asserted for cone data that differ from the background's near an axis, for data of
finite regularity or for densities that are not smooth, and no other result of this paper uses these developments.""")
new90a = W("""The results on localised data concern the explicit two-dust background of [[sec:bg-data]]: invariant data near the
background's data on its slice Σ_τ0 or on a slice bent from it, and data of any size on the two null cones through its
corner sphere ([[ch:localised-data]]). Data localised in angle away""")
assert new90a.endswith('Data localised in angle away')
new90b = W("""small amplitude when the first-order part perturbs the extrinsic curvature alone ([[thm:charge-sign]]). On the two null
cones through the corner sphere, data localised in an angular band exist exactly, with or without dust
([[prop:loc-cones]]); when the band avoids the axes they have a development in the double-null gauge on a neighbourhood
{min(u, v) ≤ δ} of the cones, without smallness, equal to the background outside a slightly wider band and unique in
the gauge among solutions that equal the background near the axes; δ depends on the data and is explicit only for data
near the background's ([[thm:civp-large]], [[pending:civp-tier1-theorem]]). Developments of cone data that differ from
the background's near an axis are not established.""")
assert old01.split('\n')[1].endswith('the threshold λ0 at a')
new01 = W("""([[ch:class-system]]), restricted massless Vlasov limits ([[ch:vlasov]]), localised data, their development from two
null cones, and the sign of the charge ([[ch:localised-data]]), the boundary at equality ([[ch:equality-layer]],
[[ch:equality-edge]]), the threshold λ0 at a""")
new03 = """  construction of that background does not decide ([[cor:vlasov-two-dust]]); developments in the double-null gauge
  of data on the two null cones through the corner sphere of the explicit two-dust background of [[sec:bg-data]],
  localised in an angular band away from the axes, with or without dust and without smallness, on a neighbourhood of
  the two cones that depends on the data, localised and unique in the gauge among solutions equal to the background
  near the axes ([[thm:civp-large]]); and exactly localised vacuum data"""
new98 = old98.replace('Dissertationes Math. (2016), 1–72.', 'Dissertationes Math. 515 (2016), 1–67.')
assert new98 != old98
labels = re.findall(r'\{#((?:thm|lem|prop|cor|def|rem|eq|sec):[a-z0-9-]+)\}', body)
labs = ', '.join(labels[:-1]) + ' and ' + labels[-1]
T = []
A = T.append
A(''); A(W("""Each item names the place, the old text and the new text. Old and new texts are given as the lines of the chapter
source, unindented except where the chapter indents them, each preceded by a line ending "Old:" or "New:"; every old
text occurs exactly once in its chapter. Line numbers are those of the current chapter sources and serve only to find
the place. The section above follows the section of [[pending:civp-tier1-theorem]] and uses three of its results, each
marked where it is first used and stated there: the theorem itself, for comparison, the analogue of [[prop:loc-cones]] on
𝒞_in with the gauge b = 0 there ([[pending:civp-tier1-cin-cones]]), and, for [[prop:civp-large-corner]], its local
construction ([[pending:civp-tier1-local]]). Where that section also changes a text listed below, the new text below
replaces both.""")); A('')
A(W("""*1. Where the section goes.* The section above, from its heading through [[rem:civp-large-beyond]], is inserted in
[[ch:localised-data]] after the section of [[pending:civp-tier1-theorem]], which follows [[sec:loc-cones]], and before
the heading "### The static Killing field and the charge {#sec:loc-kid}" (line 602), with one blank line before and one
after. It defines """ + labs + """, none of which is defined elsewhere; the prefix may be changed to the chapter's
prefix loc- without other changes. Numbers are resolved at assembly.""")); A('')
A('*2. [[ch:localised-data]], its opening paragraph (lines 8–9).* Old:'); A(''); A(old83a); A(''); A('New:'); A(''); A(new83a); A('')
A('*3. [[ch:localised-data]], the paragraph after [[prop:loc-cones]] (lines 593–600).* Old:'); A(''); A(old83b); A(''); A('New:'); A(''); A(new83b); A('')
A(W("""*4. [[ch:scope]], the paragraph on localised data (lines 195–196 and 204).* Its opening sentence and its last line
change. Old:""")); A(''); A(old90a); A(''); A('New:'); A(''); A(new90a); A('')
A('Old:'); A(''); A(old90b); A(''); A('New:'); A(''); A(new90b); A('')
A('*5. [[ch:introduction]], the paragraph on [[part:further]] (lines 192–193).* Old:'); A(''); A(old01); A(''); A('New:'); A(''); A(new01); A('')
A('*6. [[ch:theorems]], the item *More families* (line 368).* Old:'); A(''); A(old03); A(''); A('New:'); A(''); A(new03); A('')
A(W("""*7. [[app:standard-results]], [[sec:std-characteristic]].* Insert before [[thm:std-ctg-neighbourhood]] (line 467),
with one blank line after each item; this defines thm:std-cctw-existence and thm:std-cctw-strips. New:""")); A('')
A(app_a); A(''); A(app_b); A('')
A(W("""*8. The references, [CCTW16] (lines 26–28).* The publisher's page gives volume 515 and pages 1–67; the page numbers
cited in the edition are those of arXiv:1406.3009v2, as the appendix states for all arXiv versions. Old:""")); A('')
A(old98); A(''); A('New:'); A(''); A(new98); A('')
A(W("""*9. No change.* [[ch:two-dusts]], [[ch:class-system]], [[ch:vlasov]] and [[ch:ten-l5]] need no change: no result
there uses the cone developments, and the section uses only results those chapters state. The crosswalk of
[[ch:localised-data]] receives one row for each label listed in item 1, and that of [[app:standard-results]] one row
each for thm:std-cctw-existence and thm:std-cctw-strips."""))
out = body + '### Placement\n' + '\n'.join(T) + '\n'
open(P, 'w', encoding='utf-8').write(out)
print('ok', len(labels))
