# Dondurulmuş soru: iplik geçişi Arf'ı ne sıklıkla değiştirir?

Bu dosya hiçbir değişme oranı görülmeden yazıldı ve donduruldu (2 Ocak 2027). Özeti
`DONDURMA.sha256` içindedir. Sonradan değişirse hüküm komutu çalışmaz.

## Soru

Halka biçimli bir DNA'da iki iplik birbirine değecek kadar yaklaşıyor ve biri ötekinin
içinden geçiyor. Düğümün Arf değeri hangi sıklıkla değişir? Halka uzadıkça bu oran yazı
turaya (%50) mı gider, yoksa altında mı durur?

## Bilinen matematik (bizim bulgumuz değil)

Bir çaprazlama değişince c2, o çaprazlama yönlü düzleştirildiğinde çıkan iki halkanın
bağlanma sayısı kadar değişir. Arf = c2 mod 2 olduğundan **Arf ancak o bağlanma sayısı
tekse değişir**. Ölçtüğümüz şey bu kuralın rastgele halkalardaki sıklığıdır.

## Model

- **Halka (asıl):** n köşeli kapalı Gauss çokgeni. Bağımsız ve kesin örneklenir, ısınma
  süresi yoktur. Kenarın karekök ortalama boyu 1 birimdir (DNA'da kabaca 100 nm).
- **Halka (sağlama):** eş kenarlı kapalı çokgen (Cantarella ve ark. 2016 yöntemi).
- **Yakın geçiş:** komşu olmayan, en yakın noktaları iki kenarın da içinde kalan ve
  aralığı 0,1'den küçük olan kenar çiftlerinden biri eşit olasılıkla seçilir. Geçiş bu en
  kısa aralık boyunca yapılır. Molekül başına bir geçiş sayılır. Böyle bir çifti olmayan
  molekül oranın paydasına girmez, sayısı ayrıca bildirilir.
- **Karşılaştırma (rastgele çaprazlama):** aynı molekülün sabit yönden çiziminde, uzaklığa
  bakılmadan eşit olasılıkla seçilen bir çaprazlama değiştirilir.
- **İlmek boyu s:** geçişin ayırdığı iki parçadan kısa olanın kenar sayısı.

DNA'nın sertliği, kalınlığı ve enzimin seçiciliği modelde yoktur. Sonuç "gerçek enzim
böyle yapar" diye okunamaz; rastgele geçiş için bir taban çizgisidir.

## Öngörüler ve ölçütler

Oranlar q ile, aralıklar %99 güvenle (Wilson; farklarda normal yaklaşım). Arada kalan
her sonuç **belirsiz** sayılır.

| Öngörü | Desteklenir | Çürür |
|---|---|---|
| 1. Yazı turanın altında kalır: q_yakın(2048) | aralık tümüyle 0,40'ın altında | tümüyle 0,40'ın üstünde |
| 2. Doyar: q_yakın(2048) − q_yakın(1024) | aralık tümüyle 0,02'nin altında | tümüyle 0,02'nin üstünde |
| 3. Uzun ilmekte yazı turadır: n = 2048, s ≥ 512 | aralık tümüyle 0,45–0,55 içinde | tümüyle dışında |
| 4. Yakınlık önemlidir: q_rastgele(2048) − q_yakın(2048) | aralık tümüyle 0,10'un üstünde | tümüyle 0,10'un altında |

**Gerekçe:** rastgele bir halkada s kenar ayrık iki noktanın değme olasılığı s^(−3/2) ile
düşer. Geçişlerin çoğu kısa ilmeklerdedir ve kısa ilmek halkanın kalanına seyrek dolanır.

## Örneklem ve durma kuralı

- Gauss: n = 64, 128, 256, 512, 1024, 2048; her boyda 1000 blok × 100 molekül.
- Eş kenarlı: n = 64, 128, 256; aynı sayıda. Öngörülere girmez, tabloda yan yana verilir.
- Hüküm bir kez, **bütün bloklar bitince** verilir. `durum` komutu o ana kadar yalnız
  ilerlemeyi gösterir, oranları göstermez.
- Her bloğun tohumu (kök 20270102, model, n, blok) ile sabittir.
- Her blokta bir molekülde Arf iki ayrı bakış yönünden ve geçişten sonra baştan
  hesaplanır. Tek uyuşmazlık bile varsa hüküm verilmez, nedeni araştırılır.
- Küçük deneme ayrı kökle (1) koşulur ve hükme katılmaz.

## Yan çalışma: yayımlanmış ızgara tabloları

Barbensi ve ark. 2020 tablolarında düğüm adları Arf'a çevrilir. 8'den çok çaprazlamalı
düğümler orada "other" diye toplandığı için Arf'ları bilinmez; oran bu yüzden alt ve üst
sınırla verilir.

- **Öngörü T:** kancalı (en sıkı) geçişte 0→1 oranı rastgeleden düşük, 1→0 oranı
  yüksektir. Yalnız iki ucu da adlı geçişler sayılır. "other" başlangıçlı geçiş payının
  rastgele tabloda %10'dan az olduğu **bütün** ızgara boylarında iki eşitsizlik de
  tutarsa desteklenir, birinde bile ters çıkarsa çürür.
- Önceden bildiğimiz: makalenin metninden, 6'lık ızgarada düğümsüz halkadan geçişlerin
  yaklaşık %91,7'sinin türü değiştirmediğini ve kancalı geçişin düğümü azalttığını
  okuduk. Yani Öngörü T tam kör değildir; tabloların sayılarına bakılmadı.
