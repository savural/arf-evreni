import json
import signal
import subprocess
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
import pytest

D = Path(__file__).resolve().parents[1] / "deney" / "iplik-gecisi"
sys.path.insert(0, str(D))
import cekirdek as c  # noqa: E402
import isci  # noqa: E402


def determinant(p1, p2, ust):
    """Boyama matrisinden düğüm determinantı: Arf için bağımsız yol (Murasugi)."""
    m = len(p1)
    if m < 2:
        return 1
    altlar = np.sort(np.where(ust, p2, p1))
    yay = lambda x: int(np.searchsorted(altlar, x, side="right")) % m  # noqa: E731
    M = [[Fraction(0)] * m for _ in range(m)]
    for r in range(m):
        o, a = (p1[r], p2[r]) if ust[r] else (p2[r], p1[r])
        k = int(np.searchsorted(altlar, a))
        M[r][yay(o)] += 2
        M[r][k] -= 1
        M[r][(k + 1) % m] -= 1
    M = [s[:-1] for s in M[:-1]]
    det = Fraction(1)
    for i in range(m - 1):
        q = next((r for r in range(i, m - 1) if M[r][i]), None)
        if q is None:
            return 0
        if q != i:
            M[i], M[q] = M[q], M[i]
        det *= M[i][i]
        for r in range(i + 1, m - 1):
            f = M[r][i] / M[i][i]
            if f:
                M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return abs(int(det))


def yonca():
    t = np.linspace(0, 2 * np.pi, 60, endpoint=False) + 0.01
    return np.stack([np.sin(t) + 2 * np.sin(2 * t), np.cos(t) - 2 * np.cos(2 * t),
                     -np.sin(3 * t)], axis=1)


def test_yonca():
    _, _, p1, p2, u = c.caprazlamalar(yonca())
    assert len(p1) == 3 and c.arf(p1, p2, u) == 1 and determinant(p1, p2, u) == 3
    assert all(c.degisir(p1, p2, u, k) == 1 for k in range(3))  # düğümsüze döner


@pytest.mark.parametrize("uret", [c.gauss_cokgen, c.eskenar_cokgen])
def test_arf_determinantla_ve_her_yonden_ayni(uret):
    rng = np.random.default_rng(7)
    gorulen = set()
    for _ in range(60):
        p = uret(32, rng)
        _, _, p1, p2, u = c.caprazlamalar(p)
        a = c.arf(p1, p2, u)
        gorulen.add(a)
        det = determinant(p1, p2, u)
        assert det % 2 == 1 and a == int(det % 8 in (3, 5))
        z = rng.normal(size=3)
        _, _, q1, q2, v = c.caprazlamalar(c.dondur(p, z / np.linalg.norm(z)))
        assert c.arf(q1, q2, v) == a
        for k in range(len(p1)):
            assert c.degisir(p1, p2, u, k) == a ^ c._sonra(p1, p2, u, k)
    assert gorulen == {0, 1}


def test_gecis_gercekten_ipligi_oteye_gecirir():
    """Yakın çifti uzayda elle geçirip Arf'ı baştan hesaplar; öngörülenle aynı olmalı."""
    rng = np.random.default_rng(3)
    sinanan = degisen = 0
    while sinanan < 60:
        p = c.gauss_cokgen(40, rng)
        i, j, z = c.yakin_ciftler(p, esik=0.02)
        for a, b, zz in zip(i, j, z):
            q = c.dondur(p, zz)
            ci, cj, p1, p2, u = c.caprazlamalar(q)
            k = int(np.flatnonzero((ci == a) & (cj == b))[0])
            s, t = p1[k] - a, p2[k] - b
            x = q[a] + s * (q[a + 1] - q[a])
            y = q[b] + t * (q[(b + 1) % 40] - q[b])
            # a kenarına, geçiş noktasında z boyunca karşıya uzanan küçük bir diken ekle
            e = 1e-4
            yon = (q[a + 1] - q[a]) * e
            tepe = x + np.array([0, 0, 2 * (y[2] - x[2])])
            yeni = np.concatenate([q[: a + 1], [x - yon, tepe - yon, tepe + yon, x + yon],
                                   q[a + 1:]])
            w = rng.normal(size=3)
            # dikenin yolunda başka iplik olmadığını aralığın küçüklüğü neredeyse sağlar
            r = c.caprazlamalar(c.dondur(yeni, w / np.linalg.norm(w)))
            d = c.degisir(p1, p2, u, k)
            assert c.arf(*r[2:]) == c.arf(p1, p2, u) ^ d
            sinanan += 1
            degisen += d
    assert degisen


