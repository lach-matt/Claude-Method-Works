import sys
sys.path.insert(0,'/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fcivp12-num')
from wrap import wrap
p='proofs/P-CIVP.md'
s=open(p,encoding='utf-8').read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: sys.exit('count %d for: %r'%(n,old[:90]))
    s=s.replace(old,new)
# placement opening paragraph (nit 5 + citations)
old="""Each item names the place, the old text and the new text. Old and new texts are given as the lines of the chapter
source, unindented except where the chapter indents them, each preceded by a line ending "Old:" or "New:". Line numbers
are those of the chapter sources at the current head and serve only to find the place; every old text below occurs
there exactly once, as whole lines. The new texts of items 3 to 7 are the merged texts of the independent reading of
this file: each replaces, at its site, both this file's item and the corresponding item of the Tier 2 section on large
data (its items 2, 3, 5 and 6 and the second pair of its item 4), which uses the same texts, so that every site is
changed once. They cite [[thm:civp-large]] and [[def:civp-large-data]] of that section, which follows
[[sec:loc-cone-proof]] in [[ch:localised-data]]; item 11 says what changes if it is not merged.
"""
par=('Each item names the place, the old text and the new text. Old and new texts are given as the lines of the chapter '
 'source, unindented except where the chapter indents them, each preceded by a line ending "Old:" or "New:". Line numbers '
 'are those of the chapter sources at the current head and serve only to find the place; every old text below occurs '
 'there exactly once, as whole lines. The new texts of items 3 to 7 are the merged texts of the independent reading of '
 "this file: each replaces, at its site, both this file's item and the corresponding item of the Tier 2 section on large "
 'data (its items 2, 3, 5 and 6 and the second pair of its item 4, which defer to these), so that every site is '
 'changed once. They cite [[thm:civp-large]], [[def:civp-large-data]], [[lem:civp-large-free]] and '
 '[[lem:civp-large-rectangle]] of that section, which follows [[sec:loc-cone-proof]] in [[ch:localised-data]]; item 11 '
 'says what changes if it is not merged.')
rep(old,wrap(par)+'\n')
# merged text B
oldB="""([[def:civp-large-data]]), have a development in the gauge [[eq:loc-double-null]] on a neighbourhood {min(u, v) ≤ δ} of
the two cones whenever their band avoids the axes; among them, when the background is defined on [0, u_1] × [0, v_1] for
some v_1 > 4.5 and u_1 > 7.2, are every perturbation of the shell or of the packet of any amplitude for which e^ϕ stays
positive and every density added in the band. That development equals the background outside a slightly wider band
and is unique in the gauge among solutions that equal the background near the axes ([[thm:civp-large]]); the number δ
depends on the data. For vacuum data of any size, before the shell (v_1 < 3) and on 𝒞_in before the packet (u_1 < 5.7),
"""
newB="""([[def:civp-large-data]]), have a development in the gauge [[eq:loc-double-null]] on a neighbourhood {min(u, v) ≤ δ} of
the two cones whenever their band avoids the axes; among them, with v_1 = 4.5 and u_1 = 7.2, are every perturbation of
the shell or of the packet, or of both, and every density added in the band, of any amplitude for which e^ϕ stays
positive, and such perturbations exist of every amplitude ([[lem:civp-large-free]], [[lem:civp-large-rectangle]]). That
development equals the background outside a slightly wider band and is unique in the gauge among solutions that equal
the background near the axes ([[thm:civp-large]]); the number δ depends on the data. For vacuum data of any size,
before the shell (v_1 < 3) and on 𝒞_in before the packet (u_1 < 5.7),
"""
rep(oldB,newB)
# line numbers of items 6 and 7
rep('the bullet "More families" (line 375, the site of','the bullet "More families" (line 376, the site of')
rep('its last line (line 208; also the second pair','its last line (line 210; also the second pair')
open(p,'w',encoding='utf-8').write(s)
print('ok')
