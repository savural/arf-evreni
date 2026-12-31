"""Faz 0 kapısı: Polyak-Viro sayımları KnotInfo tablosunun tamamıyla birebir tutmalı."""
import pytest

from arfnet.gauss import arf, c2
from arfnet.knotinfo import dugumler


@pytest.fixture(scope="module")
def tablo():
    return dugumler()


def test_tablo_boyu(tablo):
    assert len(tablo) == 12965


def test_c2_orgu_sozcugunden(tablo):
    hatali = [d.ad for d in tablo if c2(d.braid) != d.c2]
    assert not hatali, hatali[:10]


def test_arf_uc_gosterimden(tablo):
    for d in tablo:
        assert arf(d.braid) == arf(d.gauss) == arf(d.dt) == d.arf, d.ad


def test_murasugi_determinant_mod8(tablo):
    # Murasugi 1969, Teorem 2: Arf = 0 <=> det = ±1 (mod 8)
    for d in tablo:
        assert (d.determinant % 8 in (1, 7)) == (d.arf == 0), d.ad
