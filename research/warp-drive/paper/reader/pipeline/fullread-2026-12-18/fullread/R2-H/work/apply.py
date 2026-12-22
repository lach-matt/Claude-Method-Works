import json,sys,os
root=sys.argv[1]
for pf in sys.argv[2:]:
    for p in json.load(open(pf)):
        fn=os.path.join(root,'chapters',os.path.basename(p['file']))
        s=open(fn,encoding='utf-8').read()
        n=s.count(p['old'])
        if n!=1: print('FAIL',p['id'],n); sys.exit(1)
        open(fn,'w',encoding='utf-8').write(s.replace(p['old'],p['new']))
        print('applied',p['id'])
