"""The same laws through the corpus's reference instrument tools/cypher.py (blob 2b0010a5)."""
import importlib.util, itertools, json, sys
spec = importlib.util.spec_from_file_location("corpus_cypher", "/home/user/Claude-Method-Works/tools/cypher.py")
C = importlib.util.module_from_spec(spec); sys.modules["corpus_cypher"] = C; spec.loader.exec_module(C)
def admits(coords, cells):
    ix = C.Index("audit", list(coords), sorted(set(cells)))
    out = {}
    for lang, entry in C.ADMISSION.items():
        fn = entry[0]
        res = fn(ix, {"statistics_order": 2, "algebra_budget": 20000})
        got = res[0] if isinstance(res, tuple) else res
        if got is None:
            out[lang] = None; continue
        out[lang] = {tuple(ix.decode[i][v] for i, v in enumerate(c)) for c in got}
    return out
res = {}
box4 = list(itertools.product([-1, 0, 1], repeat=4))
law4 = [x for x in box4 if x[0] + x[1] == x[2] + x[3]]
a = admits("abcd", law4)
common = set.intersection(*(v for v in a.values() if v is not None)) - set(law4)
res["four_body_charge"] = {"languages": sorted(k for k, v in a.items() if v is not None),
                           "violating_true": len(common)}
exec(open("/tmp/claude-0/s/274122499401/scratchpad/p35/p3_euler.py").read().split("out = {")[0].replace("from common import B, spec, demanded", ""))
a = admits("VEF", rows)
common = set.intersection(*(v for v in a.values() if v is not None)) - set(rows)
res["euler"] = {"true": len(common), "violating": sum(c[0] - c[1] + c[2] != 2 for c in common)}
print(json.dumps(res))
