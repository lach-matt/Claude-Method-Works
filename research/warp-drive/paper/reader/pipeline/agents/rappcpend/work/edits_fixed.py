import json,os
_d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"edits_fixed.json"),encoding="utf-8"))
EDITS=[tuple(x) for x in _d["EDITS"]]
REFS=[tuple(x) for x in _d["REFS"]]
PLACEMENT=[tuple(x) for x in _d["PLACEMENT"]]
