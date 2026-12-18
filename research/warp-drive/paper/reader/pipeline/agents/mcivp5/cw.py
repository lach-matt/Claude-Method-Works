import sys
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/mcivp5/'
P = open(S + 'P-80223c9a.md', encoding='utf-8').read().split('\n')
start = P.index('### Crosswalk rows')
groups = {}; cur = None
for s in P[start + 1:]:
    if s.startswith('For crosswalk/'):
        f, after = s[len('For crosswalk/'):].split(', after the row of ')
        cur = (f, after.rstrip(':')); groups[cur] = []
    elif '\t' in s:
        groups[cur].append(s)
rows_total = sum(len(v) for v in groups.values()); print('rows', rows_total)
assert rows_total == 31
SRC = 'paper/reader/proofs/P-CIVP5.md'
def fix(row):
    f = row.split('\t'); assert len(f) == 4, row
    lab, src, name, note = f
    assert src.startswith(SRC + ':'), src
    n = int(src[len(SRC) + 1:])
    assert '{#' + lab + '}' in P[n - 1], (lab, n, P[n - 1][:80])
    assert sum(('{#' + lab + '}') in s for s in P[:P.index('### Placement')]) == 1, lab
    return '\t'.join([lab, '%s@80223c9a:%d' % (SRC, n), name, note])
NOTES = {
 'prop:loc-cones': '; before the last sentence of the closing paragraph, the development with further null dusts that cross the cones at the axes (thm:loc-t5), families tangent to a cone along an axis generator not treated (prop:loc-t5-grazing) and developed away from that axis (prop:loc-t5-cut), proof P-CIVP5, Placement 4 (P-CIVP5 text 4)',
 'rem:loc-axis-scope': '; (ii) ends with a pointer to sec:loc-t5 for further families that cross the cones at the axes (thm:loc-t5, prop:loc-t5-grazing), proof P-CIVP5, Placement 5 (P-CIVP5 text 5)',
 'rem:class-scope': '; last sentence: for the characteristic problem the same alternative at an axis decides whether a further family crosses a cone or is tangent to it (lem:loc-t5-dichotomy), proof P-CIVP5, Placement 6 (P-CIVP5 text 6)',
 'lem:loc-t5-uniqueness': '; the components of family A of U_2 − U_1 bounded pointwise on the d_A-neighbourhood, their first derivatives by L_A (P-CIVP5 review, optional nit)',
}
done = set()
for fname in ('81-class-system.tsv', '83-localised-data.tsv'):
    T = open(R + 'crosswalk/' + fname, encoding='utf-8').read().split('\n')
    assert T[-1] == ''
    for (f, after), rows in groups.items():
        if f != fname: continue
        idx = [i for i, s in enumerate(T) if s.split('\t')[0] == after]
        assert len(idx) == 1, (after, idx)
        new = [fix(r) for r in rows]
        T = T[:idx[0] + 1] + new + T[idx[0] + 1:]
        print(fname, 'inserted', len(new), 'after', after)
    for i, s in enumerate(T):
        lab = s.split('\t')[0]
        if lab in NOTES:
            f = s.split('\t'); assert len(f) == 4
            f[3] = f[3] + NOTES[lab]; T[i] = '\t'.join(f); done.add(lab)
            print(fname, 'note appended to', lab)
    if '--write' in sys.argv:
        open(R + 'crosswalk/' + fname, 'w', encoding='utf-8').write('\n'.join(T))
assert done == set(NOTES), done
