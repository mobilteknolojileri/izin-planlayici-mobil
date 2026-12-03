# 18 Play'e yükleme hazırlığı

Bağımlılık: 17.

Durum: kapalı test yayında, 14 günlük test süresi işliyor. Dahili testte 1.0.0 (versionCode 2), kapalı testte 1.0.0 (versionCode 4) yayında. versionCode 4 ve yenilenen `08-hakkinda.png` ekran görüntüsü 24 Kasım 2026'da yayına girdi. Test kullanıcıları `testers-community@googlegroups.com` ve TheClosedTest uygulamasının `developers-community-official@googlegroups.com` Google gruplarından gelir. Grup üyeleri teste `https://play.google.com/apps/testing/com.izinplanla.app` bağlantısıyla katılır. Kontrol paneli 2 Aralık 2026'da 12 test kullanıcısının 4 gündür kesintisiz kayıtlı olduğunu gösterdi. Sayı 12'nin altına düşmezse 14 günlük süre en erken 12 Aralık 2026'da dolar. Test kullanıcıları TheClosedTest takasıyla toplanıyor, kurallar aşağıdaki bölümde. Mağaza girişi, uygulama içeriği beyanları ve GitHub Pages'taki gizlilik politikası tamam. Play Console'daki satıcı statüsü beyanı yapılmadı, son tarih 1 Şubat 2027. Üretim başvurusu, en az 12 test kullanıcısı 14 gün kesintisiz testte kaldıktan sonra 1.0.0 (versionCode 5) ile yapılır. Bu sürüm kapalı teste yüklenmez. Sekme ekranlarından açılan alt sayfaların sekme çubuğunun altında kalmasını ve ondalık sayılarda noktanın silinmesini düzeltir. Yüklemeden önce kod değiştiyse AAB `flutter build appbundle --release` ile yeniden derlenir. Kök `README.md` tamam, Play linki uygulama herkese açılınca eklenir.

## Yapılacaklar

1. Upload keystore `~/.keystores/izin-planla/` altında, şifreleri aynı klasördeki `key.properties` dosyasında. `android/key.properties` bu dosyanın kopyasıdır ve `.gitignore`'dadır. Klasörü şifre yöneticisine veya şifreli bir yedeğe kopyala, çünkü anahtar kaybolursa Play Console'dan upload key sıfırlama talebi açmak gerekir.
2. `android/app/build.gradle.kts` release signing'i `key.properties`'ten okusun.
3. `pubspec.yaml`'daki build numarası her Play yüklemesinde bir artar, çünkü Play aynı versionCode'u ikinci kez kabul etmez. Dahili test 2, kapalı test 3 ve 4 ile yüklendi. Build numarası 5, kapalı test bitince doğrudan üretime yüklenecek sürüme ayrıldı.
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

1. Her gün Türkiye saatiyle 21:30'dan (12:00 AM IST) önce TheClosedTest'teki "Tests" sekmesi açılır, çünkü gün o saatte kapanır ve üst üste 3 gün kaçan takas iptal olur.
2. Her aktif takasta ortağın uygulaması açılır, ekran görüntüsü alınır ve "Your proof" alanına yüklenir.
3. Ortağın İzin Planla ekran görüntüsü gerçek kullanımı gösteriyorsa "Accept" ile onaylanır.
4. Yeni kabul edilen takasta ortağın uygulaması kurulmadan önce `https://play.google.com/apps/testing/<paket>` sayfasında "Become a tester" denir, çünkü bu adım olmadan Google o kişiyi ortağın test kullanıcısı saymaz.
5. Aynı geliştiricinin ikinci uygulamasıyla takas yapılmaz, çünkü aynı kişi tek test kullanıcısı sayılır ama iş iki katına çıkar.
6. Bir istek reddedilir veya takas düşerse pazar yerinden itibarı yüksek yeni bir geliştirici seçilir.
7. 8 Aralık 2026'daki günlük testte Pousada PAM, 12 Testers Free, JVEG Rechner, Schießbuch, 減価償却計算, Fae & Flame ve CalmTimer takaslarının ortaklarına sohbetten 12 Aralık 2026'ya kadar testten ayrılmamaları yazılır, çünkü bu takaslar 14 günlük süreden önce biter.
8. Pousada PAM'a geliştiricisinin takas sohbetinde paylaştığı demo hesabıyla girilir ve sadece uydurma veri yazılır, çünkü giriş ekranı zayıf bir kanıttır. Hesap bilgisi repoya yazılmaz.

## Kabul

İmzalı AAB hazır, Play Console'a girilecek tüm metin ve görseller `store/` altında.
