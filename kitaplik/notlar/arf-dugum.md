# Arf değişmezi: düğümler

İlgili araştırmalar: Düğüm, Öğrenme, Neden zor?, Ham eğri.

Aynı Arf değerine farklı yollardan varılır. Yolların aynı cevabı vermesi, etiketlerimizin doğruluğunun güvencesidir.

| Yol | Durum |
|---|---|
| Çizimdeki belirli çaprazlama çiftlerini say, tek mi bak (depodaki kural) | KnotInfo'nun 12.965 düğümünde tabloyla birebir |
| Determinant 8'e bölününce kalan 1 ya da 7 ise Arf = 0, 3 ya da 5 ise 1 (Murasugi 1969) | 12.965 düğümde birebir; Sage'in `arf_invariant` kodu da bunu kullanır |
| İki yolun karşılaştırması, SnapPy'nin Seifert matrisiyle | 300 rastgele örgü, 200 rastgele çizim ve 30 kenarlı 8 ham eğride birebir (1 Ocak 2027) |

Pratik: 30 kenarlı, köşeleri küp içinde rastgele seçilen eğriler 60-107 çaprazlama verdi. Bu yoldan 8 eğri yaklaşık yarım dakika sürdü, yani büyük veri için daha hızlı bir üretici gerekir.

Kaynaklar: snappy, sage, codex-dugum (kaynaklar.json).
