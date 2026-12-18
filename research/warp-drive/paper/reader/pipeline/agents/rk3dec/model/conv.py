# R-K3-DEC: my census (cen.npz) in the keys striptree2 reads (k3, elem, box, lev); level 0 only.
import sys, numpy as np
sys.dont_write_bytecode = True
Z = np.load(sys.argv[1])
np.savez(sys.argv[2], k3=Z['k3'], elem=Z['E'], box=Z['box'], lev=np.zeros(len(Z['k3']), int))
print(len(Z['k3']), 'cells')
