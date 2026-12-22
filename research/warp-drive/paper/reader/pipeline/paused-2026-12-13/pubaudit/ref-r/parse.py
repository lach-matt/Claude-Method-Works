import re,sys,json
src=open(sys.argv[1],encoding='utf-8').read()
ents=re.split(r'\n(?=- \[)',src)
out=[]
for e in ents:
    m=re.match(r'- \[([^\]]+)\]',e)
    if not m: continue
    t=' '.join(e.split())
    dois=re.findall(r'doi:(\S+?)(?=[\s,;]|$)',t)
    ax=re.findall(r'arXiv:(\S+)',t)
    out.append(dict(key=m.group(1),dois=[d.rstrip('.') for d in dois],arxiv=ax,text=t))
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(len(out), sum(len(o['dois']) for o in out), sum(len(o['arxiv']) for o in out))
