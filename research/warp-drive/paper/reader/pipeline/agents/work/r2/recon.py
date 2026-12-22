import re
R='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/work/r2/'
C='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/'
rev=open(R+'review.md').read()
blocks=re.findall(r'```\n(.*?)\n```',rev,re.S)
B=dict(zip(['m1a','m1b','m2stmt','m2sec','m3','n1'],[b.split('\n') for b in blocks]))
old40=open(R+'40-old.md').read().split('\n'); new40=open(C+'40-s21-parameters.md').read().split('\n')
old41=open(R+'41-old.md').read().split('\n'); new41=open(C+'41-s22-kerr-face.md').read().split('\n')
def apply(old,reps):
    out=list(old)
    for (a,b,blk) in sorted(reps,reverse=True):
        out[a-1:b]=blk
    return out
r40=apply(old40,[(493,495,B['m3']),(586,588,B['n1']),(748,752,B['m2sec']),(1137,1140,B['m2stmt'])])
r41=apply(old41,[(1428,1433,B['m1a']),(1459,1461,B['m1b'])])
print('40 reconstruct equal:', r40==new40)
print('41 reconstruct equal:', r41==new41)
for nm,(a,b) in {'m3':(493,495),'n1':(586,588),'m2sec':(748,752),'m2stmt':(1137,1140)}.items():
    print('---',nm,'old',a,b); 
    for i in range(a-4,b+3): print(i, ('>>' if a<=i<=b else '  '), old40[i-1])
for nm,(a,b) in {'m1a':(1428,1433),'m1b':(1459,1461)}.items():
    print('---',nm,'old',a,b)
    for i in range(a-4,b+3): print(i, ('>>' if a<=i<=b else '  '), old41[i-1])
