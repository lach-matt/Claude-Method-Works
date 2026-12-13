"""S5 (WP-I): the certificates eq:appc-certificate of every element of the run's case row (built for (1, D_A)) from the
outputs of s5own.py and s5ovl.py, with the coverage and binding checks.

  B^(ab)_(ij,alpha) = own^(ab)_alpha + max over the strips of element (i, j) of Lambda^(ab)_alpha     (rounded upward)
by prop:appc-element-bound (own, on 𝔅 ⊇ U_ij) and prop:appc-overlap (Lambda = 0 off the strips); then
  B^rho_ij = max over ab, |alpha| <= 3 of B (held against rho_ij = rho_t/(2 G^rho_ij)),
  B^Xi_ij  = max over ab, |alpha| <= 4 of mu^(|alpha|/2) B, mu the row's (sec:appc-outcomes: 10^-5 for (1, D_A))
             (held against f_ij = f e^(phi_ij/2)).
Refuses unless: every element of the row's layout has exactly one own file and one overlap file, each naming that element and its
box; the overlap file holds each strip of the element (s5layout.strips) exactly once and nothing else; every file is bound
to this case.txt and digests.txt, with the digests of the blocks it read, and to this run's row, p, (N_t, N_s) and M.

usage: s5sum.py RUNDIR [--mu MU] [--rho-t LOG10] [--f LOG10] [--twoG 11=LOG10 12=LOG10 21=LOG10 22=LOG10]
                [--elements 21 ...] [--gphi DIR]
mu defaults to the row's; --rho-t and --f to the row's printed targets (sec:appc-outcomes), recorded as such.
With --gphi, 2 G^rho_ij is read from p1A's element records DIR/el_i_j.npz (key Grho, the bound over the element's
cells; finite required; the file's sha256 must equal el_i_j.npz.sha256 beside it) and recorded with that digest; a
--twoG value for the same element is refused.  (R-WP-I fix: each record must also be kind gphi of its own element, at
mu = 1 with kmax >= 3, for background prod:<this case's sha256>, with Grho >= every G^Phi_J it holds; and every own
and overlap file must have K = 4 and hold exactly the 35 orders |alpha| <= 4.)  Copy the records out of p1A's store first (they are read only there).
writes RUNDIR/certificates.json and RUNDIR/certificates.txt.  With --elements, a preliminary reading of those elements
only (every check above, restricted to them), written to RUNDIR/partial_<elements>.json/.txt and marked partial: it
is there so that element (2,1)'s margin can be read before the other elements finish, and it is not the certificate set.
"""
import sys, os, json, math, argparse, glob, hashlib
from decimal import Decimal, ROUND_CEILING
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s5case, s5layout, s5own

COMPS = s5own.COMPS
FN = s5own.FN
ALPHAS = {'%d%d%d' % (a, b, c) for a in range(5) for b in range(5) for c in range(5) if a + b + c <= 4}   # R-WP-I fix


def up(x, sig=3):
    """x rounded upward to sig significant digits (exact decimal arithmetic on the binary value of x)"""
    if x == 0:
        return '0'
    if not math.isfinite(x):
        return 'inf'
    d = Decimal(x)
    e = d.adjusted() - (sig - 1)
    q = (d.scaleb(-e)).to_integral_value(rounding=ROUND_CEILING).scaleb(e)
    return '{:.{}e}'.format(q, sig - 1)


