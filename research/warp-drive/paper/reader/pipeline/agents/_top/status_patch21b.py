import textwrap,sys
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
a,b=sys.argv[1],sys.argv[2]
i=t.index('**Paused (author'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split()); assert s.count(a)==1,a; s=s.replace(a,b)
t=t[:i]+'\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+t[j:]
open(p,'w').write(t)