def test_eskenar_dagilimi():
    rng = np.random.default_rng(5)
    n, kare = 16, []
    for _ in range(3000):
        p = c.eskenar_cokgen(n, rng, parti=256)
        assert np.allclose(np.linalg.norm(np.roll(p, -1, 0) - p, axis=1), 1)
        kare.append([((p[k] - p[0]) ** 2).sum() for k in (4, 8)])
    beklenen = [k * (n - k) / (n - 1) for k in (4, 8)]
    sapma = (np.mean(kare, 0) - beklenen) / (np.std(kare, 0) / np.sqrt(len(kare)))
    assert np.all(np.abs(sapma) < 4)


def kos(veri, *ek):
    return subprocess.run([sys.executable, str(D / "isci.py"), *ek, "--veri", str(veri)],
                          capture_output=True, text=True)


ORTAK = ["--kok", "1", "--pay", "1", "--blok-sayisi", "2", "--en-az-bellek-mb", "0",
         "--en-cok-isi", "999"]


def test_kaldigi_yerden_surer_ve_birlesir(tmp_path, monkeypatch):
    monkeypatch.setattr(isci, "PLAN", [("gauss", 16), ("eskenar", 16)])
    monkeypatch.setattr(isci, "bekleme_nedeni", lambda a: None)
    monkeypatch.setattr(isci.os, "nice", lambda x: 0)
    calis = lambda v, *ek: isci.main(["calis", "--veri", str(v), *ORTAK, *ek])  # noqa: E731
    once = signal.getsignal(signal.SIGINT)
    try:
        calis(tmp_path / "tek", "--ad", "T")
        a, b = tmp_path / "a", tmp_path / "b"
        calis(a, "--ad", "A", "--en-cok-blok", "2")
        ilk = (a / "A.jsonl").read_bytes()
        (a / "A.jsonl").write_bytes(ilk + b'{"yarim": ')        # elektrik kesildi
        calis(a, "--ad", "A", "--en-cok-blok", "1")
        assert (a / "A.jsonl").read_bytes().startswith(ilk)
        calis(b, "--ad", "B", "--tersten", "--en-cok-blok", "2")  # internetsiz ikinci makine
    finally:
        signal.signal(signal.SIGINT, once)
        signal.signal(signal.SIGTERM, signal.SIG_DFL)
    hepsi, ayni, farkli = isci.topla([a / "A.jsonl", b / "B.jsonl"])
    assert (len(hepsi), ayni, farkli) == (4, 1, [])
    tek = isci.topla([tmp_path / "tek" / "T.jsonl"])[0]
    assert {k: v["sonuc"] for k, v in hepsi.items()} == {k: v["sonuc"] for k, v in tek.items()}


def test_durdurma_ve_erken_hukum_yasagi(tmp_path):
    p = subprocess.Popen([sys.executable, str(D / "isci.py"), "calis", "--ad", "A", "--veri",
                          str(tmp_path), *ORTAK, "--blok-sayisi", "50"],
                         stdout=subprocess.PIPE, text=True)
    yol = tmp_path / "A.jsonl"
    for _ in range(200):
        if yol.exists() and yol.read_bytes().count(b"\n") >= 2:
            break
        time.sleep(0.05)
    ikinci = kos(tmp_path, "calis", "--ad", "A", *ORTAK)
    assert ikinci.returncode and "zaten var" in ikinci.stderr
    p.send_signal(signal.SIGTERM)
    assert "kaldığı yerden" in p.communicate(timeout=60)[0]
    for s in yol.read_text().splitlines():
        json.loads(s)
    assert kos(tmp_path, "hukum").returncode
    d = kos(tmp_path, "durum").stdout
    assert "Toplam" in d and "oran" not in d


def test_hukum_sinirlari():
    def kayit(n, yakin, rast):
        return {"sonuc": {"yakin": yakin, "rastgele": rast, "temassiz": 0, "uyumsuz": 0}}
    h = {("gauss", 2048, 0): kayit(2048, {"1|0": [90000, 18000], "9|1": [10000, 5000]},
                                   {"5|0": [100000, 40000]}),
         ("gauss", 1024, 0): kayit(1024, {"1|0": [100000, 23000]}, {})}
    o = isci.hukum_ver(h)["ongoru"]
    assert [o[k][1] for k in "1234"] == ["desteklendi"] * 4
    h[("gauss", 2048, 0)] = kayit(2048, {"1|0": [90000, 45000], "9|1": [10000, 1000]},
                                  {"5|0": [100000, 50000]})
    o = isci.hukum_ver(h)["ongoru"]
    assert [o[k][1] for k in "1234"] == ["çürüdü"] * 4
