"""R-WP-AX: axself.t_ineq over a given directory's cmp/cmpax.jsonl (read only).  usage: ineq.py DIR"""
import sys, os
C = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code'); sys.path.insert(0, C)
import axself as AS
AS.X = sys.argv[1]; AS.t_ineq()
