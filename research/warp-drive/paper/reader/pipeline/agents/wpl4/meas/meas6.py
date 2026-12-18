"""WP-L4 measurement: the letters with order-six words on a batch of cells, CPU-s, VmHWM, and the values (npz).
usage: meas6.py MODE OUT.json CHUNK.npz [--ids 0,1,..] [--seed 1] [--K 3] [--prod RUNDIR]
MODE: orig5 (letters.py, N = 5), full5 (letters6 'full', N = 5), old6 (letters6 'full', N = 6: the existing letters from
order-6 jets), full6 (letters6 'full6', N = 6), only4 (letters6 'only4', N = 6)
CHUNK.npz: a WP-D store chunk or level plan (its 'box' and 'elem')."""
import sys, os, json, time, argparse
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = os.path.join(S, 'wpd2', 'code'); ENG = os.path.join(CODE, 'eng')
for p in (ENG, CODE):
    sys.path.insert(0, p)
import numpy as np
import threading


def _watchdog(limit_mb=2400):
    """the brief's memory rule: leave (code 3) before the resident set passes 2.4 GB"""
    def run():
        while True:
            for ln in open('/proc/self/status'):
                if ln.startswith('VmRSS:') and int(ln.split()[1]) // 1024 > limit_mb:
                    sys.stderr.write('RSS over %d MB: abandoned\n' % limit_mb); sys.stderr.flush(); os._exit(3)
            time.sleep(1.0)
    threading.Thread(target=run, daemon=True).start()


_watchdog()


def vm(tag):
    for ln in open('/proc/self/status'):
        if ln.startswith(tag):
            return int(ln.split()[1]) // 1024


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mode'); ap.add_argument('out'); ap.add_argument('chunk')
    ap.add_argument('--ids', default=''); ap.add_argument('--seed', type=int, default=1); ap.add_argument('--K', type=int, default=3)
    ap.add_argument('--prod', default='', help='a WP-D production run directory (config.json): background from prodbg')
    a = ap.parse_args()
    import tmk as TK
    TK.set_order(a.K)
    Z = np.load(a.chunk)
    bx = Z['box']; el = Z['elem'] if 'elem' in Z.files else np.zeros((len(bx), 2), int)
    if a.ids:
        ids = [int(q) for q in a.ids.split(',')]
        bx = bx[ids]; el = el[ids]
    c0 = time.process_time(); w0 = time.time()
    if a.prod:
        sys.path.insert(0, os.path.join(S, 'wpd2'))
        import wpd as WPD
        cfg = WPD.cfg_load(a.prod)
        D = WPD.Prod(cfg); bg = D.bg(el[0])
    else:
        import cells as CL
        bg = CL.Background(a.seed)
    tbg = time.process_time() - c0
    c1 = time.process_time()
    if a.mode == 'orig5':
        import letters as LT
        out, tm = LT.cell_letters(bg, bx, 5, 'tmk', words='full')
    else:
        import letters6 as L6
        N = 5 if a.mode == 'full5' else 6
        words = {'full5': 'full', 'old6': 'full', 'full6': 'full6', 'only4': 'only4'}[a.mode]
        out, tm = L6.cell_letters6(bg, bx, N, 'tmk', words=words)
    cpu = time.process_time() - c1
    arr = {'box': bx}
    for key in ('L', 'LR', 'H'):
        if key in out:
            for i, v in enumerate(out[key]):
                arr['%s%d' % (key, i + (1 if key == 'L' else 0))] = np.asarray(v, float)
    for key in ('L4x', 'LR4'):
        if key in out:
            arr[key] = np.asarray(out[key], float)
    for (kind, m), v in out['lev'].items():
        arr['lev_%s_%d' % (kind, m)] = np.asarray(v, float)
    np.savez(a.out.replace('.json', '.npz'), **arr)
    rec = dict(mode=a.mode, chunk=a.chunk, ncells=len(bx), K=a.K, cpu_letters=cpu, cpu_bg=tbg, wall=time.time() - w0,
               vmhwm_mb=vm('VmHWM:'), timing=tm, prod=a.prod or None,
               values={k: [float(x) for x in v] for k, v in arr.items() if k != 'box'})
    json.dump(rec, open(a.out, 'w'), indent=1)
    print(json.dumps({k: rec[k] for k in ('mode', 'ncells', 'cpu_letters', 'cpu_bg', 'wall', 'vmhwm_mb')}))


if __name__ == '__main__':
    main()
