import json, sys, os, shutil, re
S2 = sys.argv[1]; order = sys.argv[2].split(','); out = sys.argv[3]
if os.path.exists(out): shutil.rmtree(out)
shutil.copytree(S2 + '/base', out)
p33 = out + '/chapters/33-s14-constraint-damping.md'; p34 = out + '/chapters/34-s15-linearised.md'
c1 = out + '/crosswalk/33-s14-constraint-damping.tsv'; c2 = out + '/crosswalk/34-s15-linearised.tsv'
t = {k: open(v, encoding='utf-8').read() for k, v in (('c33', p33), ('c34', p34), ('w33', c1), ('w34', c2))}
b = json.load(open(S2 + '/blocks.json'))
pg = json.load(open(S2 + '/pg24b.json'))
pgnote = "; P-G24b: dual estimate displayed (eq:iv6-1-3), its strong sense with ℓ_1 above the threshold at R_out; shift and sink symbol defined; (B.20), (B.29), pp. 89–90 replaced by the pieces of ch. 20 and the proof of thm:i-c-4-3 (eq:iv6-1-4); uniformity on sets of admissible orders (T24–T29)"
def rep(txt, old, new, name, whole=False):
    n = txt.count(old)
    if n != 1: raise SystemExit('FAIL %s: %d occurrences' % (name, n))
    p = txt.find(old)
    if whole and (not (p == 0 or txt[p-1] == '\n') or txt[p+len(old)] != '\n'): raise SystemExit('FAIL %s whole' % name)
    return txt.replace(old, new)
def append_note(w, label, note, name):
    rows = w.split('\n'); hit = 0
    for i, r in enumerate(rows):
        f = r.split('\t')
        if f[0] == label:
            assert len(f) == 4, name
            if note.startswith('; ') and f[3] == '': f[3] = note[2:]
            elif not note.startswith('; ') and f[3] != '': f[3] = f[3] + '; ' + note
            else: f[3] = f[3] + note
            rows[i] = '\t'.join(f); hit += 1
    assert hit == 1, name
    return '\n'.join(rows)
for o in order:
    if o == 'pri':
        t['c33'] = rep(t['c33'], b[1], b[2], 'P-RI-1', True)
        t['c33'] = rep(t['c33'], b[3], b[4], 'P-RI-2', True)
        t['c34'] = rep(t['c34'], b[5], b[6], 'P-RI-3', True)
        t['w33'] = append_note(t['w33'], 'prop:iv6-1-1', b[7], 'cw33')
        t['w34'] = append_note(t['w34'], 'lem:iii-f1-3-1', b[8], 'cw34')
    else:
        for s in pg:
            bb = s['blocks']
            old, new = (bb[2], bb[3]) if s['name'] == 'T41' else (bb[0], bb[1])
            t['c33'] = rep(t['c33'], old, new, s['name'])
        t['w33'] = append_note(t['w33'], 'prop:iv6-1-1', pgnote, 'pg-cw')
    print('applied', o)
for k, v in (('c33', p33), ('c34', p34), ('w33', c1), ('w34', c2)):
    open(v, 'w', encoding='utf-8').write(t[k])
