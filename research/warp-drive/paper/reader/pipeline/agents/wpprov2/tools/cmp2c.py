"""WP-PROV2 item 2 / item 6: compare each consumer run's figures with the adopted ones, bit for bit (float.hex), and
show the s1 each used.  Read only.  usage: cmp2c.py [STEP...]"""
import json, os, sys, hashlib

O = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/out/pass_0'
ADOPT = {
    'F_stub': ('F_stub/wpfrun_s1_A.json', [('log10W.entry_txtPi1L2', 11.928497971430534)]),
    'F_p1A': ('F/wpfrun_s1_A.json', [('log10W.entry_txtPi1L2', 12.321921895471224)]),
    'F_s1h': ('F_s1h/wpfrun_s1_A.json', [('log10W.entry_txtPi1L2', 12.321921895471224)]),     # must MOVE
    'G_stub': ('G_stub.json', [('steps.-1.wpp.SF_o', 14.560788566205085), ('steps.-1.wpp.SF_i', 14.952204528161676)]),
    'G_p1A': ('G.json', [('steps.-1.wpp.SF_o', 15.69463915381859)]),
    'WL2': ('WL2/wdv_ad_wpf.json', [('query.log10W', 11.435774124039838), ('deep.log10W', 11.406814498097589), ('final_covq.log10W', 11.402180695328438)]),
    'WL2_p1A': ('WL2_p1A/wdv_ad_wpf.json', [('query.log10W', 11.435774124039838), ('deep.log10W', 11.406814498097589), ('final_covq.log10W', 11.402180695328438)]),
}
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
REF = {   # the adopted output files: every numeric leaf is compared (timings and memory excepted)
    'F_stub': S + '/wpprov/out/wpf_stub/wpfrun_s1_A.json',
    'F_p1A': S + '/wpprov/out/wpf_store_p1A/wpfrun_s1_A.json',
    'F_s1h': S + '/wpprov/out/wpf_store_p1A/wpfrun_s1_A.json',
    'WL2': S + '/wl2/code/out/wdv_ad_wpf.json',
    'WL2_p1A': S + '/wl2/code/out/wdv_ad_wpf.json',
}
SKIP = ('cpu', 'wall', 'VmHWM', 'time', 'maxrss', 'built_cells', 'builds', 'calls', 'hits')


def leaves(d, p=''):
    if isinstance(d, dict):
        for k, v in d.items():
            yield from leaves(v, p + str(k) + '.')
    elif isinstance(d, list):
        for i, v in enumerate(d):
            yield from leaves(v, p + str(i) + '.')
    elif isinstance(d, (int, float)) and not isinstance(d, bool):
        yield p[:-1], float(d)


def fullcmp(new, ref):
    A = dict(leaves(new)); B = dict(leaves(ref))
    keys = sorted(k for k in set(A) & set(B) if not any(x in k for x in SKIP))
    diff = [k for k in keys if not (A[k] == B[k] or (A[k] != A[k] and B[k] != B[k]))]
    return len(keys), diff, sorted(set(B) - set(A))[:5], sorted(set(A) - set(B))[:5]



def get(d, path):
    for k in path.split('.'):
        if isinstance(d, list):
            d = d[int(k)]
        else:
            d = d[k]
    return d


def main(steps):
    for s in steps or ADOPT:
        fn, figs = ADOPT[s]
        p = os.path.join(O, fn)
        if not os.path.exists(p):
            print('%-8s no output (%s)' % (s, fn)); continue
        d = json.load(open(p))
        sh = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        su = d.get('s1_used') or {}
        print('%-8s %s sha256 %s  s1 used %s (%s) from %s, equal to dump: %s' % (
            s, fn, sh[:16], su.get('s1'), su.get('s1_repr'), os.path.basename(su.get('path') or '-'), su.get('equal_to_dump')))
        for path, want in figs:
            try:
                got = float(get(d, path))
            except (KeyError, IndexError, TypeError, ValueError) as e:
                print('   %-28s not found (%s)' % (path, e)); continue
            print('   %-28s %r %s  adopted %r %s  %s' % (path, got, got.hex(), want, want.hex(),
                  'BIT FOR BIT' if got == want else 'MOVED by %+.6g dec' % (got - want)))
        if s in REF and os.path.exists(REF[s]):
            n, diff, only_ref, only_new = fullcmp(d, json.load(open(REF[s])))
            print('   every numeric leaf against %s (md5 %s): %d compared, %d differ%s; only in the adopted: %s; only here: %s' % (
                REF[s].split('scratchpad/')[1], hashlib.md5(open(REF[s], 'rb').read()).hexdigest()[:8], n, len(diff),
                (' e.g. ' + ', '.join(diff[:6])) if diff else '', only_ref, only_new))


if __name__ == '__main__':
    main(sys.argv[1:])
