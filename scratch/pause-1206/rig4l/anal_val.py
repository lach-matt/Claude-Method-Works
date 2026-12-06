"""RIG-LIE task 1: analysis of val_che.py's per-point dump (valche_s<seed>_<nodes>_N5.npz).
(a) word level, normalised by the letter the word enters (the largest word of its group at that point: Lambda group
    {P, G1, G2, G3}, R group, H group, each at fixed length |w|), so that words which vanish (or nearly) at a node, whose
    float values are rounding noise in both codes, are measured against what the letter is;
(b) arbitration: where |eng - ref| > 1e-10 * scale, is lie5c's float inside the engine's thin ball [lo, hi]?
(c) letter level: the letters assembled from the complex words by the same triangle bound (letters.real_bounds, via the
    reflection-canonical classes of che.canon), from lie5c's words and from the engine's, compared pointwise.
usage: anal_val.py NPZ"""
import sys, ast, json, itertools, numpy as np
import che as CH
Z = np.load(sys.argv[1])
keys = [ast.literal_eval(k) for k in Z['keys']]
ref, eng, lo, hi, xs = Z['ref'], Z['eng'], Z['lo'], Z['hi'], Z['xs']
ax = np.abs(xs); inner = ax <= 0.99
idx = {k: i for i, k in enumerate(keys)}
grp = lambda k: ('L' if k[0] in ('P', 'G1', 'G2', 'G3') else k[0], len(k[2]))
groups = sorted(set(grp(k) for k in keys))
scale = {g: np.max(np.abs(ref[[i for i, k in enumerate(keys) if grp(k) == g]]), axis=0) for g in groups}
out = {'file': sys.argv[1], 'npts': int(len(xs)), 'n_inner': int(inner.sum()), 'words': {}, 'letters': {}}
for g in groups:
    ii = [i for i, k in enumerate(keys) if grp(k) == g]
    sc = np.maximum(scale[g], 1e-300)
    err = np.abs(eng[ii] - ref[ii]) / sc
    dis = err > 1e-10
    outside = dis & ((ref[ii] < lo[ii] * (1 - 1e-15)) | (ref[ii] > hi[ii] * (1 + 1e-15)))
    bw = (hi[ii] - lo[ii]) / sc
    w = np.unravel_index(np.argmax(np.where(inner, err, -1)), err.shape)
    # the same, at the points where the group does not vanish: its largest word there is at least 1e-6 of its largest
    # word over the node set (at the initial slice t = -1 whole groups vanish and both codes return rounding noise)
    live = scale[g] >= 1e-6 * scale[g].max()
    err_live = err[:, inner & live].max() if (inner & live).any() else float('nan')
    live3 = scale[g] >= 1e-3 * scale[g].max()
    err_live3 = err[:, inner & live3].max() if (inner & live3).any() else float('nan')
    err_glob = (np.abs(eng[ii] - ref[ii]) / scale[g].max())[:, inner].max()
    out['words']['%s|w|=%d' % g] = dict(n_words=len(ii), max_err_over_scale_inner=float(err[:, inner].max()),
        max_err_over_scale_inner_live=float(err_live), n_points_not_live=int((~live).sum()),
        max_err_over_scale_inner_live3=float(err_live3), n_points_not_live3=int((~live3).sum()),
        max_err_over_nodeset_max_inner=float(err_glob),
        worst=str(keys[ii[w[0]]]), worst_x=float(xs[w[1]]), max_err_over_scale_outer=float(err[:, ~inner].max()),
        n_disagree_inner=int(dis[:, inner].sum()), n_ref_outside_ball_inner=int(outside[:, inner].sum()),
        n_disagree_outer=int(dis[:, ~inner].sum()), n_ref_outside_ball_outer=int(outside[:, ~inner].sum()),
        max_ballwidth_over_scale_inner=float(bw[:, inner].max()), max_ballwidth_over_scale_outer=float(bw[:, ~inner].max()))
# (c) letters from canonical classes
cls = {}
for k in keys:
    zc, wc = CH.canon(k[1], k[2])
    cls.setdefault((k[0], zc, wc), idx[k])
miss = set()
def valf_of(arr):
    def valf(kind, z, w):
        zc, wc = CH.canon(z, w)
        if kind == 'G3' and not w: kind = 'G2'
        i = cls.get((kind, zc, wc))
        if i is None:
            miss.add((kind, len(w))); return np.full(arr.shape[1], np.nan)
        return arr[i]
    return valf
import letters as LT
la = LT.real_bounds(valf_of(ref), len(xs)); lb = LT.real_bounds(valf_of(eng), len(xs))
for nm, n_ in (('L', 3), ('LR', 4), ('H', 3)):
    for m in range(n_):
        a, b = la[nm][m], lb[nm][m]
        if not np.all(np.isfinite(a)) or np.any(np.isnan(a)):
            out['letters']['%s%d' % (nm, m)] = 'incomplete in the reference word set'; continue
        r = np.abs(b - a) / np.maximum(np.abs(a), 1e-300)
        out['letters']['%s%d' % (nm, m)] = dict(max_rel_inner=float(r[inner].max()), max_rel_outer=float(r[~inner].max()),
                                                 value_range_inner=[float(a[inner].min()), float(a[inner].max())])
out['missing_classes'] = sorted(str(m) for m in miss)
print(json.dumps(out, indent=1))
json.dump(out, open(sys.argv[1].replace('.npz', '_anal.json'), 'w'), indent=1)
