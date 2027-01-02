# İlk deneyler (31 Aralık 2026)

*The exploratory notebook that preceded the frozen experiments, with its recorded outputs and raw JSON results.*

Bunlar keşif koşularıdır: eşikleri önceden yazılmadı. Deneyler hücre hücre koşulduğu için ayrı betikleri yok.
[arf-ilk-deneyler.ipynb](arf-ilk-deneyler.ipynb) kodu ve o gün kaydedilen çıktıları taşır; `sonuclar/` ham JSON
sonuçlarıdır. Kodu Claude yazdı. **Hakem denetiminden geçmedi.**

Özgün kayıttan farkı: 54 hücreden deney olmayanlar (kaynak arama, yazım denetimi, ortam yoklaması) çıkarıldı, dosya
yolları `sonuclar/` yapıldı, çalışma kimlikleri silindi, başlık ve notlar eklendi. Kalan hücrelerin kodu ve sayıları
değişmedi. Numaralar özgün sıradır, o yüzden aralarında boşluk var.

| Hücre | Deney | Sonuç dosyası |
|---|---|---|
| 21, 22 | Arf'ın bilinen iki tanımını tabloyla karşılaştırma | çıktıda |
| 23-28 | Determinant merdiveni | `merdiven-sonuclari.json` |
| 29, 30 | Ayırt edici kontrol: determinant büyüklük ya da bit olarak verilince | `ayirt-edici-kontrol.json` |
| 33-35 | Örgü sözcüğünden transformer (33 hata verdi) | `transformer-sonuclari.json` |
| 37 | Örgüden Gauss kodu ve sayım kuralının denenmesi | çıktıda |
| 38 | Gauss diyagramından transformer | `gauss-sonuclari.json` |
| 39 | Ayrıştırma: yerel kesişim, sayım, teklik | `ayristirma-sonuclari.json` |
| 40 | Sayım neredeyse doğruyken teklik neden çıkmıyor | `parite-mekanizmasi.json` |
| 42 | Aralık ve genişlik taraması (bir saatte kesildi) | çıktıda |
| 43 | Ezber sınaması | `ezber-sinamasi.json` |
| 44 | İki yol aynı düğümlerde mi yanılıyor | `ortusme-sinamasi.json` |
| 46 | Doğrusal sonda | `sonda-sinamasi.json` |
| 48 | Doğrusal olmayan sonda ve eğitilmemiş ağ tabanı | `sonda-dogrusal-olmayan.json` |
| 49 | Gradyan ölçümü (**kusurlu**, başlıklar eğitilmemiş) | `gradyan-olcumu.json` |
| 51 | Gradyan ölçümü, başlıklar eğitildikten sonra | `gradyan-olcumu-baslik-egitimli.json` |

## Geri çekilen yorumlar

Hücrelerdeki ve JSON dosyalarındaki yorumlar o günkü hâliyle duruyor. Sonraki denetimde şunları geri çektik:

- **"Arf'ın gradyanı sayımınkinden 200 kat zayıf"** (51): ölçü gerçek etiketi karıştırılmış etiketten ayıramadı.
  Bkz. [../kestirme/gradyan_kontrol.py](../kestirme/gradyan_kontrol.py).
- **"Toplam sayımı öğretmek çözer"** (39): toplam sayımı öğrenen ağ Arf'ı yine bilemiyor (K3).
- **"Aralık 64'ten sonra teklik okunamaz"** (42): girdinin ölçeğine ve eğitim süresine bağlı, sabit bir yasa değil.

## Yeniden koşmak

```bash
pip install notebook torch scikit-learn pandas "database_knotinfo==2026.12.16"
cd deney/ilk-deneyler      # hücreler sonuclar/ klasörüne yazar ve eskisinin üstüne geçer
jupyter notebook arf-ilk-deneyler.ipynb
```

- Hücreleri sırayla koşun; sonrakiler öncekilerin değişkenlerini kullanır. 43'ten sonrası tek başına da koşulur.
- 23, 25, 26 ve 33 bilerek hatalı hâlleriyle duruyor, hata verince devam edin: 25 ve 33'ün hatadan önce
  kurdukları sonra kullanılıyor.
- 42 bir saati aşabilir. Atlanabilir, sonraki hücreler ona bağlı değil.
- 28, 30 ve 35'teki bazı sayılar (oranlar, taban değerleri) önceki çıktılardan elle yazılmıştır, yeniden koşunca değişmez.
- Özgün ortam: torch 2.12.1, işlemci, dört iş parçacığı. Transformer hücreleri saatler sürebilir.
