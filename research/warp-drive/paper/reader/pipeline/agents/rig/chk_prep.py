"""RIG-S1: prep_nodes.py on G0w's grid (block 9: t-nodes 36-39) against the stored g0/cdb_s1.npz and g0c/exactm_s1.npz"""
import numpy as np
P = np.load('g0wchk/parts/s1_b009.npz'); C = np.load('../g0/cdb_s1.npz'); E = np.load('../g0c/exactm_s1.npz')
sl = lambda a: a.reshape(48, 37, 15)[36:40].ravel()
for k in ('cs', 'P1', 'P0', 'pitot', 'lamM', 'dpi', 'pi_T', 'pi_E'):
    print('cdb %-6s max rel diff %.2e' % (k, np.max(np.abs(P['c_' + k] / sl(C[k]) - 1))))
for k in ('mfull', 'mp', 'mm', 'mpar', 'pi11'):
    print('exactm %-6s max rel diff %.2e' % (k, np.max(np.abs(P['e_' + k] / sl(E[k]) - 1))))
