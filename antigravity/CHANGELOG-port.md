# CHANGELOG (Port) — Academic Research Skills · Antigravity Edition

Format: Keep-a-Changelog; port sürümleri [SemVer]. Upstream eşlemesi her girdide.
Kaynak: https://github.com/Imbad0202/academic-research-skills (CC-BY-NC-4.0, © Cheng-I Wu)

## [1.2.0] — 2026-12-13 · upstream 8eb8669

- Beş giriş dosyasına 24.000 bayt ve 5.000 kelime sınırı eklendi. Ayrıntılar ilgili becerinin references dizininde.
- Gizli hakemlik ve dış paylaşım için izin kontrolü eklendi. PRISMA, ROBINS-I, GRADE ve meta-analiz yönergeleri güncellendi.
- Kurulumda yedekleme ve geri yükleme, iki ZIP için karşılaştırma, 35 mod için tetik örnekleri ve CLI doğrulaması eklendi.

## [1.1.0] — 2026-12-11 — patched varyant (upstream @8eb8669, v3.24.5 +36 commit)

### Added
- Antigravity lifecycle hooks add-on'u (`hooks/`): PreToolUse yazma-kapsamı koruması (fail-open) + SessionStart duyurusu; `INSTALL-HOOKS.md` kurulum kılavuzu.
- Plugin/Marketplace sarmalayıcı üreticisi (`tools/build_plugin.py` → `plugin.json` + `skills/` + logo + hooks).
- Türkçe tetikleyiciler (5 skill; önceden 0) ve negatif tetikler ("Don't use for …") — yönlendirme belirsizliği için.
- Kullanıcı dokümanları: `QUICKSTART.md`, `EXAMPLES-PROMPTS.md` (TR+EN), README SSS.
- `tools/evals/`: 48 istemlik tetik seti (16 EN + 16 TR + 8 çok dilli + 8 çeldirici), yönlendirme çakışma analizörü, 3 kanonik görevlik rubrik, altın-cevaplı fixture'lar, canlı koşum RUNBOOK.
- IPI (dolaylı prompt enjeksiyonu) değerlendirme fixture'ları artık pakette — probe alıcı ortamda çalışır.

### Changed
- **Token tasarrufu (progressive disclosure):** mod protokolü bölümleri `references/` altına taşındı (öncesi/sonrası kelime sayıları `manifest.json`); MODE_REGISTRY işaretçisi gövdede.
- **Description'lar** yeniden yazıldı: kısaltıldı (preload ~%25 aşağı), tetik sahipliği netleştirildi.
- `metadata.related_skills` liste → string; `metadata` değerleri tamamen string (Agent Skills standardı).
- `docs/` paketlemesi dosya-bazlı: yalnızca referans edilen dokümanlar (108 tasarım dosyası × 5 kopya yerine); dist 74→~50 MB, zip ~24→~17 MB.
- Sürüm sabitleri tek kaynağa alındı (`tools/version.env`); manifest sürümleri oradan doğrulanır.

### Fixed
- ROBINS-I genel yargı kuralı (resmî Table 3 eşikleri) — `M1-robins-i-overall`.
- Az-çalışmalı meta-analizde fixed-effect reçetesi → REML + Hartung-Knapp — `M2-few-studies-model`.
- Sıfır-olay hücrelerinde koşulsuz 0.5 düzeltme → düzeltmesiz yöntemler + duyarlılık analizi — `M3-zero-cell-correction`.
- GRADE rate-up kısıtı (yalnız gözlemsel kanıt) — `M5-grade-rate-up-scope`.
- Kırık `../shared/` yolları (2); `/ars-*` ve iç içe klasörler için port bildirimi — `P4-*`.
- INSTALL.md: ruamel-yaml bağımlılığı + doğrulama komutu; `--workspace` pwd uyarısı; zip çıkarma örneği.

### Security
- Yazma-kapsamı koruması Antigravity hook formatına portlandı (opsiyonel add-on).

## [1.0.0] — 2026-12-11 — ilk port (upstream v3.24.5, commit 8eb8669)

- 5 skill'lik kendi kendine yeterli Antigravity dağıtımı; transitif kapanış paketleme; 115 kontrollük doğrulama süiti; kurulum betiği; TR+EN dokümantasyon.
