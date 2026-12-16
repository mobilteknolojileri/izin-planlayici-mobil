# 18 Play'e yükleme hazırlığı

Bağımlılık: 17.

Durum: üretimde yayında. 1.0.0 (versionCode 5) 15 Aralık 2026'da %100 kullanıma sunuldu ve Google Play'de herkese açık. Kapalı test şartı tamamlandı, TheClosedTest takası artık yapılmaz. Satıcı statüsü beyanı yapılmadı. Beyan yapılmazsa uygulama Google Play'den kaldırılır. Beyanı sadece hesap sahibi yapabilir, son tarih 1 Şubat 2027. Play Console üretim sürümü için uçtan uca ekran önerisi gösteriyor, bu öneri yayını engellemiyor.

## Yapılacaklar

1. Upload keystore `~/.keystores/izin-planla/` altında, şifreleri aynı klasördeki `key.properties` dosyasında. `android/key.properties` bu dosyanın kopyasıdır ve `.gitignore`'dadır. Klasörü şifre yöneticisine veya şifreli bir yedeğe kopyala, çünkü anahtar kaybolursa Play Console'dan upload key sıfırlama talebi açmak gerekir.
2. `android/app/build.gradle.kts` release signing'i `key.properties`'ten okusun.
3. `pubspec.yaml`'daki build numarası her Play yüklemesinde bir artar, çünkü Play aynı versionCode'u ikinci kez kabul etmez. Dahili test 2, kapalı test 3 ve 4, üretim 5 ile yüklendi. Sonraki yükleme 6 ile yapılır.
4. Gizlilik politikasını GitHub Pages ile repo üzerinden yayınla, URL'yi Play Console'a gir.
5. Kök `README.md`'yi tamamla: ekran görüntüleri, Play linki, CI ve lisans rozetleri.
6. Play Console adımları için kullanıcıya tek numaralı liste hazırla:
   - Uygulama oluştur (ad, dil: Türkçe, ücretsiz)
   - Uygulama içeriği beyanları (gizlilik politikası, reklam yok, Data safety, içerik derecelendirme, hedef kitle, finansal özellikler: yok)
   - Store listesi (task 15 çıktısı, task 17 ekran görüntüleri)
   - Closed testing sürümü oluştur, AAB yükle, test kullanıcılarını ekle, incelemeye gönder
   - Hesap 13 Kasım 2023'ten sonra açılmış kişisel hesapsa production başvurusundan önce en az 12 test kullanıcısı 14 gün kesintisiz kapalı teste katılmış olmalı. Test kullanıcısı listesi bu yüzden erken hazırlanır.

## TheClosedTest takası

İzin Planla, MuMu'daki TheClosedTest uygulamasında listelidir ve 12 farklı geliştiriciye takas isteği gönderildi. Takasları ajan yürütür. Kullanıcı her gün bir oturum açıp "günlük testleri yap" der, çünkü ajan oturumlar arasında kendi başına çalışamaz.

1. Her gün Türkiye saatiyle 21:30'dan (12:00 AM IST) önce TheClosedTest'teki "Tests" sekmesi açılır, çünkü gün o saatte kapanır ve 48 saat test yapılmayan takas itibar cezasıyla iptal edilir.
2. Her aktif takasta ortağın uygulaması açılır, ekran görüntüsü alınır ve "Your proof" alanına yüklenir.
3. Ortağın İzin Planla ekran görüntüsü gerçek kullanımı gösteriyorsa "Accept" ile onaylanır.
4. Yeni kabul edilen takasta ortağın uygulaması kurulmadan önce `https://play.google.com/apps/testing/<paket>` sayfasında "Become a tester" denir, çünkü bu adım olmadan Google o kişiyi ortağın test kullanıcısı saymaz.
5. Aynı geliştiricinin ikinci uygulamasıyla takas yapılmaz, çünkü aynı kişi tek test kullanıcısı sayılır ama iş iki katına çıkar.
6. Bir istek reddedilir veya takas düşerse pazar yerinden itibarı yüksek yeni bir geliştirici seçilir.
7. Pousada PAM'a geliştiricisinin takas sohbetinde paylaştığı demo hesabıyla girilir ve sadece uydurma veri yazılır, çünkü giriş ekranı zayıf bir kanıttır. Hesap bilgisi repoya yazılmaz.

## Kabul

İmzalı AAB hazır, Play Console'a girilecek tüm metin ve görseller `store/` altında.
