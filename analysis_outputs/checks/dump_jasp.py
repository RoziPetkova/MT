"""Print every cached table of chosen analyses in a .jasp file (columns by name, data are column-major).
Usage: python dump_jasp.py <file.jasp> <analysis id> [...]   (ids: see analyses.json)
Factor levels appear as JaspExtraOptions_N_Encoded; decode them against known means, codes differ between files.
Run with PYTHONIOENCODING=utf-8 on Windows."""
import zipfile, json, sys
f, ids = sys.argv[1], sys.argv[2:]
z = zipfile.ZipFile(f)
SKIP = {".isNewGroup","isWithinTerm","vovkSellke","eta","genEta","omega","partialOmega","Sum Sq","Mean Sq","Error SS"}
def fmt(v):
    if isinstance(v, float): return f"{v:.6f}"
    return str(v)
def walk(n, path=""):
    if isinstance(n, dict):
        if n.get("type") == "table":
            cols = n["colNames"]["rows"]; data = n["data"]
            if not data or not data[0]: return
            print(f"\n### {n.get('title','')}  [{path}]")
            keep = [i for i,c in enumerate(cols) if c not in SKIP]
            print(" | ".join(cols[i] for i in keep))
            for r in range(len(data[0])):
                print(" | ".join((fmt(data[i][r]) if i < len(data) and r < len(data[i]) else "") for i in keep))
            fn = [x.get("text") if isinstance(x,dict) else x for x in n.get("footnotes",{}).get("rows",[])] if isinstance(n.get("footnotes"),dict) else []
            fn = [x for x in fn if x]
            if fn: print("footnotes:", fn)
            return
        for k, v in n.items():
            if k in ("data",) and n.get("type")!="collection" and not isinstance(v,(dict)): 
                if isinstance(v,list): [walk(x, path) for x in v]
                continue
            walk(v, path + "/" + k if k!="data" else path)
    elif isinstance(n, list):
        for v in n: walk(v, path)
for i in ids:
    print(f"\n================ analysis {i}")
    walk(json.loads(z.read(f"resources/{i}/jaspResults.json")))
