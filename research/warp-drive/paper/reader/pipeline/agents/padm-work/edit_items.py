import re
p="texts.py"
s=open(p,encoding="utf-8").read()
def setitem(key, f, a, b, pre, new, title=None):
    global s
    i=s.index('("%s",'%key)
    m=re.compile(r'\("%s", "([^"]+)", (\d+), (\d+), ("[^"]*"),\n(.*?)\n(  ".*?"\),)'%key, re.S).match(s, i)
    assert m, key
    t=m.group(6) if title is None else '  "%s"),'%title
    nb='("%s", "%s", %d, %d, %s,\n"""%s""",\n%s'%(key,f,a,b,'"'+pre+'"',new,t)
    s=s[:i]+nb+s[m.end():]
def additem(after_key, key, f, a, b, pre, new, title):
    global s
    i=s.index('("%s",'%after_key)
    m=re.compile(r'\("%s", "([^"]+)", (\d+), (\d+), ("[^"]*"),\n(.*?)\n(  ".*?"\),)'%after_key, re.S).match(s, i)
    assert m
    nb='\n ("%s", "%s", %d, %d, "%s",\n"""%s""",\n  "%s"),'%(key,f,a,b,pre,new,title)
    s=s[:m.end()]+nb+s[m.end():]
