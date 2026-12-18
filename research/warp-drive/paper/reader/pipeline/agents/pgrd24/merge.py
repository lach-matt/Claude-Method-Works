"""merge.py TREE MINE: merge P-GRD23, then P-RIG0, then MINE (the section file) into TREE/chapters/87-ten-l5.md, each
after the last line of the chapter with its pointer line appended to the last remark, as their Placements say."""
import sys, hashlib
tree, mine = sys.argv[1], sys.argv[2]
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/'
ch = tree + '/chapters/87-ten-l5.md'
s = open(ch).read()
assert hashlib.md5(s.encode()).hexdigest().startswith('0061f4d3'), 'chapter 87 is not 56924576/2a368a83'
def section(text):
    t = text.split('\n### Placement')[0].rstrip('\n')
    return t
def add(s, pointer, sec):
    s = s.rstrip('\n')
    return s + '\n' + pointer + '\n\n' + sec + '\n'
g23 = section(open(R + 'P-GRD23.md').read())
rig = section(open(R + 'P-RIG0.md').read())
me = open(mine).read().rstrip('\n')
s = add(s, '[[sec:tl5-hftheta]] enlarges the smallness 𝔰₁^v of the bootstrap ([[thm:tl5-hftheta4]], [[thm:tl5-hftheta]]).', g23)
s = add(s, '[[sec:tl5-hfxi]] states what an evaluation of the constants of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] by bounds needs.', rig)
n_before = len(s.rstrip('\n').split('\n'))
if len(sys.argv) > 3:
    s = add(s, sys.argv[3], me)
open(ch, 'w').write(s)
print('lines before mine', n_before, 'after', len(s.rstrip('\n').split('\n')), 'md5', hashlib.md5(s.encode()).hexdigest())
