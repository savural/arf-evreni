"""Ek hipotezin üç deneyi. Kullanım: python deney.py k1|k2|k3 [--deneme]  (--deneme: sonuç yazmaz)"""
import hashlib, json, os, sys, time
from collections import defaultdict
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import GroupKFold, train_test_split

from veri import UZ, ciftler, doldur, etiketle, gauss, harf_sayimlari, knotinfo, rastgele

BURASI = Path(__file__).resolve().parent
DENEME = "--deneme" in sys.argv
torch.set_num_threads(int(os.environ.get("IS_PARCACIGI", 4)))


def govde(d=64, kat=2):
    l = nn.TransformerEncoderLayer(d, 4, 4 * d, dropout=0.1, batch_first=True, norm_first=True)
    return nn.TransformerEncoder(l, kat, enable_nested_tensor=False)


class Orgu(nn.Module):
    """Özgün örgü transformeri (kod hücresi 34)."""
    def __init__(s, d=64):
        super().__init__()
        s.emb = nn.Embedding(27, d, padding_idx=0); s.pos = nn.Parameter(torch.randn(1, UZ, d) * .02)
        s.enc = govde(d); s.head = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, 2))

    def forward(s, w):
        t = torch.where(w != 0, w.long() + 13, 0); m = w == 0
        h = s.enc(s.emb(t) + s.pos, src_key_padding_mask=m)
        return s.head((h * (~m).unsqueeze(-1)).sum(1) / (~m).sum(1, keepdim=True))


def egit(net, kayip, n, adim, tohum, parti=512):
    opt = torch.optim.AdamW(net.parameters(), lr=3e-4, weight_decay=.01)
    sch = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=9e-4, total_steps=adim)
    g = torch.Generator().manual_seed(tohum); net.train(); k = 0
    while k < adim:
        p = torch.randperm(n, generator=g)
        for i in range(0, n, parti):
            if k == adim: break
            opt.zero_grad(); kayip(p[i:i + parti]).backward()
            nn.utils.clip_grad_norm_(net.parameters(), 1.); opt.step(); sch.step(); k += 1
    net.eval()


@torch.no_grad()
def puan(net, W):
    o = torch.cat([net(W[i:i + 4096]) for i in range(0, len(W), 4096)])
    return (o[:, 1] - o[:, 0]).numpy()


def eslenmis(H, y, p, tohum=0):
    """Gruplardaki bütün (Arf=1, Arf=0) çiftlerinde doğru sıralama oranı; grup ağırlığı min(n1, n0)."""
    g = defaultdict(list)
    for i, h in enumerate(H): g[h.tobytes()].append(i)
    pay, agr = [], []
    for v in g.values():
        v = np.array(v); a, b = p[v[y[v] == 1]], p[v[y[v] == 0]]
        if len(a) and len(b):
            f = a[:, None] - b[None]
            k = min(len(a), len(b)); pay.append(k * ((f > 0).mean() + .5 * (f == 0).mean())); agr.append(k)
    pay, agr = np.array(pay), np.array(agr); r = np.random.default_rng(tohum)
    ix = r.integers(0, len(pay), (4000, len(pay))); b = pay[ix].sum(1) / agr[ix].sum(1)
    return {"oran": pay.sum() / agr.sum(), "alt95": np.quantile(b, .05), "ust95": np.quantile(b, .95),
            "grup": len(pay), "cift": int(agr.sum())}


def hukum(destek, curuk):
    return "desteklendi" if destek else "curudu" if curuk else "belirsiz"


