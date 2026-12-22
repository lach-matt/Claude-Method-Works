import sys
D='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fcivp12-num/'
sys.path.insert(0,D)
from wrap import wrap
s=open(D+'P-CIVP2.stage1.md',encoding='utf-8').read()
a=s.index('### Placement\n')
b=s.index('*7. [[app:standard-results]], [[sec:std-characteristic]].*')
L=s[:a]
labels=('sec:civp-large, eq:civp-large-band, def:civp-large-data, lem:civp-large-free, lem:civp-large-rectangle, '
 'sec:civp-large-frame, eq:civp-large-h, lem:civp-large-frame, eq:civp-large-coefficients, eq:civp-large-null, '
 'eq:civp-large-box, eq:civp-large-dust, eq:civp-large-table, lem:civp-large-reduction, eq:civp-large-reduced, '
 'eq:civp-large-m, eq:civp-large-system, prop:civp-large-system, eq:civp-large-form, sec:civp-large-data, '
 'lem:civp-large-data, sec:civp-large-energy, lem:civp-large-energy, eq:civp-large-linear, sec:civp-large-local, '
 'prop:civp-large-corner, sec:civp-large-theorem, thm:civp-large, eq:civp-large-localised, eq:civp-large-delta, '
 'rem:civp-large-domain and rem:civp-large-beyond')
P=[]
P.append('### Placement')
P.append(wrap('Each item names the place, the old text and the new text. Old and new texts are given as the lines of the '
 'chapter source, unindented except where the chapter indents them, each preceded by a line ending "Old:" or "New:"; '
 'every old text occurs exactly once in its chapter. Line numbers are those of the current chapter sources and serve '
 'only to find the place. The section above follows [[sec:loc-cone-proof]] and uses four of its results: '
 '[[thm:loc-cone-development]], for comparison; [[lem:loc-cone-in]], the analogue of [[prop:loc-cones]] on 𝒞_in in the '
 'gauge b = 0; the class solutions in the gauge of [[sec:loc-cone-setting]]; and [[prop:loc-cone-local]], for '
 '[[prop:civp-large-corner]]. The sites that both sections change, those of items 2, 3, 5 and 6 and of the second pair '
 'of item 4 below, are changed once, by the merged texts of items 3 to 7 of the placement of [[sec:loc-cone-proof]], '
 'which name [[thm:civp-large]], [[def:civp-large-data]], [[lem:civp-large-free]] and [[lem:civp-large-rectangle]] of '
 'this section.'))
P.append(wrap('*1. Where the section goes.* The section above, from its heading through [[rem:civp-large-beyond]], is '
 'inserted in [[ch:localised-data]] after [[sec:loc-cone-proof]], which follows [[sec:loc-cones]], and before the heading '
 '"### The static Killing field and the charge {#sec:loc-kid}" (line 602), with one blank line before and one after. It '
 'defines '+labels+', none of which is defined elsewhere; the prefix may be changed to the chapter\'s prefix loc- '
 'without other changes. Numbers are resolved at assembly.'))
P.append(wrap('*2. [[ch:localised-data]], its opening paragraph (lines 8–9).* Changed by item 3 of the placement of '
 '[[sec:loc-cone-proof]], whose new text is the merged text for both sections; no separate change.'))
P.append(wrap('*3. [[ch:localised-data]], the paragraph after [[prop:loc-cones]] (lines 593–600).* Changed by item 4 of '
 'the placement of [[sec:loc-cone-proof]], whose new text is the merged text for both sections; no separate change.'))
P.append(wrap('*4. [[ch:scope]], the paragraph on localised data (lines 201–202).* Its opening sentence changes; its last '
 'line (line 210) is changed by item 7 of the placement of [[sec:loc-cone-proof]], whose new text is the merged text '
 'for both sections. Old:'))
P.append("""The results on localised data concern the explicit two-dust background of [[sec:bg-data]], on its slice Σ_τ0 or on a
slice bent from it, and invariant data near the background's data ([[ch:localised-data]]). Data localised in angle away""")
P.append('New:')
P.append("""The results on localised data concern the explicit two-dust background of [[sec:bg-data]]: invariant data near the
background's data on its slice Σ_τ0 or on a slice bent from it, and data of any size on the two null cones through its
corner sphere ([[ch:localised-data]]). Data localised in angle away""")
P.append(wrap('*5. [[ch:introduction]], the paragraph on [[part:further]] (lines 192–193).* Changed by item 5 of the '
 'placement of [[sec:loc-cone-proof]], whose old text (lines 191–193) contains these lines and whose new text names the '
 'development from two null cones; no separate change.'))
P.append(wrap('*6. [[ch:theorems]], the item *More families* (line 376).* Changed by item 6 of the placement of '
 '[[sec:loc-cone-proof]], whose old text is this item\'s and whose new text is the merged text for both sections; no '
 'separate change.'))
rest=s[b:]
rest=rest.replace('Insert before [[thm:std-ctg-neighbourhood]] (line 467), with','Insert before [[thm:std-ctg-neighbourhood]] (line 467), with')
s=L+'\n\n'.join(P)+'\n\n'+rest
open(D+'P-CIVP2.stage2.md','w',encoding='utf-8').write(s)
print('pending left',s.count('pending'))
