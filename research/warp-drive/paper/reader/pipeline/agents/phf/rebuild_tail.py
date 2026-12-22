import sys, re
SP = sys.argv[1]
sys.path.insert(0, SP)
import new_texts
from reflow import reflow
for k in list(new_texts.NEW):
    new_texts.NEW[k] = reflow(new_texts.NEW[k], [])
open(SP + '/new_texts_flowed.py', 'w', encoding='utf-8').write('NEW = ' + repr(new_texts.NEW) + '\n')
import importlib, make_placement  # noqa: placement uses new_texts module; regenerate with flowed texts
