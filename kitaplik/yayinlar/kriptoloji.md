# Kriptoloji: önceki çalışmalar

Bu sayfa `yayinlar.json` ve `dunyalar.json` dosyalarından üretilir, elle değiştirilmez.

## Zaten yapılmış

- Karesel formülü az soruyla bulan, en iyiye yakın algoritma yayımlanmış.
- Ağla doğrusal olmama tahmini 4 ve 5 bitte yapılmış.

## Geliştirebileceğimiz yer

- Tablonun tamamı yerine yalnız birkaç yanıt gören ağ: taramada bu kurulumu bulamadık.
- Zorunlu taban: gürültüsüz 6 bitte 22 bilinmeyenli denklem çözümü. Ağın asıl şansı yanıtlar gürültülüyken olabilir.

## Yapılmış, tekrar etmeyelim (2)

- **[A near-optimal Quadratic Goldreich-Levin algorithm](https://doi.org/10.48550/arxiv.2505.13134)**, Jop Briët ve Davi Castro-Silva, 2025 (ilgili bölümleri okundu). Aynı işi n bit için yaklaşık n² soruyla yapar ve bunun en iyiye yakın olduğunu kanıtlar. Algoritma istediği noktayı sorabilir. *Bizim için:* Bizim ağ yalnız rastgele örnek görüyor, yani kurulum farklı. Gürültüsüz durumda 6 bit için 22 bilinmeyenli doğrusal denklem sistemi yeter; bu taban mutlaka raporlanmalı.
- **[Quadratic Goldreich-Levin Theorems](https://doi.org/10.1137/12086827x)**, Madhur Tulsiani ve Julia Wolf, 2014 (yalnız özeti okundu). Bir fonksiyona en yakın karesel formülü bulmanın verimli algoritmasını verir. *Bizim için:* Kuralı bulmak algoritmayla mümkün. Ağımızın karşılaştırılacağı taban bu aile.

## Üzerine kurabiliriz (3)

- **[Which functions do neural networks get wrong? A census of small networks on Boolean functions](https://doi.org/10.48550/arxiv.2612.44259)**, Miit Daga ve Swarna Priya Ramu, 2026 (ilgili bölümleri okundu). Dört ve beş girdili bütün Boole fonksiyonlarında küçük ağların hangi satırları yanlış tamamladığını sayar. Eşlikte ağ, gizlenen satırı neredeyse hep ters tahmin eder. *Bizim için:* Küçük sayımlarda gördüğümüz "ters yanıt" olgusunun genel hâli burada yapılmış. Altı girdili karesel fonksiyonlar sayımda yok; bizim kriptoloji sorumuz bir sonraki adım. Veri ya da kod: https://github.com/researchbackup27-sudo/boolean-census (MIT)
- **[Learning Nonlinearity of Boolean Functions An Experimentation with Neural Networks](https://doi.org/10.1007/978-981-92-2638-2_21)**, Sriram Ranga ve ark., 2026 (ilgili bölümleri okundu). Ağ, fonksiyonun tam tablosundan doğrusal olmayışını 4 ve 5 bitte yüzde 95'in üstünde tahmin eder; 6 bitte başaramaz. *Bizim için:* Sorumuza en yakın çalışma. Farkımız: biz tablonun yalnız birkaç satırını veriyoruz ve çoğunluğu soruyoruz. Onların 6 bitteki tıkanması karşılaştırma noktası.
- **[Fourier Analysis of Neural Distinguishers](https://doi.org/10.46586/tosc.v2026.i1.441-467)**, Yufei Yuan ve ark., 2026 (yalnız özeti okundu). Şifre ayırt eden ağların ne öğrendiğini Fourier çözümlemesiyle okur. *Bizim için:* Ağımızın karesel kuralı mı ezberi mi öğrendiğini aynı araçla okuyabiliriz.

## Dikkatli kullanılacaklar (2)

- **[Exact Rank, Radical Vanishing, Arf Invariant, and Linear-Time Reduction Theorems for Graph Quadratic Forms of Odd-Cycle Families over F_2](https://doi.org/10.5281/zenodo.25457664)**, Nihat Efendiyev, 2026 (yalnız özeti okundu). Tek çevrimlerden kurulan çizgelerin Arf değerini kapalı formülle verir. *Bizim için:* Ağa sınama ailesi olabilir. Hakemsiz; önce kendimiz hesaplamalıyız. Veri ya da kod: https://doi.org/10.5281/zenodo.25457664 (CC BY 4.0)
- **[The Arf invariant is an interference pattern: Wave mechanics over a finite field](https://doi.org/10.5281/zenodo.25455951)**, Hasan Efe Karabulut, 2026 (yalnız özeti okundu). Arf'ı bir dalga girişiminin işareti olarak anlatır ve küçük bir kuantum deneyi önerir. *Bizim için:* Anlatım için güzel bir benzetme. Hakemsiz; matematiği bilinen sonuçların yeniden söylenişi.

## Arka plan (19)

- **[Deterministic NC Quadratic Root Counting in Characteristic Two](https://doi.org/10.48550/arxiv.2609.12669)**, Sanyam Agarwal ve Gorav Jindal, 2026 (yalnız özeti okundu). İkilik karesel denklemin kök sayısını paralel ve kesin hesaplayan algoritma verir. *Bizim için:* Arf'ın hesabı kolay, bu kesin. Dolayısıyla öğrenme zorluğu hesap zorluğu değildir. Hakemsiz.
- **[On Counts and Densities of Homogeneous Bent Functions: An Evolutionary Approach](https://doi.org/10.1007/978-3-032-23604-3_14)**, Claude Carlet ve ark., 2026 (yalnız özeti okundu). Aynı dereceli terimlerden oluşan bükük fonksiyonların sayısını ve sıklığını evrimsel yöntemle inceler. *Bizim için:* Karesel ötesine geçersek kaynak.
- **[Representation vs. Architecture in Neural Differential Distinguishers](https://doi.org/10.62056/a6ksude-3)**, Alireza Shahrbejari ve Reza Ebrahimi Atani, 2026 (yalnız özeti okundu). Şifre ayırt etmede girdi gösteriminin ağın büyüklüğünden daha belirleyici olduğunu bulur. *Bizim için:* Düğümlerdeki bulgumuzla aynı yönde: gösterim ağdan önemli.
- **[Practically Solving LPN in High Noise Regimes Faster Using Neural Networks](https://doi.org/10.48550/arxiv.2303.07987)**, Haozhe Jiang ve ark., 2023 (yalnız özeti okundu). Gürültülü eşlik problemini iki katmanlı ağlarla, yüksek gürültü ve düşük boyutta klasik yöntemlerden hızlı çözer. *Bizim için:* Ağın algoritmayı geçtiği nadir durum. Yanıtlara gürültü eklenen bir kol, ağın asıl avantajını gösterebilir.
- **[SALSA: Attacking Lattice Cryptography with Transformers](https://doi.org/10.52202/068431-2535)**, Emily Wenger ve ark., 2022 (yalnız özeti okundu). Dönüştürücü ağlarla kafes tabanlı şifrelemenin küçük örneklerinde gizli anahtarı bulur. *Bizim için:* Modüler aritmetik öğrenmenin güvenlik tarafı.
- **[A Deeper Look at Machine Learning-Based Cryptanalysis](https://doi.org/10.1007/978-3-030-77870-5_28)**, Adrien Benamira ve ark., 2021 (yalnız künyesi görüldü). Yapay öğrenmeyle şifre çözümlemesinin neye dayandığını inceler. *Bizim için:* Yorumlama örneği.
- **[Quantum algorithms for learning the algebraic normal form of quadratic Boolean functions](https://doi.org/10.1007/s11128-020-02778-3)**, Xuexuan Hao ve ark., 2020 (yalnız künyesi görüldü). Karesel Boole formülünü kuantum algoritmasıyla öğrenir. *Bizim için:* Klasik ağa karşı kuantum taban.
- **[Understanding Boolean Function Learnability on Deep Neural Networks: PAC Learning Meets Neurosymbolic Models](https://doi.org/10.48550/arxiv.2009.05908)**, Márcio Nicolau ve ark., 2020 (yalnız özeti okundu). Derin ağların mantık formüllerini ne kadar öğrenebildiğini dener. *Bizim için:* Genel Boole fonksiyonu öğrenme tabanı; karesel formüllere özel değil.
- **[Bent Function Synthesis by Means of Cartesian Genetic Programming](https://doi.org/10.1007/978-3-319-10762-2_41)**, Radek Hrbáček ve Vaclav Dvořák, 2014 (yalnız künyesi görüldü). Bükük fonksiyonları evrimsel programlamayla üretir. *Bizim için:* Üretme tarafı yapılmış; bizim sorumuz tanıma.
- **[The quantum query complexity of learning multilinear polynomials](https://doi.org/10.1016/j.ipl.2012.03.002)**, Ashley Montanaro, 2012 (yalnız künyesi görüldü). Çok doğrusallı polinomları öğrenmek için gereken kuantum soru sayısını inceler. *Bizim için:* Kaç örnek gerektiğinin kuramsal sınırı.
- **[Quantum Algorithms to Solve the Hidden Shift Problem for Quadratics and for Functions of Large Gowers Norm](https://doi.org/10.1007/978-3-642-03816-7_56)**, Martin Rötteler, 2009 (yalnız künyesi görüldü). Karesel fonksiyonlarda gizli kaymayı bulan kuantum algoritmaları. *Bizim için:* Bükük fonksiyonların kuantum tarafı.
- **[Symmetric Boolean Functions](https://doi.org/10.1109/tit.2005.851743)**, Anne Canteaut ve Marion Videau, 2005 (yalnız özeti okundu). Simetrik Boole fonksiyonlarının kriptografik özelliklerini sınıflandırır. *Bizim için:* Temel kaynak.
- **[On Bent and Semi-Bent Quadratic Boolean Functions](https://doi.org/10.1109/tit.2005.858929)**, Pascale Charpin ve ark., 2005 (yalnız özeti okundu). Karesel bükük ve yarı bükük fonksiyon aileleri kurar. *Bizim için:* Sınama örneği üretmek için.
- **[On Self-Dual Quantum Codes, Graphs, and Boolean Functions](https://doi.org/10.48550/arxiv.quant-ph/0503236)**, Lars Eirik Danielsen, 2005 (yalnız özeti okundu). Kuantum kodlarını çizgeler ve Boole fonksiyonlarıyla eşler, 12 uzunluğa kadar sınıflandırır. *Bizim için:* Kuantum ve Kriptoloji dünyaları arasındaki hazır köprü.
- **[Noise-tolerant learning, the parity problem, and the statistical query model](https://doi.org/10.1145/792538.792543)**, Avrim L. Blum ve ark., 2003 (yalnız özeti okundu). Gürültülü eşlik öğrenme için üstel altı bir algoritma verir. *Bizim için:* Ağ ile kesin algoritmayı karşılaştırırken taban.
- **[The Z4-linearity of Kerdock, Preparata, Goethals, and related codes](https://doi.org/10.1109/18.312154)**, A. Roger Hammons ve ark., 1994 (yalnız özeti okundu). Ünlü doğrusal olmayan kodların mod 4 doğrusal yapısını gösterir. *Bizim için:* Karesel formların kodlama kuramındaki yeri.
- **[Spreads, Translation Planes and Kerdock Sets. II](https://doi.org/10.1137/0603032)**, William M. Kantor, 1982 (yalnız özeti okundu). Kerdock kümeleri için yeni yapılar verir. *Bizim için:* Birbirinden uzak karesel formlar üretmek için.
- **[On “bent” functions](https://doi.org/10.1016/0097-3165%2876%2990024-8)**, Oscar S. Rothaus, 1976 (yalnız künyesi görüldü). Bükük fonksiyonları tanımlayan makale. *Bizim için:* Temel kaynak.
- **[Untersuchungen über quadratische Formen in Körpern der Charakteristik 2. (Teil I.)](https://doi.org/10.1515/crll.1941.183.148)**, Cahït Arf, 1941 (yalnız künyesi görüldü). Arf değişmezinin tanımlandığı özgün makale. *Bizim için:* Temel kaynak.
