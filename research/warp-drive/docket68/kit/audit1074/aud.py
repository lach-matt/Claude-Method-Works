# python3.11 -B aud.py /abs/path/to/chainmap-copy.html : the warp map's own 17 checks on your copy (reads docket68, changes nothing)
import importlib.util,sys
s=importlib.util.spec_from_file_location('ma','/home/user/Claude-Method-Works/research/warp-drive/docket68/lemmas/map_audit.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
m.MAP=sys.argv[1]
try: m.audit()
except TypeError: m.audit(open(m.MAP,encoding='utf8').read())
