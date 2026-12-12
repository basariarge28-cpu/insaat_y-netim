# İnşaat Yönetim ERP

ERPNext / Frappe üzerinde şirket içi kullanım için geliştirilen özel inşaat yönetim uygulaması.

## Mimari

- ERP altyapısı: ERPNext + Frappe Framework.
- Özel geliştirmeler: ERPNext çekirdeğinden bağımsız `insaat_yonetim` uygulaması.
- Hedef: 5–20 kullanıcı; masaüstü ve mobil tarayıcı erişimi.
- Standart ERPNext kayıtları: Project, Customer, Supplier, Accounts, Buying, Stock ve Employee.

## İlk geliştirilen modüller

- **Şantiye:** Şantiye adı/kodu, bağlı ERPNext projesi, şirket, sorumlu, durum, tarihler, adres ve planlanan bütçe.
- **Şantiye Gideri:** Proje ve şantiye bağlantısı, tarih, gider kategorisi, tutar, ödeme hesabı ve belge eki.
- **Hak Edis:** Proje ve şantiye bağlantısı, sözleşme referansı, dönem, brüt tutar, kesintiler, net tutar ve ödeme durumu.
- **Proje Şantiye Bütçe Raporu:** Proje/şantiye ve tarih filtreleriyle planlanan bütçe, toplam gider, kalan bütçe ve hakediş toplamları.
- Proje ana kaydı ayrıca oluşturulmaz; ERPNext'in standart **Project** DocType'ı kullanılır.

## Kurulum

Frappe Bench ve uyumlu ERPNext sürümü kurulu bir ortamda:

```bash
bench get-app insaat_yonetim <REPOSITORY_URL>
bench --site <SITE_NAME> install-app insaat_yonetim
bench --site <SITE_NAME> migrate
```

Kurulum ve migration sonrasında Desk aramasında **Şantiye**, **Şantiye Gideri**, **Hak Edis** ve **Proje Şantiye Bütçe Raporu** aranabilir.

## Satın alma ve muhasebe bağlantısı

- Satın Alma Siparişi Kalemi, Mal Kabul Kalemi ve Alış Faturası Kalemi üzerinde **Şantiye** bağlantı alanı migration sırasında otomatik oluşturulur.
- Satın alma süreci ERPNext'in standart **Purchase Order**, **Purchase Receipt** ve **Purchase Invoice** belgeleriyle yürütülür.
- Bütçe raporu, yalnızca gönderilmiş (submitted) Alış Faturası kalemlerinin şantiye bazlı vergi hariç şirket para birimi tutarını satın alma giderlerine dahil eder. Sipariş ve mal kabul ayrıca gider sayılmaz; böylece aynı alım iki kez toplanmaz.
- Tedarikçi cari hesabı, faturanın borç bakiyesi ve ödeme işlemleri ERPNext'in standart **Supplier**, **Purchase Invoice** ve **Payment Entry** kayıtlarında tutulur. Ödeme için özel bir ikinci kasa/cari defteri oluşturulmaz.
- Bir alış faturasında her kalem için doğru şantiye seçilmelidir. Şantiye seçilmezse o kalem şantiye bütçe raporuna dahil edilmez.
- Aynı faturayı ayrıca manuel **Şantiye Gideri** olarak kaydetmeyin; aksi halde bütçe raporunda mükerrer sayım oluşur.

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
- [x] Proje/şantiye bütçe ve gider raporu
- [ ] Otomatik testler ve kurulum doğrulaması
- [ ] Hakediş onay ve tahsilat/ödeme akışı
- [ ] Muhasebe fişleriyle güvenli entegrasyon
- [ ] Proje bazlı detaylı gelir-gider raporları
- [ ] Rol ve yetki matrisi

## Önemli

Bu depo geliştirme başlangıcıdır; henüz kurulup test edilmiş veya üretim ortamına hazır bir ERP değildir. Bütçe raporundaki kalan bütçe, şantiye kartındaki planlanan bütçeden kayıtlı şantiye giderlerinin çıkarılmasıyla hesaplanır. Tarih filtresi kullanıldığında gider ve hakediş toplamları seçilen döneme göre hesaplanır. Muhasebe, vergi ve bordro süreçleri canlı kullanımdan önce uzmanlarca doğrulanmalıdır.
