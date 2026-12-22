import sys, re
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/phf')
from new_texts_flowed import NEW
ch = open('chapters/87-ten-l5.md', encoding='utf-8').read().split('\n')
def find(prefix, start=0):
    for i in range(start, len(ch)):
        if ch[i].startswith(prefix):
            return i
    raise SystemExit('not found: ' + prefix)
def block(i):  # paragraph from line i to before next blank line
    j = i
    while j < len(ch) and ch[j].strip():
        j += 1
    return i, j  # [i, j)
sb = find('### Continuation beyond the seed {#sec:tl5-beyond}')
A = block(sb + 2)
lem = find('**Lemma {#lem:tl5-continuation}**')
endlem = find('Then there is a solution g on D, and y_σ(g) ≤ 2A for every σ ∈ [1/2, v*].', lem)
B = (lem, endlem + 1)
C = block(endlem + 2)
pr = find('*Proof.* First, if 4AB < 1', C[1])
endpr = find('So I = (1/2, v*], and v* ∈ I is the claim. ∎', pr)
D = (pr, endpr + 1)
E = block(endpr + 2)
F = block(find('**Remark {#rem:tl5-beyond}**'))
last = len(ch)
while not ch[last-1].strip(): last -= 1
items = [('A', A), ('B', B), ('C', C), ('D', D), ('E', E), ('F', F)]
names = {'A': 'the first paragraph of [[sec:tl5-beyond]]', 'B': 'the statement of [[lem:tl5-continuation]]',
         'C': 'the paragraph after the statement of [[lem:tl5-continuation]]',
         'D': 'the proof of [[lem:tl5-continuation]]', 'E': 'the paragraph after the proof of [[lem:tl5-continuation]]',
         'F': '[[rem:tl5-beyond]]'}
out = []
out.append('### Placement')
out.append('')
out.append('This part and the crosswalk rows below are instructions for merging; they are not chapter text. Line numbers are those')
out.append('of the chapter sources at the time of writing and serve only to find the place; each old text is quoted exactly, and')
out.append('each new text replaces it as a whole, with the line breaks shown.')
out.append('')
out.append('*1. Where the section goes.* The section above, from its heading through [[rem:tl5-hf-level]], is inserted at the end')
out.append('of [[ch:ten-l5]], after the last line of [[rem:tl5-constants]] (line %d), with one blank line before it. It cites' % last)
out.append('[[lem:tl5-continuation]] in the form of item 3 below, and the labels of the wave-gauge sections (sec:tl5-wg, sec:tl5-dn),')
out.append('which come before [[sec:tl5-beyond]]; it defines the labels listed in the crosswalk rows, none of which is defined')
out.append('elsewhere. No number already printed changes.')
out.append('')
k = 2
for key, (i, j) in items:
    out.append('*%d. %s (lines %d–%d).* Old:' % (k, names[key][0].upper() + names[key][1:], i + 1, j))
    out.append('')
    out.extend(ch[i:j])
    out.append('')
    out.append('New:')
    out.append('')
    out.extend(NEW[key].split('\n'))
    out.append('')
    k += 1
open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/phf/placement.md', 'w').write('\n'.join(out))
print(items, last)
