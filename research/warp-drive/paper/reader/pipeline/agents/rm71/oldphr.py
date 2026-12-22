import re,difflib,glob
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rm71/'
old=open(S+'old71.md',encoding='utf-8').read().split('\n')
new=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/71-explicit-constants.md',encoding='utf-8').read().split('\n')
sm=difflib.SequenceMatcher(None,old,new,autojunk=False)
newnorm=' '.join(' '.join(new).split())
allch=' '.join(' '.join(open(f,encoding='utf-8').read().split()) for f in glob.glob('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/*.md'))
K=6
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    o=' '.join(old[i1:i2]).split(); n=' '.join(' '.join(new[j1:j2]).split())
    rem=[]
    for k in range(len(o)-K+1):
        w=' '.join(o[k:k+K])
        if w not in n:
            if w in allch: rem.append(w)
    print(tag,i1+1,i2,'->',j1+1,j2,'old 6-grams absent from new hunk but found in chapters:',len(rem))
    for w in rem[:6]: print('    ',w)
