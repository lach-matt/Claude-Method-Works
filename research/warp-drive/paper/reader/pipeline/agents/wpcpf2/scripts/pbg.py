"""WP-CPF2: the production background of a pilot store, built as wpd.py's Prod does (read only: the store's case cache and
block files are only np.load-ed), and a provisional one.  usage from a script: import pbg; bg = pbg.store_bg(RUN, elem)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.environ.get('WPCPF2_CODE', os.path.join(os.path.dirname(HERE), 'code'))
for p in (os.path.join(CODE, 'eng'), CODE):
    if p not in sys.path:
        sys.path.insert(0, p)


def store_bg(run, elem=None):
    cfg = json.load(open(os.path.join(run, 'config.json')))
    if cfg['mode'] == 'prov':
        import cells as CL
        return CL.Background(int(cfg['seed'])), cfg
    import prodbg as PB
    npz = os.path.join(cfg['run'], 'case_cache.npz')
    assert os.path.exists(npz), 'case cache missing (would be written): %s' % npz
    case = PB.Case(os.path.join(cfg['case_dir'], 'case.txt'), cfg['cfg'], cfg['layout'],
                   digests=os.path.join(cfg['case_dir'], 'digests.txt'), npz=npz, store=os.path.join(cfg['run'], 'blocks'))
    if elem is None:
        elem = [int(q) for q in cfg['elements'].split()[0].split(',')]
    return case.bg(int(elem[0]), int(elem[1])), cfg
