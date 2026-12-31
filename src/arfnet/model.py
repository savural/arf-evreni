"""Arf ağı ve karşılaştırma ağları (JAX).

Girdi: bir çizimin bütün çaprazlama çiftlerinin dört bitlik özellikleri
(gauss.pair_features). Çiftler değişken sayıda olduğu için maske ile doldurulur.

Arf ağı:
  1. Her çift için küçük ortak bir ağ, "say" olasılığı s ∈ (0,1) verir.
  2. Sayılan her çift işareti bir kez çevirir: m = Π (1 - 2 s).
  3. P(Arf = 1) = (1 - m) / 2.  Sayım tek ise m = -1, çift ise +1.
Çıkış, tek/çift okumayı yapının kendisine koyar; ağ yalnız hangi çiftlerin
sayılacağını öğrenir.
"""
from __future__ import annotations

from typing import Callable

import jax
import jax.numpy as jnp
import numpy as np

from .gauss import GaussCode, pair_features

# ---------------------------------------------------------------- veri

def paketle(gs: list[GaussCode], extra: Callable | None = None):
    """Çizim listesini (X, maske) dizilerine çevirir. X: (N, P, 4)."""
    feats = [pair_features(g) for g in gs]
    P = max(1, max(len(f) for f in feats))
    X = np.zeros((len(gs), P, 4), np.float32)
    M = np.zeros((len(gs), P), np.float32)
    for i, f in enumerate(feats):
        if f:
            X[i, : len(f)] = np.asarray(f, np.float32)
            M[i, : len(f)] = 1
    return jnp.asarray(X), jnp.asarray(M)


# ---------------------------------------------------------------- yardımcılar

def _dense(key, n_in, n_out):
    k1, _ = jax.random.split(key)
    return {"W": jax.random.normal(k1, (n_in, n_out)) * jnp.sqrt(2.0 / n_in),
            "b": jnp.zeros(n_out)}


def _mlp_init(key, sizes):
    keys = jax.random.split(key, len(sizes) - 1)
    return [_dense(k, a, b) for k, a, b in zip(keys, sizes[:-1], sizes[1:])]


def _mlp(params, x):
    for i, l in enumerate(params):
        x = x @ l["W"] + l["b"]
        if i < len(params) - 1:
            x = jax.nn.relu(x)
    return x


# ---------------------------------------------------------------- Arf ağı

def arf_init(key, gizli: int = 16):
    return {"g": _mlp_init(key, [4, gizli, 1])}


def arf_logp(params, X, M):
    """log P(Arf=1) ve log P(Arf=0); sayısal kararlılık için log uzayında."""
    s = jax.nn.sigmoid(_mlp(params["g"], X)[..., 0])
    t = 1.0 - 2.0 * s                                   # (-1, 1)
    t = jnp.where(M > 0, t, 1.0)
    logabs = jnp.sum(jnp.log(jnp.abs(t) + 1e-12), -1)
    sgn = jnp.prod(jnp.sign(t), -1)
    m = sgn * jnp.exp(logabs)                           # Π t
    p1 = jnp.clip((1 - m) / 2, 1e-7, 1 - 1e-7)
    return jnp.log(p1), jnp.log1p(-p1)


def arf_kural(params, esik: float = 0.5) -> dict[tuple[int, ...], bool]:
    """Öğrenilen kuralı okunur hâle getirir: 16 çift türünün her biri sayılıyor mu."""
    tipler = np.array([[(t >> k) & 1 for k in range(4)] for t in range(16)], np.float32)
    s = np.asarray(jax.nn.sigmoid(_mlp(params["g"], jnp.asarray(tipler))[..., 0]))
    return {tuple(int(v) for v in tipler[i]): bool(s[i] > esik) for i in range(16)}


# ---------------------------------------------------------------- karşılaştırma ağları

def deepsets_init(key, gizli: int = 64):
    k1, k2 = jax.random.split(key)
    return {"phi": _mlp_init(k1, [4, gizli, gizli]), "rho": _mlp_init(k2, [gizli, gizli, 1])}


def deepsets_logit(params, X, M):
    """Sıradan çıkış: çift özelliklerini toplar, sonucu standart bir ağdan geçirir."""
    h = jax.nn.relu(_mlp(params["phi"], X)) * M[..., None]
    return _mlp(params["rho"], jnp.sum(h, 1))[..., 0]


def histogram_init(key, gizli: int = 64):
    return {"f": _mlp_init(key, [16, gizli, gizli, 1])}


def histogram_logit(params, X, M):
    """16 çift türünün sayımlarını (sayı olarak) alan tam bağlı ağ."""
    idx = (X * jnp.array([1, 2, 4, 8], jnp.float32)).sum(-1).astype(jnp.int32)
    oh = jax.nn.one_hot(idx, 16) * M[..., None]
    return _mlp(params["f"], jnp.sum(oh, 1))[..., 0]


