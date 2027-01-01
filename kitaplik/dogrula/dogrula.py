# SPDX-License-Identifier: GPL-2.0-or-later
"""Kitaplıktaki sınanabilir iddiaları ve depodaki Arf kuralını bağımsız yoldan dener.

Arf iki yoldan hesaplanır: depodaki çift sayımı (arfnet.gauss) ve SnapPy'nin Seifert
matrisinden determinant mod 8 (Murasugi 1969). Bütün çizimler rastgele üretilir;
mühürlü 14 çaprazlamalı tablo kullanılmaz.
Kullanım: pip install snappy numpy ; python kitaplik/dogrula/dogrula.py [--egri 3]
"""
import argparse
import random
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

import spherogram
from snappy.exterior_to_link.link_projection import LinkProjection
from snappy.exterior_to_link.rational_linear_algebra import QQ, Vector3

from arfnet.gauss import GaussCode, c2, from_braid


def determinant(satirlar):
    M = [[Fraction(int(x)) for x in r] for r in satirlar]
    d = Fraction(1)
    for i in range(len(M)):
        p = next((r for r in range(i, len(M)) if M[r][i]), None)
        if p is None:
            return 0
        if p != i:
            M[i], M[p] = M[p], M[i]
            d = -d
        d *= M[i][i]
        for r in range(i + 1, len(M)):
            f = M[r][i] / M[i][i]
            if f:
                M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return int(d)


def arf_seifert(L):
    V = [[int(x) for x in r] for r in L.seifert_matrix()]
    n = len(V)
    d = abs(determinant([[V[i][j] + V[j][i] for j in range(n)] for i in range(n)]))
    assert d % 2 == 1, "düğümün determinantı tek olmalı"
    return int(d % 8 in (3, 5))


def arf_sayim(g):
    # mod 2 sayımda işaret düşer
    return c2(GaussCode(g.seq, (1,) * g.n)) % 2


def gauss_kodu(L):
    """SnapPy çiziminin PD kodundan Gauss kodu (ilk giriş alttan geçer)."""
    pd = L.PD_code()
    n, gecis = 2 * len(pd), {}
    for c, (a, b, _, d) in enumerate(pd):
        gecis[a] = (c, False)
        gecis[b if (d - b) % n == 1 else d] = (c, True)
    assert len(gecis) == n
    return GaussCode(tuple(gecis[k] for k in sorted(gecis)), (0,) * len(pd))


def orguler(adet):
    while adet:
        n = random.randint(3, 6)
        w = [random.choice([-1, 1]) * random.randint(1, n - 1) for _ in range(random.randint(8, 24))]
        g = from_braid(w, n)
        if g is not None and set(map(abs, w)) == set(range(1, n)):
            adet -= 1
            yield g, spherogram.Link(braid_closure=w)


def cizimler(adet):
    while adet:
        L = spherogram.random_link(random.randint(10, 40), num_components=1)
        if len(L.link_components) == 1 and len(L.crossings) >= 3:
            adet -= 1
            yield gauss_kodu(L), L


def egriler(adet, kenar=30):
    for _ in range(adet):
        P = [Vector3([QQ(random.randint(-10**4, 10**4)) / 10**4 for _ in range(3)]) for _ in range(kenar)]
        L = LinkProjection([P]).link()
        yield gauss_kodu(L), L


def kuadratik(m):
    """2m değişkenli bütün formlar: (Arf 0 adedi, Arf 1 adedi, çoğunluk hep Arf mı)."""
    X = list(product((0, 1), repeat=2 * m))
    adet, cogunluk = [0, 0], True
    for t in X:
        arf = sum(t[2 * i] * t[2 * i + 1] for i in range(m)) % 2
        birler = sum((sum(x[2 * i] * x[2 * i + 1] for i in range(m))
                      + sum(p * q for p, q in zip(t, x))) % 2 for x in X)
        adet[arf] += 1
        cogunluk &= (birler > len(X) // 2) == bool(arf)
    return adet[0], adet[1], cogunluk


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--egri", type=int, default=3, help="30 kenarlı eğri sayısı (yavaş, eğri başına birkaç saniye)")
    a = ap.parse_args()
    random.seed(1)
    tamam = True
    for ad, kume in (("rastgele örgü", orguler(300)), ("rastgele çizim", cizimler(200)),
                     ("30 kenarlı eğri", egriler(a.egri))):
        sonuc = [(arf_sayim(g), arf_seifert(L)) for g, L in kume]
        uyan = sum(x == y for x, y in sonuc)
        tamam &= uyan == len(sonuc)
        print(f"{ad}: {uyan}/{len(sonuc)} uyuştu (Arf = 1 olan {sum(x for x, _ in sonuc)})")
    for m in (1, 2, 3):
        s = kuadratik(m)
        tamam &= s == (2**(m - 1) * (2**m + 1), 2**(m - 1) * (2**m - 1), True)
        print(f"kuadratik form, {2 * m} değişken: Arf 0 / 1 = {s[0]} / {s[1]}, çoğunluk = Arf: {s[2]}")
    sys.exit(0 if tamam else "UYUŞMAZLIK VAR")
