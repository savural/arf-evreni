"""Makale deneylerinin ortak verisi: KnotInfo ve rastgele örgüler, girdiler, etiketler.

14 çaprazlamalı mühürlü sınama kümesi burada hiç kullanılmaz.
"""
from __future__ import annotations

import ast

import numpy as np

UZ = 22      # en uzun örgü sözcüğü (KnotInfo: 21)
IPLIK = 13   # KnotInfo'da en çok iplik


def _liste(v):
    v = ast.literal_eval(v) if isinstance(v, str) else v
    return [int(x) for x in (v[0] if isinstance(v[0], (list, tuple)) else v)]


def knotinfo():
    """Arf değeri ve örgü sözcüğü olan 12.965 düğüm."""
    from database_knotinfo import link_list
    K = [k for k in link_list() if k["name"][:1].isdigit() and k["name"] != "0_1"]
    return ([_liste(k["braid_notation"]) for k in K],
            np.array([int(k["arf_invariant"]) for k in K]),
            np.array([int(k["determinant"]) for k in K]),
            np.array([int(k["signature"]) for k in K]))


def doldur(sozcukler):
    W = np.zeros((len(sozcukler), UZ), np.int8)
    for i, w in enumerate(sozcukler):
        W[i, :len(w)] = w
    return W


def gauss(W):
    """Dolu sözcük dizisi -> (gecerli, sira, ust). Toplu hesap.

    sira[i, c] = c. çaprazlamanın (ilk, ikinci) geçiş konumu; ust[i, c] ilk geçiş üstten mi.
    Kapanışı tek bileşenli olmayanlarda gecerli = False.
    """
    n, L = W.shape
    ip = np.abs(W).max(1).astype(int) + 1
    uz = (W != 0).sum(1)
    sira = np.full((n, L, 2), -1, np.int16)
    ust = np.zeros((n, L), bool)
    poz = np.zeros(n, int); t = np.zeros(n, int); tur = np.zeros(n, int)
    acik = np.ones(n, bool)
    r = np.arange(n)
    for _ in range(int(ip.max())):
        for c in range(L):
            g = W[:, c].astype(int); a = np.abs(g) - 1
            sol = acik & (g != 0) & (poz == a); sag = acik & (g != 0) & (poz == a + 1)
            gec = sol | sag
            ilk = gec & (sira[:, c, 0] < 0); iki = gec & ~ilk
            u = np.where(sol, g > 0, g < 0)
            sira[r[ilk], c, 0] = t[ilk]; ust[r[ilk], c] = u[ilk]
            sira[r[iki], c, 1] = t[iki]
            poz = poz + sol.astype(int) - sag.astype(int)
            t += gec
        tur += acik
        acik &= poz != 0
    return (~acik) & (tur == ip) & (t == 2 * uz), sira, ust


def ciftler(sira, ust):
    """Sayılan kiriş çiftleri (n, L, L): a önce başlar, iç içe, a alttan, b üstten."""
    a1, a2 = sira[:, :, None, 0], sira[:, :, None, 1]
    b1, b2 = sira[:, None, :, 0], sira[:, None, :, 1]
    return (a1 >= 0) & (b1 >= 0) & (a1 < b1) & (b1 < a2) & (a2 < b2) & ~ust[:, :, None] & ust[:, None, :]


def etiketle(W):
    """(gecerli, sayim, arf). Arf = sayımın paritesi."""
    ok, s, u = gauss(W)
    c = ciftler(s, u).sum((1, 2))
    return ok, c, c % 2


def harf_sayimlari(W):
    g = np.arange(-(IPLIK - 1), IPLIK)
    return (W[:, :, None] == g[g != 0]).sum(1).astype(np.int16)


def rastgele(rng, adet, iplik=(3, 5), uz=(8, 20)):
    """adet tane farklı, tek bileşenli rastgele örgü sözcüğü ve Arf değeri."""
    parca, var = [], set()
    while len(var) < adet:
        m = 200_000
        n = rng.integers(iplik[0], iplik[1] + 1, m); L = rng.integers(uz[0], uz[1] + 1, m)
        W = (rng.integers(0, 1 << 30, (m, UZ)) % (n[:, None] - 1) + 1) * rng.choice([-1, 1], (m, UZ))
        W = np.where(np.arange(UZ) < L[:, None], W, 0).astype(np.int8)
        tam = np.array([np.abs(W) == k for k in range(1, iplik[1])]).any(2).sum(0) == n - 1
        W = W[tam]; W = W[etiketle(W)[0]]
        for w in W:
            b = w.tobytes()
            if b not in var:
                var.add(b); parca.append(w)
                if len(var) == adet:
                    break
    W = np.array(parca)
    return W, etiketle(W)[1]
