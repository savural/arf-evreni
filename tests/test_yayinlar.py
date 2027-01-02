"""Yayın veritabanı sağlam mı, ve kuantum dünyasının etiketlerini üretecek formül doğru mu?"""
import importlib.util
import itertools
import random
from fractions import Fraction
from pathlib import Path

import pytest

YOL = Path(__file__).resolve().parents[1] / "kitaplik" / "yayinlar" / "ara.py"
spec = importlib.util.spec_from_file_location("ara", YOL)
ara = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ara)


def test_veritabani_ve_sayfalar():
    kayitlar, dunyalar = ara.yukle()
    assert ara.denetle(kayitlar, dunyalar) == []
    for slug in dunyalar:
        assert ara.ara(kayitlar, dunya=slug), slug
        assert (YOL.parent / f"{slug}.md").read_text(encoding="utf-8") == ara.sayfa(slug, kayitlar, dunyalar)


def test_denetim_yineleneni_yakalar():
    kayitlar, dunyalar = ara.yukle()
    kopya = {**kayitlar[0], "id": "baska-ad", "baslik": "Başka başlık"}
    assert ara.denetle([*kayitlar, kopya], dunyalar)


def test_arama_aksana_takilmaz():
    kayitlar, _ = ara.yukle()
    assert ara.ara(kayitlar, ["EŞLİK"]) == ara.ara(kayitlar, ["eslik"]) != []


def determinant(m):
    m, d = [[Fraction(x) for x in satir] for satir in m], Fraction(1)
    for i in range(len(m)):
        p = next((r for r in range(i, len(m)) if m[r][i]), None)
        if p is None:
            return 0
        if p != i:
            m[i], m[p], d = m[p], m[i], -d
        d *= m[i][i]
        for r in range(i + 1, len(m)):
            f = m[r][i] / m[i][i]
            m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    return int(d)


@pytest.mark.parametrize("n, adet", [(2, None), (4, None), (6, 60), (8, 20)])
def test_raza_iki_determinant_formulu(n, adet):
    """Raza ve ark. 2023, Teorem 7: |A| tekse Arf = (|B| - (-1)^(n/2)|A|)/4 mod 2."""
    ciftler = list(itertools.combinations(range(n), 2))
    rng = random.Random(1)
    cizgeler = (
        itertools.product((0, 1), repeat=len(ciftler)) if adet is None
        else ([rng.randint(0, 1) for _ in ciftler] for _ in range(adet))
    )
    sinanan = 0
    for bitler in cizgeler:
        kenarlar = [c for c, b in zip(ciftler, bitler) if b]
        a, b = ([[0] * n for _ in range(n)] for _ in range(2))
        for i, j in kenarlar:
            a[i][j] = a[j][i] = b[i][j] = 1
            b[j][i] = -1
        det_a = determinant(a)
        if det_a % 2 == 0:
            continue
        toplam = sum((-1) ** sum(x >> i & x >> j & 1 for i, j in kenarlar) for x in range(2**n))
        assert abs(toplam) == 2 ** (n // 2)
        fark = determinant(b) - (-1) ** (n // 2) * det_a
        assert fark % 4 == 0 and (fark // 4) % 2 == (toplam < 0)
        sinanan += 1
    assert sinanan
