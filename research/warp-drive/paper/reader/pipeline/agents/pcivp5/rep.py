import re,sys
def rx(old):
    parts=old.split()
    return re.compile(r'\s+'.join(re.escape(p) for p in parts))
def replace(s,old,new,count=1):
    r=rx(old); m=r.search(s)
    if not m: raise SystemExit('NOT FOUND: '+old[:80])
    return s[:m.start()]+new+s[m.end():]
