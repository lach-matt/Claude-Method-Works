"""WP-PROV planner: refine NAMED leaves only, one level, writing the next level's plan the way wpd.py's refine writes it
(write_level: children of wpd.bisect, kept when they may meet D^kappa of some case, grouped into chunks of one element
and one side of x = 0, at most cfg['chunk'] cells each, plev/parent/pq recorded).  The leaves are named either as
(level, index) pairs or by consumer boxes (u0 u1 v0 v1 x0 x1): every leaf the provider would read for that box.

This file is the DRY RUN and the specification: it writes the plan into a directory of its own (a copy of the run's
config.json and levels/, never the run), checks it with storeprov.Store's tiling check, and prints the cost.  On the
live run the same selection goes through wpd.py's own write_level and flags (wpd's Ball arithmetic) by a separate
program, prov/refine_named.py (WP-PROV2; R-WP-PROV m8: a subcommand inside wpd.py would move its md5 042da6c7, which
WP-L4's install pins), run by the run's owner after DONE.json, so that the plan is wpd's own; the rules are below.

Rules the planner keeps (each is what the provider's proof or wpd's verify relies on):
  R1  only leaves are refined (a cell already refined is refused: the provider's tiling check refuses a cell refined
      twice, and refine-named must not create one);
  R2  children are exactly wpd.bisect's (snap_mid on the 2^-24 grid), all 8 kept unless one is wholly outside D^kappa of
      every case (then dropped, as refine drops it; the provider re-proves each dropped child outside);
  R3  the new level is the run's next level index; plev = the parent's level, parent = its index, pq = the parent's
      stored letters as stored, +inf included (children's letters are min(own, parent) as the workers store them, so a
      +inf in pq leaves the child's own value; WP-PROV2 n3: the original read pq through value_at, which refuses +inf,
      so a failed cell could not be refined by name);
  R4  chunks: one element and one side of x = 0, at most cfg['chunk'] cells (write_level's lexsort order);
  R5  after the workers write the new chunks, every registered addq is run on them with the same accepted module
      (cpl 2d86d7dd, cpf2 c097ac5a with IMAX = 0, ax f99b6236), and WP-L4's L4 record is written (computed only at the
      levels in config l4.levels, inherited child-cap-parent otherwise); the parents' cpf2 records are flagged interior
      as cpfmod2 does (the provider never reads an interior cell's record);
  R6  the plan and every record get their .sha256; DONE.json is set aside (renamed, as wpd's retol does) and never
      restored: while it stands, wpd's next answers DONE and the workers stop; after the named level wpd's own REFINE
      writes the next DONE.json, which restoring the old one would destroy (R-WP-PROV m7, corrected).  No child of a
      named non-hot leaf of a complete run can be hot, and at maxlev REFINE writes DONE at once.
Cost (WP-AX, p1A settings, estimated): about 1,500 CPU-s per refined leaf per level with every addq (letters, cpl,
cpf at WPCPF_MMAX=3, ax), 610-650 with cpfmod2; about 3 KB of records per child (KB_PER_CHILD).
usage: planner.py STORE OUTDIR [--expect tB2] [--case 1A] (--leaf LEV,IDX ... | --box u0,u1,v0,v1,x0,x1 ...)"""
import os, sys, json, shutil, argparse, hashlib
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import storeprov as SP

COST_ALL = 1500.0; COST_CPF2 = 630.0
KB_PER_CHILD = 3.0      # p1A L00: 28 KB per 32-cell chunk; cpl, cpf2, ax about 0.8, 0.6, 0.4 KB per cell (85, 66, 42 keys)


def write_npz(fn, **arrs):
    with open(fn, 'wb') as f:
        np.savez(f, **arrs)
    open(fn + '.sha256', 'w').write(hashlib.sha256(open(fn, 'rb').read()).hexdigest() + '  ' + os.path.basename(fn) + '\n')


def leaves_of_box(St, box):
    u0, u1, v0, v1, x0, x1 = (Fr(z) for z in box)
    Q = St.from_uv(u0, u1, v0, v1, x0, x1)
    if Q is None:
        return []
    St._gapcheck(Q)
    _, kept = St._kept(Q)
    holes = [k for k in kept if St.c_kind[k] == 1]
    if holes:
        raise SP.Refusal('gap', 'the box meets a hole of the cover')
    return [(int(St.c_lev[k]), int(St.c_idx[k])) for k in kept]


def parent_letters(St, l, i):
    """R3 (WP-PROV2 n3): the parent's letters exactly as the chunk stores them, read through the provider's checked chunk
    load (sha256, background, engine, ids); +inf is kept (wpd stores +inf where a letter has no finite upper end, and
    writes pq the same way), NaN or -inf is refused"""
    c = int(St.plans[l]['chunk'][i])
    St._chunk(l, c)
    q = []
    for nm in SP.LETTERS:
        v = St.vals.get((l, 'let:' + nm))
        if v is None:
            raise SP.Refusal('quantity', 'L%02d cell %d: the chunk holds no %s' % (l, i, nm))
        x = float(v[i])
        if np.isnan(x) or x == -np.inf:
            raise SP.Refusal('quantity', 'L%02d cell %d: stored %s is %s' % (l, i, nm, x))
        q.append(x)
    return q


