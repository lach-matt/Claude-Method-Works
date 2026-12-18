import numpy as np, time
import sources as S, lvl3, lvl3b, evalapp as EA
Z = np.load('appC_R528_264_40_48.npz'); ch = S.Chart(-10., -1.1, .5, 3.5)
F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, EA.nodes(9), EA.nodes(7), EA.gauss(5), 3)
Fs = S.seed(U, V, X, 3)
t0 = time.time(); cs = lvl3b.commutator_data_b(Fs, U, V, X); print('seed: max of all:', {k: '%.1e' % np.abs(cs[k]).max() for k in ('cs', 'P1', 'P0', 'dpi', 'pitot')}, '%.1f s' % (time.time() - t0))
t0 = time.time(); cb = lvl3b.commutator_data_b(F, U, V, X); print('approx: %.1f s' % (time.time() - t0))
ca = lvl3.commutator_data(F, U, V, X, N=3)
print('pi_T: b %.4f a %.4f | dpi_T: b %.4f a %.4f | pi_E: b %.4f a %.4f' % (cb['pi_T'].max(), ca['piT'].max(), cb['dpi_T'].max(), ca['dpiT'].max(), cb['pi_E'].max(), np.sqrt(ca['piE2']).max()))
print('rel diff pi_T %.1e dpi_T %.1e pi_E %.1e' % (np.abs(cb['pi_T'] - ca['piT']).max() / ca['piT'].max(), np.abs(cb['dpi_T'] - ca['dpiT']).max() / ca['dpiT'].max(), np.abs(cb['pi_E'] - np.sqrt(ca['piE2'])).max() / np.sqrt(ca['piE2']).max()))
for k in ('cs', 'P1', 'P0', 'dpi', 'dpi_E', 'P1_T', 'P1_E', 'P0_T', 'P0_E'):
    print('  %-6s max %.3f median %.3f' % (k, cb[k].max(), np.median(cb[k])))
print('  old crude cross coefficient C1*2*(dpiT + 3 sqrt piE2): max %.2f median %.2f' % ((9.354 * 2 * (ca['dpiT'] + 3 * np.sqrt(ca['piE2']))).max(), np.median(9.354 * 2 * (ca['dpiT'] + 3 * np.sqrt(ca['piE2'])))))
print('  old same-level coefficient Krec*pitot: max %.3f median %.3f' % ((ca['Krec'] * ca['pitot']).max(), np.median(ca['Krec'] * ca['pitot'])))
