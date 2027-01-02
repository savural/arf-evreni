# Ham eğri: önceki çalışmalar

Bu sayfa `yayinlar.json` ve `dunyalar.json` dosyalarından üretilir, elle değiştirilmez.

## Zaten yapılmış

- Koordinattan düğüm türü tanımak yapılmış: dönüştürücü ağla ortalama yüzde 99,4.
- Koordinattan Arf'a giden kesin bir integral formülü var. Ağın hedefi formülü bulmak değil, öğrenip öğrenemediğini ölçmek.

## Geliştirebileceğimiz yer

- Yüzde 95 hedefi, geometri ipuçları dengelenmiş bir sınavda ölçülsün. Aynı sınavda öteki yöntemler yazı turaya düşmüştü.
- Önce ikinci Vassiliev değişmezini, sonra onun tek ya da çift oluşunu öğretmek.

## Yapılmış, tekrar etmeyelim (3)

- **[Generating knotted polymer and protein structures by machine learning](https://doi.org/10.1038/s42004-026-02082-8)**, Zhiyu Zhang ve ark., 2026 (ilgili bölümleri okundu). Dönüştürücü ağ, 100 ile 1000 boncuk arası zincirlerde sekiz düğüm türünü ortalama yüzde 99,4 tanır. Eğitimde 2,4 milyon örnek üretilmiştir. *Bizim için:* Koordinattan düğüm tanımanın en güçlü tabanı. Arf sorulmamış. Başarı fizik benzetimi verisinde ölçülmüş; dengeli veride sınanmalı.
- **[Vassiliev measures of complexity of open and closed curves in 3-space](https://doi.org/10.1098/rspa.2021.0440)**, Eleni Panagiotou ve Louis Hirsch Kauffman, 2021 (yalnız özeti okundu). Mod 2'si Arf olan değişmezi doğrudan eğrinin koordinatlarından hesaplayan bir integral verir; açık eğrilerde de çalışır. *Bizim için:* Koordinattan Arf'a kesin formül var. Ağın işi bunu bulmak değil, öğrenip öğrenemeyeceğini göstermek. Formül hazır bir öğretmen ve ara denetim.
- **[Identifying knot types of polymer conformations by machine learning](https://doi.org/10.1103/physreve.101.022502)**, Olafs Vandans ve ark., 2020 (yalnız özeti okundu). 100 boncuklu zincirlerde beş düğüm türünü yüzde 99'un üstünde tanır. *Bizim için:* Bu sınıflandırma yapılmış. Kestirme ipucu uyarısı bu veri için de geçerli.

## Üzerine kurabiliriz (2)

- **[Shortcut learning in geometric knot classification](https://doi.org/10.1088/2632-2153/ae622d)**, Djordje Mihajlovic ve Davide Michieletto, 2026 (ilgili bölümleri okundu). Koordinattan düğüm tanıyan ağların yüzde 99'luk başarısının kıvrılma ve büyüklük gibi kestirme ipuçlarından geldiğini gösterir. İpuçları dengelenince koordinat ağı yazı turaya (yüzde 49,9) düşer. *Bizim için:* Ham eğri hedefimiz için en önemli uyarı. Yüzde 95 ancak geometrisi dengelenmiş bir sınavda anlam taşır. Hazır kümelerinde yalnız düğümsüz halka ve yonca düğümü var; Arf için daha çok düğüm türü üretmek gerekir. Veri ya da kod: https://github.com/djordjepmihajlovic/GEOKNOT (MIT)
- **[Revisiting the second Vassiliev (In)variant for polymer knots](https://doi.org/10.1088/1751-8121/ad4d32)**, Alexander R. Klotz ve Benjamin Estabrooks, 2024 (yalnız özeti okundu). Aynı değişmezin açık zincirlerde hızlı hesabını DNA benzeri benzetimlerde kullanır. *Bizim için:* Ham eğri için ara hedef: önce bu sayıyı öğret, sonra tek ya da çift oluşunu oku.

## Arka plan (12)

- **[Writhe-based polymer link classification using machine learning](https://doi.org/10.1063/5.0353566)**, Jack Beda ve ark., 2026 (yalnız özeti okundu). Kıvrılma matrisinden ilk altı halkayı yüzde 97 tanır; eğri gürültüyle bozulunca başarı hızla düşer. *Bizim için:* Gürültü sınavı bizim eğri deneyimize de eklenebilir.
- **[A persistent homology signature of knotting](https://doi.org/10.1098/rsif.2026.0715)**, Aurelie Jodelle Kemme ve ark., 2026 (yalnız özeti okundu). Nokta bulutunun delik yapısından düğümlülük izi arar. *Bizim için:* Farklı bir öznitelik adayı.
- **[The Gordian Knot for VLMs: Diagrammatic Knot Reasoning as a Hard Benchmark](https://doi.org/10.48550/arxiv.2605.09900)**, Hao Liu ve Jicheng Liu, 2026 (yalnız özeti okundu). Görüntü okuyan büyük yapay zekâ modellerini düğüm çizimlerinde sınar; çoğu görevde rastgeleye yakın kalırlar. *Bizim için:* "Hazır bir yapay zekâya resmi gösterelim" yolu denenmiş ve zayıf. 14 çaprazlamalı düğümler de içerebilir, eğitime alınmaz.
- **[EuLearn: a 3D database for learning Euler characteristics](https://doi.org/10.1088/2632-2153/ae622e)**, Pablo Suárez–Serrato ve ark., 2026 (yalnız özeti okundu). Düğümlü yüzeylerden oluşan açık bir 3B veri kümesi; yaygın ağlar cins sayısını kötü tahmin eder. *Bizim için:* Yüzey verisi; ileride Arf'ın yüzey tanımı için denenebilir. Veri ya da kod: https://github.com/appliedgeometry/EuLearn_db (lisans denetlenmedi)
- **[Variational autoencoders understand knot topology](https://doi.org/10.1103/mdpw-lvcy)**, Anna Braghetto ve ark., 2025 (yalnız özeti okundu). Düğüm koordinatlarından öğrenen bir ağın iç haritasında düğüm ailelerinin kümelendiğini gösterir. *Bizim için:* İç temsilde Arf'ın ayrışıp ayrışmadığına bakmak yeni olur.
- **[The space writhes and signatures of polymer knots](https://doi.org/10.1140/epjb/s10051-025-00942-1)**, Finn Thompson ve ark., 2025 (yalnız künyesi görüldü). Polimer düğümlerinde kıvrılma ile imza arasındaki ilişkiyi inceler. *Bizim için:* İmza için yapılanın Arf için yapılmamış karşılığı sorulabilir.
- **[Knots and θ-Curves Identification in Polymeric Chains and Native Proteins Using Neural Networks](https://doi.org/10.1021/acs.macromol.3c02479)**, Fernando Bruno da Silva ve ark., 2024 (yalnız özeti okundu). Açık zincirlerde ve proteinlerde düğüm tanır. *Bizim için:* Protein verisine açılmak istersek.
- **[Geometric learning of knot topology](https://doi.org/10.1039/d3sm01199b)**, Joseph Lahoud Sleiman ve ark., 2024 (yalnız özeti okundu). Eğriyi kıvrılma matrisiyle gösterince polinomların ayıramadığı düğümleri bile ayırır. *Bizim için:* Koordinat yerine kıvrılma matrisi vermek güçlü bir seçenek, ama aynı kestirme yol uyarısı bu gösterimi de kapsıyor.
- **[Machine Learning Understands Knotted Polymers](https://doi.org/10.1021/acs.macromol.2c02555)**, Anna Braghetto ve ark., 2023 (yalnız özeti okundu). Sıkışık zincirlerde düğüm tanır; yanlışlar çoğunlukla aynı aileden çıkar. *Bizim için:* Hataların Arf değerine göre dağılımına bakılmamış.
- **[The second Vassiliev measure of uniform random walks and polygons in confined space](https://doi.org/10.1088/1751-8121/ac4abf)**, Philip Smith ve Eleni Panagiotou, 2022 (yalnız özeti okundu). Kapalı hacimde uzun rastgele zincirlerde bu değişmezin uzunluğun karesiyle büyüdüğünü kanıtlar. *Bizim için:* Uzun eğrilerde sayım büyür ve tek-çift okuması zorlaşır; 30 kenar seçimimiz için gerekçe.
- **[A study of polymer knots using a simple knot invariant consisting of multiple contour integrals](https://doi.org/10.1088/1742-5468/2013/10/p10010)**, Yani Zhao ve Franco Ferrari, 2013 (yalnız özeti okundu). Basit bir düğüm değişmezini eğri üzerinden integrallerle hesaplar. *Bizim için:* Koordinattan doğrudan hesabın erken örneği.
- **[A Statistical Study of Random Knotting Using the Vassiliev Invariants](https://doi.org/10.1142/s0218216594000241)**, Tetsuo Deguchi ve Kyoichi Tsurusaki, 1994 (yalnız özeti okundu). Rastgele çokgenlerin hangi düğüm olduğunu Vassiliev değişmezleriyle ayırıp olasılıklarını ölçer. *Bizim için:* Rastgele eğride düğüm türü dağılımı ölçülmüş; Arf dağılımı ayrıca verilmemiş görünüyor.