def plan(St, named):
    named = sorted(set(named))
    lev_new = St.levels
    B, E, P, PL, PQ = [], [], [], [], []
    dropped = 0
    for (l, i) in named:
        if St.refined[l][i]:
            raise SP.Refusal('plan', 'cell (%d, %d) is not a leaf (R1)' % (l, i))
        pb = St.plans[l]['box'][i]; pe = tuple(St.plans[l]['elem'][i])
        q = parent_letters(St, l, i)                                    # R3: refuses when the parent's chunk is not written
        for kb in SP.bisect8(pb):
            if St.outside(St.xi_of_t(pe, kb[0, 0]), St.v_of_s(pe, kb[1, 0])):
                dropped += 1; continue                                  # R2
            B.append(kb); E.append(pe); P.append(i); PL.append(l); PQ.append(q)
    boxes = np.array(B); elems = np.array(E, np.int64); parent = np.array(P, np.int64); plev = np.array(PL, np.int64)
    pq = np.array(PQ)
    # R4: write_level's chunking, verbatim
    side = np.where(boxes[:, 2, 1] <= 0, 0, 1)
    assert np.all((boxes[:, 2, 1] <= 0) | (boxes[:, 2, 0] >= 0)), 'a cell straddles x = 0'
    order = np.lexsort((side, elems[:, 1], elems[:, 0]))
    boxes, elems, parent, pq, side, plev = (boxes[order], elems[order], parent[order], pq[order], side[order], plev[order])
    chunk = np.zeros(len(boxes), np.int64); c = -1; prev = None; cnt = 0
    for k in range(len(boxes)):
        key = (elems[k, 0], elems[k, 1], side[k])
        if key != prev or cnt >= St.cfg['chunk']:
            c += 1; cnt = 0; prev = key
        chunk[k] = c; cnt += 1
    arr = dict(box=boxes, elem=elems, parent=parent, plev=plev, pq=pq, chunk=chunk, nchunk=np.array(c + 1))
    may = np.ones(len(boxes), bool)                                    # dry run: kept children may meet D^kappa
    for cs in St.cfg['cases']:
        arr['may_' + cs] = may; arr['sure_' + cs] = np.zeros(len(boxes), bool)
    return lev_new, arr, dict(named=len(named), children=len(boxes), dropped_outside=dropped, chunks=c + 1,
                              cost_cpu_s_all_addq=COST_ALL * len(named), cost_cpu_s_cpf2=COST_CPF2 * len(named),
                              disk_kb=KB_PER_CHILD * len(boxes))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('store'); ap.add_argument('out'); ap.add_argument('--expect', default=''); ap.add_argument('--case', default='1A')
    ap.add_argument('--leaf', action='append', default=[]); ap.add_argument('--box', action='append', default=[])
    a = ap.parse_args()
    exp = SP.PILOT_EXPECT[a.expect] if a.expect else None
    # R-WP-PROV: OUTDIR is created fresh and never deleted.  The original removed an existing OUTDIR with rmtree, so
    # 'planner.py RUN RUN' (or an OUTDIR inside the run, or one holding it) would have deleted the live run.
    st_r, out_r = os.path.realpath(a.store), os.path.realpath(a.out)
    if os.path.exists(a.out):
        raise SystemExit('REFUSED: %s exists; the planner writes a new directory and deletes nothing' % a.out)
    if out_r == st_r or out_r.startswith(st_r + os.sep) or st_r.startswith(out_r + os.sep):
        raise SystemExit('REFUSED: OUTDIR %s is, or is inside, or holds the store %s' % (out_r, st_r))
    St = SP.Store(a.store, a.case, expect=exp)
    named = [tuple(int(z) for z in s.split(',')) for s in a.leaf]
    for b in a.box:
        named += leaves_of_box(St, [float(z) for z in b.split(',')])
    lev, arr, rep = plan(St, named)
    os.makedirs(os.path.join(a.out, 'levels'))
    shutil.copy(os.path.join(St.run, 'config.json'), a.out)
    for l in range(St.levels):
        for suf in ('', '.sha256'):
            shutil.copy(os.path.join(St.run, 'levels', 'L%02d.npz%s' % (l, suf)), os.path.join(a.out, 'levels'))
    write_npz(os.path.join(a.out, 'levels', 'L%02d.npz' % lev), **arr)
    St2 = SP.Store(a.out, a.case, expect=exp)                           # the provider's tiling check on the new plan
    rep.update(level=lev, leaves_before=St.n_leaves, leaves_after=St2.n_leaves, holes_kept=St2.n_holes,
               holes_dropped_outside=St2.n_holes_out, plan_accepted=True)
    print(json.dumps(rep, indent=1))


if __name__ == '__main__':
    main()