def load_checked(rundir, case, only=None):
    own, ovl = {}, {}
    names = {os.path.basename(f) for f in glob.glob(os.path.join(rundir, 'own_??.json')) + glob.glob(os.path.join(rundir, 'ovl_??.json'))}
    expected = set()
    for (i, j) in s5layout.elements():
        e = '%d%d' % (i + 1, j + 1)
        expected |= {'own_%s.json' % e, 'ovl_%s.json' % e}
    if names - expected:
        raise s5case.Refused('files for no element of the layout of row %s: %s' % (s5layout.ROW, sorted(names - expected)))
    for (i, j) in (only or s5layout.elements()):
        e = '%d%d' % (i + 1, j + 1)
        fo, fv = os.path.join(rundir, 'own_%s.json' % e), os.path.join(rundir, 'ovl_%s.json' % e)
        if not (os.path.exists(fo) and os.path.exists(fv)):
            raise s5case.Refused('element (%d,%d): own or overlap output missing' % (i + 1, j + 1))
        O = json.load(open(fo)); V = json.load(open(fv))
        for R, kind in ((O, 'own'), (V, 'overlap')):
            if R.get('kind') != kind or R.get('element') != [i + 1, j + 1]:
                raise s5case.Refused('%s file of element (%d,%d) names element %s' % (kind, i + 1, j + 1, R.get('element')))
            s5case.check_binding(R, case)
        mine = {'%d %d %s' % (i + 1, j + 1, F) for F in FN}
        if set(O['binding']['blocks']) != mine:
            raise s5case.Refused('own file of (%d,%d) was formed from blocks %s' % (i + 1, j + 1, sorted(O['binding']['blocks'])))
        box = s5layout.box_B(i, j)
        if (Fr(O['box']['tc']), Fr(O['box']['th']), Fr(O['box']['sc']), Fr(O['box']['sh'])) != box:
            raise s5case.Refused('own file of (%d,%d) is on another box' % (i + 1, j + 1))
        want = [([str(q) for q in xr], [str(q) for q in vr], kind, sorted('%d%d' % (a + 1, b + 1) for a, b in nb))
                for (xr, vr, kind, nb) in s5layout.strips(i, j)]
        got = [(s['strip'][0], s['strip'][1], s['kind'], sorted(s['neighbours'])) for s in V['strips']]
        if sorted(map(str, got)) != sorted(map(str, want)) or len(got) != len(want):
            raise s5case.Refused('overlap file of (%d,%d): strips %s, expected each of %s once' % (i + 1, j + 1, got, want))
        need = mine | {'%d %d %s' % (a + 1, b + 1, F) for (_, _, _, nb) in s5layout.strips(i, j) for (a, b) in nb for F in FN}
        if not need <= set(V['binding']['blocks']):
            raise s5case.Refused('overlap file of (%d,%d) lacks the digests of blocks %s' % (i + 1, j + 1, sorted(need - set(V['binding']['blocks']))))
        if O.get('K') != 4 or V.get('K') != 4:
            raise s5case.Refused('element (%d,%d): own file K = %s, overlap file K = %s; eq:appc-certificate and B^Xi need '
                                 'every |alpha| <= 4 (K = 4)' % (i + 1, j + 1, O.get('K'), V.get('K')))
        for ab in COMPS:
            if set(O['bounds'][ab]) != ALPHAS:
                raise s5case.Refused('own file of (%d,%d): component %s does not hold exactly the %d orders |alpha| <= 4' % (
                    i + 1, j + 1, ab, len(ALPHAS)))
        for s in V['strips']:
            if set(s['beta']) != ALPHAS or len(s['beta']) != len(ALPHAS) or any(len(s['Lambda'][ab]) != len(ALPHAS) for ab in COMPS):
                raise s5case.Refused('overlap file of (%d,%d): a strip does not hold exactly the %d orders |alpha| <= 4' % (
                    i + 1, j + 1, len(ALPHAS)))
        own[(i, j)] = O; ovl[(i, j)] = V
    return own, ovl


def gphi_records(d, case):
    """2 G^rho_ij (log10) from p1A's element records el_i_j.npz in d, each checked against its .sha256 file"""
    import numpy as np
    out = {}
    for (i, j) in s5layout.elements():
        f = os.path.join(d, 'el_%d_%d.npz' % (i + 1, j + 1))
        if not os.path.exists(f):
            continue
        sha = hashlib.sha256(open(f, 'rb').read()).hexdigest()
        want = open(f + '.sha256').read().split()[0] if os.path.exists(f + '.sha256') else None
        if sha != want:
            raise s5case.Refused('%s: sha256 %s differs from its .sha256 file (%s)' % (f, sha[:16], want and want[:16]))
        z = np.load(f, allow_pickle=False)
        if not bool(z['finite']):
            raise s5case.Refused('%s: Grho is not finite' % f)
        g = float(z['Grho'])
        # R-WP-I fix: the record must be p1A's 2 G^rho record of this element, at mu = 1 over |J| <= 3, for this case
        meta = json.loads(str(z['meta']))
        if meta.get('kind') != 'gphi' or meta.get('element') != [i + 1, j + 1]:
            raise s5case.Refused('%s: a record of kind %s for element %s, not the G^rho record of (%d,%d)' % (
                f, meta.get('kind'), meta.get('element'), i + 1, j + 1))
        if meta.get('mu') != 1.0 or not isinstance(meta.get('kmax'), int) or meta['kmax'] < 3:
            raise s5case.Refused('%s: mu %s, kmax %s; G^rho_ij is the bound at mu = 1 over |J| <= 3' % (f, meta.get('mu'), meta.get('kmax')))
        if meta.get('background') != 'prod:' + case.case_sha:
            raise s5case.Refused('%s: background %s, not this case (prod:%s)' % (f, meta.get('background'), case.case_sha[:16]))
        gj = max(float(np.max(z['GJ_%d' % k])) for k in range(4))
        if not g >= gj:
            raise s5case.Refused('%s: Grho %r is below the largest G^Phi_J of |J| <= 3 in the record (%r)' % (f, g, gj))
        out['%d%d' % (i + 1, j + 1)] = dict(log10_2G=math.log10(2 * g), Grho=g, sha256=sha, ncells=int(z['ncells']), file=os.path.abspath(f),
                                            written=meta.get('written'), kmax=meta['kmax'], gf=bool(meta.get('gf')))
    return out


