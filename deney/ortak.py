"""Deneylerin ortak parçaları: sınama kümesi, karar kuralı, sonuç yazımı."""
from __future__ import annotations

import hashlib
import json
import platform
import time
from pathlib import Path

import numpy as np

from arfnet.gauss import arf, from_dt

KOK = Path(__file__).resolve().parent.parent
SINAMA_14 = KOK / "veri" / "uretilen" / "sinama_14.txt"
SINAMA_14_SHA256 = "a970bc9d6023ee0f994538b5a055ba64f090c323414ad09c1fdb8280e070ed36"


def sinama_14():
    """Dondurulmuş 14 çaprazlamalı sınama kümesi. Özet tutmazsa durur."""
    b = SINAMA_14.read_bytes()
    h = hashlib.sha256(b).hexdigest()
    if h != SINAMA_14_SHA256:
        raise SystemExit(f"sinama_14.txt değişmiş: {h}")
    gs = [from_dt([int(x) for x in line.split("\t")[1].split(",")])
          for line in b.decode().splitlines()]
    return gs, np.array([arf(g) for g in gs])


def karar(deger: float, dogrulanir, curur) -> str:
    """HIPOTEZ.md'deki üç sonuçlu kural: doğrulandı / çürüdü / belirsiz."""
    if dogrulanir(deger):
        return "dogrulandi"
    if curur(deger):
        return "curudu"
    return "belirsiz"


def yaz(ad: str, veri: dict):
    out = KOK / "sonuclar" / f"{ad}.json"
    out.parent.mkdir(exist_ok=True)
    veri = {"deney": ad, "zaman": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "python": platform.python_version(), **veri}
    out.write_text(json.dumps(veri, ensure_ascii=False, indent=2))
    print(json.dumps(veri, ensure_ascii=False, indent=2))
