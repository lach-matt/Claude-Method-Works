import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
def bullet(s):
    l=textwrap.wrap(s,width=118,break_long_words=False,break_on_hyphens=False)
    return '- '+l[0]+'\n'+''.join('  '+x+'\n' for x in l[1:])
def para(s):
    return '\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+'\n'
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
a='(the same-floor row 1.47, the front moved by 0.05 or 0.10 2.36 and 2.50)'
assert s.count(a)==1
s=s.replace(a,'(the same-floor row 1.47; the front moved by 0.05 or 0.10, 2.36 and 2.50)')
t=t[:i]+para(s).rstrip('\n')+t[j:]
i=t.index('- Production of (1, D_A).'); j=t.index('\n\n',i)
s=' '.join(t[i+2:j].split())
a='and later segments start the same way.'
assert s.endswith(a)
s+=' Segment 1 had 124 of its 240 cells at 19:35 UTC.'
t=t[:i]+bullet(s).rstrip('\n')+t[j:]
open(p,'w').write(t)
