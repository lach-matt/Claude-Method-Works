import sys; sys.dont_write_bytecode = True
import numpy as np
Z = np.load('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rk3dec/cen.npz')
E = Z['E']; k = Z['k3']; hot = Z['hot']
for e in [(2, 1), (2, 2)]:
    me = np.all(E == e, axis=1)
    print(e)
    for sd in (0, 1):
        for t in range(5):
            r = []
            for s in range(9):
                m = me & (Z['side'] == sd) & (Z['trow'] == t) & (Z['srow'] == s)
                r.append('%8.0f%s' % (k[m].max(), '*' if hot[m].any() else ' ') if m.any() else '       -  ')
            print(' side %d t%d' % (sd, t), ' '.join(r))
