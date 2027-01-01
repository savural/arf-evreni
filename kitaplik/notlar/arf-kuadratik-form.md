# Arf değişmezi: ikili formüller

İlgili araştırmalar: Kriptoloji, Kuantum.

Değişkenleri yalnız 0 ve 1 olan ikinci dereceden bir formül düşünün. Uygun değişkenlerle Q = x₁y₁ + … + xₘyₘ + (tek bitlik terimler) biçimine gelir. Arf değeri, her (x, y) çiftindeki iki tek bitlik terimin çarpımlarının toplamının tekliğidir.

| Bilgi | Durum |
|---|---|
| Arf = Σ Q(eᵢ)Q(fᵢ) mod 2 | Codex Wiki'den; aşağıdaki iki satır bu tanımla hesaplandı |
| 2m değişkende Arf = 0 olan 2^(m−1)(2^m+1), Arf = 1 olan 2^(m−1)(2^m−1) form vardır | m = 1, 2, 3 için hepsi sayılarak doğrulandı: 3/1, 10/6, 36/28 |
| Arf, formülün çoğunlukla verdiği cevaptır | m = 1, 2, 3 için hepsinde doğrulandı |

Uyarı: Bu formüller şifrelemedeki "bükük" (bent) fonksiyonların en basit türüdür. Sage'in `BooleanFunction` sınıfı büküklüğü ve doğrusal olmama ölçüsünü hesaplar.

Kaynak: codex-kuadratik (kaynaklar.json).
