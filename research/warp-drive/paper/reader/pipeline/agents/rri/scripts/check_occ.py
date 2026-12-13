import json, sys
b = json.load(open(sys.argv[1]))
ch = open(sys.argv[2], encoding='utf-8').read()
cw = open(sys.argv[3], encoding='utf-8').read()
print('section2 == P-RI-2 new:', b[0] == b[4])
for name, k, txt in (('P-RI-1 old', 1, ch), ('P-RI-2 old', 3, ch), ('CW old', 5, cw), ('P-RI-1 new', 2, ch), ('P-RI-2 new', 4, ch), ('CW new', 6, cw)):
    t = b[k]
    n = txt.count(t)
    pos = txt.find(t)
    line = txt[:pos].count('\n') + 1 if pos >= 0 else None
    print(name, 'count', n, 'first line', line)