def k1():
    w, y, _, _ = knotinfo(); W = doldur(w); H = harf_sayimlari(W); T = torch.from_numpy(W); Y = torch.from_numpy(y)
    _, grup = np.unique(H, axis=0, return_inverse=True)
    p, q, eg = np.zeros(len(y)), np.zeros(len(y)), []
    for k, (a, b) in enumerate(GroupKFold(5, shuffle=True, random_state=1).split(W, y, grup.ravel())):
        torch.manual_seed(100 + k); net = Orgu(); A, ya = T[a], Y[a]
        egit(net, lambda j: nn.functional.cross_entropy(net(A[j]), ya[j]), len(a), (1 if DENEME else 60) * (-(-len(a) // 512)), k)
        p[b] = puan(net, T[b]); eg.append(float(((puan(net, A) > 0) == y[a]).mean()))
        q[b] = HistGradientBoostingClassifier(random_state=0).fit(H[a], y[a]).predict_proba(H[b])[:, 1]
        print("kat", k, flush=True)
    e = eslenmis(H, y, p)
    return {"egitim_dogrulugu": eg, "ag_dogruluk": float(((p > 0) == y).mean()), "harf_sayan_dogruluk": float(((q > .5) == y).mean()),
            "cogunluk": float(max(y.mean(), 1 - y.mean())), "eslenmis": e, "eslenmis_harf_sayan": eslenmis(H, y, q),
            "hukum": hukum(e["ust95"] < .53, e["alt95"] > .53)}


def k2():
    N = 20_000 if DENEME else 1_000_000
    W, c = rastgele(np.random.default_rng(2027), N + 60_000); y = c % 2; H = harf_sayimlari(W)
    _, g = np.unique(H, axis=0, return_inverse=True); g = g.ravel()
    sec = np.random.default_rng(1).permutation(g.max() + 1); sina = np.isin(g, sec[:max(1, int(.04 * len(sec)))])
    hav = np.flatnonzero(~sina); te = np.flatnonzero(sina); T = torch.from_numpy(W); Y = torch.from_numpy(y.astype(np.int64))
    out = {"sinama": len(te), "cogunluk": float(max(y[te].mean(), 1 - y[te].mean()))}
    for n in ([2000] if DENEME else [10_000, 100_000, 1_000_000]):
        a = hav[:n]; A, ya = T[a], Y[a]; torch.manual_seed(200); net = Orgu(); t = time.time()
        egit(net, lambda j: nn.functional.cross_entropy(net(A[j]), ya[j]), len(a), 20 if DENEME else 3_000_000 // 512, 200)
        p = puan(net, T[te]); m = HistGradientBoostingClassifier(random_state=0).fit(H[a], y[a])
        out[str(n)] = {"egitim_ornegi": len(a), "egitim_dogrulugu": float(((puan(net, A[:50_000]) > 0) == y[a][:50_000]).mean()),
                       "dogruluk": float(((p > 0) == y[te]).mean()), "harf_sayan_dogruluk": float((m.predict(H[te]) == y[te]).mean()),
                       "eslenmis": eslenmis(H[te], y[te], p), "sn": time.time() - t}
        if not DENEME: print(n, out[str(n)], flush=True)
    e = out[str(n)]["eslenmis"]
    return {**out, "hukum": hukum(e["ust95"] < .55, e["alt95"] > .75)}


class Gauss(nn.Module):
    """Özgün Gauss diyagramı transformeri (hücre 40); cift=True ise her kiriş çiftine bir karar."""
    def __init__(s, cift, d=64):
        super().__init__()
        s.inp = nn.Linear(2 + 2 * UZ, d); s.pos = nn.Parameter(torch.randn(1, 2 * UZ, d) * .02); s.enc = govde(d); s.cift = cift
        s.head = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, 2))
        if cift:
            s.a, s.b, s.son = nn.Linear(2 * d, 64), nn.Linear(2 * d, 64), nn.Sequential(nn.GELU(), nn.Linear(64, 1))

    def forward(s, x, m, sira):
        h = s.enc(s.inp(x) + s.pos, src_key_padding_mask=m)
        if not s.cift:
            return s.head((h * (~m).unsqueeze(-1)).sum(1) / (~m).sum(1, keepdim=True))
        r = torch.arange(len(x))[:, None]; k = torch.cat([h[r, sira[..., 0]], h[r, sira[..., 1]]], -1)
        return s.son(s.a(k)[:, :, None] + s.b(k)[:, None])[..., 0]


def k3():
    w, y, _, _ = knotinfo(); W = doldur(w); _, sira, ust = gauss(W); P = ciftler(sira, ust); c = P.sum((1, 2)); n = len(W)
    X = np.zeros((n, 2 * UZ, 2 + 2 * UZ), np.float32); i, k = np.nonzero(W)
    for z in (0, 1):
        t, es = sira[i, k, z], sira[i, k, 1 - z]
        X[i, t, 0] = ust[i, k] ^ (z == 1); X[i, t, 1] = np.sign(W[i, k]); X[i, t, 2 + es] = 1
    M = torch.from_numpy(np.arange(2 * UZ) >= 2 * (W != 0).sum(1)[:, None]); X = torch.from_numpy(X)
    S = torch.from_numpy(np.maximum(sira, 0).astype(np.int64)); B = torch.from_numpy(sira[:, :, 0].astype(np.int64))
    G = (B[:, :, None] >= 0) & (B[:, None] >= 0) & (B[:, :, None] < B[:, None])   # a önce başlayan çiftler
    Pt, Y, C = torch.from_numpy(P).float(), torch.from_numpy(y), torch.from_numpy(c).float()
    bce = nn.functional.binary_cross_entropy_with_logits
    R = {k: [] for k in "ABCD"}
    for th in ([10] if DENEME else [10, 11, 12]):
        a, b = map(torch.from_numpy, train_test_split(np.arange(n), test_size=.1, random_state=th, stratify=y))
        for ko in "ABCD":
            torch.manual_seed(th); net = Gauss(ko in "CD")
            def kayip(j):
                j = a[j]; o = net(X[j], M[j], S[j])
                if ko == "A": return nn.functional.cross_entropy(o, Y[j])
                if ko == "B": return nn.functional.mse_loss(o[:, 0], C[j])
                if ko == "C": return bce(o[G[j]], Pt[j][G[j]])
                u = torch.where(G[j], -torch.tanh(o / 2), 1.).flatten(1).prod(1).clamp(-1 + 1e-6, 1 - 1e-6)   # Π(1-2s)
                return nn.functional.nll_loss(torch.log(torch.stack([(1 + u) / 2, (1 - u) / 2], 1)), Y[j])
            egit(net, kayip, len(a), 3 if DENEME else 60 * (-(-len(a) // 512)), th)
            def olc(ix):
                with torch.no_grad(): o = torch.cat([net(X[j], M[j], S[j]) for j in ix.split(1024)])
                if ko == "A": t, say = o.argmax(1), None
                elif ko == "B": say = o[:, 0].round(); t = say % 2
                else: say = ((o > 0) & G[ix]).flatten(1).sum(1); t = say % 2
                r = {"arf": float((t == Y[ix]).float().mean())}
                if say is not None: r["tam_sayim"] = float((say == C[ix]).float().mean())
                return r
            R[ko].append({"tohum": th, "sinama": olc(b), "egitim": olc(a)})
            if not DENEME: print(ko, R[ko][-1], flush=True)
    o = {k: float(np.median([v["sinama"]["arf"] for v in R[k]])) for k in R}
    return {"kosullar": R, "ortanca": o, "hukum": hukum(o["C"] >= .9 and max(o["A"], o["B"]) <= .6, o["C"] < .75 or max(o["A"], o["B"]) > .75)}


if __name__ == "__main__":
    ad = sys.argv[1]
    if not DENEME:
        for s in (BURASI / "DONDURMA.sha256").read_text().splitlines():
            h, f = s.split()
            assert hashlib.sha256((BURASI / f).read_bytes()).hexdigest() == h, f"dondurulmuş dosya değişmiş: {f}"
    t = time.time(); r = {"k1": k1, "k2": k2, "k3": k3}[ad]()
    if DENEME: print(ad, "çalışıyor,", round(time.time() - t), "sn")
    else:
        r["sure_sn"] = round(time.time() - t); (BURASI / "sonuclar").mkdir(exist_ok=True)
        (BURASI / "sonuclar" / f"{ad}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1, default=float)); print(json.dumps(r, default=float))
