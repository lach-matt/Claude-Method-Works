# usage: python3 drive.py OUT start stop step   (gamma_C = start, start+step, ..., < stop; h = 1/gamma_C)
import sys, multiprocessing as mpc
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt')
def work(g):
    import engine, mpmath as mp
    o = engine.scan(mp.mpf(1)/g)
    e2 = o['ex2']; e1 = o['ex1']
    # distinct next: skip conjugate duplicate
    def nxt(lst):
        a = lst[0]
        for b in lst[1:]:
            if not (b[1] == a[1] and abs(b[0]-a[0]) < mp.mpf(10)**-40):
                return b
        return lst[1]
    n2 = nxt(e2); n1 = nxt(e1)
    ab = o['above'][0] if o['above'] else (mp.mpf(1), -1, 0)
    return '\t'.join(str(s) for s in [g, o['N3'], o['Nc'], mp.nstr(o['S1'], 15), mp.nstr(o['S2'], 15),
        mp.nstr(e2[0][0], 8), e2[0][1], e2[0][2], e2[0][3], mp.nstr(n2[0], 8), n2[1],
        mp.nstr(e1[0][0], 8), e1[0][1], mp.nstr(n1[0], 8), n1[1], mp.nstr(ab[0], 6), ab[1], o['Nfl']])
if __name__ == "__main__":
    out, a, b, s = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    gs = list(range(a, b, s))
    with mpc.Pool(4) as pool, open(out, 'w') as f:
        for line in pool.imap(work, gs, chunksize=4):
            f.write(line + '\n'); f.flush()
