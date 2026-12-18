"""rwscan_diag.py (R-WP-F1): run WP-F1's wscan.py UNALTERED (path given), with two read-only recorders added from
outside, for the reader's question on Sigma^Pi (22 % on 70 chunks against 70 % on 46):
  - the hybrid's stub readers are wrapped, so every chart box whose letter fell back to the stub is recorded;
  - after the first EntryPi3.port() the cover, inL/inP, the upper and lower letters per cover cell, bP_up and bo_lo
    (both families, k_dir^Lambda), and per letter whether the cover cell was served by the store or by the stub, are
    saved to RW_DIAG (absolute path, .npz).
Nothing in wscan's computation is changed: the recorders only copy arguments and read attributes after port().
usage: rwscan_diag.py /abs/path/wscan.py TAG     env as wscan.py, plus RW_DIAG=/abs/out.npz"""
import sys, os, runpy
import numpy as np
CODE, TAG = os.path.abspath(sys.argv[1]), sys.argv[2]
DIAG = os.path.abspath(os.environ['RW_DIAG'])
PROV = os.environ['WPF1_PROV']
WPF = os.path.join(PROV, 'cons', 'wpf')
sys.path.insert(0, os.path.dirname(CODE)); sys.path.insert(0, WPF)
os.environ.setdefault('WPPROV_PATH', os.path.join(PROV, 'prov'))
import wpfrun as WR
sys.path.insert(0, os.environ['WPPROV_PATH'])
import adapters as AD

STUB = {}
_init = AD.ChartLetters.__init__


def _init2(self, store, chart, F, mu, N, stub_readers=None, IV=None):
    if stub_readers is not None:
        def wrap(k, f):
            def g(bx):
                STUB.setdefault(k, set()).update(r.tobytes() for r in np.ascontiguousarray(np.asarray(bx, float)))
                return f(bx)
            return g
        stub_readers = {k: wrap(k, f) for k, f in stub_readers.items()}
    _init(self, store, chart, F, mu, N, stub_readers=stub_readers, IV=IV)


AD.ChartLetters.__init__ = _init2
_port = WR.PR.EntryPi3.port
DONE = [False]


def _port2(self, log=print):
    _port(self, log)
    if DONE[0]:
        return
    DONE[0] = True
    I, bx = self.Iface, np.ascontiguousarray(self.cover)
    e1, e7 = self._ells(I); l1, l7 = self._ells(I, lower=True)
    kL = I['kdirL']
    out = dict(cover=bx, inL=self.inL, inP=self.inP, su2=float(self.su2),
               bP1=self._bP_up(I, e1, kL[0]), bP7=self._bP_up(I, e7, kL[0]), bo1=self._bo_lo(I, l1), bo7=self._bo_lo(I, l7))
    for nm in ('alphaA', 'aA1', 'aA7', 'varpi'):
        out[nm + '_up'] = np.asarray(self.prov[nm].up(bx), float); out[nm + '_lo'] = np.asarray(self.prov[nm].lo(bx), float)
        s = STUB.get(nm, set())
        out['stub_' + nm] = np.array([r.tobytes() in s for r in bx], bool)
    np.savez_compressed(DIAG, **out)
    log('RW_DIAG %s: %d cover cells; inL %.4f; stub share alphaA %.4f varpi %.4f; inL on served %.4f, on stub %.4f'
        % (DIAG, len(bx), out['inL'].mean(), out['stub_alphaA'].mean(), out['stub_varpi'].mean(),
           out['inL'][~out['stub_varpi'] & ~out['stub_alphaA']].mean() if (~out['stub_varpi'] & ~out['stub_alphaA']).any() else float('nan'),
           out['inL'][out['stub_varpi'] | out['stub_alphaA']].mean() if (out['stub_varpi'] | out['stub_alphaA']).any() else float('nan')))


WR.PR.EntryPi3.port = _port2
sys.argv = [CODE, TAG]
runpy.run_path(CODE, run_name='__main__')
