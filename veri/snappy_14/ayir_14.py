# SPDX-License-Identifier: GPL-2.0-or-later
"""14 çaprazlamalı 46.972 düğümün DT kodlarını sınama kümesi olarak ayırır.

Yalnız DT kodları yazılır, etiket yazılmaz. Arf etiketleri Faz 1 değerlendirmesinde,
modeller donduktan sonra hesaplanır. Dosyanın SHA-256 özeti HIPOTEZ.md ile birlikte
kaydedilir; böylece sınama kümesinin sonradan değişmediği gösterilir.
Kullanım: python veri/snappy_14/ayir_14.py  ->  veri/uretilen/sinama_14.txt
"""
import hashlib
from pathlib import Path

import snappy

out = Path(__file__).resolve().parent.parent / "uretilen" / "sinama_14.txt"
out.parent.mkdir(exist_ok=True)
H = snappy.HTLinkExteriors(knots_vs_links="knots", crossings=14)
with out.open("w") as f:
    for M in H:
        dt = M.DT_code()[0]
        f.write(M.name() + "\t" + ",".join(str(x) for x in dt) + "\n")
print("SnapPy", snappy.__version__, len(H), "düğüm ->", out)
print("sha256", hashlib.sha256(out.read_bytes()).hexdigest())
