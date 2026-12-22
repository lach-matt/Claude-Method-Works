import sys, os
sys.argv = ['t_fast.py']
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import t_fast as T
T.ball_pow(np.random.default_rng(11))
