"""Gauss diyagramları: örgü sözcüğünden Gauss kodu ve Polyak-Viro sayımları.

Bir Gauss kodu, düğüm boyunca taban noktasından başlayarak geçilen çaprazlamaların
listesidir. Her girdi (c, ust) çiftidir: c çaprazlama numarası, ust True ise ip o
çaprazlamada üstten geçer. Her çaprazlamanın ayrıca bir işareti (+1/-1) vardır.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations


@dataclass(frozen=True)
class GaussCode:
    seq: tuple[tuple[int, bool], ...]  # (çaprazlama, üstten mi)
    sign: tuple[int, ...]              # çaprazlama başına işaret

    @property
    def n(self) -> int:
        return len(self.sign)


def from_braid(word: list[int], strands: int | None = None) -> GaussCode | None:
    """Örgü sözcüğünün kapanışından Gauss kodu. Kapanış tek bileşenli değilse None.

    Kural: sigma_i (i>0) konum i-1'den i'ye geçen ipi üstten geçirir, işareti +1'dir.
    Ayna görüntüsü kuralı c2'yi ve Arf'ı değiştirmez.
    """
    if not word:
        return None
    n = strands or (max(abs(g) for g in word) + 1)
    # her harfte konumlar arası geçiş
    seq: list[tuple[int, bool]] = []
    pos = 0
    visited_start = set()
    while True:
        if pos in visited_start:
            break
        visited_start.add(pos)
        for c, g in enumerate(word):
            i = abs(g) - 1  # konumlar i ve i+1
            if pos == i:
                seq.append((c, g > 0))
                pos = i + 1
            elif pos == i + 1:
                seq.append((c, g < 0))
                pos = i
    if pos != 0 or len(visited_start) != n:
        return None
    if len(seq) != 2 * len(word):
        return None
    sign = tuple(1 if g > 0 else -1 for g in word)
    return GaussCode(tuple(seq), sign)


def from_knotinfo_gauss(gauss: list[int]) -> GaussCode:
    """KnotInfo 'gauss_notation' alanından (işaretsiz; işaretler 0 kalır).

    KnotInfo'da negatif sayı alttan geçişi gösterir. İşaret bilgisi bu alanda yok;
    Arf için gerekmez (mod 2 sayımda işaret düşer).
    """
    labels = sorted({abs(x) for x in gauss})
    idx = {l: k for k, l in enumerate(labels)}
    seq = tuple((idx[abs(x)], x > 0) for x in gauss)
    return GaussCode(seq, tuple(0 for _ in labels))


def positions(g: GaussCode) -> list[tuple[int, int]]:
    """Her çaprazlama için (ilk geçiş, ikinci geçiş) konumları."""
    first: dict[int, int] = {}
    out = [(-1, -1)] * g.n
    for p, (c, _) in enumerate(g.seq):
        if c in first:
            out[c] = (first[c], p)
        else:
            first[c] = p
    return out


def pair_features(g: GaussCode) -> list[tuple[int, int, int, int]]:
    """Her çaprazlama çifti için dört bit: modelin tek girdisi.

    Çift (a, b), ilk geçişi önce gelen a olacak biçimde sıralanır.
      b0: çift iç içe mi (a ... b ... a ... b)
      b1: a'ya ilk varışta ip üstten mi
      b2: b'ye ilk varışta ip üstten mi
      b3: işaretlerin çarpımı +1 mi (işaret bilinmiyorsa 0)
    """
    pos = positions(g)
    over_first = [None] * g.n
    for p, (c, up) in enumerate(g.seq):
        if pos[c][0] == p:
            over_first[c] = up
    feats = []
    for a, b in combinations(range(g.n), 2):
        if pos[b][0] < pos[a][0]:
            a, b = b, a
        (a1, a2), (b1, b2) = pos[a], pos[b]
        inter = int(a1 < b1 < a2 < b2)
        s = int(g.sign[a] * g.sign[b] > 0)
        feats.append((inter, int(over_first[a]), int(over_first[b]), s))
    return feats


def c2(g: GaussCode) -> int:
    """Conway polinomunun z^2 katsayısı (Polyak-Viro 1994 formülü).

    İç içe çiftlerde, taban noktasından sonra a'ya alttan, b'ye üstten ilk varılan
    çiftlerin işaret çarpımları toplanır.
    """
    pos = positions(g)
    over_first = {}
    for p, (c, up) in enumerate(g.seq):
        if pos[c][0] == p:
            over_first[c] = up
    tot = 0
    for a, b in combinations(range(g.n), 2):
        if pos[b][0] < pos[a][0]:
            a, b = b, a
        (a1, a2), (b1, b2) = pos[a], pos[b]
        if a1 < b1 < a2 < b2 and (not over_first[a]) and over_first[b]:
            tot += g.sign[a] * g.sign[b]
    return tot


def arf(g: GaussCode) -> int:
    """Arf değişmezi = c2 mod 2. İşaret gerekmez: yalnız çift sayısının paritesi."""
    pos = positions(g)
    over_first = {}
    for p, (c, up) in enumerate(g.seq):
        if pos[c][0] == p:
            over_first[c] = up
    cnt = 0
    for a, b in combinations(range(g.n), 2):
        if pos[b][0] < pos[a][0]:
            a, b = b, a
        (a1, a2), (b1, b2) = pos[a], pos[b]
        if a1 < b1 < a2 < b2 and (not over_first[a]) and over_first[b]:
            cnt += 1
    return cnt % 2


def from_dt(dt: list[int]) -> GaussCode:
    """Dowker-Thistlethwaite kodundan Gauss kodu (işaretsiz).

    k. çaprazlama 2k-1 (tek) ve |dt[k]| (çift) konumlarında geçilir. Pozitif dt[k]
    tek konumda üstten geçiş demektir, negatif ters çevirir. Ayna görüntüsü kuralı
    Arf'ı değiştirmez. Çaprazlama işaretleri bu koddan okunmadığı için 0 bırakılır.
    """
    n = len(dt)
    slot: list[tuple[int, bool] | None] = [None] * (2 * n)
    for k, e in enumerate(dt):
        up = e > 0
        slot[2 * k] = (k, up)
        slot[abs(e) - 1] = (k, not up)
    return GaussCode(tuple(slot), tuple(0 for _ in range(n)))  # type: ignore[arg-type]
