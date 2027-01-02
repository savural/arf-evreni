"""K3'ü tohum ve koşul başına ayrı işlemde koşar. Dondurulmuş deney.py'nin aynı kodu çalışır; yalnız
döngü listeleri bölünür (her koşul kendi tohumunu yeniden kurduğu için sonuç sıradan bağımsızdır).
Kullanım: python k3_tohum.py 11 CD      Hüküm: python k3_tohum.py birlestir <günlük dosyaları>"""
import ast, json, sys
from pathlib import Path
import numpy as np
B = Path(__file__).resolve().parent; S = B / "sonuclar"; t = sys.argv[1]
if t == "birlestir":
    R = {k: {} for k in "ABCD"}
    for f in sys.argv[2:]:
        for s in Path(f).read_text().splitlines():
            if s[:2] in ("A ", "B ", "C ", "D "): v = ast.literal_eval(s[2:]); R[s[0]][v["tohum"]] = v
    assert all(sorted(R[k]) == [10, 11, 12] for k in "ABC"), R
    o = {k: float(np.median([v["sinama"]["arf"] for v in R[k].values()])) for k in R}
    h = "desteklendi" if o["C"] >= .9 and max(o["A"], o["B"]) <= .6 else "curudu" if o["C"] < .75 or max(o["A"], o["B"]) > .75 else "belirsiz"
    (S / "k3.json").write_text(json.dumps({"kosullar": {k: [v[s] for s in sorted(v)] for k, v in R.items()}, "ortanca": o, "hukum": h}, indent=1)); print(o, h)
else:
    kod = (B / "deney.py").read_text(); assert kod.count("[10, 11, 12]") == 1 and kod.count('for ko in "ABCD"') == 1
    kod = kod.replace("[10, 11, 12]", f"[{int(t)}]").replace('for ko in "ABCD"', f'for ko in "{sys.argv[2]}"').replace(
        "    o = {k: float(np.median", "    return R\n    o = {k: float(np.median")
    g = {"__name__": "k3", "__file__": str(B / "deney.py")}; sys.argv = ["deney.py"]; sys.path.insert(0, str(B))
    exec(compile(kod, "deney.py", "exec"), g); g["k3"]()
