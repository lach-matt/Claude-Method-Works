"""R-W-DEC: write the Files section (md5 of each of R-W-DEC's own files) into the review draft"""
import hashlib, os, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwdec'
F = [('W-DEC.fixed.md', 'the fixed copy of the report; every change marked [R-W-DEC …]'),
     ('code_fix/wdproved.py', 'W-DEC\'s wdproved.py (937f1dcb) with `rup(·, 2)` at 261 and 399–403 (M1); the other .py are links to W-DEC\'s'),
     ('code_fix/wdself3.py', 'new test of the ζ₁ rounding in `EntryW._u1`, exact arithmetic, with a round-to-nearest control'),
     ('code/out/wdself3_orig.log', 'wdself3 on W-DEC\'s code: FAIL (10,025 and 9,947 of 20,000)'),
     ('code_fix/wdself3_fix.log', 'wdself3 on the fixed code: OK'),
     ('code/out/wdself2.json', 'wdself2 rerun on W-DEC\'s code: ALL OK'),
     ('code_fix/out/wdself2_fix.log', 'wdself2 rerun on the fixed code: ALL OK'),
     ('code/out/wdv_z0cbR.json', 'z0cbR final stage rerun on W-DEC\'s code (equal to W-DEC\'s)'),
     ('code/out/z0cbR_rerun.log', 'its log'),
     ('code_fix/out/wdv_z0cbR.json', 'z0cbR final stage on the fixed code'),
     ('code_fix/out/z0cbR_fix.log', 'its log'),
     ('scripts/altorder.py', 'the node decomposition first order first, with W-DEC\'s wdnm.py imported unchanged'),
     ('out/altorder_s1.json', 'its result at (1, D_A)'),
     ('out/altorder_s2.json', 'its result at (2, D_A)'),
     ('out/wdtargets.log', 'wdtargets.py 11.591370 11.588716 rerun'),
     ('NOTES.md', 'running notes')]
rows = ['All under S/rwdec (S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad). '
        'code/ is a copy of W-DEC\'s .py files (md5-identical) and pb/, with W-DEC\'s large inputs linked, not copied.', '',
        '| file | md5 | what |', '|---|---|---|']
for f, w in F:
    p = os.path.join(S, f)
    rows.append('| %s | %s | %s |' % (f, hashlib.md5(open(p, 'rb').read()).hexdigest()[:8], w))
p = os.path.join(S, 'R-W-DEC.draft.md'); t = open(p).read()
assert t.count('{SEC9}') == 1
open(p, 'w').write(t.replace('{SEC9}', '\n'.join(rows)))
print('\n'.join(rows))
