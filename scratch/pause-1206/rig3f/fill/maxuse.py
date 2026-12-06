"""reproduce the full run's W K3 (60 cells) and B K2 (10 cells) jet checks with the use printed to 7 digits"""
import sys, os
sys.argv = ['t_fast.py']
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import t_fast as T
rng = np.random.default_rng(7)
T.remat_identity(rng)
T.sec_W(3, T.rand_cells(60, rng), rng, old=False)
