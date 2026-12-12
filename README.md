# İnşaat Yönetim ERP

ERPNext / Frappe üzerinde şirket içi kullanım için geliştirilen özel inşaat yönetim uygulaması.

## Mimari

- ERP altyapısı: ERPNext + Frappe Framework.
- Özel geliştirmeler: ERPNext çekirdeğinden bağımsız `insaat_yonetim` uygulaması.
- Hedef: 5–20 kullanıcı; masaüstü ve mobil tarayıcı erişimi.
- Standart ERPNext kayıtları: Project, Customer, Supplier, Accounts, Buying, Stock ve Employee.

## Modüller

1. Cari hesaplar
2. Şantiye giderleri
3. Proje takibi
4. Kasa / Banka
5. Satın alma
6. Raporlama
7. Stok / Depo
8. Gelir / Gider
9. Hakediş takibi
10. Personel

## İlk geliştirilen ekranlar

- **Şantiye:** Şantiye adı/kodu, bağlı ERPNext projesi, şirket, sorumlu personel, durum, tarihler, adres, irtibat ve planlanan bütçe.
- **Şantiye Gideri:** Proje, şantiye, tarih, gider kategorisi, tutar, ödeme hesabı ve fiş/belge.
- **Hak Edis:** Proje, şantiye, sözleşme referansı, dönem, brüt tutar, kesintiler, net tutar ve ödeme durumu.
- Proje ana kaydı ayrıca oluşturulmaz; ERPNext'in standart **Project** DocType'ı kullanılır.

## Kurulum

Frappe Bench ve uyumlu ERPNext sürümü kurulu bir ortamda:

```bash
bench get-app insaat_yonetim <REPOSITORY_URL>
bench --site <SITE_NAME> install-app insaat_yonetim
bench --site <SITE_NAME> migrate
```

Uygulama kurulduktan sonra Desk aramasında **Şantiye**, **Şantiye Gideri** ve **Hak Edis** kayıt türleri aranabilir.

## Geliştirme ilkeleri

- ERPNext çekirdek dosyaları değiştirilmez.
- Finansal kayıtlar mümkün olduğunca ERPNext'in standart muhasebe belgeleriyle ilişkilendirilir.
- Erişimler rol bazlı ve en az ayrıcalık prensibiyle sınırlandırılır.
- Gerçek verilerle canlıya geçmeden önce kurulum, test, yedekleme ve yetki kontrolleri yapılır.

## Yol haritası

- [x] Proje kapsamı ve mimari
- [x] Frappe özel uygulama iskeleti
- [x] Şantiye kartı
- [x] Şantiye gideri kartı ve şantiye/proje bağlantısı
- [x] Hakediş kartı ve net tutar hesabı
- [ ] Otomatik testler ve kurulum doğrulaması
- [ ] Hakediş onay ve tahsilat/ödeme akışı
- [ ] Muhasebe fişleriyle güvenli entegrasyon
- [ ] Proje bazlı bütçe ve gerçekleşen raporları
- [ ] Rol ve yetki matrisi

## Önemli

Bu depo geliştirme başlangıcıdır; henüz kurulup test edilmiş veya üretim ortamına hazır bir ERP değildir. Muhasebe, vergi ve bordro süreçleri canlı kullanımdan önce uzmanlarca doğrulanmalıdır.