def certificates(own, ovl, mu=1e-5):
    out = {}
    for (i, j), O in own.items():
        V = ovl[(i, j)]
        K = O['K']
        B = {}; split = {}
        for ab in COMPS:
            B[ab] = {}
            for al, v in O['bounds'][ab].items():
                lam = 0.0
                for s in V['strips']:
                    lam = max(lam, s['Lambda'][ab][s['beta'].index(al)])
                ow = v['main'] + v['tail']
                B[ab][al] = (ow + lam) * (1 + 1e-12)
                split.setdefault(al, []).append((ab, ow, lam))
        by_order = {}
        for k in range(K + 1):
            als = [al for al in B['ll'] if sum(map(int, al)) == k]
            b = max(B[ab][al] for ab in COMPS for al in als)
            ow = max(O['bounds'][ab][al]['main'] + O['bounds'][ab][al]['tail'] for ab in COMPS for al in als)
            lam = max(s['Lambda'][ab][s['beta'].index(al)] for s in V['strips'] for ab in COMPS for al in als)
            mainp = max(O['bounds'][ab][al]['main'] for ab in COMPS for al in als)
            tailp = max(O['bounds'][ab][al]['tail'] for ab in COMPS for al in als)
            by_order[k] = dict(B=b, own=ow, interpolant=mainp, tail=tailp, overlap=lam)
        Brho = max(B[ab][al] for ab in COMPS for al in B[ab] if sum(map(int, al)) <= 3)
        BXi = max(mu ** (sum(map(int, al)) / 2) * B[ab][al] for ab in COMPS for al in B[ab] if sum(map(int, al)) <= 4)
        out[(i, j)] = dict(B=B, by_order=by_order, B_rho=Brho * (1 + 1e-12), B_Xi=BXi * (1 + 1e-12))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('rundir'); ap.add_argument('--mu', type=float)
    ap.add_argument('--rho-t', type=float); ap.add_argument('--f', type=float)
    ap.add_argument('--twoG', nargs='*', default=[])
    ap.add_argument('--elements', nargs='*')
    ap.add_argument('--gphi')
    a = ap.parse_args(argv)
    cfg, case = s5own.open_run(a.rundir)
    s5layout.check_against_bsolv()
    R = s5layout.ROWS[s5layout.ROW]
    src = {}
    for name in ('mu', 'rho_t', 'f'):
        if getattr(a, name) is None:
            setattr(a, name, float(R[name])); src[name] = 'row %s (text)' % s5layout.ROW
        else:
            src[name] = 'argument'
    only = None
    if a.elements:
        only = []
        for e in a.elements:
            ij = (int(e[0]) - 1, int(e[1]) - 1) if len(e) == 2 and e.isdigit() else None
            if ij not in s5layout.elements():
                raise s5case.Refused('element %s is not an element of the layout of row %s' % (e, s5layout.ROW))
            only.append(ij)
    own, ovl = load_checked(a.rundir, case, only)
    C = certificates(own, ovl, a.mu)
    twoG = {kv.split('=')[0]: float(kv.split('=')[1]) for kv in a.twoG}
    grec = gphi_records(a.gphi, case) if a.gphi else {}
    if set(grec) & set(twoG):
        raise s5case.Refused('2 G^rho of %s given both by --twoG and by p1A\'s records' % sorted(set(grec) & set(twoG)))
    twoG.update({e: r['log10_2G'] for e, r in grec.items()})
    lines = ['S5 certificates, case %s (digests.txt %s), row %s, p = %d, (N_t, N_s) = %s, M %s; mu = %g (%s); rho_t = 10^%.2f (%s), '
             'f = 10^%.2f (%s)' % (case.case_sha, case.digests_sha, case.run['row'], case.run['p'], tuple(case.run['NtNs']), case.run['M'],
                                  a.mu, src['mu'], a.rho_t, src['rho_t'], a.f, src['f'])]
    if only:
        lines[0] = 'PARTIAL (elements %s only; not the certificate set) ' % ' '.join(a.elements) + lines[0]
    res = dict(binding=case.binding([]), mu=a.mu, rho_t_log10=a.rho_t, f_log10=a.f, sources=src, row=s5layout.row_record(), elements={})
    for (i, j) in (only or s5layout.elements()):
        O = own[(i, j)]; c = C[(i, j)]; e = '%d%d' % (i + 1, j + 1)
        rec = dict(box=O['box'], element_box=O['element_box'], rho=O['rho'], N=O['N'], nodes=O['nodes'], prec=O['prec'], M=up(O['M']),
                   analytic=O['analytic'], B={ab: {al: up(v) for al, v in c['B'][ab].items()} for ab in COMPS},
                   by_order={k: {kk: up(vv) for kk, vv in v.items()} for k, v in c['by_order'].items()},
                   B_rho=up(c['B_rho']), B_Xi=up(c['B_Xi']),
                   strips=[dict(strip=s['strip'], kind=s['kind'], neighbours=s['neighbours'],
                                Lambda_by_order={k: up(v) for k, v in s['Lambda_by_order'].items()}) for s in ovl[(i, j)]['strips']])
        lines.append('element (%d,%d): box t %s..%s, sigma %s..%s; rho %s; N %s (%d nodes); M %s; r_s %.4f, q_R %.3e; '
                     'H covered by %d balls of side %g; covering of E_rho1: %d squares' % (
                         i + 1, j + 1, O['box']['t'][0], O['box']['t'][1], O['box']['sigma'][0], O['box']['sigma'][1], O['rho'], O['N'],
                         O['nodes'], up(O['M']), O['analytic']['r_s'], O['analytic']['q_R'], O['analytic']['H_balls'], O['analytic']['nH'],
                         O['analytic']['t_cover']))
        for k, v in c['by_order'].items():
            lines.append('   |alpha| = %d: B %s = own %s (interpolant %s, tail %s) + overlap %s' % (
                k, up(v['B']), up(v['own']), up(v['interpolant']), up(v['tail']), up(v['overlap'])))
        lines.append('   B^rho = %s, B^Xi = %s' % (up(c['B_rho']), up(c['B_Xi'])))
        if a.rho_t is not None and e in twoG:
            rij = a.rho_t - twoG[e]
            rec['rho_ij_log10'] = rij; rec['margin_rho_decades'] = rij - math.log10(c['B_rho'])
            rec['twoG_rho'] = grec.get(e, dict(log10_2G=twoG[e], source='--twoG'))
            lines.append('   rho_ij = 10^%.3f (2G^rho = 10^%.4f, %s): margin %.2f decades' % (
                rij, twoG[e], ('p1A el_%s_%s.npz sha %s' % (e[0], e[1], grec[e]['sha256'][:16])) if e in grec else '--twoG',
                rec['margin_rho_decades']))
        if a.f is not None:
            rec['margin_f_decades_at_least'] = a.f - math.log10(c['B_Xi'])
            lines.append('   against f = 10^%.2f (f_ij >= f): margin at least %.2f decades' % (a.f, rec['margin_f_decades_at_least']))
        res['elements'][e] = rec
    if only:
        res['partial'] = True
        res['coverage'] = 'elements %s only: one own part, one overlap file with each of its strips once; all bound to the case' % ' '.join(a.elements)
        base = 'partial_' + '_'.join(a.elements)
    else:
        res['coverage'] = 'each of the %d elements: one own part, one overlap file with each of its strips once; all bound to the case and the run' % len(s5layout.elements())
        base = 'certificates'
    # R-WP-I n9: written via .tmp and os.replace, so that until_done never takes a cut-off file for a result
    fj, ft = os.path.join(a.rundir, base + '.json'), os.path.join(a.rundir, base + '.txt')
    with open(fj + '.tmp', 'w') as fh:
        json.dump(res, fh, indent=1)
    with open(ft + '.tmp', 'w') as fh:
        fh.write('\n'.join(lines) + '\n')
    os.replace(ft + '.tmp', ft); os.replace(fj + '.tmp', fj)
    print('\n'.join(lines))
    return res


if __name__ == '__main__':
    try:
        main()
    except s5case.Refused as ex:
        print('REFUSED:', ex, flush=True)
        sys.exit(2)
