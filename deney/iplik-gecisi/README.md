# İplik geçişi Arf'ı ne sıklıkla değiştirir?

Rastgele kapalı halkalarda tek iplik geçişi yapıp Arf'ın değişme sıklığını ölçen, yapay
zekâ kullanmayan bir deney işçisi. Soru ve ölçütler sonuçlardan önce yazıldı:
[HIPOTEZ.md](HIPOTEZ.md).

| Dosya | İşi |
|---|---|
| `cekirdek.py` | Halka üretimi, yakın geçiş, Arf. Dondurulmuştur. |
| `isci.py` | Blokları koşar, kaydeder, birleştirir, sonunda hüküm verir. |
| `izgara_tablolari.py` | Yayımlanmış ızgara tablolarını Arf'a göre okur. |
| `kurulum/` | Sunucu (Docker) ve Mac için çalıştırma dosyaları. |

## Kullanım

Sunucu, `kurulum/` içinde:

    docker compose up -d --build       # başlat ya da sürdür
    docker compose stop                # durdur (biten bloklar korunur)
    docker compose run --rm isci durum # ilerleme

Mac, yine `kurulum/` içinde: bir kez `./mac.sh kur`, sonra `./mac.sh`. Durdurmak için Ctrl-C.

İşçi yük, ısı ya da bellek sınırı aşılınca kendiliğinden bekler. Yarım kalan blok atılır,
bitenler tekrar koşulmaz. Mac sondan, sunucu baştan başlar; iki makine haberleşmeden
ortada buluşur. İki dosya `isci.py birlestir` ile birleşir, aynı blok bir kez sayılır.
Oranlar bütün bloklar bitmeden gösterilmez; `isci.py hukum` erken çağrılırsa reddeder.

Testler: depo kökünde `pytest tests/test_iplik_gecisi.py`.

İşlemci türü farkı, sınırdaki bir bölmede son basamağı ve seçilen geçişi değiştirebilir.
Birleştirme böyle blokları sayıp bildirir, ad sırasında ilk dosyanınkini tutar.
