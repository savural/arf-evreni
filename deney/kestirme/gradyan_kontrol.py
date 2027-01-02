"""Betimsel: gradyan işaret-gürültü oranı, gerçek ve karıştırılmış etiketle (özgün ölçüm: kod hücresi 51).

Rastgele gövde, gövde donukken eğitilmiş doğrusal başlık, 40 parti x 256. Karıştırılmış etiket
sinyalsiz tabanı verir. Beş tohum. Hüküm vermez.
"""
import json, sys
from pathlib import Path
import numpy as np, torch, torch.nn as nn
sys.argv = ["x"]
from deney import Gauss
from veri import UZ, ciftler, doldur, gauss, knotinfo
torch.set_num_threads(2)
w, y, _, _ = knotinfo(); W = doldur(w); _, sira, ust = gauss(W); c = ciftler(sira, ust).sum((1, 2)); n = len(W)
X = np.zeros((n, 2 * UZ, 2 + 2 * UZ), np.float32); i, k = np.nonzero(W)
for z in (0, 1):
    X[i, sira[i, k, z], 0] = ust[i, k] ^ (z == 1); X[i, sira[i, k, z], 1] = np.sign(W[i, k]); X[i, sira[i, k, z], 2 + sira[i, k, 1 - z]] = 1
X = torch.from_numpy(X); M = torch.from_numpy(np.arange(2 * UZ) >= 2 * (W != 0).sum(1)[:, None])

def olc(tohum, hedef, reg):
    torch.manual_seed(tohum); net = Gauss(False).eval(); bas = nn.Linear(64, 1 if reg else 2)
    t = torch.from_numpy((hedef - hedef.mean()) / hedef.std()).float() if reg else torch.from_numpy(hedef)
    lf = (lambda o, v: nn.functional.mse_loss(o[:, 0], v)) if reg else nn.functional.cross_entropy
    def h(j):
        e = net.enc(net.inp(X[j]) + net.pos, src_key_padding_mask=M[j]); m = ~M[j]
        return (e * m.unsqueeze(-1)).sum(1) / m.sum(1, keepdim=True)
    with torch.no_grad(): H = torch.cat([h(j) for j in torch.arange(n).split(2048)])
    opt = torch.optim.AdamW(bas.parameters(), lr=3e-3)
    for _ in range(30):
        for j in torch.randperm(n).split(512): opt.zero_grad(); lf(bas(H[j]), t[j]).backward(); opt.step()
    P = list(net.enc.parameters()) + list(net.inp.parameters()) + [net.pos]; G = []
    for _ in range(40):
        j = torch.randperm(n)[:256]; G.append(torch.cat([g.flatten() for g in torch.autograd.grad(lf(bas(h(j)), t[j]), P)]))
    G = torch.stack(G); return float(G.mean(0).norm() ** 2 / (G.norm(dim=1) ** 2).mean())

R = {"arf": [], "arf_karisik": [], "sayim": [], "sayim_karisik": []}
for s in range(5):
    r = np.random.default_rng(s)
    R["arf"].append(olc(s, y, False)); R["arf_karisik"].append(olc(s, r.permutation(y), False))
    R["sayim"].append(olc(s, c.astype(float), True)); R["sayim_karisik"].append(olc(s, r.permutation(c).astype(float), True))
Path(__file__).with_name("sonuclar").mkdir(exist_ok=True)
Path(__file__).with_name("sonuclar").joinpath("gradyan-kontrol.json").write_text(json.dumps(R, indent=1)); print(R)