def dikkat_init(key, d: int = 32):
    ks = jax.random.split(key, 5)
    return {"emb": _dense(ks[0], 4, d), "q": _dense(ks[1], d, d), "k": _dense(ks[2], d, d),
            "v": _dense(ks[3], d, d), "out": _mlp_init(ks[4], [d, d, 1])}


def dikkat_logit(params, X, M):
    """Tek başlı öz-dikkat katmanı + ortalama havuzlama (dikkat tabanlı rakip)."""
    h = X @ params["emb"]["W"] + params["emb"]["b"]
    q = h @ params["q"]["W"]; k = h @ params["k"]["W"]; v = h @ params["v"]["W"]
    a = jnp.einsum("npd,nqd->npq", q, k) / jnp.sqrt(q.shape[-1])
    a = jnp.where(M[:, None, :] > 0, a, -1e9)
    h = h + jax.nn.softmax(a, -1) @ v
    pooled = (h * M[..., None]).sum(1) / jnp.maximum(M.sum(1, keepdims=True), 1)
    return _mlp(params["out"], pooled)[..., 0]


MODELLER = {
    "arf": (arf_init, None),
    "deepsets": (deepsets_init, deepsets_logit),
    "histogram": (histogram_init, histogram_logit),
    "dikkat": (dikkat_init, dikkat_logit),
}


# ---------------------------------------------------------------- eğitim

def _loss_fn(ad):
    init, logit = MODELLER[ad]
    if ad == "arf":
        def loss(p, X, M, y):
            l1, l0 = arf_logp(p, X, M)
            return -jnp.mean(y * l1 + (1 - y) * l0)
        def pred(p, X, M):
            l1, l0 = arf_logp(p, X, M)
            return (l1 > l0).astype(jnp.int32)
    else:
        def loss(p, X, M, y):
            z = logit(p, X, M)
            return jnp.mean(jax.nn.softplus(z) - y * z)
        def pred(p, X, M):
            return (logit(p, X, M) > 0).astype(jnp.int32)
    return init, loss, pred


def egit(ad: str, X, M, y, seed: int, adim: int = 2000, lr: float = 1e-2,
         yigin: int | None = None):
    """Adam ile eğitir. Parametreleri ve tahmin fonksiyonunu döndürür."""
    init, loss, pred = _loss_fn(ad)
    key = jax.random.PRNGKey(seed)
    p = init(key)
    y = jnp.asarray(y, jnp.float32)
    m = jax.tree.map(jnp.zeros_like, p); v = jax.tree.map(jnp.zeros_like, p)
    b1, b2 = 0.9, 0.999

    @jax.jit
    def step(p, m, v, t, Xb, Mb, yb):
        g = jax.grad(loss)(p, Xb, Mb, yb)
        m = jax.tree.map(lambda a, b: b1 * a + (1 - b1) * b, m, g)
        v = jax.tree.map(lambda a, b: b2 * a + (1 - b2) * b * b, v, g)
        mh = jax.tree.map(lambda a: a / (1 - b1 ** t), m)
        vh = jax.tree.map(lambda a: a / (1 - b2 ** t), v)
        p = jax.tree.map(lambda a, b, c: a - lr * b / (jnp.sqrt(c) + 1e-8), p, mh, vh)
        return p, m, v

    rng = np.random.default_rng(seed)
    N = X.shape[0]
    for t in range(1, adim + 1):
        if yigin and yigin < N:
            i = rng.choice(N, yigin, replace=False)
            p, m, v = step(p, m, v, t, X[i], M[i], y[i])
        else:
            p, m, v = step(p, m, v, t, X, M, y)
    return p, jax.jit(pred), jax.jit(loss)


def dogruluk(pred, p, X, M, y, parca: int = 4096) -> float:
    out = []
    for i in range(0, X.shape[0], parca):
        out.append(np.asarray(pred(p, X[i:i + parca], M[i:i + parca])))
    return float(np.mean(np.concatenate(out) == np.asarray(y)))


def en_iyi_baslangic(X, M, y, tohum: int, baslangic: int = 64, adim: int = 1500):
    """Arf ağı için çok başlangıçlı eğitim; eğitim verisine en iyi uyanı seçer.

    Seçim yalnız eğitim verisine bakar, sınama verisi görülmez.
    """
    best = None
    for k in range(baslangic):
        s = tohum * 1000 + k
        p, pred, loss = egit("arf", X, M, y, seed=s, adim=adim)
        acc = dogruluk(pred, p, X, M, y)
        l = float(loss(p, X, M, jnp.asarray(y, jnp.float32)))
        key = (acc, -l)
        if best is None or key > best[0]:
            best = (key, p, pred, s)
        if acc == 1.0 and l < 1e-3:
            break
    (acc, nl), p, pred, s = best
    return p, pred, {"egitim_dogrulugu": acc, "egitim_kaybi": -nl, "secilen_tohum": s}
