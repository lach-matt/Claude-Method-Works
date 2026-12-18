import json, sys
o = json.load(open(sys.argv[1])); st = o.get('m1_stats', {}); fb = o['store_account']['fell_back_cell_pieces']
L = ['Lk1', 'Lk2', 'Lk3', 'LR0', 'LR1', 'LR2', 'LR3'] + (['Lk4', 'LR4', 'H0', 'H1', 'H2', 'H3'] if sys.argv[2] == '1' else [])
bad = {k: st.get(k) for k in ('outside', 'nobox', 'branch_open', 'j_not') if st.get(k)}
bad.update({k: fb.get(k) for k in L if fb.get(k)})
print('post-G check:', 'clean' if not bad else 'NOT CLEAN %s' % bad, '| m1_labels', o.get('m1_labels'))
sys.exit(1 if bad and sys.argv[3] != '1' else 0)
