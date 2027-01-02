# Kuantum: önceki çalışmalar

Bu sayfa `yayinlar.json` ve `dunyalar.json` dosyalarından üretilir, elle değiştirilmez.

## Zaten yapılmış

- Genliğin işaretini Arf'ın belirlediği en az iki kez yayımlanmış (2023, 2026). Bizim bulgumuz diye sunulmaz.

## Geliştirebileceğimiz yer

- Bir ağ bu işareti yalnız çizgeden öğrenebilir mi? Taramada bunu soran çalışma bulamadık.
- Etiketler iki determinantla kesin hesaplanır; 9 kubite kadar çizge aileleri hazır. Eğitim ve sınav aileye göre ayrılır.

## Yapılmış, tekrar etmeyelim (2)

- **[Fun with Graph States: Nonlocal Bell Pairs and the Arf Invariant](https://doi.org/10.48550/arxiv.2606.06582)**, Bartłomiej Czech ve ark., 2026 (ilgili bölümleri okundu). Çizge durumlarında bir genliğin büyüklüğünü çizgenin rankı, işaretini Arf belirler. Yazarlar sonucun daha önce başka biçimde yayımlandığını da belirtir. *Bizim için:* "İşaret Arf'tır" bizim bulgumuz diye sunulamaz. Açık kalan, bir ağın bunu çizgeden öğrenip öğrenemeyeceği. Arf tanımsız olan çizgeler ayrı tutulmalı.
- **[The Quantum States of a Graph](https://doi.org/10.3390/math11102310)**, Mohd Arif Raza ve ark., 2023 (ilgili bölümleri okundu). Çizgeden gelen kuantum durumunun katsayılarını verir; artı ve eksi sayısını Arf belirler. Arf'ı iki tamsayı determinantla hesaplayan formül de burada. *Bizim için:* Kuralın kendisi bilinen sonuç. Formül kendi sınamamızda 2, 4, 6 ve 8 köşeli çizgelerde tuttu (tests/test_yayinlar.py). Ağ için etiket üretmek bedava.

## Üzerine kurabiliriz (3)

- **[Nonstabilizerness estimation using graph neural networks](https://doi.org/10.1088/2632-2153/ae4b08)**, Vincenzo Lipardi ve ark., 2026 (yalnız özeti okundu). Kuantum devrelerinin bir kaynağını çizge ağlarıyla tahmin eder ve daha çok kubite geneller. *Bizim için:* Çizge ağı kurulumu örnek alınabilir; işareti sormamışlar.
- **[Representations of Graph States with Neural Networks](https://doi.org/10.1007/s10114-023-1353-1)**, Ying Yang, 2023 (yalnız künyesi görüldü). Çizge durumlarını sinir ağlarıyla temsil etmeyi inceler. *Bizim için:* Bizim soruya en yakın başlıklardan. İşaretin örnekten öğrenilip öğrenilmediğine bakmak için tam metni okunmalı.
- **[Mapping graph state orbits under local complementation](https://doi.org/10.22331/q-2020-08-07-305)**, Jeremy C. Adcock ve ark., 2020 (yalnız özeti okundu). 9 kubite kadar 587 çizge durumu ailesini veri ve programlarıyla yayımlar. *Bizim için:* Hazır çizge kümesi. Eğitim ve sınavı aileye göre ayırmak için uygun.

## Dikkatli kullanılacaklar (3)

- **[Exact Rank, Radical Vanishing, Arf Invariant, and Linear-Time Reduction Theorems for Graph Quadratic Forms of Odd-Cycle Families over F_2](https://doi.org/10.5281/zenodo.25457664)**, Nihat Efendiyev, 2026 (yalnız özeti okundu). Tek çevrimlerden kurulan çizgelerin Arf değerini kapalı formülle verir. *Bizim için:* Ağa sınama ailesi olabilir. Hakemsiz; önce kendimiz hesaplamalıyız. Veri ya da kod: https://doi.org/10.5281/zenodo.25457664 (CC BY 4.0)
- **[The Arf invariant is an interference pattern: Wave mechanics over a finite field](https://doi.org/10.5281/zenodo.25455951)**, Hasan Efe Karabulut, 2026 (yalnız özeti okundu). Arf'ı bir dalga girişiminin işareti olarak anlatır ve küçük bir kuantum deneyi önerir. *Bizim için:* Anlatım için güzel bir benzetme. Hakemsiz; matematiği bilinen sonuçların yeniden söylenişi.
- **[The survivor count of a binary linear code: exact structure, counting complexity, and the bridge to Clifford+T circuits](https://doi.org/10.5281/zenodo.22804144)**, N. Podgorski, 2026 (yalnız özeti okundu). Kuantum devresi toplamında kaç terimin kaldığını sayar; kalan her terimin işareti Arf'tan gelir. *Bizim için:* Hakemsiz, tek yazarlı; yalnız yön gösterir.

## Arka plan (12)

- **[Arf-Brown-Kervaire invariant on a lattice](https://doi.org/10.1103/wyp3-bptq)**, Sho Araki ve ark., 2026 (yalnız özeti okundu). Arf'ın sekiz değerli genellemesini kafes üzerinde sayısal hesaplar. *Bizim için:* Yalnız tek-çift değil mod 8 sorusu için fizik örneği.
- **[Local Equivalence of Stabilizer States: A Graphical Characterisation](https://doi.org/10.4230/lipics.stacs.2025.27)**, Nathan Claudet ve Simon Perdrix, 2024 (yalnız özeti okundu). Hangi çizge durumlarının eşdeğer olduğunu çizge işlemleriyle tanımlar. *Bizim için:* Çizge verisi üretirken aynı durumu iki kez saymamak için.
- **[U(1) spin Chern-Simons theory and Arf invariants in two dimensions](https://doi.org/10.1016/j.nuclphysb.2020.115272)**, Takuya Okuda ve ark., 2021 (yalnız özeti okundu). Arf ile değiştirilen iki boyutlu kuramların hesaplarını yapar. *Bizim için:* Kuramsal arka plan.
- **[Quantum algorithms for learning the algebraic normal form of quadratic Boolean functions](https://doi.org/10.1007/s11128-020-02778-3)**, Xuexuan Hao ve ark., 2020 (yalnız künyesi görüldü). Karesel Boole formülünü kuantum algoritmasıyla öğrenir. *Bizim için:* Klasik ağa karşı kuantum taban.
- **[A web of 2d dualities: Z₂ gauge fields and Arf invariants](https://doi.org/10.21468/scipostphys.7.1.007)**, Andreas Karch ve ark., 2019 (yalnız özeti okundu). İki boyutlu fizik kuramları arasındaki eşdeğerlikleri Arf üzerinden kurar. *Bizim için:* Kuramsal arka plan.
- **[The Arf-Brown TQFT of pin⁻ surfaces](https://doi.org/10.1090/conm/718/14478)**, Arun Debray ve Sam Gunningham, 2018 (yalnız özeti okundu). Arf-Brown değişmezini veren alan kuramını inceler. *Bizim için:* Kuramsal arka plan.
- **[The quantum query complexity of learning multilinear polynomials](https://doi.org/10.1016/j.ipl.2012.03.002)**, Ashley Montanaro, 2012 (yalnız künyesi görüldü). Çok doğrusallı polinomları öğrenmek için gereken kuantum soru sayısını inceler. *Bizim için:* Kaç örnek gerektiğinin kuramsal sınırı.
- **[On the optimality of the Arf invariant formula for graph polynomials](https://doi.org/10.1016/j.aim.2010.06.021)**, Martin Loebl ve Gregor Masbaum, 2011 (yalnız künyesi görüldü). Çizge polinomlarında Arf formülünün en iyi olup olmadığını inceler. *Bizim için:* Kaç terimin zorunlu olduğuna dair bir sınır; ağ büyüklüğü tartışmasına bağlanabilir.
- **[Weight of quadratic forms and graph states](https://doi.org/10.1103/physreva.80.052309)**, Alessandro Cosentino ve Simone Severini, 2009 (yalnız özeti okundu). Karesel formun ağırlığı ile çizge durumunun dolanıklığı arasında bağ kurar. *Bizim için:* Büyüklük tarafının öncülü.
- **[Quantum Algorithms to Solve the Hidden Shift Problem for Quadratics and for Functions of Large Gowers Norm](https://doi.org/10.1007/978-3-642-03816-7_56)**, Martin Rötteler, 2009 (yalnız künyesi görüldü). Karesel fonksiyonlarda gizli kaymayı bulan kuantum algoritmaları. *Bizim için:* Bükük fonksiyonların kuantum tarafı.
- **[On Self-Dual Quantum Codes, Graphs, and Boolean Functions](https://doi.org/10.48550/arxiv.quant-ph/0503236)**, Lars Eirik Danielsen, 2005 (yalnız özeti okundu). Kuantum kodlarını çizgeler ve Boole fonksiyonlarıyla eşler, 12 uzunluğa kadar sınıflandırır. *Bizim için:* Kuantum ve Kriptoloji dünyaları arasındaki hazır köprü.
- **[Multiparty entanglement in graph states](https://doi.org/10.1103/physreva.69.062311)**, M. Hein ve ark., 2004 (yalnız özeti okundu). Çizge durumlarının dolanıklığını inceleyen temel çalışma. *Bizim için:* Temel kaynak.
