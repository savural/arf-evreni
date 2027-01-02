# Arf ağı

Arf değişmezinin kuralını örneklerden bulan küçük bir model ve deneyleri.
*A small network that learns the counting rule behind the Arf invariant of knots.*

Bu çalışma Metin (GitHub: savural) tarafından Claude Code ile birlikte yürütülüyor.
Kod, veri betikleri ve sonuçlar açık; Claude'un kendisi açık kaynak değildir.

## Soru

Sinir ağları bir düğümün Arf değişmezini öğrenemiyor: en iyi bildirilen sonuç %62
(Lindsay ve Ruehle 2026, doi:10.4310/atmp.260413004720). Neden, ve hangi küçük yapı
değişikliği bunu çözer?

## Model

1. **Çifte bakar.** Her çaprazlama çifti için dört bit: iç içe mi, ip birinciye ilk
   varışta üstten mi, ikinciye ilk varışta üstten mi, işaretler aynı mı.
2. **Say ya da sayma der.** Bu kararı her çiftte aynı olan küçük bir ağ verir.
3. **Tek mi çift mi okur.** Sayılan her çift işareti bir kez çevirir:
   P(Arf = 1) = (1 − Π(1 − 2sᵢ)) / 2.

Model hangi çift türünü sayacağını etiketlerden bulur; `arfnet.model.arf_kural` öğrenilen
kuralı okunur verir. Doğru kural Polyak-Viro sayımıdır: iç içe çiftlerde birinciye alttan,
ikinciye üstten varılanlar.

## Hipotez ve ön kayıt

[HIPOTEZ.md](HIPOTEZ.md), dört öngörü ve eşikleriyle birlikte Faz 1'den önce donduruldu.
Özeti [HIPOTEZ.sha256](HIPOTEZ.sha256) dosyasında; ilk commit'in tarihi ön kaydın tarihidir.

## Kurulum ve tekrar üretim

```bash
python -m pip install -e ".[test]"
pytest                                  # Faz 0 kapısı: 12.965 düğümde c2 ve Arf tablo ile birebir
python veri/knotinfo_indir.py           # KnotInfo özetini yeniden üretir (depoya konmaz)
pip install snappy && python veri/snappy_14/ayir_14.py   # 14 çaprazlamalı sınama kümesi
python deney/faz1_ongoru1.py            # her deneyin --kucuk ile hızlı duman testi var
```

Her deney sabit tohumlarla koşar ve sonucunu `sonuclar/` altına JSON olarak yazar.
`sonuclar/duman/` yalnız betiklerin çalıştığını gösteren küçük koşulardır; 14 çaprazlamalı
sınama kümesine dokunmazlar.

## Durum

| Faz | Durum |
|---|---|
| 0. Kurulum ve ön kayıt | Tamam: testler geçiyor, hipotez donduruldu, sınama kümesi ayrıldı |
| 1. Arf ağı rakiplerine karşı (Öngörü 1, 2) | Betikler hazır, asıl koşu yapılmadı |
| 2. Arf'a özgü mü, genel mi? (Öngörü 3) | İkili kurallar hazır, üçlü kurallar yazılacak |
| 3. Ham eğriden Arf (Öngörü 4) | Plan: [deney/FAZ3.md](deney/FAZ3.md) |

Ana fazların dışında, aynı soruya bakan iki deney grubu daha var. Hakem denetiminden geçmediler:

- [deney/kestirme/](deney/kestirme/README.md): ağların Arf'taki küçük başarısı öğrenme mi, kestirme yol mu? Koşuldu;
  kod, ham sonuçlar ve günlükler içinde.
- [deney/ilk-deneyler/](deney/ilk-deneyler/README.md): önceki keşif deneyleri, çıktıları ve geri çekilen yorumlar.

## Kitaplık

[kitaplik/](kitaplik/README.md): yararlandığımız ve elediğimiz kaynaklar, kısa notlar ve notlardaki
iddiaları yeniden hesaplayan bir betik.

[kitaplik/yayinlar/](kitaplik/yayinlar/README.md): her dünya için daha önce yapılmış çalışmaların aranabilir
veritabanı. Yeni bir deneyden önce buraya bakın.

## Katkı

Sorular, hatalar ve öneriler için bir issue açın. Bir deneyi kendi makinenizde tekrar koşup
sonucunu paylaşmanız en değerli katkıdır.

## Lisans ve atıf

- Kod: MIT ([LICENSE](LICENSE)). `veri/snappy_14/` ve `kitaplik/dogrula/` SnapPy'yi içe aktardığı için
  GPL-2.0-or-later ([açıklama](veri/snappy_14/LICENSE-NOTE.md)).
- Metin ve şekiller: CC BY 4.0 ([LICENSE-docs](LICENSE-docs)).
- Veri: C. Livingston and A. H. Moore, *KnotInfo: Table of Knot Invariants*,
  knotinfo.math.indiana.edu (database_knotinfo 2026.12.16). M. Culler, N. M. Dunfield,
  M. Goerner, J. R. Weeks, *SnapPy*, snappy.computop.org. Tablolar depoya konmaz,
  betiklerle indirilir.
- Bu depoyu kullanırsanız [CITATION.cff](CITATION.cff) dosyasındaki bilgilerle atıf yapın.
