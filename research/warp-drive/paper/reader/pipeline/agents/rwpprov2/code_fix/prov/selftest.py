"""WP-PROV selftest: every claim of the provider with a negative control.  Works on copies of the tB2b pilot (WP-D's
pilot store of R-WP-AX: production 1A, element (2, 1), chunk c00100 = cells 200 and 201 with cpl, cpf2, ax sidecars of
the accepted md5s) written under S/wpprov/test/, some of them altered (an altered copy is a TEST store: its values are
not records of anything).  Prints one line per check and exits 1 on any failure.
usage: selftest.py"""
import os, sys, json, shutil, hashlib, math
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import storeprov as SP
from flint import arb, ctx

S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
PH = os.path.dirname(HERE)               # R-WP-PROV: paths relative to the provider's home (S/wpprov when installed)
BASE = PH + '/pilot/tB2b'
TEST = PH + '/test'
EXP = SP.PILOT_EXPECT['tB2']
NFAIL = [0]; NCHK = [0]


def chk(name, cond, detail=''):
    NCHK[0] += 1
    if not cond:
        NFAIL[0] += 1
    print('%-4s %s%s' % ('ok' if cond else 'FAIL', name, (' -- ' + detail) if detail else ''), flush=True)


def refuses(fn, kind):
    try:
        fn()
    except SP.Refusal as r:
        return r.kind == kind, str(r)
    return False, 'served (no refusal)'


def sha(fn):
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest()


def write_npz(fn, **arrs):
    with open(fn, 'wb') as f:
        np.savez(f, **arrs)
    open(fn + '.sha256', 'w').write(sha(fn) + '  ' + os.path.basename(fn) + '\n')


