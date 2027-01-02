# Dondurulmuş ek hipotez: Arf'taki başarı öğrenme mi, kestirme yol mu?

- **Dondurma tarihi:** 1 Ocak 2027, aşağıdaki üç deney koşulmadan önce
- **Onay:** Metin (GitHub: savural), 1 Ocak 2027, yeni ana soruyu ve kodun yeniden kurulmasını
  onayladı. Tasarımı, eşikleri ve kodu Claude yazdı.
- **Dondurulan dosyalar:** `DONDURMA.sha256`
- Kök dizindeki `HIPOTEZ.md` değişmedi. 14 çaprazlamalı mühürlü sınama kümesi burada kullanılmaz.

## Soru

Sinir ağları örgü sözcüğünden Arf'ı %55-62 biliyor. Bu gerçek öğrenme mi, yoksa harflerin kaçar
kez geçtiğine bakan bir kestirme yol mu? Daha çok veri bunu değiştirir mi? Ara adımları öğretmek
sorunu çözer mi?

## Üç öngörü

| Öngörü | Desteklendi | Çürüdü |
|---|---|---|
| K1. Başarı kestirme yoldan gelir | Harf sayıları aynı, Arf'ı farklı düğüm çiftlerinde ağın doğru sıralama oranının tek yönlü %95 üst sınırı < %53 | Alt sınırı > %53 |
| K2. Daha çok veri sorunu çözmez | 1 milyon rastgele örgüyle eğitilen ağda aynı oranın üst sınırı < %55 | Alt sınırı > %75 |
| K3. Toplamı değil her çifti öğretmek çözer | Çift çift denetimde Arf ≥ %90; yalnız Arf ve yalnız toplam sayım denetiminde ≤ %60 (3 tohumun ortancası) | Çift çift denetimde < %75 ya da ötekilerden biri > %75 |

Öteki her sonuç **belirsiz**. Claude'un beklentisi: üçü de desteklenir.

## Ölçüm kuralları

- **Eşlenmiş çift:** harf sayıları birebir aynı, biri Arf = 0, öteki Arf = 1 olan iki sözcük. Ağ
  Arf = 1 olana daha yüksek puan verirse doğru sayılır. Yalnız harf sayan her model burada tam
  %50'dir. Belirsizlik, harf sayısı grupları bütün olarak 4.000 kez yeniden örneklenerek bulunur.
- **K1:** KnotInfo'nun 12.965 düğümü, beş kat; aynı harf sayılı düğümler hep aynı katta kalır.
  Ağ ve ayarlar özgün transformer deneyinin aynısıdır (2 katman, 64 boyut, 60 epok, son epok).
- **K2:** 3-5 iplikli, 8-20 harfli, tek bileşenli farklı rastgele örgüler. 10 bin, 100 bin ve 1
  milyon eğitim örneği; hepsinde aynı ağ ve 3 milyon örnek gösterimi. Sınamada harf sayıları
  eğitimde hiç geçmeyen gruplar kullanılır. Eğitim başarısı da yazılır.
- **K3:** KnotInfo, eşleşmesi verilmiş Gauss diyagramı, aynı gövde, %90/%10 bölme, tohumlar 10,
  11, 12, 60 epok. Dört koşul: (A) yalnız Arf; (B) toplam sayım, tahminin yuvarlanıp tekliği;
  (C) her çiftin "sayılır mı" kararı, sayılanların tekliği; (D) C ile aynı yapı, ama yalnız Arf
  etiketi ve tek/çift çarpımı. D hükme girmez; yapının mı denetimin mi işe yaradığını ayırır.

## Dondurmadan önce bilinenler

Harf sayan basit model KnotInfo'da yaklaşık %55 aldı. Özgün deneylerde (A) %52,0, (B) %51,2 çıkmıştı.
Eşlenebilir grup sayıları sayıldı; hiçbir ağın eşlenmiş çiftlerdeki başarısına bakılmadı.

## Sınırlar

K2'deki ağ Lindsay ve Ruehle'nin 2,5 milyon parametreli ağından çok küçüktür (işlemci sınırı).
Olumsuz bir K2 yalnız bu ağ ve bu eğitim süresi için geçerlidir.
