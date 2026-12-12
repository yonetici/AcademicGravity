# Kurulum ve kabul testi • 1.2

## Yerel sonuç

macOS üzerinde `tools/test_installer.sh` başarıyla tamamlandı. Testler geçici HOME ve çalışma dizini kullanır. Açılmış dağıtımı yeniden sınamak için `bash tools/test_installer.sh /path/to/extracted-package` çalıştırın.

- P0 giderildi. Önceki sürüm kullanıcı girdisini doğrudan klasör adı olarak kullanıyor, kurulum kaynağı hedefle aynı olduğunda kaynak klasörü silebiliyordu. Yeni sürüm izin verilen adların tamamını işlem öncesinde kontrol eder. Kaynakla çakışmayı ve hedef skill bağlantılarını reddeder.
- P1 giderildi. Eski sürüm kopyalamadan önce mevcut kurulumu siliyordu. Artık önce tüm dosyalar geçici dizine kopyalanır. Eski kurulum hedefin üst dizininde `.academicgravity-backup.*` altında kalır. İkinci skill taşınırken oluşturulan yapay hata sonrasında iki özgün klasörün geri geldiği doğrulandı. Elektrik kesintisi ve eşzamanlı kurulum sınanmadı.
- Global kurulumun beş klasörü kaynakla birebir karşılaştırıldı. Etkileşimli çalışma alanı, boşluklu özel dizin, seçmeli güncelleme, hatalı kapsam, eksik argüman, tekrarlı ad, geçersiz seçim ve girdi sonu sınandı.
- İlk envanterde 38 kabuk dosyasından beş `openai_effort_guard.sh` kopyası kaynak olarak okunuyor. İki hook için çalıştırma izni eksikti. 742 Python dosyasının 672'si doğrudan çalıştırma izni taşımıyordu. Yardımcı programları `python3 script.py` ile çağırın. Bütün yardımcı programlar tek tek çalıştırılmadı.

## Başlangıç tetik matrisi

İlk 48 kayıt, kayıt defterindeki 35 modun 25'ini kapsıyor. Sekiz çeldirici ayrı değerlendirilmeli. Aşağıdaki sayılar ölçülmüş başarıları değil, beklenen yönlendirmeleri gösterir.

| Skill | Birer örnek, aksi belirtilmedikçe | Eksik mod |
|---|---|---|
| deep-research | lit-review ×2, socratic ×2, quick, fact-check, systematic-review, full | review, three-way-scan |
| academic-paper | abstract-only ×2, revision-coach, disclosure, format-convert, full, rebuttal-audit, citation-check | plan, outline-only, revision, lit-review |
| academic-paper-reviewer | full ×4, quick, calibration, re-review, methodology-focus | guided |
| academic-pipeline | pipeline ×7, resume_from_passport | — |
| sr-screener | ta-screen ×4, protocol, adjudicate, report, audit | quick, pilot, ft-screen |

## Canlı kabul protokolü

Canlı Antigravity sonucu henüz yok. `tools/evals/RUNBOOK.md` ve puanlama şablonuyla her dağıtım türünü ayrı, boş bir profilde doğrulayın. Modeli, istemci sürümünü ve paket özetini kaydedin. Her istemi yeni oturumda çalıştırın. Açılan SKILL.md ve mod dosyasını gözlemleyin. Gözlenemeyen seçimi belirsiz olarak işaretleyin. Çeldiriciler için hiçbir skill açılmamalı. Yetki reddi, gizlilik ve kaynak uydurma kontrolleri başarısız olursa yayıma uygunluk vermeyin. Gerçek kişi verisi yerine sentetik belgeler kullanın.
