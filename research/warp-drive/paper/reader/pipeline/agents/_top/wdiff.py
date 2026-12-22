import subprocess, difflib, sys
base='research/warp-drive/paper/reader/chapters/'
for f in ['43-s24-tame.md','71-explicit-constants.md','90-scope.md']:
    a=subprocess.run(['git','show','3cfabf6f^:'+base+f],capture_output=True,text=True).stdout.split()
    b=subprocess.run(['git','show','3cfabf6f:'+base+f],capture_output=True,text=True).stdout.split()
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print('=====',f)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal':
            print(op,'| OLD:',' '.join(a[max(0,i1-3):i2+3]))
            print('    | NEW:',' '.join(b[max(0,j1-3):j2+3]))
            print('    | removed:',' '.join(a[i1:i2]))
            print('    | added  :',' '.join(b[j1:j2]))
