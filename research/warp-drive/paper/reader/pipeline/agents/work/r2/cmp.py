import re,sys
R='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/work/r2/'
C='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/'
rev=open(R+'review.md').read()
blocks=re.findall(r'```\n(.*?)\n```',rev,re.S)
print(len(blocks),'blocks')
new40=open(C+'40-s21-parameters.md').read().split('\n')
new41=open(C+'41-s22-kerr-face.md').read().split('\n')
old40=open(R+'40-old.md').read().split('\n')
old41=open(R+'41-old.md').read().split('\n')
def find(lines,blk):
    b=blk.split('\n')
    for i in range(len(lines)-len(b)+1):
        if lines[i:i+len(b)]==b: return i+1
    return None
names=['m1a','m1b','m2stmt','m2sec','m3','n1']
files=[new41,new41,new40,new40,new40,new40]
for n,blk,f in zip(names,blocks,files):
    print(n, 'found at line', find(f,blk), 'nlines', len(blk.split('\n')))
