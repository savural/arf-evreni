"""Hızlı duman testi: Arf ağı küçük çizimlerden öğrenip büyük çizimlerde uygular."""
import numpy as np

from arfnet.cizim import cizimler
from arfnet.gauss import arf
from arfnet.model import arf_kural, dogruluk, en_iyi_baslangic, paketle


def test_kucukten_buyuge():
    tr = cizimler(1, 280, 3, 6)
    te = cizimler(2, 500, 20, 40)
    Xtr, Mtr = paketle(tr); ytr = np.array([arf(g) for g in tr])
    Xte, Mte = paketle(te); yte = np.array([arf(g) for g in te])
    p, pred, info = en_iyi_baslangic(Xtr, Mtr, ytr, tohum=0, baslangic=16)
    assert info["egitim_dogrulugu"] == 1.0
    assert dogruluk(pred, p, Xte, Mte, yte) == 1.0
    sayilan = {k for k, v in arf_kural(p).items() if v}
    # Polyak-Viro türü: iç içe, a'ya alttan, b'ye üstten (işaret bitinden bağımsız)
    assert sayilan == {(1, 0, 1, 0), (1, 0, 1, 1)}
