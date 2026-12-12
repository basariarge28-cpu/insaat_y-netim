# İnşaat Yönetim ERP

ERPNext / Frappe üzerinde şirket içi kullanım için geliştirilen özel inşaat yönetim uygulaması.

## Mimari karar

- ERP altyapısı: ERPNext + Frappe Framework.
- Özelleştirmeler: ERPNext çekirdeğinden bağımsız `insaat_yonetim` özel uygulaması.
- Hedef kullanıcı sayısı: 5–20.
- Erişim: İnternet üzerinden masaüstü ve mobil tarayıcı.
- Öncelik: Açık kaynak, düşük işletme maliyeti, sürdürülebilir özelleştirme.

## İlk modüller

1. Cari hesaplar (ERPNext Customer, Supplier ve Accounting altyapısı ile)
2. Şantiye giderleri
3. Proje takibi
4. Kasa / Banka (ERPNext Accounts altyapısı ile)
5. Satın alma (ERPNext Buying altyapısı ile)
6. Raporlama
7. Stok / Depo (ERPNext Stock altyapısı ile)
8. Gelir / Gider
9. Hakediş takibi
10. Personel (ERPNext HRMS entegrasyonu değerlendirilerek)

## Geliştirme ilkeleri

- ERPNext çekirdek dosyaları değiştirilmez.
- Özel kayıtlar Frappe DocType olarak modellenir.
- Finansal hareketlerde mümkün olduğunca ERPNext'in standart muhasebe belgeleri kullanılır.
- Yetkiler rol bazlı ve en az ayrıcalık prensibine göre tanımlanır.
- Her modül test ve dokümantasyonla geliştirilir.
- Gerçek şirket verileri, yedekleme ve yetkilendirme testleri yapılmadan canlıya alınmaz.

## Geliştirme ortamı

Frappe Bench ve ERPNext'in desteklenen sürümü gerekir. Yerel geliştirme için Frappe'nin resmi kurulum dokümantasyonunu izleyin: https://frappeframework.com/docs

Uygulama kurulduktan sonra:

```bash
bench get-app insaat_yonetim <REPOSITORY_URL>
bench --site <SITE_NAME> install-app insaat_yonetim
```

## Yol haritası

- [x] Proje kapsamı ve mimari karar
- [ ] Frappe özel uygulama iskeleti
- [ ] Proje ve şantiye temel kayıtları
- [ ] Şantiye giderleri ve belge ekleri
- [ ] Hakediş ve kesinti yapısı
- [ ] Cari / kasa / banka entegrasyonu
- [ ] Satın alma ve stok bağlantıları
- [ ] Gelir-gider ve yönetim raporları
- [ ] Rol ve yetki matrisi
- [ ] Testler ve kurulum dokümantasyonu

## Not

Bu depo başlangıç iskeletidir; henüz üretim ortamına hazır bir ERP değildir. Muhasebe kayıtları, vergi uygulamaları, bordro ve yasal raporlar canlı kullanımdan önce mali müşavir ve teknik ekip tarafından doğrulanmalıdır.
