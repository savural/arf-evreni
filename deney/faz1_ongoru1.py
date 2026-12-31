"""Öngörü 1 (az örnek).

En çok 100 düğümle eğitilen Arf ağı, 14 çaprazlamalı 46.972 düğümde en az %99 doğruluk
verirse doğrulanır, %90'ın altında kalırsa çürür. 10 yeni tohumun ortancası ölçülür.
Eğitim düğümleri KnotInfo'nun en küçük düğümleridir (pilotla aynı): 14 = 7 çaprazlamaya
kadar, 35 = 8'e kadar, 84 = 9'a kadar bütün düğümler; 100 = bunlara ek olarak tohumla
seçilen 16 tane 10 çaprazlamalı düğüm. Tohum ayrıca başlangıç ağırlıklarını belirler.
Model seçimi yalnız eğitim verisine bakar.

Kullanım:
  python deney/faz1_ongoru1.py            # asıl koşu (Faz 1)
  python deney/faz1_ongoru1.py --kucuk    # duman testi: 14 çaprazlamaya dokunmaz
"""
import sys

import numpy as np

from arfnet.gauss import arf
from arfnet.knotinfo import dugumler
from arfnet.model import dogruluk, en_iyi_baslangic, paketle
from ortak import karar, sinama_14, yaz

KUCUK = "--kucuk" in sys.argv
TOHUMLAR = [101, 102, 103, 104, 105, 106, 107, 108, 109, 110]
BOYLAR = [14, 35, 84, 100]

tablo = dugumler()
if KUCUK:
    TOHUMLAR, BOYLAR = TOHUMLAR[:2], [35]
    havuz = [d for d in tablo if d.caprazlama <= 12]
    test = [d.dt for d in tablo if d.caprazlama == 13][:3000]
    yte = np.array([arf(g) for g in test])
else:
    havuz = tablo
    test, yte = sinama_14()
Xte, Mte = paketle(test)


def kucukler(n, rng):
    """En küçük n düğüm; son çaprazlama düzeyi taşarsa o düzeyden tohumla seçilir."""
    sirali = sorted(havuz, key=lambda d: d.caprazlama)
    sinir = sirali[n - 1].caprazlama
    alt = [d for d in sirali if d.caprazlama < sinir]
    ust = [d for d in sirali if d.caprazlama == sinir]
    ek = [ust[i] for i in rng.choice(len(ust), n - len(alt), replace=False)]
    return alt + ek

sonuc = {}
for n in BOYLAR:
    acc = []
    for t in TOHUMLAR:
        rng = np.random.default_rng(t)
        sec = kucukler(n, rng)
        tr = [d.dt for d in sec]  # DT gösterimi: eğitim ve sınama aynı biçimde
        X, M = paketle(tr); y = np.array([d.arf for d in sec])
        p, pred, info = en_iyi_baslangic(X, M, y, tohum=t)
        acc.append(dogruluk(pred, p, Xte, Mte, yte))
        print(n, t, info, acc[-1], flush=True)
    sonuc[n] = {"dogruluklar": acc, "ortanca": float(np.median(acc))}

o = sonuc[max(BOYLAR)]["ortanca"]
yaz("faz1_ongoru1" + ("_kucuk" if KUCUK else ""), {
    "sonuc": sonuc,
    "karar": karar(o, lambda v: v >= 0.99, lambda v: v < 0.90),
})
