"""Rastgele kapalı çokgende tek iplik geçişi ve Arf. Yalnız numpy kullanır."""
from __future__ import annotations

import numpy as np

KOK = 20270102
ESIK = 0.1          # geçiş için en büyük iplik aralığı (kenar boyu cinsinden)
BLOK = 100          # bir bloktaki molekül sayısı
MODEL_NO = {"gauss": 0, "eskenar": 1}


def gauss_cokgen(n, rng):
    k = rng.normal(size=(n, 3)) / np.sqrt(3.0)
    k -= k.mean(axis=0)
    return np.cumsum(k, axis=0)


def eskenar_cokgen(n, rng, parti=2048):
    """Eş kenarlı kapalı çokgen: köşegen boyları ret yöntemiyle, açılar düzgün."""
    while True:
        # d[0]=|v1-v0|=1, d[i+1]=d[i]+s; son köşegen ile son kenar üçgen kapatmalı
        d = np.ones((parti, 1))
        for bas in range(0, n - 3, 16):
            adim = rng.uniform(-1, 1, size=(len(d), min(16, n - 3 - bas)))
            yeni = d[:, -1:] + np.cumsum(adim, axis=1)
            onceki = np.concatenate([d[:, -1:], yeni[:, :-1]], axis=1)
            uygun = ((yeni >= 0) & (yeni + onceki >= 1)).all(axis=1)
            d = np.concatenate([d, yeni], axis=1)[uygun]
            if not len(d):
                break
        if len(d):
            d = d[d[:, -1] <= 2]
        if len(d):
            d = d[0]
            break
    d = np.append(d, 1.0)  # |v_{n-1}-v0|
    kose = np.zeros((n, 3))
    u = np.array([1.0, 0, 0])            # v_i yönü
    w = np.array([0, 1.0, 0])            # üçgen düzleminde u'ya dik
    kose[1] = u
    for i in range(1, n - 1):
        a, b = d[i - 1], d[i]
        c = np.clip((a * a + b * b - 1) / (2 * a * b), -1, 1)
        s = np.sqrt(1 - c * c)
        kose[i + 1] = b * (c * u + s * w)
        yu = c * u + s * w
        yw = -s * u + c * w
        dik = np.cross(yu, yw)
        aci = rng.uniform(0, 2 * np.pi)
        u = yu / np.linalg.norm(yu)
        w = np.cos(aci) * yw + np.sin(aci) * dik
        w -= (w @ u) * u
        w /= np.linalg.norm(w)
    return kose


def _komsu_degil(n):
    i, j = np.triu_indices(n, 2)
    tut = ~((i == 0) & (j == n - 1))
    return i[tut], j[tut]


def yakin_ciftler(p, esik=ESIK):
    """En yakın noktaları iki kenarın da içinde kalan, aralığı esik'ten küçük çiftler.

    Aralık iki doğrunun ortak dikmesidir. Dönen: (i, j, birim dikme).
    """
    n = len(p)
    i, j = _komsu_degil(n)
    e = np.roll(p, -1, axis=0) - p
    # ucuz ön eleme: orta noktalar uzaksa kenarlar değemez
    orta = p + e / 2
    boy = np.sqrt((e * e).sum(1))
    f = orta[i] - orta[j]
    yakin = (f * f).sum(1) <= (esik + (boy[i] + boy[j]) / 2) ** 2
    i, j = i[yakin], j[yakin]
    u, v, w = e[i], e[j], p[i] - p[j]
    dik = np.cross(u, v)
    a, b, c = (u * u).sum(1), (u * v).sum(1), (v * v).sum(1)
    d, g = (u * w).sum(1), (v * w).sum(1)
    pay = a * c - b * b
    with np.errstate(divide="ignore", invalid="ignore"):
        s = (b * g - c * d) / pay
        t = (a * g - b * d) / pay
        r = np.sqrt((dik * dik).sum(1))
        uz = np.abs((w * dik).sum(1)) / r
    tut = (s > 0) & (s < 1) & (t > 0) & (t < 1) & (uz < esik)
    return i[tut], j[tut], dik[tut] / r[tut, None]


def dondur(p, z):
    """Noktaları, z birim vektörü üçüncü eksen olacak biçimde yazar."""
    t = np.eye(3)[np.argmin(np.abs(z))]
    x = np.cross(t, z)
    x /= np.linalg.norm(x)
    return p @ np.stack([x, np.cross(z, x), z], axis=1)


