# Önceki çalışmalar

Yeni bir deney kurmadan önce buraya bakılır. Amaç iki tane: yapılmış işi tekrarlamamak ve üzerine kurulabilecek işi bulmak.

| Dünya | Sayfa |
|---|---|
| Düğüm | [dugum.md](dugum.md) |
| Öğrenme | [ogrenme.md](ogrenme.md) |
| Ham eğri | [egri.md](egri.md) |
| Kriptoloji | [kriptoloji.md](kriptoloji.md) |
| Kuantum | [kuantum.md](kuantum.md) |
| DNA | [dna.md](dna.md) |

```bash
python kitaplik/yayinlar/ara.py eşlik gradyan          # sözcükle ara
python kitaplik/yayinlar/ara.py --dunya dna            # bir dünyanın kayıtları
python kitaplik/yayinlar/ara.py --doi 2605.28612       # bu yayın zaten var mı?
```

## Kayıtlar nasıl okunur

`yayinlar.json` her satırda bir yayın tutar. İki alan önemlidir:

- `karar`: **tekrar-etme** (yapılmış, yeni diye sunulmaz), **uzerine-kur**, **dikkatli** (hakemsiz, zayıf ya da bizi yanıltabilecek iş), **arka-plan**.
- `okundu`: **ilgili-bolumler**, **ozet**, **kunye**. Çoğu kaydın yalnız özeti okundu. Bir deney ya da makale bir kayda dayanacaksa önce yayının kendisi okunur.

Özetler kendi cümlelerimizdir. Yayınların tam metni ve özgün özetleri buraya konmaz; `adres` yayının kendisine gider. `lisans` alanı OpenAlex kaydından gelir ve yayının lisansıdır, kodun ya da verinin değil.

## Taramanın sınırı

Tarama 2 Ocak 2027'de OpenAlex, alphaXiv ve web aramasıyla yapıldı. İki boşluk (Arf'ı düğümden öğrenen ağ, Arf ile DNA) OpenAlex'in tam metin aramasıyla bir kez daha tarandı. Google Scholar denendi, doğrulama ekranı çıktığı için taranamadı. "Bulamadık" sözü "yok" demek değildir. Bütün DOI'ler kayıtlı; Crossref'te bulunanlar arasında geri çekilmiş yayın çıkmadı, arXiv ve Zenodo kayıtlarında bu denetlenemedi.

## Yeni kayıt eklemek

1. `ara.py --doi` ile yayının zaten bulunmadığına bakın.
2. `yayinlar.json`'a aynı alanlarla bir satır ekleyin. "Zaten yapılmış" ve "geliştirebileceğimiz yer" listeleri `dunyalar.json`'dadır.
3. `ara.py --sayfa` ile sayfaları yenileyin, `ara.py --denetle` ile sınayın.