def mk(name):
    d = os.path.join(TEST, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(BASE, d)
    return d


def npz(fn):
    Z = np.load(fn)
    return {k: Z[k] for k in Z.files}


def Q_of(St, u0, u1, v0, v1, x0, x1):
    return St.from_uv(Fr(u0), Fr(u1), Fr(v0), Fr(v1), Fr(x0), Fr(x1))


def main():
    os.makedirs(TEST, exist_ok=True)
    rec = npz(BASE + '/store/L00/c00100.npz'); ax = npz(BASE + '/store/L00/c00100.ax.npz')
    cpl = npz(BASE + '/store/L00/c00100.cpl.npz'); cpf = npz(BASE + '/store/L00/c00100.cpf2.npz')
    St = SP.Store(BASE, '1A', expect=EXP)
    # the two cells' physical boxes (exact), for queries
    e = (2, 1); E = St.E[e]
    b200 = rec['box'][0]; b201 = rec['box'][1]
    xi0, xi1 = St.xi_of_t(e, b200[0, 0]), St.xi_of_t(e, b200[0, 1]); v0, v1 = St.v_of_s(e, b200[1, 0]), St.v_of_s(e, b200[1, 1])
    uin0 = float(St.u_lo(xi0)) + 0.05; uin1 = float(St.u_lo(xi1)) - 0.05          # strictly inside in u
    vin0 = float(v0) + 0.02; vin1 = float(v1) - 0.02
    names = ['let:L1', 'let:H2', 'ax:Maleph', 'ax:A_3_0', 'cpl:H_0', 'cpl:Eo_0_1A', 'cpl:T_lo', 'cpf:F_0_0', 'cpf:F_3_par']

    # 1. config and case digest
    ok, d = refuses(lambda: SP.Store(BASE, '1A'), 'config')
    chk('config: the pilot refused against the production case digest', ok, d)
    chk('config control: accepted with the pilot digest named', St.n_leaves == 720)

    # 2. the value served is the max (upper) / min (lower) of the meeting leaves' records, unchanged
    Q = Q_of(St, uin0, uin1, vin0, vin1, -1, -0.8)
    o, acct = St.enclose(names, Q)
    want = {'let:L1': max(rec['L1']), 'let:H2': max(rec['H2']), 'ax:Maleph': max(ax['Maleph']), 'ax:A_3_0': max(ax['A_3_0']),
            'cpl:H_0': max(cpl['H_0']), 'cpl:Eo_0_1A': min(cpl['Eo_0_1A']), 'cpl:T_lo': min(cpl['T_lo']),
            'cpf:F_0_0': max(cpf['F_0_0']), 'cpf:F_3_par': max(cpf['F_3_par'])}
    chk('values: max of upper ends / min of lower ends over both meeting leaves, bit for bit',
        all(float(o[k][0]) == float(want[k]) for k in names) and acct['leaves'] == 2, json.dumps({k: float(o[k][0]) for k in names}))
    Q1 = Q_of(St, uin0, uin1, vin0, vin1, -0.95, -0.9)
    o1, a1 = St.enclose(names, Q1)
    chk('values control: x strictly inside cell 200 reads cell 200 only',
        a1['leaves'] == 1 and float(o1['let:L1'][0]) == float(rec['L1'][0]) and float(o1['cpl:Eo_0_1A'][0]) == float(cpl['Eo_0_1A'][0]))

    # 3. closed boxes: a face or a corner meets
    Qf = Q_of(St, uin0, uin1, vin0, vin1, -0.875, -0.875)
    of, af = St.enclose(['let:L1'], Qf)
    chk('closed: a query on the face x = -7/8 meets both cells', af['leaves'] == 2 and float(of['let:L1'][0]) == float(max(rec['L1'])))
    # the corner (xi0, v0, -1) of cell 200: as a degenerate box mapped from u = u(xi0) exactly is not binary64; take the face
    # xi = xi0 itself in store coordinates directly
    Qc = ((xi0, xi0), (v0, v0), (Fr(-1), Fr(-1)))
    ok, d = refuses(lambda: St.enclose(['let:L1'], Qc), 'missing-leaf')
    chk('closed: the lower corner of cell 200 meets its unwritten neighbours (refused)', ok, d)

    # 4. missing leaf
    ok, d = refuses(lambda: St.enclose(['let:L1'], Q_of(St, uin0, uin1, vin0, vin1, -0.75, -0.7)), 'missing-leaf')
    chk('missing leaf: a box meeting cell 202 (chunk c00101 not written) is refused', ok, d)

    # 5. gap: a part of the box in no element of the store (tB2b's plan holds element (2, 1) only)
    ok, d = refuses(lambda: St.enclose(['let:L1'], Q_of(St, -6, -5.5, 1.0, 1.1, -1, -0.9)), 'gap')
    chk('gap: a box in element (1, 1), which this store does not plan, is refused', ok, d)

    # 6. gap from a hole: a level-1 refinement of cell 200 with one child (inside D^kappa) left out
    d6 = mk('hole')
    kids = SP.bisect8(b200)
    P0 = npz(d6 + '/levels/L00.npz')
    keep = list(range(1, 8))                          # child 0 (the lower-left-front one) left out
    kb = np.array([kids[q] for q in keep])
    P1 = dict(box=kb, elem=np.tile([2, 1], (7, 1)).astype(np.int64), parent=np.full(7, 200, np.int64), plev=np.zeros(7, np.int64),
              pq=np.zeros((7, 10)), chunk=np.zeros(7, np.int64), nchunk=np.array(1),
              may_1A=np.ones(7, bool), sure_1A=np.ones(7, bool))
    write_npz(d6 + '/levels/L01.npz', **P1)
    os.makedirs(d6 + '/store/L01', exist_ok=True)
    ch = dict(box=kb, elem=P1['elem'], id=np.arange(7), parent=P1['parent'], plev=P1['plev'], meta=rec['meta'])
    for q in SP.LETTERS:
        ch[q] = np.full(7, rec[q][0] * 0.5); ch[q + '_raw'] = ch[q]      # TEST values: half the parent's
    write_npz(d6 + '/store/L01/c00000.npz', **ch)
    Sh = SP.Store(d6, '1A', expect=EXP)
    chk('tiling: the level-1 plan with 7 of 8 children is accepted with one hole', Sh.n_holes >= 1)
    # child 0 = bits 0 = lower half in every axis
    k0 = kids[0]
    xa_, xb_ = Sh.xi_of_t(e, k0[0, 0]), Sh.xi_of_t(e, k0[0, 1])
    Qh = ((xa_ + (xb_ - xa_) / 4, xb_ - (xb_ - xa_) / 4), (Sh.v_of_s(e, k0[1, 0]) + Fr(1, 1000), Sh.v_of_s(e, k0[1, 1]) - Fr(1, 1000)),
          (Fr(k0[2, 0]) + Fr(1, 100), Fr(k0[2, 1]) - Fr(1, 100)))
    ok, d = refuses(lambda: Sh.enclose(['let:L1'], Qh), 'gap')
    chk('gap: a box inside the left-out child is refused (the interior parent is not read)', ok, d)
    k7 = kids[7]
    xa_, xb_ = Sh.xi_of_t(e, k7[0, 0]), Sh.xi_of_t(e, k7[0, 1])
    Qk = ((xa_ + (xb_ - xa_) / 4, xb_ - (xb_ - xa_) / 4), (Sh.v_of_s(e, k7[1, 0]) + Fr(1, 1000), Sh.v_of_s(e, k7[1, 1]) - Fr(1, 1000)),
          (Fr(k7[2, 0]) + Fr(1, 100), Fr(k7[2, 1]) - Fr(1, 100)))
    ok_, ak = Sh.enclose(['let:L1'], Qk)
    chk('gap control: a box inside a present child reads the child (level 1), not the parent',
        float(ok_['let:L1'][0]) == float(rec['L1'][0] * 0.5) and ak['levels'] == [1], 'L1 %r levels %s' % (float(ok_['let:L1'][0]), ak['levels']))

    # 7. interior record: the same with all 8 children, the parent's cpf2 flagged interior; then the L01 plan removed
    d7 = mk('interior')
    kb8 = np.array(kids)
    P1 = dict(box=kb8, elem=np.tile([2, 1], (8, 1)).astype(np.int64), parent=np.full(8, 200, np.int64), plev=np.zeros(8, np.int64),
              pq=np.zeros((8, 10)), chunk=np.zeros(8, np.int64), nchunk=np.array(1), may_1A=np.ones(8, bool), sure_1A=np.ones(8, bool))
    write_npz(d7 + '/levels/L01.npz', **P1)
    os.makedirs(d7 + '/store/L01', exist_ok=True)
    ch = dict(box=kb8, elem=P1['elem'], id=np.arange(8), parent=P1['parent'], plev=P1['plev'], meta=rec['meta'])
    for q in SP.LETTERS:
        ch[q] = np.full(8, rec[q][0] * 0.5); ch[q + '_raw'] = ch[q]
    write_npz(d7 + '/store/L01/c00000.npz', **ch)
    csha = sha(d7 + '/store/L01/c00000.npz')
    m = json.loads(str(cpf['meta'])); m['chunk_sha256'] = csha
    sc = {k: (np.full(8, cpf[k][0] * 0.5) if k not in ('id', 'meta') else None) for k in cpf}
    sc['id'] = np.arange(8); sc['meta'] = np.array(json.dumps(m)); sc['cpf_interior'] = np.zeros(8)
    write_npz(d7 + '/store/L01/c00000.cpf2.npz', **sc)
    # the parent's cpf2 record: interior flag on cell 200, m >= 1 values +inf there (IMAX = 0), re-bound to its chunk
    pc = dict(cpf); pc['cpf_interior'] = np.array([1.0, 0.0])
    for k in pc:
        if k.startswith(('F_1', 'F_2', 'F_3', 'FD_1', 'FD_2', 'FD_3', 'FY_1', 'FY_2', 'FY_3')):
            a = np.array(pc[k], float); a[0] = np.inf; pc[k] = a
    write_npz(d7 + '/store/L00/c00100.cpf2.npz', **pc)
    Si = SP.Store(d7, '1A', expect=EXP)
    oi, ai = Si.enclose(['cpf:F_3_par', 'let:L1'], Qk)
    chk('interior control: with the level-1 plan the box is served from the children; the interior parent is not read',
        ai['levels'] == [1] and math.isfinite(float(oi['cpf:F_3_par'][0])), 'F_3_par %r' % float(oi['cpf:F_3_par'][0]))
    os.remove(d7 + '/levels/L01.npz'); os.remove(d7 + '/levels/L01.npz.sha256')
    Si2 = SP.Store(d7, '1A', expect=EXP)
    ok, d = refuses(lambda: Si2.enclose(['cpf:F_0_0'], Qk), 'interior')
    chk('interior: with the level-1 plan gone, cell 200 looks like a leaf and its interior-flagged record is refused', ok, d)

    # 8. wrong md5: config and sidecar both naming a module outside the accepted set
    d8 = mk('md5')
    cfg = json.load(open(d8 + '/config.json')); cfg['extras']['cpl']['md5'] = '2367c21d000000000000000000000000'
    json.dump(cfg, open(d8 + '/config.json', 'w'))
    S8 = SP.Store(d8, '1A', expect=EXP)
    ok, d = refuses(lambda: S8.enclose(['cpl:H_0'], Q), 'md5')
    chk('md5: a coupling sidecar registered under an unaccepted module md5 is refused', ok, d)
    o8, _ = S8.enclose(['ax:Maleph'], Q)
    chk('md5 control: the ax sidecar (accepted) is still served from the same store', float(o8['ax:Maleph'][0]) == float(max(ax['Maleph'])))
    d8b = mk('md5b')
    m = json.loads(str(cpl['meta'])); m['module_md5'] = '2367c21d000000000000000000000000'
    c2 = dict(cpl); c2['meta'] = np.array(json.dumps(m)); write_npz(d8b + '/store/L00/c00100.cpl.npz', **c2)
    S8b = SP.Store(d8b, '1A', expect=EXP)
    ok, d = refuses(lambda: S8b.enclose(['cpl:H_0'], Q), 'md5')
    chk('md5: a sidecar whose own meta names another module than the config is refused', ok, d)

    # 9. tampered checksum: one byte of the chunk; then the .sha256 of a sidecar
    d9 = mk('tamper')
    fn = d9 + '/store/L00/c00100.npz'
    b = bytearray(open(fn, 'rb').read()); b[len(b) // 2] ^= 1; open(fn, 'wb').write(bytes(b))
    S9 = SP.Store(d9, '1A', expect=EXP)
    ok, d = refuses(lambda: S9.enclose(['let:L1'], Q), 'checksum')
    chk('checksum: a chunk with one bit flipped is refused', ok, d)
    d9b = mk('tamper2')
    open(d9b + '/store/L00/c00100.ax.npz.sha256', 'w').write('0' * 64 + '  c00100.ax.npz\n')
    S9b = SP.Store(d9b, '1A', expect=EXP)
    ok, d = refuses(lambda: S9b.enclose(['ax:Maleph'], Q), 'checksum')
    chk('checksum: a sidecar whose .sha256 was changed is refused', ok, d)
    o9, _ = S9b.enclose(['let:L1'], Q)
    chk('checksum control: the untouched chunk of the same store is served', float(o9['let:L1'][0]) == float(max(rec['L1'])))
    d9c = mk('rebind')
    c3 = dict(rec); c3['L1'] = rec['L1'] * 1.0000001; write_npz(d9c + '/store/L00/c00100.npz', **c3)   # a consistent new chunk
    S9c = SP.Store(d9c, '1A', expect=EXP)
    ok, d = refuses(lambda: S9c.enclose(['cpl:H_0'], Q), 'binding')
    chk('binding: a rewritten chunk (consistent checksum) unbinds its old sidecars', ok, d)
    d9d = mk('plantamper')
    fn = d9d + '/levels/L00.npz'; b = bytearray(open(fn, 'rb').read()); b[-100] ^= 1; open(fn, 'wb').write(bytes(b))
    ok, d = refuses(lambda: SP.Store(d9d, '1A', expect=EXP), 'checksum')
    chk('checksum: a level plan with one bit flipped is refused at load', ok, d)

    # 10. tiling refusals: a child that is not a cell of the bisection; a cell refined twice
    d10 = mk('badplan')
    kbad = np.array(kids); kbad[3, 0, 1] += 2.0 ** -24
    P1 = dict(box=kbad, elem=np.tile([2, 1], (8, 1)).astype(np.int64), parent=np.full(8, 200, np.int64), plev=np.zeros(8, np.int64),
              pq=np.zeros((8, 10)), chunk=np.zeros(8, np.int64), nchunk=np.array(1), may_1A=np.ones(8, bool), sure_1A=np.ones(8, bool))
    write_npz(d10 + '/levels/L01.npz', **P1)
    ok, d = refuses(lambda: SP.Store(d10, '1A', expect=EXP), 'plan')
    chk('tiling: a child shifted by 2^-24 off the bisection is refused', ok, d)
    P1['box'] = np.array(kids); write_npz(d10 + '/levels/L01.npz', **P1)
    write_npz(d10 + '/levels/L02.npz', **P1)          # the same parent refined again at level 2
    ok, d = refuses(lambda: SP.Store(d10, '1A', expect=EXP), 'plan')
    chk('tiling: a cell refined twice is refused', ok, d)
    os.remove(d10 + '/levels/L02.npz'); os.remove(d10 + '/levels/L02.npz.sha256')
    chk('tiling control: the exact bisection is accepted', SP.Store(d10, '1A', expect=EXP).n_leaves == 727)
    d10b = mk('badplan0')
    P0b = npz(d10b + '/levels/L00.npz'); P0b['box'] = P0b['box'].copy(); P0b['box'][5, 1, 1] += 2.0 ** -24
    write_npz(d10b + '/levels/L00.npz', **P0b)
    ok, d = refuses(lambda: SP.Store(d10b, '1A', expect=EXP), 'plan')
    chk('tiling: a level-0 grid with one cell widened is refused', ok, d)

    # 11. outward maps: the provider's 200-bit interval against a 400-bit reference
    good = True; point_fails = True
    for u in (-10, -9.123456789, -5.5, -2.0000001, -2):
        Qm = St.from_uv(Fr(u), Fr(u), Fr(1), Fr(1), Fr(0), Fr(0))
        ctx.prec = 400
        q = (Fr(u) + 1) * 500
        xi = (arb(q.numerator) / q.denominator).asinh()
        good &= SP.lo_fr(xi) >= Qm[0][0] and SP.hi_fr(xi) <= Qm[0][1]
        pf = Fr(math.asinh((u + 1) * 500))          # a binary64 point map, as a degenerate interval
        point_fails &= not (SP.lo_fr(xi) >= pf and SP.hi_fr(xi) <= pf)
        ctx.prec = 200
    chk('outward: from_uv\'s xi interval contains asinh(500 (u + 1)) (400-bit reference) at five u', good)
    chk('outward control: the binary64 point map asinh((u + 1) 500) encloses it at none of the five', point_fails)
    sys.path.insert(0, PH + '/cons/wpf/g0')
    import sources as S0
    ch_ = S0.Chart(-10.0, -1.1, 0.5, 3.5)
    tt = np.array([-0.9, -0.31, 0.123, 0.77]); allin = True
    for t in tt:
        Qc_ = St.from_chart(ch_, t, t, 0.1, 0.1, 0, 0)
        if Qc_ is None:
            continue
        uf = ch_.u_of_t(t)                       # the consumer's own binary64 map, within a few ulps of the exact one
        xi_f = math.asinh((uf + 1) * 500)
        allin &= float(Qc_[0][0]) - 1e-12 <= xi_f <= float(Qc_[0][1]) + 1e-12
    chk('outward: from_chart agrees with the consumer\'s own chart map (to 1e-12, binary64 reference)', allin)

    # 12. D^kappa: the exclusion test proves only what is outside
    xi_o = SP.lo_fr(SP.aq((Fr(-19, 10) + 1) / SP.A_Q).asinh())
    chk('D^kappa: u = -1.9, v = 1 (tau_1 = -1.895 > u*) is proved outside', St.outside(xi_o, Fr(1)))
    xi_in = St.from_uv(Fr(-3), Fr(-3), 1, 1, 0, 0)[0][0]
    chk('D^kappa control: u = -3, v = 1 is not declared outside', not St.outside(xi_in, Fr(1)))
    xi_b = SP.lo_fr(SP.aq((Fr(-2) + 1) / SP.A_Q).asinh())
    chk('D^kappa: at u = u* exactly, v = 1/2 the corner is on the boundary and not declared outside', not St.outside(xi_b, Fr(1, 2)))
    chk('D^kappa: at u = u*, v = 0.6 (tau_1 = u* + 0.001) it is declared outside', St.outside(xi_b, Fr(6, 10)))

    # 13. labels: hybrid FLOAT, pure PROVED and refusing (adapter level)
    import adapters as AD
    sys.path.insert(0, PH + '/cons/wpf')
    from slabg import IV
    class Stub:
        labels = {}
    chk('labels: SlabStore pure is labelled PROVED, hybrid (with a FLOAT stub) FLOAT',
        AD.SlabStore(St, AD.wpe_map('1A'), fallback=None, IV=IV).label == 'PROVED' and
        AD.SlabStore(St, AD.wpe_map('1A'), fallback=Stub(), IV=IV).label == 'FLOAT')

    # 14. a missing sidecar
    d14 = mk('noside')
    os.remove(d14 + '/store/L00/c00100.cpl.npz'); os.remove(d14 + '/store/L00/c00100.cpl.npz.sha256')
    S14 = SP.Store(d14, '1A', expect=EXP)
    ok, d = refuses(lambda: S14.enclose(['cpl:H_0'], Q), 'missing-leaf')
    chk('missing leaf: a meeting leaf whose coupling sidecar is not written is refused', ok, d)
    o14, _ = S14.enclose(['cpf:F_0_0'], Q)
    chk('missing leaf control: the cpf2 sidecar of the same chunk is served', float(o14['cpf:F_0_0'][0]) == float(max(cpf['F_0_0'])))

    # 15. L4 records (constructed TEST records in WP-L4's format: values are not records of anything)
    def l4store(name, wpd=SP.ACCEPT['l4_wpd'][0], let6=SP.ACCEPT['l4_letters6'][0], mock=False, computed=True, bind=True, levels=(0,)):
        d = mk(name)
        cfg = json.load(open(d + '/config.json'))
        cfg['l4'] = dict(levels=list(levels)); cfg['wpl4'] = [dict(wpd_md5=wpd, letters6_md5=let6)]
        json.dump(cfg, open(d + '/config.json', 'w'))
        cs = sha(d + '/store/L00/c00100.npz')
        meta = dict(version='l4-1', kind='l4', level=0, chunk=100, computed=computed, mock=mock,
                    chunk_sha256=cs if bind else '0' * 64, background=cfg['background'])
        arr = dict(id=rec['id'], meta=np.array(json.dumps(meta)), L4=np.array([3.25, 4.5]), L4x=np.array([1.0, 2.0]),
                   LR4=np.array([7.0, 6.0]))
        for k in ('L4', 'L4x', 'LR4'):
            arr[k + '_raw'] = arr[k]
        write_npz(d + '/store/L00/c00100.l4.npz', **arr)
        return SP.Store(d, '1A', expect=EXP)
    S15 = l4store('l4ok')
    o15, _ = S15.enclose(['l4:L4', 'l4:LR4'], Q)
    chk('L4: a bound, computed, non-mock record of the accepted wpd/letters6 is served (max over the two leaves)',
        float(o15['l4:L4'][0]) == 4.5 and float(o15['l4:LR4'][0]) == 7.0)
    for nm, kw, kind, what in (('l4mock', dict(mock=True), 'binding', 'a mock record'),
                               ('l4wpd', dict(wpd='15288c29000000000000000000000000'), 'md5', 'records by another wpd.py'),
                               ('l4let', dict(let6='0' * 32), 'md5', 'records by another letters6.py'),
                               ('l4comp', dict(computed=False), 'binding', 'computed=False at a level the run computes'),
                               ('l4bind', dict(bind=False), 'binding', 'a record bound to other chunk bytes')):
        Sx = l4store(nm, **kw)
        ok, d = refuses(lambda: Sx.enclose(['l4:L4'], Q), kind)
        chk('L4: %s is refused' % what, ok, d)
    d15 = mk('l4none')
    ok, d = refuses(lambda: SP.Store(d15, '1A', expect=EXP).enclose(['l4:L4'], Q), 'missing-leaf')
    chk('L4: a store without WP-L4\'s install has no L4 to serve (refused)', ok, d)

    # 16. per-element records (gphi, C_f)
    P1A = PH + '/p1Acopy'
    Sp = SP.Store(P1A, '1A')
    g, gm = Sp.element_record('gphi', (1, 1))
    chk('gphi: p1A\'s element (1, 1) record is served with its stored G_rho', float(g['Grho']) == 10.555642475458704, repr(float(g['Grho'])))
    d16 = mk('gphiother')
    os.makedirs(d16 + '/store/gphi', exist_ok=True)
    shutil.copy(P1A + '/store/gphi/el_1_1.npz', d16 + '/store/gphi/el_2_1.npz')
    open(d16 + '/store/gphi/el_2_1.npz.sha256', 'w').write(sha(d16 + '/store/gphi/el_2_1.npz') + '  el_2_1.npz\n')
    ok, d = refuses(lambda: SP.Store(d16, '1A', expect=EXP).element_record('gphi', (2, 1)), 'binding')
    chk('gphi: a record of another background (p1A\'s, placed in the tB2 pilot) is refused', ok, d)
    Gr = npz(P1A + '/store/gphi/el_1_1.npz')
    d16b = os.path.join(TEST, 'p1Agphi')
    if os.path.exists(d16b): shutil.rmtree(d16b)
    os.makedirs(d16b + '/store/gphi'); shutil.copytree(P1A + '/levels', d16b + '/levels'); shutil.copy(P1A + '/config.json', d16b)
    G2 = dict(Gr); G2['Grho'] = np.array(np.nan); write_npz(d16b + '/store/gphi/el_1_1.npz', **G2)
    ok, d = refuses(lambda: SP.Store(d16b, '1A').element_record('gphi', (1, 1)), 'quantity')
    chk('gphi: a NaN G_rho is refused', ok, d)
    shutil.copy(P1A + '/store/gphi/el_1_1.npz', d16b + '/store/gphi/el_1_1.npz')     # .sha256 of the NaN copy kept
    ok, d = refuses(lambda: SP.Store(d16b, '1A').element_record('gphi', (1, 1)), 'checksum')
    chk('gphi: a record whose .sha256 does not match is refused', ok, d)
    os.makedirs(d16b + '/store/cf', exist_ok=True)
    for nm, pm, want in (('el_1_1', '1871c3b7' + '0' * 24, None), ('el_1_2', 'ffffffff' + '0' * 24, 'md5')):
        meta = dict(kind='cf', element=[int(nm[3]), int(nm[5])], mu=1e-05, mu_decimal='1e-05', kmax=4, phic='fast',
                    phic_md5=pm, background=Sp.cfg['background'],          # R-WP-PROV: WP-L4's cf meta keys
                    gf_md5='1e5294a6cd539fb42718318bf71e1f88')             # WP-PROV2: 042da6c7's cf records carry it
        write_npz(d16b + '/store/cf/%s.npz' % nm, meta=np.array(json.dumps(meta)),
                  **{'GJ_%d' % k: np.array(1.0 + k) for k in range(5)}, **{'Gw_%d' % k: np.array(2.0) for k in range(5)})
    Sc = SP.Store(d16b, '1A')
    cfo, _ = Sc.element_record('cf', (1, 1))
    chk('C_f: a record by the accepted phic is served', float(cfo['GJ_4']) == 5.0)
    ok, d = refuses(lambda: Sc.element_record('cf', (1, 2)), 'md5')
    chk('C_f: a record by another phic is refused', ok, d)
    ok, d = refuses(lambda: Sc.element_record('cf', (2, 2)), 'missing-leaf')
    chk('C_f: an element without a record is refused (none exists anywhere for p1A yet)', ok, d)

    # 16b. R-WP-PROV: a per-element record is bound to its element, kind, constants and background (no default)
    def g_variant(name, place, **chg):
        d = os.path.join(TEST, name)
        if os.path.exists(d): shutil.rmtree(d)
        os.makedirs(d + '/store/gphi'); shutil.copytree(P1A + '/levels', d + '/levels'); shutil.copy(P1A + '/config.json', d)
        G3 = dict(Gr); m3 = json.loads(str(G3['meta']))
        for k, v in chg.items():
            if k == 'Grho': G3['Grho'] = np.array(v)
            elif v is None: m3.pop(k, None)
            else: m3[k] = v
        G3['meta'] = np.array(json.dumps(m3)); write_npz(d + '/store/gphi/el_%d_%d.npz' % place, **G3)
        return SP.Store(d, '1A')
    Sg = g_variant('g_ctrl', (1, 1))
    chk('gphi control: an unaltered copy of the record is served', float(Sg.element_record('gphi', (1, 1))[0]['Grho']) == 10.555642475458704)
    for nm, place, chg, kind, what in (
            ('g_elem', (2, 1), {}, 'binding', "element (1,1)'s record placed as element (2,1)'s"),
            ('g_nobg', (1, 1), dict(background=None), 'binding', 'a record whose meta names no background'),
            ('g_kind', (1, 1), dict(kind='cf'), 'binding', 'a record of another kind'),
            ('g_kmax', (1, 1), dict(kmax=2), 'quantity', 'a record at kmax 2'),
            ('g_mu', (1, 1), dict(mu=1e-05), 'quantity', 'a record at another mu'),
            ('g_inf', (1, 1), dict(Grho=np.inf), 'quantity', 'G_rho = +inf'),
            ('g_neg', (1, 1), dict(Grho=-1.0), 'quantity', 'a negative G_rho')):
        Sx = g_variant(nm, place, **chg)
        ok, d = refuses(lambda: Sx.element_record('gphi', place), kind)
        chk('gphi: %s is refused' % what, ok, d)

    # 17. K3 from the stored letters reproduces wpd's stored k3 at the case constants, bit for bit
    two = [k for k in range(len(St.c_kind)) if St.c_kind[k] == 0 and St.c_lev[k] == 0 and St.c_idx[k] in (200, 201)]
    r17 = St.k3_sup('1e-5', '11/16', '1e-4', kept=two)
    chk('K3: k3_sup over cells 200, 201 at (1e-5, 11/16, 1e-4) equals max of the stored k3_1A, psi_1A, psinu_1A',
        r17['k3'] == float(max(rec['k3_1A'])) and r17['psi'] == float(max(rec['psi_1A'])) and r17['psinu'] == float(max(rec['psinu_1A'])),
        '%r %r %r' % (r17['k3'], r17['psi'], r17['psinu']))
    r17b = St.k3_sup('1e-5', '5/8', '1e-4', kept=two)
    chk('K3 control: at theta = 5/8 the value differs from the stored k3_1A', r17b['k3'] != float(max(rec['k3_1A'])), repr(r17b['k3']))
    ok, d = refuses(lambda: St.k3_sup('1e-5', '11/16', '1e-4'), 'gap')
    chk('K3: over the whole of D^kappa the pilot (element (2, 1) only) is refused', ok, d)
    ok, d = refuses(lambda: St.k3_sup('1e-5', '0.7', '1e-4', kept=two), 'quantity')
    chk('K3: a theta not exact in binary64 is refused', ok, d)

    # 18. holes: p1A's level-0 plan omits the grid cells wpd found wholly outside D^kappa; the provider re-proves each
    # outside and drops it.  A cell removed inside D^kappa is a gap.
    # p1A's level 0 is the full grid (2,880 of 2,880) of use boxes fitted to D-bar, and no level-1 child is wholly
    # outside D^kappa (measured: max tau_1 = -2.0935, max tau_2 = 3.4934 at child corners).  A deeper refinement toward
    # the corner (u*, 7/2) of element (2, 2) is built, as wpd's refine would, until a child lies wholly outside; that
    # child is dropped (wpd drops exactly such children).
    e22 = [k for k in range(len(Sp.c_kind)) if Sp.c_kind[k] == 0 and tuple(Sp.c_elem[k]) == (2, 2)]
    top = max(e22, key=lambda k: (Sp.c_box[k][0, 1], Sp.c_box[k][1, 1], Sp.c_box[k][2, 1]))
    def chain(omit_inside):
        plans = []; cur = Sp.c_box[top].copy(); par = int(Sp.c_idx[top]); out_q = None
        for l in range(1, 9):
            kids = SP.bisect8(cur)
            outs = [q for q in range(8) if Sp.outside(Sp.xi_of_t((2, 2), kids[q][0, 0]), Sp.v_of_s((2, 2), kids[q][1, 0]))]
            ks = list(range(8))
            if outs:
                out_q = outs[0]; ks = [q for q in ks if q != out_q]
                if omit_inside:
                    ks = [q for q in ks if q != [q2 for q2 in range(8) if q2 not in outs][0]]
            n = len(ks)
            plans.append(dict(box=np.array([kids[q] for q in ks]), elem=np.tile(np.array([2, 2], np.int64), (n, 1)),
                              parent=np.full(n, par, np.int64), plev=np.full(n, l - 1, np.int64), pq=np.zeros((n, 10)),
                              chunk=np.zeros(n, np.int64), nchunk=np.array(1), may_1A=np.ones(n, bool), sure_1A=np.zeros(n, bool)))
            if outs:
                return plans, l, out_q
            par = ks.index(7); cur = kids[7]
        return plans, None, None
    for nm, inside, want_out, want_in in (('holeout', False, 1, 0), ('holeboth', True, 1, 1)):
        plans, lev_, q_ = chain(inside)
        d18 = os.path.join(TEST, nm)
        if os.path.exists(d18): shutil.rmtree(d18)
        os.makedirs(d18 + '/levels'); shutil.copy(P1A + '/config.json', d18)
        shutil.copy(P1A + '/levels/L00.npz', d18 + '/levels/'); shutil.copy(P1A + '/levels/L00.npz.sha256', d18 + '/levels/')
        for l, P in enumerate(plans, 1):
            write_npz(d18 + '/levels/L%02d.npz' % l, **P)
        Sx = SP.Store(d18, '1A')
        chk('holes (%s): refined to level %s, %d dropped child re-proved outside D^kappa, %d kept as a hole' % (
            nm, lev_, Sx.n_holes_out, Sx.n_holes), lev_ is not None and Sx.n_holes_out == want_out and Sx.n_holes == want_in)
        if nm == 'holeout':
            kp = Sx.all_leaves_in_Dk()
            chk('holes control: the cover with the outside child dropped is accepted over D^kappa', len(kp) > 0, '%d leaves' % len(kp))
        else:
            ok, d = refuses(lambda: Sx.all_leaves_in_Dk(), 'gap')
            chk('holes: the same chain with one inside child also dropped is refused', ok, d)
    kept_p = Sp.all_leaves_in_Dk()
    chk('holes control: the whole-domain cover of p1A\'s level 0 is accepted', len(kept_p) > 0, '%d leaves' % len(kept_p))
    in_k = None
    for k in range(len(Sp.c_kind)):
        ex = Sp.c_ex[k]
        if Sp.c_kind[k] == 0 and float(Sp.u_lo(ex[0][1])) + 0.01 * (float(ex[1][1]) - 0.5) < -2.01 and float(ex[1][1]) < 3:
            in_k = k; break
    d18 = os.path.join(TEST, 'holein')
    if os.path.exists(d18): shutil.rmtree(d18)
    os.makedirs(d18 + '/levels'); shutil.copy(P1A + '/config.json', d18)
    P0 = npz(P1A + '/levels/L00.npz'); keep = np.ones(len(P0['box']), bool); keep[int(Sp.c_idx[in_k])] = False
    P0n = {k: (v[keep] if (np.ndim(v) >= 1 and len(v) == len(keep)) else v) for k, v in P0.items()}
    write_npz(d18 + '/levels/L00.npz', **P0n)
    Sx = SP.Store(d18, '1A')
    chk('holes: with one inside cell removed the plan loads with exactly one kept hole', Sx.n_holes == 1 and Sx.n_holes_out == Sp.n_holes_out)
    ex = Sp.c_ex[in_k]
    Qh = tuple(((ex[a][0] + ex[a][1]) / 2, (ex[a][0] + ex[a][1]) / 2) for a in range(3))
    ok, d = refuses(lambda: Sx.enclose(['let:L1'], Qh), 'gap')
    chk('holes: a point at the centre of the removed inside cell is refused', ok, d)
    ok, d = refuses(lambda: Sx.all_leaves_in_Dk(), 'gap')
    chk('holes: the whole-domain reader (K3, H) refuses the cover with an inside hole', ok, d)
    engine_tests()                                                  # WP-PROV2 (m9)
    print('selftest: %d checks, %d failed' % (NCHK[0], NFAIL[0]))
    sys.exit(1 if NFAIL[0] else 0)


def engine_tests():
    """19. WP-PROV2 (m9): the engine that wrote each record.  On a copy of p1A's 45 complete level-0 chunks (P1ASNAP:
    c00000-c00023 by wpd.py 1477e3e6 before WP-GF's fix, c00024-c00044 by 15288c29 with gffix 1e5294a6), the gphi
    record of element (1, 1), p1A's superseded.tsv and the 20 superseded chunks; then damaged copies of it."""
    P = os.environ.get('WPPROV_P1ASNAP', os.path.join(os.path.dirname(PH), 'p1Asnap'))
    if not os.path.isdir(P):
        chk('engine: the p1A snapshot %s exists' % P, False); return
    import planner as PL
    St = SP.Store(P, '1A')
    nch = len(glob_chunks(P, 0))
    served = {}
    for c in range(nch):
        i = int(np.nonzero(St.plans[0]['chunk'] == c)[0][0])
        try:
            St.value_at(0, i, 'let:L1'); served[c] = St.engines[(0, c)]['bound']
        except SP.Refusal as r:
            served[c] = 'REFUSED ' + str(r)
    v1 = [c for c in served if served[c] == 'v1-residue-free']; gf = [c for c in served if served[c] == 'gf']
    chk('engine: p1A copy, %d chunks: c00000-c00023 served as v1 residue-free (wpd.py 1477e3e6), c00024-c00044 as wpd.py '
        '15288c29 with gffix (R-WP-PROV2: at least the 45 of the copy WP-PROV2 took; the live store grows)' % nch,
        v1 == list(range(24)) and gf == list(range(24, nch)) and nch >= 45,
        'v1 %s, gf %s, other %s' % (len(v1), len(gf), {c: v for c, v in served.items() if c not in v1 + gf}))
    g, gm = St.element_record('gphi', (1, 1))
    chk('engine: the gphi record of element (1, 1) (v1, no gf block) is served: its G^Phi cover has no residue cell',
        float(g['Grho']) == 10.555642475458704)

    def copy(name):
        d = os.path.join(TEST, name)
        if os.path.exists(d): shutil.rmtree(d)
        shutil.copytree(P, d, ignore=shutil.ignore_patterns('superseded_gf') if False else None)
        return d

    def rechunk(d, lev, c, meta_chg=None, arr_chg=None):
        fn = d + '/store/L%02d/c%05d.npz' % (lev, c)
        Z = npz(fn); m = json.loads(str(Z['meta']))
        for k, v in (meta_chg or {}).items():
            if v is None: m.pop(k, None)
            elif k == 'engine_key': m['engine'] = dict(m['engine'], **v)
            else: m[k] = v
        Z['meta'] = np.array(json.dumps(m)); Z.update(arr_chg or {})
        write_npz(fn, **Z)

    def refused_chunk(d, c, what, lev=0):
        Sx = SP.Store(d, '1A')
        i = int(np.nonzero(Sx.plans[lev]['chunk'] == c)[0][0])
        ok, det = refuses(lambda: Sx.value_at(lev, i, 'let:L1'), 'engine')
        chk('engine: %s is refused' % what, ok, det)
        return Sx

    d = copy('e_sup')
    for suf in ('', '.sha256'):
        shutil.copy(P + '/superseded_gf/L00/c00024.npz' + suf, d + '/store/L00/c00024.npz' + suf)
    refused_chunk(d, 24, 'the superseded v1 copy of c00024 put back (24 residue cells; listed in superseded.tsv)')
    os.remove(d + '/superseded_gf/superseded.tsv')
    refused_chunk(d, 24, 'the same copy with superseded.tsv removed (the census alone refuses it)')
    d = copy('e_v1res'); rechunk(d, 0, 30, dict(wpd_md5=SP.WPD_V1, gf_md5=None))
    refused_chunk(d, 30, 'c00030 relabelled as written by wpd.py 1477e3e6 (element (1, 2): residue cells)')
    d = copy('e_nogf'); rechunk(d, 0, 30, dict(gf_md5=None))
    refused_chunk(d, 30, 'c00030 by 15288c29 without gf_md5 (WP-GF\'s fix not installed)')
    d = copy('e_eng'); rechunk(d, 0, 5, dict(engine_key={'code/eng/k3b.py': '0' * 32}))
    refused_chunk(d, 5, 'c00005 whose engine record differs from the run\'s (k3b.py)')
    d = copy('e_other'); rechunk(d, 0, 5, dict(wpd_md5='acca2d4e2680ffddc422c4ae8370008f'))
    refused_chunk(d, 5, 'c00005 by a wpd.py outside the accepted set (acca2d4e, the pilot\'s)')
    d = copy('e_unrec'); rechunk(d, 0, 5, dict(wpd_md5=None))
    refused_chunk(d, 5, 'c00005 recording no wpd.py')
    # a level-1 chunk: v1 refused (no census below level 0); the same by 15288c29 with gffix served
    for nm, w, gfm, want in (('e_l1v1', SP.WPD_V1, None, 'engine'), ('e_l1gf', SP.WPD_GF[0], SP.GFFIX[0], None)):
        d = copy(nm)
        lev, arr, rep = PL.plan(St, [(0, 5)])
        PL.write_npz(d + '/levels/L01.npz', **arr)
        os.makedirs(d + '/store/L01')
        par = npz(P + '/store/L00/c00000.npz'); k = int(np.nonzero(par['id'] == 5)[0][0])
        n = len(arr['box']); ch = dict(id=np.arange(n), box=arr['box'], elem=arr['elem'], parent=arr['parent'], plev=arr['plev'])
        for q in SP.LETTERS:
            ch[q] = np.full(n, float(par[q][k])); ch[q + '_raw'] = ch[q]
        m = json.loads(str(par['meta'])); m.update(level=1, chunk=0, ncells=n, wpd_md5=w)
        if gfm: m['gf_md5'] = gfm
        ch['meta'] = np.array(json.dumps(m)); write_npz(d + '/store/L01/c00000.npz', **ch)
        Sx = SP.Store(d, '1A')
        if want:
            ok, det = refuses(lambda: Sx.value_at(1, 0, 'let:L1'), want)
            chk('engine: a level-1 chunk by wpd.py 1477e3e6 is refused (a sub-box of a cell has no census)', ok, det)
        else:
            x, _ = Sx.value_at(1, 0, 'let:L1')
            chk('engine control: the same level-1 chunk by 15288c29 with gffix is served', x == float(par['L1'][k]))
    # the census itself: a policy naming another census md5 refuses every v1 chunk and still serves the gf ones
    keep = dict(SP.ENGINE[St.cfg['background']])
    try:
        SP.ENGINE[St.cfg['background']]['census_md5'] = '0' * 32
        Sx = SP.Store(P, '1A')
        ok, det = refuses(lambda: Sx.value_at(0, 5, 'let:L1'), 'engine')
        i30 = int(np.nonzero(Sx.plans[0]['chunk'] == 30)[0][0])
        chk('engine: with the census not as pinned, a v1 chunk is refused and a gffix chunk still served',
            ok and Sx.value_at(0, i30, 'let:L1')[0] > 0, det)
    finally:
        SP.ENGINE[St.cfg['background']] = keep
    # gphi records: element (1, 2) without gf refused (census: residue cells); with WP-GF's gf block served
    Gr = npz(P + '/store/gphi/el_1_1.npz')
    for nm, gfb, want in (('e_g12', None, 'engine'), ('e_g12gf', dict(gffix_md5=SP.GFFIX[0]), None)):
        d = copy(nm); G = dict(Gr); m = json.loads(str(G['meta'])); m['element'] = [1, 2]
        if gfb: m['gf'] = gfb
        G['meta'] = np.array(json.dumps(m)); write_npz(d + '/store/gphi/el_1_2.npz', **G)
        Sx = SP.Store(d, '1A')
        if want:
            ok, det = refuses(lambda: Sx.element_record('gphi', (1, 2)), want)
            chk('engine: a gphi record of element (1, 2) written before WP-GF\'s fix is refused', ok, det)
        else:
            chk('engine control: the same record with WP-GF\'s gf block is served', float(Sx.element_record('gphi', (1, 2))[0]['Grho']) > 0)
    # sidecars and L4 records on the production background must carry gf_md5
    for nm, gfm, want in (('e_cplnogf', None, 'engine'), ('e_cplgf', SP.GFFIX[0], None)):
        d = copy(nm); cfg = json.load(open(d + '/config.json'))
        cfg['extras'] = {'cpl': dict(md5=SP.ACCEPT['cpl'][0])}
        cfg['l4'] = dict(levels=[0]); cfg['wpl4'] = [dict(wpd_md5=SP.ACCEPT['l4_wpd'][0], letters6_md5=SP.ACCEPT['l4_letters6'][0])]
        open(d + '/config.json', 'w').write(json.dumps(cfg))
        csha = sha(d + '/store/L00/c00030.npz'); ids = npz(d + '/store/L00/c00030.npz')['id']
        meta = dict(name='cpl', module_md5=SP.ACCEPT['cpl'][0], background=cfg['background'], chunk_sha256=csha)
        meta4 = dict(kind='l4', computed=True, mock=False, background=cfg['background'], chunk_sha256=csha)
        if gfm: meta['gf_md5'] = gfm; meta4['gf_md5'] = gfm
        write_npz(d + '/store/L00/c00030.cpl.npz', id=ids, H_0=np.ones(len(ids)), meta=np.array(json.dumps(meta)))
        write_npz(d + '/store/L00/c00030.l4.npz', id=ids, L4=np.ones(len(ids)), L4x=np.ones(len(ids)), LR4=np.ones(len(ids)),
                  meta=np.array(json.dumps(meta4)))
        Sx = SP.Store(d, '1A'); i30 = int(ids[0])
        if want:
            ok, det = refuses(lambda: Sx.value_at(0, i30, 'cpl:H_0'), want)
            chk('engine: a cpl sidecar of the production store without gf_md5 is refused', ok, det)
            ok, det = refuses(lambda: Sx.value_at(0, i30, 'l4:L4'), want)
            chk('engine: an L4 record of the production store without gf_md5 is refused', ok, det)
        else:
            chk('engine control: the same sidecar and L4 record with gf_md5 are served',
                Sx.value_at(0, i30, 'cpl:H_0')[0] == 1.0 and Sx.value_at(0, i30, 'l4:L4')[0] == 1.0)
    # n3 (WP-PROV2): the planner names a parent whose stored letter is +inf; the original planner (value_at) refused it
    d = copy('e_inf'); fn = d + '/store/L00/c00000.npz'; Z = npz(fn); k5 = int(np.nonzero(Z['id'] == 5)[0][0])
    L2 = np.array(Z['L2'], float); L2[k5] = np.inf; rechunk(d, 0, 0, arr_chg=dict(L2=L2))
    Sx = SP.Store(d, '1A'); lev, arr, rep = PL.plan(Sx, [(0, 5)])
    chk('n3: the planner names a parent whose stored L2 is +inf: %d children, pq L2 +inf, pq L1 as stored' % len(arr['box']),
        len(arr['box']) == 8 and np.all(arr['pq'][:, 1] == np.inf) and np.all(arr['pq'][:, 0] == float(Z['L1'][k5])))
    import importlib.util as IU, glob as GL
    po = sorted(GL.glob(os.path.join(HERE, 'planner.py.*')))[0]
    import importlib.machinery as IM
    ldr = IM.SourceFileLoader('planner_orig', po); spec = IU.spec_from_loader('planner_orig', ldr)
    PO = IU.module_from_spec(spec); ldr.exec_module(PO)
    ok, det = refuses(lambda: PO.plan(SP.Store(d, '1A'), [(0, 5)]), 'quantity')
    chk('n3 control: the original planner (%s) refuses that parent' % os.path.basename(po), ok, det)
    Z2 = npz(fn); L2b = np.array(Z2['L2'], float); L2b[k5] = np.nan; rechunk(d, 0, 0, arr_chg=dict(L2=L2b))
    ok, det = refuses(lambda: PL.plan(SP.Store(d, '1A'), [(0, 5)]), 'quantity')
    chk('n3: a NaN stored letter is still refused', ok, det)
    # a pilot background (no WP-GF analysis): the engine is reported, not bound
    Sb = SP.Store(BASE, '1A', expect=EXP)
    Sb.value_at(0, 200, 'let:L1')
    chk('engine: the tB2b pilot (named explicitly) is served with its engine reported, not bound',
        Sb.engines[(0, 100)].get('bound') is False and Sb.engines[(0, 100)]['engine_wpd'] == 'acca2d4e2680ffddc422c4ae8370008f',
        str(Sb.engines[(0, 100)]))


def glob_chunks(run, lev):
    import glob as G
    return sorted(G.glob(os.path.join(run, 'store', 'L%02d' % lev, 'c?????.npz')))


if __name__ == '__main__':
    main()
