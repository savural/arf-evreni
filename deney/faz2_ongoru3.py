"""Öngörü 3 (genellik), ikili kurallar bölümü.

100 gizli ikili kural üretilir: 16 çift türünden rastgele bir alt küme seçilir, etiket
o türdeki çiftlerin sayısının paritesidir. Arf ağı en çok 6 çaprazlamalı 280 çizimle
eğitilir, 20-40 çaprazlamalı 2.000 çizimde sınanır; sınamada %100 "tam bulundu" sayılır.
En az 95'i tam bulunursa ikili bölüm doğrulanır, 80'in altında kalırsa çürür.

Üçlü kurallar (100 kuralın en az 70'i; 50'nin altı çürür) üçlü özellik çıkarıcı
gerektirir; Faz 2'de eklenecek, eşik aynen geçerlidir.
"""
import sys

import numpy as np

from arfnet.cizim import cizimler
from arfnet.gauss import pair_features
from arfnet.model import dogruluk, en_iyi_baslangic, paketle
from ortak import karar, yaz

KUCUK = "--kucuk" in sys.argv
KURAL = 5 if KUCUK else 100
tr = cizimler(301, 280, 3, 6); te = cizimler(302, 2000, 20, 40)
Xtr, Mtr = paketle(tr); Xte, Mte = paketle(te)


def etiket(gs, kume):
    out = []
    for g in gs:
        t = [f[0] + 2 * f[1] + 4 * f[2] + 8 * f[3] for f in pair_features(g)]
        out.append(sum(x in kume for x in t) % 2)
    return np.array(out)


rng = np.random.default_rng(303)
tam = 0; kayit = []
for r in range(KURAL):
    while True:
        kume = set(int(x) for x in np.flatnonzero(rng.random(16) < 0.5))
        ytr = etiket(tr, kume)
        if kume and 0.2 < ytr.mean() < 0.8:
            break
    yte = etiket(te, kume)
    p, pred, info = en_iyi_baslangic(Xtr, Mtr, ytr, tohum=1000 + r, baslangic=32)
    a = dogruluk(pred, p, Xte, Mte, yte)
    tam += a == 1.0
    kayit.append({"kume": sorted(kume), "egitim": info["egitim_dogrulugu"], "sinama": a})
    print(r, sorted(kume), info["egitim_dogrulugu"], a, flush=True)

yaz("faz2_ongoru3_ikili" + ("_kucuk" if KUCUK else ""), {
    "kural": KURAL, "tam_bulunan": int(tam), "kayit": kayit,
    "karar": karar(tam, lambda v: v >= 95, lambda v: v < 80) if not KUCUK else "duman testi",
})
