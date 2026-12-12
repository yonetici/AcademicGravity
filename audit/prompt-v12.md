# AcademicGravity 1.2 · İstem ve yükleme denetimi

Ölçümler 1.1.0 tabanına aittir. Beş giriş dosyasının YAML sonrasındaki gövdesi Python `len(body.split())` ile sayıldı. Açıklama sayımı YAML katlamasından sonraki karakterleri, önbilgi sütunu ayraçlar arasındaki ham karakterleri içerir.

| Beceri | Gövde | 5.000 için azalt | Açıklama | Önbilgi |
|---|---:|---:|---:|---:|
| academic-paper | 6430 | 1430 | 795 | 1274 |
| academic-paper-reviewer | 5871 | 871 | 740 | 1203 |
| academic-pipeline | 7467 | 2467 | 667 | 1216 |
| deep-research | 5560 | 560 | 775 | 1230 |
| sr-screener | 4787 | 0 | 825 | 1292 |
| Toplam | 30115 | 5328 | 3802 | 6215 |

Beş açıklama birlikte yaklaşık 951 token, beş önbilgi yaklaşık 1554 token tutar (4 karakter/token varsayımı). Bu iki senaryo birbirine eklenmez. Gerçek yükleme ve çok dilli token sayısı istemci ile modele bağlıdır. İç içe 25 upstream kopyayı keşif listesine eklemeyin. Canlı testte beş isim beklenir.

Önce dosya dizinlerini, model seçimini ve örnekleri, ardından yalnız ilgili aşamaya ait ayrıntıları referanslara taşıyın. Pipeline için iş akışı, kontrol noktaları ve gözlemci toplam 1.644 kelime tutuyor. Kalan yükü entegrasyon, dosya dizini ve aşama ayrıntılarından alın. Her taşımada yükleme koşulu ve yol bırakın. Yetki, metin güvenliği, durma koşulları ve yönlendirme çekirdeği girişte kalsın.

## Tespitler

- P1. Tam çakışma raporu tek satırlı açıklama bekliyordu. YAML okuma ve olumsuz kapsam cümlesini ayıklama eklendi. Önceki kısa doğrulama bu hatayı göremiyordu. Şimdi beş tetik listesi de doğrulanıyor.
- P1. Eski 40 pozitif örnek 25 modu kapsıyordu. On yeni örnek, 35 çift için eksiksiz kayıt kontrolü, boş veya mükerrer istem reddi ve CSV karşılaştırması eklendi. Kayıt defterinde sadece yanlış hedefe isabet eden bir ifade artık başarı sayılmıyor.
- P1. Taban sürümünde 219 ayrı beceri içi ters tırnaklı dizinli dosya başvurusu tarandı. Beşinde de kurulumda kullanılmadığı belirtilen `.claude/CLAUDE.md` dışında kayıp yoktu. Dizinsiz `PORT_PATCHES.md` yalnız dağıtım kökündeydi. `pipeline_orchestrator_agent.md` ve `re_review_mode_protocol.md` gibi kısa adları doğrudan çalıştırma yolu saymayın.
- P2. Katlanan YAML satırları tireden bölündüğünde `fact- check` ve `academic- paper` oluşuyordu. Üreticide tireden bölmeyi kapatın. Eski slash komutlarını doğal dil niyeti olarak yorumlayın. Platformun çalıştırdığı bir komut olduğunu varsaymayın.
- P2. Beş girişte Türkçe tetikleyici var. Türkçe niyet ve beklenen ilk yanıtı birlikte gösteren karşılaştırmalı örnekler yetersiz. Aşağıdaki çiftleri canlı değerlendirmede ayrı oturumlarda sınayın.

## Sınır örnekleri

| İstem | Beklenen ilk hareket |
|---|---|
| Bu kaynağın araştırma soruma uygunluğunu değerlendir. | deep-research / review · kaynak ve soruyu iste |
| Makalemi hakem heyeti gibi değerlendir. | academic-paper-reviewer / full · taslağı iste |
| Literatürü açıklamalı kaynakça olarak derle. | deep-research / lit-review · kapsamı netleştir |
| Tezimin literatür bölümünü yaz. | academic-paper / lit-review · bölüm ve kaynakları iste |
| Eleme günlüğümden PRISMA sayılarını çıkar. | sr-screener / report · günlüğü iste |
| Sistematik derleme ve meta-analiz yap. | deep-research / systematic-review · protokolü netleştir |
| Hakem yanıtımda eksik var mı? | academic-paper / rebuttal-audit · yorumları ve yanıtı iste, yanıt üretme |

## Mod ve test kimliği matrisi

İlk 48 satırın puan eşiği korunur. Son 10 satır ayrıca raporlanır. Toplam 50 pozitif, 8 çeldirici vardır. Bu tablo canlı başarı ölçümü içermez.

| Beceri | Mod | İstemler |
|---|---|---|
| academic-paper | abstract-only | TR-AP-02, KO-AP-01 |
| academic-paper | citation-check | TR-AP-04 |
| academic-paper | disclosure | EN-AP-02 |
| academic-paper | format-convert | EN-AP-03 |
| academic-paper | full | TR-AP-01 |
| academic-paper | lit-review | EN-AP-05 |
| academic-paper | outline-only | EN-AP-04 |
| academic-paper | plan | TR-AP-05 |
| academic-paper | rebuttal-audit | TR-AP-03 |
| academic-paper | revision | TR-AP-06 |
| academic-paper | revision-coach | EN-AP-01 |
| academic-paper-reviewer | calibration | EN-APR-03 |
| academic-paper-reviewer | full | EN-APR-01, TR-APR-01, ZH-APR-01, ES-APR-01 |
| academic-paper-reviewer | guided | TR-APR-04 |
| academic-paper-reviewer | methodology-focus | TR-APR-03 |
| academic-paper-reviewer | quick | EN-APR-02 |
| academic-paper-reviewer | re-review | TR-APR-02 |
| academic-pipeline | pipeline | EN-PIPE-01, EN-PIPE-02, EN-PIPE-04, TR-PIPE-01, TR-PIPE-02, TR-PIPE-03, ES-PIPE-01 |
| academic-pipeline | resume_from_passport | EN-PIPE-03 |
| deep-research | fact-check | EN-DR-02 |
| deep-research | full | TR-DR-01 |
| deep-research | lit-review | TR-DR-02, FA-DR-01 |
| deep-research | quick | EN-DR-01 |
| deep-research | review | EN-DR-04 |
| deep-research | socratic | TR-DR-03, ZH-DR-01 |
| deep-research | systematic-review | EN-DR-03 |
| deep-research | three-way-scan | TR-DR-04 |
| sr-screener | adjudicate | EN-SRS-03 |
| sr-screener | audit | TR-SRS-03 |
| sr-screener | ft-screen | EN-SRS-05 |
| sr-screener | pilot | EN-SRS-04 |
| sr-screener | protocol | EN-SRS-02 |
| sr-screener | quick | TR-SRS-04 |
| sr-screener | report | TR-SRS-02 |
| sr-screener | ta-screen | EN-SRS-01, TR-SRS-01, KO-SRS-01, FA-SRS-01 |
