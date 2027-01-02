# Arf kitaplığı

Arf evreninin içine aldığı bilgi. İki rafı var, çünkü ikisi farklı işe yarar:

- **Bilgi rafı** (`notlar/`): Claude’un ve katılımcıların okuduğu kısa notlar. Sinir ağı bunları okumaz; araştırmayı yürütenin daha hızlı ve hatasız ilerlemesini sağlar.
- **Veri rafı**: ağın eğitildiği, etiketi hesaplanmış düğümler. Ağı yalnız bu raf eğitir.

Bilgi rafında ayrıca [yayinlar/](yayinlar/README.md) var: altı dünyanın her biri için daha önce yapılmış çalışmalar, tekrar etmeyeceklerimiz ve geliştirebileceklerimiz. Yeni bir deneyden önce oraya bakılır.

`kaynaklar.json` her kaynağın rafını, lisansını ve durumunu tutar. `dogrula/dogrula.py` notlardaki sınanabilir iddiaları yeniden hesaplar.

## Yeni bilgi nasıl girer

1. Kaynak `kaynaklar.json`'a yazılır: adres, lisans, raf, hangi araştırmaya yaradığı.
2. Ondan alınan her bilgi kendi cümlemizle nota geçer ve üç durumdan birini alır: **hesapla doğrulandı**, **yayından okundu**, **doğrulanmadı**.
3. Hesaplanabilen her iddia `dogrula/dogrula.py`'ye bir sınama olarak eklenir.
4. Arf ile ilgisi bulunmayan kaynak "alınmadı" diye, nedeniyle kaydedilir. Böylece aynı kaynak ikinci kez incelenmez.

## Değişmez kurallar

- Mühürlü 14 çaprazlamalı sınama kümesi (SnapPy tablosu) hiçbir eğitime girmez.
- Rastgele üretilen bir çizim tesadüfen mühürlü bir düğümü gösterebilir. Yeni bir eğitim kümesi kullanılmadan önce bu örtüşme denetlenmeli ya da raporda belirtilmeli. Bugün böyle bir denetim yok.
- GPL kod ve hazır düğüm tabloları MIT lisanslı depoya kopyalanmaz. Betik onları kurar ve çağırır.
- Yapay zekâ yazımı metin tek başına dayanak sayılmaz.

## Lisans

Notlar ve sicil depodaki öteki belgeler gibi CC BY 4.0. `dogrula/` klasörü SnapPy'yi içe aktardığı için GPL-2.0-or-later.

```bash
pip install snappy numpy
python kitaplik/dogrula/dogrula.py
```
