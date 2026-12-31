"""KnotInfo'nun 12.965 düğümünü pip paketinden okuyup özet bir CSV yazar.

Tablonun kendisi depoya konmaz (KnotInfo açık lisans vermiyor, atıf istiyor).
Bu betik onu her makinede yeniden üretir.
Kullanım: python veri/knotinfo_indir.py  ->  veri/uretilen/knotinfo.csv
"""
import csv
import hashlib
from pathlib import Path

from database_knotinfo import link_list, version

out = Path(__file__).parent / "uretilen" / "knotinfo.csv"
out.parent.mkdir(exist_ok=True)
alan = ["name", "crossing_number", "arf_invariant", "conway_polynomial", "determinant",
        "braid_notation", "gauss_notation", "dt_notation"]
with out.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(alan)
    for k in link_list():
        if k["name"][:1].isdigit() and k["name"] != "0_1":
            w.writerow([k[a] for a in alan])
print("database_knotinfo", version(), "->", out)
print("sha256", hashlib.sha256(out.read_bytes()).hexdigest())
