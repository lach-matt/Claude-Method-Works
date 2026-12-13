import hashlib
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
def md5(f): return hashlib.md5(open(R+f,'rb').read()).hexdigest()
def lines(f,a,b):
    L=open(R+f,encoding='utf-8').read().split('\n')
    return '\n'.join(L[a-1:b])
def rd(p): return open(p,encoding='utf-8').read().rstrip('\n')
F87='chapters/87-ten-l5.md'
sites=[
 (F87,21,23,'sites/87-021.txt','The opening of the chapter, its summary of what is proved (the second paragraph, from "the data at 10 l5 are smooth on two stages").'),
 (F87,602,604,'sites/87-602.txt','The closing paragraph of the statement of `thm:ten-l5`.'),
 (F87,2548,2549,'sites/87-2548.txt','The last sentence of `rem:tl5-wg-continuation`: the passage to the double-null gauge becomes conditional.'),
 (F87,3544,3546,'sites/87-3544.txt','The paragraph that introduces `lem:tl5-continuation` in `sec:tl5-beyond`.'),
 (F87,3574,3579,'sites/87-3574.txt','The discussion after `lem:tl5-continuation`, from "(F3_W) requires" (line 3573 is unchanged): the passage to the double-null gauge becomes conditional.'),
 (F87,3617,3631,'sites/87-3617.txt','`rem:tl5-beyond`, rewritten in full: what is claimed beyond the strip, on which regions, and what is not claimed (other regions, the double-null form, the relation to the strip solution, the family of `thm:main`).'),
 (F87,4766,4773,'sites/87-4766.txt','The paragraph after `thm:tl5-hf` on the constants: "which this paper does not provide" is replaced by where the paper does provide enclosures.'),
 (F87,12092,12093,'sites/87-12092.txt','The last sentence of `rem:tl5-hfaleph-what` (line 12091 is unchanged).'),
 ('chapters/01-introduction.md',158,160,'sites/01-158.txt','The introduction\'s sentence on the prescribed wavelength (Appendix C\'s Placement item 3 names it).'),
 ('chapters/00-front.md',38,39,'sites/00-038.txt','The last clause of the abstract.'),
 ('chapters/03-theorems.md',401,404,'sites/03-401.txt','The item "Physical wavelengths" of the list of results (a list item with a two-space continuation indent).'),
 ('chapters/90-scope.md',260,266,'sites/90-260.txt','The paragraph of the scope chapter on existence at 10 l5.'),
]
out=[rd('parts/head.md'),'']
out.append('## 1. The new statement and its proof (insertion)\n')
out.append(f'**Where.** chapters/87-ten-l5.md (md5 {md5(F87)}), in `sec:tl5-beyond`: insert the text below after line 3615 '
 '(the line ending "is the closing condition [[eq:tl5-hf-closing]], linear in that amplification."), preceded by one blank '
 'line. The existing blank line 3616 then separates it from `rem:tl5-beyond`. Nothing is deleted. The lead paragraph is '
 'chapter text, the first lines of the insertion; the theorem follows it.\n')
out.append('Line 3615 as it stands (unchanged, for location):\n')
out.append('```text\n'+lines(F87,3615,3615)+'\n```\n')
nt=rd('new-thm.txt')
out.append(f'Inserted text ({len(nt.split(chr(10)))} lines):\n')
out.append('```text\n'+nt+'\n```\n')
out.append('## 2. The sites, old and new text\n')
out.append('Each old text is lines a–b of the file as it stands at the md5 given; the new text replaces exactly those lines.\n')
for k,(f,a,b,p,desc) in enumerate(sites,1):
    new=rd(p)
    out.append(f'### 2.{k}. {f}, lines {a}–{b} (md5 {md5(f)})\n')
    out.append(desc+'\n')
    out.append(f'Old (lines {a}–{b}, {b-a+1} lines):\n')
    out.append('```text\n'+lines(f,a,b)+'\n```\n')
    out.append(f'New ({len(new.split(chr(10)))} lines):\n')
    out.append('```text\n'+new+'\n```\n')
out.append(rd('parts/optional.md')+'\n')
out.append(rd('parts/proofmap.md')+'\n')
out.append(rd('parts/markers.md')+'\n')
out.append(rd('parts/unsettled.md')+'\n')
open('P-CONT.md','w',encoding='utf-8').write('\n'.join(out))
print('written')
