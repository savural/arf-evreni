"""Yayın veritabanı: arama, denetim ve dünya sayfalarının üretimi. Yalnız standart kütüphane.

python kitaplik/yayinlar/ara.py eşlik gradyan          bütün sözcükleri içeren kayıtlar
python kitaplik/yayinlar/ara.py --dunya dna            bir dünyanın kayıtları
python kitaplik/yayinlar/ara.py --doi 10.2307/1970459  bu yayın zaten var mı?
python kitaplik/yayinlar/ara.py --denetle              alanları, yinelenenleri ve sayfaları denetler
python kitaplik/yayinlar/ara.py --sayfa                dünya sayfalarını yeniden yazar
"""
import argparse
import json
import re
import unicodedata
from pathlib import Path

KLASOR = Path(__file__).resolve().parent
ALANLAR = ("id dunya karar okundu baslik yazar yil yer tur doi arxiv adres lisans ne bizim veri tarandi").split()
BOS_OLABILIR = {"doi", "arxiv", "veri"}
KARAR = {
    "tekrar-etme": "Yapılmış, tekrar etmeyelim",
    "uzerine-kur": "Üzerine kurabiliriz",
    "dikkatli": "Dikkatli kullanılacaklar",
    "arka-plan": "Arka plan",
}
OKUNDU = {"ilgili-bolumler": "ilgili bölümleri okundu", "ozet": "yalnız özeti okundu", "kunye": "yalnız künyesi görüldü"}


def yukle(klasor=KLASOR):
    oku = lambda ad: json.loads((Path(klasor) / ad).read_text(encoding="utf-8"))
    return oku("yayinlar.json"), oku("dunyalar.json")


def sade(metin):
    """Büyük-küçük harf ve aksan farkını siler: 'Eşlik' ile 'eslik' aynı sayılır."""
    metin = metin.replace("İ", "i").replace("I", "ı").lower().replace("ı", "i")
    return "".join(c for c in unicodedata.normalize("NFD", metin) if not unicodedata.combining(c))


def ara(kayitlar, sozcukler=(), dunya=None, karar=None, doi=None):
    def uyar(k):
        metin = sade(" ".join(str(k[a]) for a in ALANLAR))
        return (
            all(sade(s) in metin for s in sozcukler)
            and (not dunya or dunya in k["dunya"])
            and (not karar or k["karar"] == karar)
            and (not doi or doi.lower() in (k["doi"].lower(), k["arxiv"].lower()))
        )
    return [k for k in kayitlar if uyar(k)]


def denetle(kayitlar, dunyalar):
    hata, gorulen = [], {}
    for k in kayitlar:
        ad = k.get("id", "?")
        if set(k) != set(ALANLAR):
            hata.append(f"{ad}: alanlar uyuşmuyor {sorted(set(k) ^ set(ALANLAR))}")
            continue
        hata += [f"{ad}: {a} boş" for a in ALANLAR if not k[a] and a not in BOS_OLABILIR]
        hata += [f"{ad}: bilinmeyen dünya {d}" for d in k["dunya"] if d not in dunyalar]
        if k["karar"] not in KARAR or k["okundu"] not in OKUNDU:
            hata.append(f"{ad}: karar ya da okundu değeri geçersiz")
        if not k["adres"].startswith("https://"):
            hata.append(f"{ad}: adres https değil")
        # Aynı yayın ikinci kez girmesin.
        for anahtar in {("id", ad), ("doi", k["doi"].lower()), ("arxiv", k["arxiv"].lower()),
                        ("baslik", re.sub(r"\W+", "", sade(k["baslik"])))}:
            if anahtar[1] and anahtar in gorulen:
                hata.append(f"{ad}: {anahtar[0]} {gorulen[anahtar]} ile aynı")
            gorulen[anahtar] = ad
    return hata


def satir(k):
    metin = f"- **[{k['baslik']}]({k['adres']})**, {k['yazar']}, {k['yil']} ({OKUNDU[k['okundu']]}). {k['ne']} *Bizim için:* {k['bizim']}"
    return metin + (f" Veri ya da kod: {k['veri']}" if k["veri"] else "")


def sayfa(slug, kayitlar, dunyalar):
    d, secilen = dunyalar[slug], ara(kayitlar, dunya=slug)
    parca = [f"# {d['ad']}: önceki çalışmalar", "",
             "Bu sayfa `yayinlar.json` ve `dunyalar.json` dosyalarından üretilir, elle değiştirilmez.", "",
             "## Zaten yapılmış", "", *[f"- {x}" for x in d["tekrar"]], "",
             "## Geliştirebileceğimiz yer", "", *[f"- {x}" for x in d["gelistir"]], ""]
    for karar, baslik in KARAR.items():
        grup = sorted((k for k in secilen if k["karar"] == karar), key=lambda k: (-k["yil"], k["id"]))
        if grup:
            parca += [f"## {baslik} ({len(grup)})", "", *map(satir, grup), ""]
    return "\n".join(parca)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("sozcuk", nargs="*")
    p.add_argument("--dunya")
    p.add_argument("--karar", choices=KARAR)
    p.add_argument("--doi", help="DOI ya da arXiv numarası")
    p.add_argument("--klasor", default=KLASOR, type=Path)
    p.add_argument("--denetle", action="store_true")
    p.add_argument("--sayfa", action="store_true")
    a = p.parse_args()
    kayitlar, dunyalar = yukle(a.klasor)
    if a.sayfa or a.denetle:
        hata = denetle(kayitlar, dunyalar)
        for slug in dunyalar:
            dosya, metin = a.klasor / f"{slug}.md", sayfa(slug, kayitlar, dunyalar) if not hata else ""
            if a.sayfa and not hata:
                dosya.write_text(metin, encoding="utf-8")
            elif not hata and (not dosya.exists() or dosya.read_text(encoding="utf-8") != metin):
                hata.append(f"{dosya.name} eski: --sayfa ile yenileyin")
        print("\n".join(hata) or f"{len(kayitlar)} kayıt, {len(dunyalar)} dünya: sorun yok")
        raise SystemExit(bool(hata))
    bulunan = ara(kayitlar, a.sozcuk, a.dunya, a.karar, a.doi)
    for k in bulunan:
        print(f"[{k['karar']}] {k['baslik']} ({k['yazar']}, {k['yil']})\n  {k['ne']}\n  Bizim için: {k['bizim']}\n  {k['adres']}\n")
    print(f"{len(bulunan)} kayıt")


if __name__ == "__main__":
    main()
