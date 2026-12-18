import json, sys
b = json.load(open(sys.argv[1]))
chp, cwp = sys.argv[2], sys.argv[3]
ch = open(chp, encoding='utf-8').read()
cw = open(cwp, encoding='utf-8').read()
def rep(txt, old, new, name):
    assert txt.count(old) == 1, (name, txt.count(old))
    p = txt.find(old)
    assert p == 0 or txt[p-1] == '\n', name + ' not at line start'
    assert txt[p+len(old)] == '\n', name + ' not at line end'
    return txt.replace(old, new)
ch = rep(ch, b[1], b[2], 'P-RI-1')
ch = rep(ch, b[3], b[4], 'P-RI-2')
cw = rep(cw, b[5], b[6], 'CW')
open(chp, 'w', encoding='utf-8').write(ch)
open(cwp, 'w', encoding='utf-8').write(cw)
print('applied')
