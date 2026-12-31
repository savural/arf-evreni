"""KnotInfo tablosunu okur (database_knotinfo paketi). Tablo depoya konmaz.

Atıf: C. Livingston and A. H. Moore, KnotInfo: Table of Knot Invariants,
knotinfo.math.indiana.edu (erişim tarihini makalede belirtin).
"""
from __future__ import annotations

import ast
import re
from dataclasses import dataclass

from .gauss import GaussCode, from_braid, from_dt, from_knotinfo_gauss


def _liste(v):
    v = ast.literal_eval(v) if isinstance(v, str) else v
    if v and isinstance(v[0], (list, tuple)):
        v = v[0]
    return [int(x) for x in v]


def _z2(conway: str) -> int:
    s = conway.replace(" ", "")
    m = re.findall(r"([+-]?\d*)\*?z\^2(?!\d)", s)
    if not m:
        return 0
    t = m[0]
    return int(t + "1") if t in ("", "+", "-") else int(t)


@dataclass
class Dugum:
    ad: str
    caprazlama: int
    arf: int
    c2: int
    determinant: int
    braid: GaussCode
    gauss: GaussCode
    dt: GaussCode


def dugumler() -> list[Dugum]:
    from database_knotinfo import link_list
    out = []
    for k in link_list():
        ad = k["name"]
        if not ad[:1].isdigit() or ad == "0_1":
            continue
        b = from_braid(_liste(k["braid_notation"]))
        assert b is not None, ad
        out.append(Dugum(ad, int(k["crossing_number"]), int(k["arf_invariant"]),
                         _z2(k["conway_polynomial"]), int(k["determinant"]), b,
                         from_knotinfo_gauss(_liste(k["gauss_notation"])),
                         from_dt(_liste(k["dt_notation"]))))
    return out