def caprazlamalar(p):
    """xy izdüşümündeki çaprazlamalar: (i, j, p1, p2, ilk_ust), i<j kenarlar.

    p1, p2 düğüm boyunca konumlar; ilk_ust, ilk varışta ipin üstte olup olmadığı.
    """
    n = len(p)
    i, j = _komsu_degil(n)
    q = np.roll(p, -1, axis=0)
    e = q - p
    ust, alt = np.maximum(p, q), np.minimum(p, q)
    kutu = ((ust[i, 0] >= alt[j, 0]) & (ust[j, 0] >= alt[i, 0])
            & (ust[i, 1] >= alt[j, 1]) & (ust[j, 1] >= alt[i, 1]))
    i, j = i[kutu], j[kutu]
    u, v, w = e[i], e[j], p[j] - p[i]
    pay = u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]
    with np.errstate(divide="ignore", invalid="ignore"):
        s = (w[:, 0] * v[:, 1] - w[:, 1] * v[:, 0]) / pay
        t = (w[:, 0] * u[:, 1] - w[:, 1] * u[:, 0]) / pay
    k = (s > 0) & (s < 1) & (t > 0) & (t < 1)
    i, j, s, t = i[k], j[k], s[k], t[k]
    ilk_ust = p[i, 2] + s * e[i, 2] > p[j, 2] + t * e[j, 2]
    return i, j, i + s, j + t, ilk_ust


def arf(p1, p2, ilk_ust):
    """Polyak-Viro: iç içe, a'ya alttan b'ye üstten varılan çift sayısının paritesi."""
    a1, a2 = p1[~ilk_ust], p2[~ilk_ust]
    b1, b2 = p1[ilk_ust], p2[ilk_ust]
    ic = (a1[:, None] < b1) & (b1 < a2[:, None]) & (a2[:, None] < b2)
    return int(np.count_nonzero(ic) & 1)


def degisir(p1, p2, ilk_ust, c):
    """c çaprazlaması değişince Arf değişir mi: düzleştirilmiş halkaların lk'sı tek mi."""
    x, y = p1[c], p2[c]
    icte1, icte2 = (p1 > x) & (p1 < y), (p2 > x) & (p2 < y)
    karma = icte1 != icte2
    karma[c] = False
    ic_ustte = np.where(icte1, ilk_ust, ~ilk_ust)
    return int(np.count_nonzero(karma & ic_ustte) & 1)


def _sonra(p1, p2, ilk_ust, c):
    u = ilk_ust.copy()
    u[c] = ~u[c]
    return arf(p1, p2, u)


def blok_kos(model, n, k, kok=KOK, molekul=BLOK):
    """Bir bloğu koşar. Sonuç yalnız (kok, model, n, k) değerlerine bağlıdır.

    yakin / rastgele: {"<log2 s>|<başlangıç Arf>": [geçiş sayısı, Arf değişen]}
    """
    rng = np.random.default_rng(np.random.SeedSequence([kok, MODEL_NO[model], n, k]))
    uret = gauss_cokgen if model == "gauss" else eskenar_cokgen
    sonuc = {"yakin": {}, "rastgele": {}, "temassiz": 0, "caprazsiz": 0, "uyumsuz": 0}

    def ekle(tur, i, j, a0, d):
        s = min(j - i, n - (j - i))
        h = sonuc[tur].setdefault(f"{int(s).bit_length() - 1}|{a0}", [0, 0])
        h[0] += 1
        h[1] += d

    for m in range(molekul):
        p = uret(n, rng)
        secim = rng.random(2)
        i, j, p1, p2, u = caprazlamalar(p)
        a0 = arf(p1, p2, u)
        if len(i):
            c = int(secim[0] * len(i))
            d = degisir(p1, p2, u, c)
            ekle("rastgele", int(i[c]), int(j[c]), a0, d)
            if m == 0 and _sonra(p1, p2, u, c) != a0 ^ d:
                sonuc["uyumsuz"] += 1
        else:
            sonuc["caprazsiz"] += 1
        yi, yj, yz = yakin_ciftler(p)
        if not len(yi):
            sonuc["temassiz"] += 1
            continue
        c = int(secim[1] * len(yi))
        i, j, p1, p2, u = caprazlamalar(dondur(p, yz[c]))
        yer = np.flatnonzero((i == yi[c]) & (j == yj[c]))
        if len(yer) != 1:
            sonuc["uyumsuz"] += 1
            continue
        d = degisir(p1, p2, u, yer[0])
        ekle("yakin", int(yi[c]), int(yj[c]), a0, d)
        if m == 0 and (arf(p1, p2, u) != a0 or _sonra(p1, p2, u, yer[0]) != a0 ^ d):
            sonuc["uyumsuz"] += 1
    return sonuc
