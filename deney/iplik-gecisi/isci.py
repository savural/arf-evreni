#!/usr/bin/env python3
"""Deney işçisi: durdurulabilir, kaldığı yerden sürer, iki makinede birleşir.

  isci.py calis --ad A            blokları sırayla koşar (ikinci makinede --ad B --tersten)
  isci.py durum                   yalnız ilerleme; oranları göstermez
  isci.py birlestir A.jsonl B.jsonl   aynı bloğu iki kez saymadan birleştirir
  isci.py hukum                   bütün bloklar bitince öngörüleri değerlendirir
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import signal
import subprocess
import sys
import time
from pathlib import Path

for _d in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_d, "1")

import cekirdek  # noqa: E402

BURASI = Path(__file__).resolve().parent
PLAN = [("gauss", n) for n in (64, 128, 256, 512, 1024, 2048)] + [
    ("eskenar", n) for n in (64, 128, 256)]
BLOK_SAYISI = 1000
Z99 = 2.5758293035489004


def surum():
    """Çekirdek ile hipotezin özeti: farklı sürümlerin sonuçları karışmasın."""
    h = hashlib.sha256()
    for ad in ("cekirdek.py", "HIPOTEZ.md"):
        h.update((BURASI / ad).read_bytes())
    return h.hexdigest()[:16]


def donuk_mu():
    for satir in (BURASI / "DONDURMA.sha256").read_text().splitlines():
        ozet, ad = satir.split()
        if hashlib.sha256((BURASI / ad).read_bytes()).hexdigest() != ozet:
            return False
    return True


def butun_isler(blok_sayisi=BLOK_SAYISI):
    """Bloklar boylar arasında dönüşümlü: yarıda kalsa bile her boy eşit ilerler."""
    return [(m, n, k) for k in range(blok_sayisi) for m, n in PLAN]


def oku(yol, onar=False):
    """Kayıtları okur. Elektrik kesintisinde yarım kalan son satır atılır."""
    if not yol.exists():
        return []
    ham = yol.read_bytes()
    saglam = ham[: ham.rfind(b"\n") + 1]
    if onar and len(saglam) != len(ham):
        with open(yol, "r+b") as f:
            f.truncate(len(saglam))
    return [json.loads(s) for s in saglam.splitlines()]


def anahtar(r):
    return (r["model"], r["n"], r["k"])


def topla(yollar):
    """Dosyaları birleştirir. Dönen: ({iş: kayıt}, aynı blok sayısı, farklı çıkanlar)."""
    hepsi, ayni, farkli = {}, 0, []
    for yol in sorted(yollar, key=lambda y: y.name):
        for r in oku(yol):
            a = anahtar(r)
            if a not in hepsi:
                hepsi[a] = r
                continue
            ayni += 1
            if hepsi[a]["sonuc"] != r["sonuc"]:
                farkli.append(a)
    surumler = {(r["surum"], r["kok"]) for r in hepsi.values()}
    if len(surumler) > 1:
        sys.exit("Farklı sürüm ya da kökle üretilmiş kayıtlar karışmış; birleştirilmedi.")
    return hepsi, ayni, farkli


def bekleme_nedeni(a):
    """Makine başka işle meşgulse, ısındıysa, belleği azaldıysa ya da pildeyse neden."""
    if a.en_cok_yuk and os.getloadavg()[0] > a.en_cok_yuk:
        return "yük yüksek"
    try:
        for s in open("/proc/meminfo"):
            if s.startswith("MemAvailable") and int(s.split()[1]) < a.en_az_bellek_mb * 1024:
                return "boş bellek az"
    except OSError:
        pass
    for t in Path("/sys/class/thermal").glob("thermal_zone*/temp"):
        try:
            if int(t.read_text()) > a.en_cok_isi * 1000:
                return "ısı yüksek"
        except (OSError, ValueError):
            pass
    if platform.system() == "Darwin":
        c = subprocess.run(["pmset", "-g", "batt"], capture_output=True, text=True).stdout
        if "Battery Power" in c:
            return "pilde çalışıyor"
    return None


def calis(a):
    import fcntl

    if not donuk_mu():
        sys.exit("Dondurulmuş dosyalar değişmiş; işçi başlamadı.")
    a.veri.mkdir(parents=True, exist_ok=True)
    yol = a.veri / f"{a.ad}.jsonl"
    kilit = open(a.veri / f"{a.ad}.kilit", "w")
    try:
        fcntl.flock(kilit, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit("Bu adla çalışan bir işçi zaten var.")
    os.nice(19)
    dur = []
    for s in (signal.SIGTERM, signal.SIGINT):
        signal.signal(s, lambda *_: dur.append(1))

    def uyu(sn):
        bitis = time.monotonic() + sn
        while not dur and time.monotonic() < bitis:
            time.sleep(min(0.5, max(0.0, bitis - time.monotonic())))

    oku(yol, onar=True)
    biten = set(topla(a.veri.glob("*.jsonl"))[0])
    isler = [i for i in butun_isler(a.blok_sayisi) if i not in biten]
    if a.tersten:
        isler.reverse()
    print(f"{len(isler)} blok kaldı.", flush=True)
    s, onceki, yapilan = surum(), None, 0
    with open(yol, "ab") as f:
        for model, n, k in isler:
            while not dur and (neden := bekleme_nedeni(a)):
                if neden != onceki:
                    print(f"Bekliyor: {neden}", flush=True)
                    onceki = neden
                uyu(60)
            if dur or (a.en_cok_blok and yapilan >= a.en_cok_blok):
                break
            onceki = None
            t = time.monotonic()
            sonuc = cekirdek.blok_kos(model, n, k, kok=a.kok)
            kayit = {"surum": s, "kok": a.kok, "model": model, "n": n, "k": k, "sonuc": sonuc}
            f.write((json.dumps(kayit, sort_keys=True) + "\n").encode())
            f.flush()
            os.fsync(f.fileno())
            yapilan += 1
            uyu((time.monotonic() - t) * (1 / a.pay - 1))
    print("Durduruldu; aynı komutla kaldığı yerden sürer." if dur
          else f"{yapilan} blok bitti.", flush=True)


def durum(a):
    hepsi, ayni, farkli = topla(a.veri.glob("*.jsonl"))
    for m, n in PLAN:
        b = sum(1 for x in hepsi if x[:2] == (m, n))
        print(f"{m:8} n={n:<5} {b}/{a.blok_sayisi} blok")
    top = len(PLAN) * a.blok_sayisi
    u = sum(r["sonuc"]["uyumsuz"] for r in hepsi.values())
    print(f"Toplam %{100 * len(hepsi) / top:.1f}; iki kez koşulan {ayni}, "
          f"farklı çıkan {len(farkli)}, sağlama uyuşmazlığı {u}")


def birlestir(a):
    hepsi, ayni, farkli = topla(a.dosyalar)
    gecici = a.cikti.with_suffix(".gecici")
    with open(gecici, "w") as f:
        for x in sorted(hepsi):
            f.write(json.dumps(hepsi[x], sort_keys=True) + "\n")
    os.replace(gecici, a.cikti)
    print(f"{len(hepsi)} ayrı blok; {ayni} tekrar atıldı, {len(farkli)} tekrarda sonuç farklı.")


def wilson(x, n):
    if not n:
        return (0.0, 1.0)
    p, z = x / n, Z99
    orta = (p + z * z / (2 * n)) / (1 + z * z / n)
    yari = z / (1 + z * z / n) * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (orta - yari, orta + yari)


def fark(x1, n1, x2, n2):
    if not n1 or not n2:
        return (-1.0, 1.0)
    p, q = x1 / n1, x2 / n2
    y = Z99 * math.sqrt(p * (1 - p) / n1 + q * (1 - q) / n2)
    return (p - q - y, p - q + y)


def say(hepsi, model, n, tur, en_az_s=0, arf0=None):
    g = d = 0
    for x, r in hepsi.items():
        if x[:2] != (model, n):
            continue
        for anah, (c, e) in r["sonuc"][tur].items():
            b, a0 = map(int, anah.split("|"))
            if 2 ** b >= en_az_s and (arf0 is None or a0 == arf0):
                g, d = g + c, d + e
    return d, g


def _karar(ar, destek, curuk):
    return "desteklendi" if destek(*ar) else "çürüdü" if curuk(*ar) else "belirsiz"


def hukum_ver(hepsi):
    buyuk, yarim = 2048, 1024
    y, yy = say(hepsi, "gauss", buyuk, "yakin"), say(hepsi, "gauss", yarim, "yakin")
    u = say(hepsi, "gauss", buyuk, "yakin", en_az_s=buyuk // 4)
    r = say(hepsi, "gauss", buyuk, "rastgele")
    a1, a2, a3, a4 = wilson(*y), fark(*y, *yy), wilson(*u), fark(*r, *y)
    ongoru = {
        "1": [a1, _karar(a1, lambda a, b: b < .40, lambda a, b: a > .40)],
        "2": [a2, _karar(a2, lambda a, b: b < .02, lambda a, b: a > .02)],
        "3": [a3, _karar(a3, lambda a, b: a >= .45 and b <= .55,
                         lambda a, b: b < .45 or a > .55)],
        "4": [a4, _karar(a4, lambda a, b: a > .10, lambda a, b: b < .10)],
    }
    tablo = []
    for m, n in PLAN:
        s = {"model": m, "n": n}
        for tur in ("yakin", "rastgele"):
            for ad, k in (("", {}), ("_uzun", {"en_az_s": n // 4}),
                          ("_arf0", {"arf0": 0}), ("_arf1", {"arf0": 1})):
                d, g = say(hepsi, m, n, tur, **k)
                s[tur + ad] = {"degisen": d, "gecis": g, "oran": d / g if g else None,
                               "aralik99": wilson(d, g)}
        s["temassiz"] = sum(v["sonuc"]["temassiz"] for x, v in hepsi.items() if x[:2] == (m, n))
        tablo.append(s)
    return {"ongoru": ongoru, "tablo": tablo}


def hukum(a):
    if not donuk_mu():
        sys.exit("Dondurulmuş dosyalar değişmiş; hüküm verilmez.")
    hepsi, _, farkli = topla(a.veri.glob("*.jsonl"))
    if not a.deneme:
        if any(r["kok"] != cekirdek.KOK for r in hepsi.values()):
            sys.exit("Deneme kökünün kayıtlarından hüküm çıkarılmaz.")
        eksik = set(butun_isler()) - set(hepsi)
        if eksik:
            sys.exit(f"{len(eksik)} blok eksik; hüküm yalnız hepsi bitince verilir.")
        if any(r["sonuc"]["uyumsuz"] for r in hepsi.values()):
            sys.exit("Sağlama uyuşmazlığı var; hüküm verilmez, nedeni araştırılmalı.")
    s = hukum_ver(hepsi)
    s["farkli_tekrar"] = len(farkli)
    if a.deneme:
        s["uyari"] = "DENEME: hüküm değildir"
    print(json.dumps(s, ensure_ascii=False, indent=1))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    alt = p.add_subparsers(required=True)

    def komut(ad, islev):
        k = alt.add_parser(ad)
        k.set_defaults(islev=islev)
        k.add_argument("--veri", type=Path, default=BURASI / "veri")
        k.add_argument("--blok-sayisi", type=int, default=BLOK_SAYISI, help="yalnız deneme için")
        return k

    c = komut("calis", calis)
    c.add_argument("--ad", required=True, help="makine etiketi, örneğin A; gerçek adını yazmayın")
    c.add_argument("--tersten", action="store_true", help="ikinci makine sondan başlar")
    c.add_argument("--pay", type=float, default=0.5, help="çalışma süresinin payı (0-1]")
    c.add_argument("--en-cok-yuk", type=float, default=0, help="yük bunu aşarsa bekle (0: bakma)")
    c.add_argument("--en-az-bellek-mb", type=int, default=2048)
    c.add_argument("--en-cok-isi", type=int, default=80)
    c.add_argument("--en-cok-blok", type=int, default=0, help="bu kadar bloktan sonra çık")
    c.add_argument("--kok", type=int, default=cekirdek.KOK, help="deneme için 1")
    komut("durum", durum)
    h = komut("hukum", hukum)
    h.add_argument("--deneme", action="store_true")
    b = komut("birlestir", birlestir)
    b.add_argument("dosyalar", type=Path, nargs="+")
    b.add_argument("--cikti", type=Path, default=Path("birlesik.jsonl"))
    a = p.parse_args(argv)
    if hasattr(a, "pay") and not 0 < a.pay <= 1:
        p.error("--pay 0 ile 1 arasında olmalı")
    a.islev(a)


if __name__ == "__main__":
    main()
