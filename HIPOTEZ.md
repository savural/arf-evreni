# Dondurulmuş hipotez: Arf ağı

- **Dondurma tarihi:** 31 Aralık 2026
- **Onaylayan:** Metin (GitHub: savural), 31 Aralık 2026, 13:28 (İstanbul)
- **Dosyanın SHA-256 özeti:** `HIPOTEZ.sha256` dosyasında. Bu dosyada sonradan yapılan
  her değişiklik özeti bozar ve Git geçmişinde görünür.

Bu dosya Faz 1 koşulmadan önce yazıldı ve dondu. Eşikler pilot sonuçlarını gördükten
sonra yazıldığı için Faz 1, pilotta kullanılmamış tohumlarla ve etiketine hiç bakılmamış
14 çaprazlamalı düğümlerle koşulur.

## Amaç

Arf değişmezinin hesap kuralını yapısına koyan küçük, yeni bir model kurmak ve sinir
ağlarının bu etikette neden takıldığını, hangi küçük yapı değişikliğinin sorunu
çözdüğünü göstermek. Arf burada sınav sorusudur: cevabı bildiğimiz için modelin kuralı
gerçekten bulduğunu denetleyebiliriz.

## Hipotez

Çaprazlama çiftlerini ve üçlülerini tek tek değerlendirip sonucu tek/çift okuyan küçük
bir ağ, kuralı az sayıda küçük örnekten bulur ve daha büyük düğümlerde de doğru uygular.
Aynı bilgi verilen standart ağlar bunu 100.000 örnekle de yapamaz. Aynı yapı, Arf'ı
çaprazlamalar verilmeden ham üç boyutlu eğriden de okuyabilir.

## Dört öngörü ve eşikleri

| Öngörü | Doğrulanır | Çürür |
|---|---|---|
| 1. Az örnek | En çok 100 düğümle eğitilen model, 14 çaprazlamalı 46.972 düğümde en az %99 | %90'ın altında kalır |
| 2. Fark | Aynı girdili üç standart ağın hiçbiri 100.000 örnekle %60'ı geçemez | Biri %75'i geçer |
| 3. Genellik | 100 yeni ikili kuralın en az 95'i, 100 üçlü kuralın en az 70'i tam bulunur | İkilide 80'in ya da üçlüde 50'nin altında kalır |
| 4. Ham eğri | Ham koordinattan Arf, 30 kenarlı kapalı eğrilerde en az %95 | %80'in altında kalır |

Arada kalan her sonuç **belirsiz** sayılır ve deney bir kez, önceden yazılmış daha büyük
örnekle tekrarlanır (Öngörü 1 ve 4'te sınama/eğitim örneği iki katı, Öngörü 3'te 200 kural).

## Ölçüm kuralları

- **Öngörü 1:** 10 yeni tohumun (101-110) ortancası. Eğitim düğümleri KnotInfo'nun en
  küçük düğümleridir: 14 = 7 çaprazlamaya kadar, 35 = 8'e kadar, 84 = 9'a kadar bütün
  düğümler, 100 = bunlara tohumla seçilen 16 tane 10 çaprazlamalı düğüm. Karar 100
  düğümlük koşuyla verilir. Her tohumda en çok 64 başlangıç denenir ve yalnız eğitim
  verisine en iyi uyan seçilir. Sınama kümesi: SnapPy HTLinkExteriors, 14 çaprazlamalı
  46.972 düğüm; DT kodları dosyasının SHA-256 özeti
  `a970bc9d6023ee0f994538b5a055ba64f090c323414ad09c1fdb8280e070ed36`.
- **Öngörü 2:** Arf ağıyla aynı girdi (çaprazlama çifti başına 4 bit). Üç ağ: toplayıp
  sıradan çıkıştan geçiren ağ (DeepSets), çift türü sayımlarını alan tam bağlı ağ,
  öz-dikkat ağı. 100.000 rastgele çizim (6-20 çaprazlama) ile eğitim, sınama Öngörü 1'in
  kümesi.
- **Öngörü 3:** Gizli kuralda hangi çift (ya da üçlü) türlerinin sayılacağı rastgele
  seçilir ve modele söylenmez. Eğitim en çok 6 çaprazlamalı 280 çizim, sınama 20-40
  çaprazlamalı 2.000 çizim; "tam bulundu", sınamada %100 demektir.
- **Öngörü 4:** Yarısında Arf'ın 1 olduğu dengeli bir kümede ölçülür; en riskli öngörü.

Kod: `deney/faz1_ongoru1.py`, `deney/faz1_ongoru2.py`, `deney/faz2_ongoru3.py`,
`deney/FAZ3.md`.

## Bilinen yakın çalışma (eşikleri değiştirmez)

Jaretzki 2023 (arXiv 2305.16808) düğüm diyagramından kurulan çizgede bir çizge
transformeri eğitip büyük düğümlere genelleme bildirmiştir; Arf'ı denememiştir. Farklı
bir girdi kullandığı için Öngörü 2'nin üç ağına dahil değildir; ayrı bir karşılaştırma
olarak yürütülür ve sonucu makalede raporlanır.

## Sınır

Ng 1998'e göre bu tür sayımlarla yakalanan tek toplamsal kobordizm değişmezi özünde
Arf'tır. İmza, Rasmussen s ve τ'nun tek/çift bilgisi bu modelle öğrenilemez; bu, makalede
açıkça yazılacak bir sınırdır.
