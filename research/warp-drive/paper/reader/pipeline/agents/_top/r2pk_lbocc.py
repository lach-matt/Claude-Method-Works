exec(open("r2pk_both.py").read().split("def apply")[0])
import difflib
for k,(f,old,new) in lb.items():
    t=open(R+"/chapters/"+f,encoding="utf-8").read()
    o="\n".join(old)
    c=t.count(o)
    # per-line occurrences
    lines=t.split("\n")
    locs=[]
    for ol in old:
        locs.append([i+1 for i,l in enumerate(lines) if l==ol])
    print(k,f,"block occurs",c,"line locs",locs)
