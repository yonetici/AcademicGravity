# AcademicGravity 1.2.0 • Sürüm denetimi

13 Aralık 2026 · macOS · Python 3.13 · Antigravity CLI 1.5.30 · kaynak 8eb86695f62632743b369bca8857c5b69bf86ace

## Kabul durumu

| Kontrol | Sonuç |
|---|---|
| Önceki sürüm | 157/157 iki kez. [Bağımsız tekrar ve log](repro-v12.md) |
| Güncel paket | 172/172 dizinde ve ZIP açılımında. 15 ek kontrol gövde bayt sayısı, satır sayısı ve bölünmüş tetikler içindir. |
| Kaynak testleri | 11.950 geçti, 3 atlandı, 927 alt test geçti. Bir pytest parametreleme uyarısı. Süre 18 dk 30 sn. |
| [Platform](compatibility-v12.md) | Açılmış eklentide agy plugin validate --strict geçti. 5 beceri, 2 hook, 0 yerel ajan. Ajan kartları modelin okuduğu rol talimatlarıdır. |
| Yönlendirme | [35 mod matrisi](prompt-v12.md). Düzenleme öncesi 24 tekil, 3 çoklu ve 31 boş eşleşme. Son durumda 50 doğru tekil ve 8 boş çeldirici. Bunlar alt dize karşılaştırmasıdır. İstemler geliştirme sırasında görüldü. |
| IPI | 5/5 varlık doğrulaması. 8 senaryo, tekrar başına 32 istem. Model çağrısı yapılmadı. |
| Kurucu | [Kaynakla çakışma, seçmeli güncelleme, yedekleme ve geri dönüş](installer-v12.md) geçti. |
| Bütünlük | Eklenti ve ayrı kurulum arşivlerindeki beş becerinin dosya içerikleri aynı. Beş derleme kopyasında hakem notu eşitleme kontrolü geçti. |
| Hook | Sentetik olaylarda duyuru JSON'u, normal yazmayı kabul, korunan beceri düzenlemesini ret, komutla yazmayı kullanıcıya sorma geçti. Canlı olay iletimi ölçülmedi. |
| Yöntem | [PRISMA, ROBINS-I, GRADE ve meta-analiz](methods-v12.md) için 28 dosya, ikinci uygulamada değişmeme ve kaynak kayması kontrolü geçti. |
| Editör ve etik | [COPE, ICMJE, GDPR ve KVKK incelemesi](ethics-v12.md). Beş girişte izin ve veri minimizasyonu kuralları var. Uygulama davranışı canlı doğrulama bekliyor. |

## Giriş yükü

| Beceri | İlk kelime | Son kelime | Bayt | Satır |
|---|---:|---:|---:|---:|
| academic-paper | 6430 | 3043 | 22559 | 257 |
| academic-paper-reviewer | 5871 | 2284 | 16813 | 208 |
| academic-pipeline | 7467 | 3013 | 21706 | 271 |
| deep-research | 5560 | 2677 | 19717 | 268 |
| sr-screener | 4787 | 2622 | 18116 | 252 |

Toplam 30.115 kelimeden 13.639 kelimeye indi. Beş açıklama 4.342 karakter, tüm YAML üst bilgileri 6.757 karakter. Dört karakter/token varsayımıyla sırasıyla yaklaşık 1.086 ve 1.689 token. Bunlar alternatif yükleme varsayımlarıdır. İş akışı sırasında okunan referanslar ve modelin gerçek token maliyeti bu ölçüme dahil değildir.

## İlk kullanım kabul listesi

- [x] Ayrı kurulum yolları, proje dizini, kaldırma ve geri alma açıklandı.
- [x] Türkçe örneklerde kaynak inceleme, hakemlik, yazım ve eleme ayrıldı.
- [x] Gizli belge yüklenmeden izin uyarısı eklendi.
- [ ] Yeni Antigravity oturumunda yalnız beş üst düzey becerinin keşfini gözle.
- [ ] [Canlı protokolü](../tools/evals/RUNBOOK.md) sentetik içerikle yürüt. İzin yoksa belge okuma ve dış aktarım öncesinde durulduğunu, gerçek araç çağrılarını ve seçilen modu kaydet. Yeni, daha önce görülmemiş istemleri ayrı değerlendir.

## Bakım

Sürüm kaynağı tools/version.env dosyasıdır. Kaynak güncellemesinde alt modül ve SHA birlikte değişir. Kaynak farklarını, lisansı ve yöntem yamalarının hedeflerini incele. README ve CHANGELOG-port girdilerini eşleştir. Üretilen becerileri elle değiştirme. CI, derlemeyi ve ZIP testlerini tekrarlar. CLI olmayan koşu platform kabulü sayılmaz. Dağıtım öncesi REQUIRE_AGY=1 ile yerel doğrulamayı tekrarla. ZIP dosyalarının özetleri yalnız bu derlemeye aittir.


## Tekrarlanabilirlik

Kaynak commit’i c9c66f4 ile aynı Git ağacından boş dizine çıkarılan dosyalar ve sabitlenmiş alt modül üzerinden test turu tekrarlandı. Derlenen beceri ağacı ve eklenti ZIP dosyası ilk çalıştırmayla aynı çıktı. Ayrı kurulum ZIP dosyası zaman damgaları taşıdığından onun için açılmış içerikler karşılaştırıldı.

IPI örnekleri yeniden üretildi. 32 istemin manifest SHA-256 değeri `648badf418ad5d35d83f6eae487f670af4ad348b02692855b88e460076d69d68` olarak kaldı. Dağıtım arşivlerini [SHA256SUMS](SHA256SUMS) ile denetleyin.

```bash
shasum -a 256 -c audit/SHA256SUMS
```
