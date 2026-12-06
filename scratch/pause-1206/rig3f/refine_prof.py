import sys, os, cProfile, pstats
sys.argv = [os.path.join(os.path.dirname(os.path.abspath(__file__)), 'refine_bench.py'), 'rig3f', '20']
src = open(sys.argv[0]).read()
cProfile.run(compile(src, sys.argv[0], 'exec'), os.path.join(os.path.dirname(sys.argv[0]), '_refine.prof'))
st = pstats.Stats(os.path.join(os.path.dirname(sys.argv[0]), '_refine.prof')); st.sort_stats('cumulative').print_stats(22)
