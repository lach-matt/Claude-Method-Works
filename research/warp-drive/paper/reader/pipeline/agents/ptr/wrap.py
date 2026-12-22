import re
BAD=re.compile(r'^(\+ |- |\* |> |#|=|\|)')
def _len(l):
    KW={'thm':'Theorem','lem':'Lemma','prop':'Proposition','cor':'Corollary','def':'Definition','rem':'Remark'}
    def res(m):
        k=m.group(1)
        if k in KW: return KW[k]+' 99.999'
        if k=='eq': return '(99.999)'
        if k=='sec': return 'Section 99.99.99'
        if k=='ch': return 'Chapter 99'
        return m.group(0)
    return max(len(l),len(re.sub(r'\[\[([a-z]+):([a-z0-9\-]+)\]\]',res,l)))
def wrap_para(t,W=120):
    words=t.split()
    out=[];cur=''
    for w in words:
        cand=w if not cur else cur+' '+w
        if cur and _len(cand)>W:
            if BAD.match(w+' '):
                a,_,last=cur.rpartition(' ')
                out.append(a); cur=last+' '+w
            else:
                out.append(cur); cur=w
        else: cur=cand
    out.append(cur)
    return '\n'.join(out)
def wrap_text(t,W=120):
    # paragraphs separated by blank lines; lines starting with 4 spaces kept verbatim (displays)
    blocks=t.split('\n\n'); res=[]
    for b in blocks:
        lines=b.split('\n')
        if any(l.startswith('    ') for l in lines) or b.startswith('|') or b.startswith('#'):
            # wrap only the non-display runs
            outl=[];run=[]
            for l in lines:
                if l.startswith('    ') or l.startswith('|') or l.startswith('#'):
                    if run: outl.append(wrap_para(' '.join(run),W)); run=[]
                    outl.append(l)
                else: run.append(l)
            if run: outl.append(wrap_para(' '.join(run),W))
            res.append('\n'.join(outl))
        else:
            res.append(wrap_para(' '.join(lines),W))
    return '\n\n'.join(res)

OPS={'≤','<','>','≥','=','∈','∉','−','+','×','·','→','∪','∩','⊂','∖',':=','≠','≈'}
def wrap_para2(t,W=120):
    toks=t.split()
    atoms=[]
    for k,w in enumerate(toks):
        if atoms and (w in OPS or atoms[-1].split(' ')[-1] in OPS):
            atoms[-1]+=' '+w
        else:
            atoms.append(w)
    out=[];cur=''
    for w in atoms:
        cand=w if not cur else cur+' '+w
        if cur and _len(cand)>W:
            if BAD.match(w+' '):
                a,_,last=cur.rpartition(' ')
                out.append(a); cur=last+' '+w
            else:
                out.append(cur); cur=w
        else: cur=cand
    out.append(cur)
    # fallback: if an atom made a line too long, split it plainly
    res=[]
    for l in out:
        if _len(l)>W: res.extend(wrap_para(l,W).split('\n'))
        else: res.append(l)
    return '\n'.join(res)
def wrap_text2(t,W=120):
    global wrap_para
    old=wrap_para
    blocks=t.split('\n\n'); res=[]
    for b in blocks:
        lines=b.split('\n')
        outl=[];run=[]
        for l in lines:
            if l.startswith('    ') or l.startswith('|') or l.startswith('#'):
                if run: outl.append(wrap_para2(' '.join(run),W)); run=[]
                outl.append(l)
            else: run.append(l)
        if run: outl.append(wrap_para2(' '.join(run),W))
        res.append('\n'.join(outl))
    return '\n\n'.join(res)
