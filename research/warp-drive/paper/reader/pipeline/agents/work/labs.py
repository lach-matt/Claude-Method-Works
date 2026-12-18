P='/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
g={'__name__':'asm','__file__':P+'/assemble.py'}
exec(compile(open(P+'/assemble.py',encoding='utf-8').read(),'assemble.py','exec'),g)
n,l,p=g['number'](g['load']())
for k in ['lem:iii-k-2-3','lem:iii-j2-2-3','lem:iii-j2-2-1','lem:iii-j2-1-2','cor:iii-i-5-2','thm:iii-i-5-3','thm:iii-j2-4-1','thm:iii-j2-4-2','eq:s27-rinv','sec:iii-j2-3','thm:iii-k-3-2']:
    print(k,'->',l[k])
