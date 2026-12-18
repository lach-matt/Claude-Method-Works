"""DZ-FIX2 port test: movement of the full patch P in levelL, ZSC config (the pins' config) and ZSY config (round 26's
level-four D_A records with every SK_/SL_ switch off), against levelJ's P movement (DZ-FIX)."""
import json, os
IDX = (5, 7, 8, 9, 10, 11, 22)
def load(fn):
    r = json.load(open(fn)); return r[list(r)[0]]['rule']['1|-']
for s in (1, 2):
    pairs = [('levelJ ZSC (DZ-FIX)', '../pgrd25/levelV_s%d_4_-2.0_vq_dDK_ZSC.json' % s, 'levelV_s%d_4_-2.0_vq_dDK_ZSC_P.json' % s),
             ('levelL ZSC', '../pgrd25/levelV_s%d_4_-2.0_vq_dDK_ZSC.json' % s, 'levelV_s%d_4_-2.0_vq_dDK_LZSC_P.json' % s),
             ('levelJ ZSY (round 25)', '../scopel/p25/levelV_s%d_4_-2.0_vq_dDK_ZSY.json' % s, None),
             ('levelL ZSY', 'levelV_s%d_4_-2.0_vq_dDK_LZSY_ref.json' % s, 'levelV_s%d_4_-2.0_vq_dDK_LZSY_P.json' % s),
             ('levelJ ZSY', '../scopel/p25/levelV_s%d_4_-2.0_vq_dDK_ZSY.json' % s, 'levelV_s%d_4_-2.0_vq_dDK_JZSY_P.json' % s),
             ('round 26 LA (pgrd26)', '../pgrd26/levelV_s%d_4_-2.0_vq_dDK_LA.json' % s, None),
             ('levelL LA (SK on)', 'levelV_s%d_4_-2.0_vq_dDK_LLA_ref.json' % s, 'levelV_s%d_4_-2.0_vq_dDK_LLA_P.json' % s)]
    for nm, a_, b_ in pairs:
        if not os.path.exists(a_): continue
        a = load(a_)
        if b_ is None or not os.path.exists(b_):
            print('s%d %-22s ref f/10 %.5f rho/10 %.5f' % (s, nm, a[1] - 1, a[2] - 1)); continue
        b = load(b_)
        print('s%d %-22s ref f/10 %.5f rho/10 %.5f | P f/10 %.5f rho/10 %.5f | move f %+.5f rho %+.5f | opt %s' % (
            s, nm, a[1] - 1, a[2] - 1, b[1] - 1, b[2] - 1, b[1] - a[1], b[2] - a[2],
            'same' if all(a[i] == b[i] for i in IDX) else 'MOVED ' + str([b[i] for i in IDX])))
