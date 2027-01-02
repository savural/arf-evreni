#!/usr/bin/env python3
"""Yayımlanmış ızgara geçiş tablolarını Arf'a göre yeniden okur (HIPOTEZ.md, Öngörü T).

Veri: Barbensi ve ark. 2020, github.com/agnesedaniele/DNAandGrids (GPL-3.0, buraya
kopyalanmaz). Arf: database_knotinfo paketi.  Kullanım: izgara_tablolari.py <klasör>
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path


def arflar():
    from database_knotinfo import link_list
    out = {"0_1": 0, "other": None}
    for k in link_list():
        if re.fullmatch(r"[3-8]_\d+", k["name"]):
            out[k["name"]] = int(k["arf_invariant"])
            assert out[k["name"]] == int(int(k["determinant"]) % 8 in (3, 5))
    return out


def satirlar(metin):
    for s in metin.splitlines():
        r = [int(x) for x in re.findall(r"\d+", s)]
        if len(r) >= 9 and re.fullmatch(r"[\s\d,&\\\[\]]+", s):
            yield r


def adlar(metin):
    return [a for a in re.findall(r"(\d+_\d+|other)\$?\s*=", metin)]


def oku(klasor):
    """{GN: [rastgele tablo, en sıkı kancalı tablo]} ve düğüm adları."""
    out = {}
    tam = (klasor / "ExactEnumerationGN5-7.txt").read_text()
    ad = ["0_1", "3_1", "4_1", "5_1", "5_2", "6_1", "6_2", "6_3", "other"]
    for p in re.split(r"Gordian Matrix for GN in", tam)[1:]:
        gn = int(re.search(r"\d+", p).group())
        b = re.split(r"HOOKED PASSAGES", p)
        # kancalılar içinde en sıkı olan, geçiş sayısı en az olandır
        t = [list(satirlar(x)) for x in b]
        out[gn] = (ad, t[0], min(t[1:], key=lambda m: sum(map(sum, m))))
    for f in klasor.glob("dataGN*.txt"):
        gn = int(re.search(r"GN(\d+)", f.name).group(1))
        top = None
        for p in f.read_text().split("Grid number =")[1:]:
            ad = adlar(p.split("Total knots")[0])
            s = list(satirlar(p.split("Total knots")[1].split("\n", 1)[1]))
            b = len(ad)
            assert len(s) == b * (gn - 2), (gn, len(s), b)
            toplam = [sum(map(sum, s[i:i + b])) for i in range(0, len(s), b)]
            assert toplam[-1] == min(toplam), "son tablo en sıkı kancalı olmalı"
            iki = [s[:b], s[-b:]]
            top = iki if top is None else [
                [[x + y for x, y in zip(r, q)] for r, q in zip(u, v)] for u, v in zip(top, iki)]
        out[gn] = (ad, *top)
    for gn, (ad, *t) in out.items():
        for m in t:
            assert len(m) == len(ad) and all(len(r) == len(ad) for r in m), gn
    return dict(sorted(out.items()))


def ozet(ad, tablo, arf):
    say = defaultdict(int)
    for i, r in enumerate(tablo):
        for j, x in enumerate(r):
            say[arf[ad[i]], arf[ad[j]]] += x
    top = sum(say.values())
    bilinen = sum(say[a, b] for a in (0, 1) for b in (0, 1))
    deg = say[0, 1] + say[1, 0]
    oran = lambda a: say[a, 1 - a] / (say[a, 0] + say[a, 1]) if say[a, 0] + say[a, 1] else None  # noqa: E731
    return {"gecis": top, "degisen_alt": deg / top, "degisen_ust": (deg + top - bilinen) / top,
            "adli_gecislerde": deg / bilinen, "0->1": oran(0), "1->0": oran(1),
            "adsiz_baslangic": sum(say[None, b] for b in (0, 1, None)) / top}


if __name__ == "__main__":
    arf, sonuc, tutan = arflar(), {}, {}
    for gn, (ad, r, k) in oku(Path(sys.argv[1])).items():
        r, k = ozet(ad, r, arf), ozet(ad, k, arf)
        sonuc[gn] = {"rastgele": r, "kancali": k}
        if r["adsiz_baslangic"] < 0.10:
            farklar = [r["0->1"] - k["0->1"], k["1->0"] - r["1->0"]]
            tutan[gn] = "ters" if min(farklar) < 0 else "eşit" if min(farklar) == 0 else "tuttu"
    d = set(tutan.values())
    karar = "çürüdü" if "ters" in d else "belirsiz" if "eşit" in d else "desteklendi"
    print(json.dumps({"tablolar": sonuc, "ongoru_T": tutan, "karar": karar},
                     ensure_ascii=False, indent=1))
