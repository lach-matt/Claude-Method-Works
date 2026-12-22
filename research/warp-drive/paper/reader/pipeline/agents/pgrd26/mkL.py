"""P-GRD26: levelK.py (c0793d46) + P10 at every level x (diagnostic only, inside try): per mu|x, the least log10 margin of the
text's old Y^l lower bound over the evaluator's new Y_(o,t) on the faces where the new option is taken (the Y half in the
text's forms, without products), the same margin with the products (X1 old over X1 new), and the share taken."""
src = open('levelK_c0793d46.py').read()
old = "                            d['Y1u'] = np.where(tk_, Y1n_, d['Y1u'])\n"
assert src.count(old) == 1
new = old + ("                            try:                                                         # P-GRD26 P10x: P10 at every level x\n"
             "                                uMx_ = (vr_ * 2 * G2_).max(axis=1) * (7 * sig_x / Y1po_) ** 2\n"
             "                                cx_ = np.log10(np.sqrt(mu * uMx_ * vr_.max(axis=1)) / Y1n_)\n"
             "                                cxp_ = cx_ + np.log10(np.broadcast_to(X1o_ / d['X1u'], cx_.shape))\n"
             "                                SK_STAT.setdefault('p10x', {})['%g|%g' % (mu, x)] = [(float(cx_[tk_].min()) if np.any(tk_) else None),\n"
             "                                                                                    (float(cxp_[tk_].min()) if np.any(tk_) else None), float(np.mean(tk_))]\n"
             "                            except Exception as e__:\n"
             "                                SK_STAT['p10x_err'] = repr(e__)\n")
src = src.replace(old, new)
open('levelK.py', 'w').write(src)
