"""Rastgele düğüm çizimleri: rastgele örgü sözcüklerinin tek bileşenli kapanışları."""
from __future__ import annotations

import numpy as np

from .gauss import GaussCode, from_braid


def rastgele_cizim(rng: np.random.Generator, en_az: int, en_cok: int,
                   iplik: tuple[int, int] = (2, 5)) -> GaussCode:
    """en_az..en_cok çaprazlamalı, tek bileşenli rastgele bir çizim."""
    while True:
        n = int(rng.integers(iplik[0], iplik[1] + 1))
        L = int(rng.integers(en_az, en_cok + 1))
        word = [int(rng.integers(1, n)) * int(rng.choice([-1, 1])) for _ in range(L)]
        if len({abs(w) for w in word}) != n - 1:
            continue
        g = from_braid(word, n)
        if g is not None:
            return g


def cizimler(seed: int, adet: int, en_az: int, en_cok: int) -> list[GaussCode]:
    rng = np.random.default_rng(seed)
    return [rastgele_cizim(rng, en_az, en_cok) for _ in range(adet)]
