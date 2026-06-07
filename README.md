BVS Vinç Sistemleri İmalat Simülasyonu Projesi
Bu projede, Bülbüloğlu Vinç Sistemleri (BVS) firmasının imalat sürecini modelleyen ve vinç üretim sürelerini tahmin eden bir Python kütüphanesi geliştirdim. Fabrika sahasındaki B1M41 (Monoray) ve B1A41 (Arabalı) vinçlerin operasyon akış şemalarını, öncül-ardıl ilişkilerini ve işlem sürelerini (boya ve montaj gibi elenmesi gereken süreçler filtrelenmiş olarak) doğrudan kütüphanenin veri katmanına (bvs/data.py) gömülü sabit istatistiksel matrisler olarak entegre ettim. Böylece kütüphane, çalışmak için dışarıdan herhangi bir Excel veya CSV dosyasına ihtiyaç duymaz; BVS'nin gerçek saha parametrelerini kendi içinde barındırarak bağımsız ve taşınabilir bir paket olarak simülasyon üretir.

Proje, kılavuzda istenen 6 temel ders çıktısını karşılayacak şekilde kurulabilir bir paket yapısında tasarlanmıştır.

Projede Yer Alan Ders Çıktıları ve Kod Eşleşmeleri
1. Object-Oriented Programming (OOP)
Kodun Olduğu Yer: bvs/core.py (İçindeki BaseCrane, MonorailCrane ve TrolleyCrane sınıfları)

Açıklama: Projenin temelini nesne yönelimli programlama üzerine kurdum. BaseCrane adında soyut bir üst sınıf oluşturdum ve vinç tiplerini bu sınıftan türeterek kalıtım (Inheritance) kullandım. Sınıfların içindeki değişkenleri dışarıya kapatarak kapsülleme (Encapsulation) sağladım. fit veya simulate mantığında polimorfizmden yararlandım.

2. Functional Programming (Fonksiyonel Programlama)
Kodun Olduğu Yer: bvs/data.py (İçindeki load_clean_stats ve process_results_pipeline fonksiyonları)

Açıklama: Hocamızın belirttiği gibi "Boya", "Boya Kuruma" ve "Montaj" gibi süreçleri hesaplamadan çıkarmak için fonksiyonel programlama yaklaşımını seçtim. Burada yazdığım fonksiyonlar tamamen saf fonksiyondur (Pure Function), dışarıdaki bir değişkeni değiştirmezler. Ayrıca simülasyon çıktılarını listeye dönüştürürken map yapısını kullandım.

3. Concurrency (Eşzamanlılık)
Kodun Olduğu Yer: bvs/core.py (İçindeki simulate_batch_parallel metodu)

Açıklama: Kullanıcı aynı anda çok sayıda (örneğin 50-100 adet) vinç üretimi simüle etmek istediğinde işlemcinin yorulmaması ve sistemin hızlı çalışması için concurrent.futures kütüphanesinden ThreadPoolExecutor kullandım. Böylece her bir vincin üretim hesaplaması arka planda paralel thread'ler halinde eşzamanlı olarak çalışıyor.

4. Recursion (Özyineleme)
Kodun Olduğu Yer: bvs/core.py (İçindeki _resolve_tree_delay_recursive fonksiyonu)

Açıklama: Veri tablosunda gördüğümüz Öncül ve Ardıl (Predecessor/Successor) ilişkisi aslında bir ağaç yapısı oluşturuyor. Bir parçanın üretilmesi, kendinden önceki alt parçaların bitmesine bağlı olduğu için bu montaj hiyerarşisini ve birikimli gecikme sürelerini çözmek amacıyla kendi kendini çağıran özyinelemeli (recursive) bir fonksiyon yazdım.

5. SOLID Prensiplerine Uygunluk
Açıklama: Kodun spagettiye dönüşmemesi için Tek Sorumluluk (Single Responsibility) ilkesine dikkat ettim. Veri işleme mantığını data.py içine, simülasyonun ana motorunu core.py içine ve dosya kaydetme işlerini utils.py içine koyarak her dosyaya tek bir görev verdim. Üst seviye modüller alt modüllere değil, soyut sınıflara bağımlı kılındı.

6. Tasarım Desenleri (Design Patterns)
Kodun Olduğu Yer: bvs/core.py (İçindeki CraneFactory ve ProductionTimeStrategy yapıları)

Açıklama: Projede iki farklı tasarım deseni kullandım. Birincisi Factory Pattern; kullanıcı vinç nesnesini doğrudan oluşturmak yerine fabrika sınıfına vinç adını gönderiyor ve nesne otomatik üretiliyor. İkincisi Strategy Pattern; üretim sürelerini rastgele simüle ederken kullanılacak matematiksel dağılım modelini esnek ve değiştirilebilir kılmak için strateji deseniyle enjekte ettim.