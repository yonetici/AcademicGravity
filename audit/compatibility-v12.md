# Antigravity uyumluluk matrisi

13 Aralık 2026. Dayanaklar [Google Agent skills](https://antigravity.google/docs/skills/) ve [Build plugins](https://antigravity.google/docs/build-plugins/). Sınırlar UTF-8 bayt ve satır olarak ayrı ölçüldü.

| Yüzey | Ölçüt | Sonuç |
|---|---|---|
| Üst bilgi | Ad en fazla 64 karakter, açıklama en fazla 1.024 karakter, dizin adıyla eşleşme | Beşinde de geçti. En uzun açıklama 943 karakter. |
| Ön yükleme | YAML sonrası 24.000 bayt | En büyük gövde 22.559 bayt. En küçük kalan pay 1.441 bayt. |
| Etkinleştirme | Tek okumada 800 satır veya 46.080 bayt. Taşınabilirlik önerisi 500 satır altı. | Girişler 208–271 satır. Uzun destek dosyaları parçalı okuma gerektirebilir. |
| Eklenti | Ad, sürüm, logo, komut yolları, üst bilgi ve gövde uyarıları | 1.5.30 katı doğrulaması açılmış ZIP üzerinde geçti. |
| Bağımsız kurulum | Proje ve kullanıcı kapsamı, tek beceri | Geçici dizinlerde açılmış ZIP ile geçti. Canlı keşif ayrıca sınanmalı. |
| Uygulama ve IDE | Etkinleşme, erişim izinleri ve çıktı kalitesi | Ölçülmedi. Aşağıdaki protokol izlenmeli. |

## Tekrar

```bash
agy --version
agy plugin validate --strict ./plugin-build/academic-research-skills
```

Her kabul koşusunda istemci sürümünü, modeli, kapsamı, dili ve zamanı kaydet. Temiz bir projede yalnız bir dağıtımı etkinleştir. Yeni oturumda beş adı kontrol et. Karşılaştırma için önce aynı modelde eklentisiz koşuyu kaydet. [İstemleri](../tools/evals/trigger-set.json) bağımsız oturumlarda çalıştır. Beklenen yanıtı modele gösterme. İsim beyanını tek başına yeterli sayma, yüklenen giriş ve başvurulan protokolü kaydet. Gözlenemeyen yönlendirmeyi ayrı işaretle.

[Değerlendirme kılavuzu](../tools/evals/RUNBOOK.md) ve [etik senaryolar](ethics-v12.md) ile devam et. Yazma denetimini geçici proje içinde dene. Gerçek makale, kurum anahtarı veya kişisel veri kullanma. Model davranışı ve dağıtım doğrulaması için ayrı sonuç ver.
