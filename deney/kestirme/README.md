# Öğrenme mi, kestirme yol mu? (K1, K2, K3)

*Three frozen-threshold experiments asking whether a small transformer's above-chance Arf accuracy is
learning or a letter-counting shortcut. Code, raw results and logs.*

Sinir ağları örgü sözcüğünden Arf'ı yazı turadan biraz iyi biliyor. Bu klasör, o küçük fazlalığın
nereden geldiğini soran üç deneyin kodunu, ham sonuçlarını ve günlüklerini taşır. Sorular ve eşikler
[HIPOTEZ-2.md](HIPOTEZ-2.md) dosyasında. Tasarımı ve kodu Claude yazdı, yeni ana soruyu Metin onayladı.
**Hakem denetiminden geçmedi, bağımsız tekrarı yapılmadı.**

## Sonuçlar

| Deney | Ne bulundu | Önceden yazılan eşiğe göre |
|---|---|---|
| K1 | Harf sayıları aynı, Arf'ı farklı çiftlerde ağ %51,5 (%90 güven aralığı 50,1-52,9). Bütün düğümlerde ağ %54,5, yalnız harf sayan model %55,5 | Desteklendi, sınıra çok yakın (eşik %53) |
| K2 | 10 binden 1 milyona çıkan veriyle genel başarı %60,0'dan %64,5'e çıktı; aynı çiftlerde %50,5'te kaldı | Desteklendi |
| K3 | Yalnız Arf %51,7, toplam sayım %55,3, her çifti ayrı öğretmek %98,8 (3 tohumun ortancası) | Desteklendi |

## Yeniden koşmak

```bash
pip install torch scikit-learn "database_knotinfo==2026.12.16"
cd deney/kestirme
python deney.py k1 --deneme     # hızlı duman testi, sonuç yazmaz; k2 ve k3 için de var
python deney.py k1              # asıl koşu, sonuclar/k1.json dosyasının üstüne yazar
python gradyan_kontrol.py       # betimsel gradyan ölçümü
```

Özgün koşu: torch 2.12.1, yalnız işlemci, dört iş parçacığı (`IS_PARCACIGI` ile değişir). K1 yaklaşık 26
dakika, K2 yaklaşık 74 dakika sürdü. Başka makinede küçük sayı farkları beklenir.

K3'ün tohum 11 ve 12 koşuları, süreyi kısaltmak için `k3_tohum.py` ile ayrı işlemlerde koşuldu. Günlüklerden
`k3.json` şöyle kurulur:

```bash
python k3_tohum.py birlestir sonuclar/gunluk/k3*.log
```

## Dondurma

`deney.py` asıl koşudan önce `DONDURMA.sha256` özetlerini denetler; hipotez, deney ya da veri dosyası
değişmişse durur. Bu üç dosyayı değiştirmeyin, değişiklik için kopya alın.

Dosyalar 1 Ocak 2027'de, koşulardan önce özel bir depoda donduruldu. Buraya **sonuçlardan sonra** kondu; yani
bu deponun geçmişi, eşiklerin önceden yazıldığını bağımsız olarak kanıtlamaz.

## Sınırlar

- Ağ yaklaşık 100 bin parametreli. Sonuçlar yalnız bu boyut ve eğitim süresi için geçerlidir; Lindsay ve
  Ruehle'nin yaklaşık 2,5 milyon parametreli ağının %62'sini açıklamaz.
- Eşlenmiş çiftler yalnız harf sayımını dışlar, başka kestirme yolları dışlamaz.
- K3'te kural çift etiketlerinde hazırdır ve tekliği biz alırız: ağ kuralı keşfetmiş olmaz. Düğümler rastgele
  bölündü, benzer düğümler iki tarafta da bulunabilir.
- `gradyan-kontrol.json`: bu ölçü gerçek etiketi karıştırılmış etiketten ayıramadı.
- 14 çaprazlamalı mühürlü sınama kümesi kullanılmadı.
