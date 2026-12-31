"""Öngörü 2 (fark).

Arf ağıyla aynı girdiyi (çift başına 4 bit) alan üç standart ağ 100.000 rastgele çizimle
eğitilir: toplayıp sıradan çıkıştan geçiren ağ (DeepSets), çift türü sayımlarını alan tam
bağlı ağ ve öz-dikkat ağı. Sınama 14 çaprazlamalı 46.972 düğüm.
Hiçbiri %60'ı geçmezse doğrulanır, biri %75'i geçerse çürür.
Not: Jaretzki 2023'ün çizge transformeri farklı bir girdi kullanır; o karşılaştırma ayrı
yürütülür ve bu öngörünün eşiğini değiştirmez.

Kullanım: python deney/faz1_ongoru2.py [--kucuk]
"""
import sys

import numpy as np

from arfnet.cizim import cizimler
from arfnet.gauss import arf
from arfnet.model import dogruluk, egit, paketle
from ortak import karar, sinama_14, yaz

KUCUK = "--kucuk" in sys.argv
N = 2000 if KUCUK else 100_000
ADIM = 300 if KUCUK else 20_000

tr = cizimler(201, N, 6, 20)
X, M = paketle(tr); y = np.array([arf(g) for g in tr])
if KUCUK:
    te = cizimler(202, 2000, 14, 14)
    yte = np.array([arf(g) for g in te])
else:
    te, yte = sinama_14()
Xte, Mte = paketle(te)

sonuc = {}
for ad in ["deepsets", "histogram", "dikkat"]:
    p, pred, _ = egit(ad, X, M, y, seed=203, adim=ADIM, lr=1e-3, yigin=512)
    sonuc[ad] = {"egitim": dogruluk(pred, p, X, M, y), "sinama": dogruluk(pred, p, Xte, Mte, yte)}
    print(ad, sonuc[ad], flush=True)

enb = max(v["sinama"] for v in sonuc.values())
yaz("faz1_ongoru2" + ("_kucuk" if KUCUK else ""), {
    "egitim_ornegi": N, "sonuc": sonuc, "en_yuksek": enb,
    "karar": karar(enb, lambda v: v <= 0.60, lambda v: v > 0.75),
})
