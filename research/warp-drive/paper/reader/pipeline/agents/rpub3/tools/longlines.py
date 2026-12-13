import sys
sys.path.insert(0,'.')
import assemble as a
n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l)
long=[x for x in f if len(x)>121]
print(len(long))
for x in long: print(len(x), x[:100])
