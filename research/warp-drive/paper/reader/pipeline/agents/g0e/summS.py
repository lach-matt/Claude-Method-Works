import json, sys, glob
def load(seed):
    R = {}
    for fn in sorted(glob.glob('levelS_s%d_*.json' % seed)):
        J = json.load(open(fn))
        for us, rw in J.items():
            for N, out in rw.items():
                for k, d in out.items():
                    R[(us, int(N), k)] = d
    return R
if __name__ == '__main__':
    seed = int(sys.argv[1]); R = load(seed)
    for (us, N, k), d in sorted(R.items(), key=lambda t: (t[0][0], t[0][1], t[0][2])):
        if k.startswith('G0b'):
            print(us, N, k, 'Mw %.1f f %.1f' % (d['logMw'], d['logf'])); continue
        print(us, N, k, 'Mw %.1f SF %.1f SM %s f %.1f rho %.1f eta %.1f s1 %.0e %s' % (d['logMw'], d['logSF'], ('%.1f' % d['logSM']) if d['logSM'] is not None else '-', d['logf'], d['logrho'], d['logeta'], d['s1'], d['bind']))
