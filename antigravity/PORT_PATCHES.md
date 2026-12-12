# Port Yamaları — Academic Research Skills (Antigravity Edition)

*PORT_PATCHES.md — patched varyantın upstream'den bilinçli olarak saptığı her nokta.*
*Makine-okur karşılığı: `manifest.patches.json` (validator bunun üzerinden parite doğrular).*

Upstream referansı: v3.24.5, commit `8eb8669` · Port: **v1.2.0 (patched)** · Lisans: CC-BY-NC-4.0 (© Cheng-I Wu)

## A. Metodoloji düzeltmeleri (literatür gerekçeli; ekibin metodoloji hakemi bulgusu M1–M3, M5)

| ID | Dosya (her paket kopyasına uygulanır) | Değişiklik | Gerekçe |
|---|---|---|---|
| `M1-robins-i-overall` | `deep-research/agents/risk_of_bias_agent.md` | "Genel yargı = en ağır domain" kuralı → resmî ROBINS-I Table 3 eşik kuralları (Low/Moderate/Serious/Critical) + NI domain'lerinin otomatik maksimuma katılmaması | Sterne 2016, BMJ i4919; mekanik kural NI domainli her çalışmayı otomatik NI yapar |
| `M2-few-studies-model` | `deep-research/agents/meta_analysis_agent.md` | "<5 çalışmada fixed-effect kullan" → REML/Paule-Mandel + Hartung-Knapp (veya Kenward-Roger) GA; M8 ile nihai model seçimi tahmin hedefine ve varsayımlara bağlandı | IntHout 2014; Cochrane Handbook 10.10.4; FE az-çalışmada GA'yı yapay daraltır |
| `M3-zero-cell-correction` | `deep-research/agents/meta_analysis_agent.md` | "0.5 süreklilik düzeltmesi ekle" → düzeltmesiz MH/Peto/GLMM tercih; zorunluysa treatment-arm (Sweeting 2004) + duyarlılık analizi | BMJ EBM 2018;21:72; Tsujimoto 2024: sabit 0.5 OR'ları null'a büker |
| `M5-grade-rate-up-scope` | `deep-research/agents/meta_analysis_agent.md` | GRADE rate-up maddelerine "(yalnız gözlemsel kanıt)" kısıtı eklendi | GRADE kuralı: RCT kanıtı HIGH'tan başlar, yalnız rate-down edilir |

## B. Yol ve yüzey düzeltmeleri (ekibin prompt denetçisi bulgusu P-4)

| ID | Kapsam | Değişiklik |
|---|---|---|
| `P4-broken-shared-paths` | Tüm SKILL.md gövdeleri | `../shared/…` → `shared/…` (paket içi çözünürlük; 2 kırık bağlantı) |
| `P4-inactive-surfaces` | Tüm SKILL.md (port bildirimi) | `/ars-*` slash komutları, `AskUserQuestion`, model pinleri Antigravity'de etkinsiz — mod adları kullanılır |
| `P4-ghost-note` | Tüm SKILL.md (port bildirimi) | İç içe `<skill>/` klasörleri upstream referans kopyasıdır; yalnız üst düzey 5 klasör skill'dir |

## C. Frontmatter yenileme (ekip bulguları P-6 + 7-F2 + UX)

| Kalem | Değişiklik |
|---|---|
| `description` | 5 skill'de yeniden yazıldı: daha kısa (preload tasarrufu), ayırt edici tetikler, **Türkçe tetikler eklendi** (önce 0 idi), **negatif tetikler** ("Don't use for …") eklendi |
| `metadata.related_skills` | Liste → tek string (Agent Skills standardı: metadata değerleri string olmalı) |
| `metadata.port_variant` | `patched` eklendi (faithful/patched ayrımı manifest'ten izlenebilir) |

## D. Mod protokolü taşımaları (progressive disclosure — token tasarrufu)

`tools/extract_modes.py` tarafından uygulanır; her taşıma için: bölüm metni **bayt-bayt** `references/` altındaki yeni/mevcut dosyaya taşınır, gövdeye kısa işaretçi kalır, eşlenik senkron-lint scriptleri port-moduna alınır. Güncel liste `manifest.patches.json` → `patches` alanındadır.

Taşınma listesi (audit/2-prompt-auditor.md §1.3; gövde kelime sayıları önce → sonra):

| Yama | Skill | Taşınan bölüm | Hedef dosya | Kelime |
|---|---|---|---|---|
| `PD1` | academic-paper | § v3.6.6 Generator-Evaluator Contract Protocol (1.719) | `references/generator_evaluator_contract_overview.md` (yeni) | 9.506 → 6.441 |
| `PD2` | academic-paper | § Revision Mode Patch Protocol (#390) mekanizma kopyası (345; #1068/#936 paragrafları gövdede kalır) | `references/revision_patch_protocol.md` (mevcut, sonuna eklendi) | ↑ |
| `PD3` | academic-paper + deep-research | review-form-note (#921) gövde kopyaları (978 ×2) | `shared/references/review_form_note.md` (kanonik; kopya silinir) | ↑ |
| `PD4` | academic-paper | Operational Modes çevresi Output/dispatch ayrıntıları: disclosure contract + acronym check #849 (74), committee routing (125), Citation-Check output (262), Rebuttal-Audit "What it produces" (54) | `references/mode_selection_guide.md` (mevcut, sonuna eklendi) | ↑ |
| `PD5` | academic-paper-reviewer | 4 karar mektubu eki protokolü + author letter (#849/#1001/#1002/#1108/#1078; 1.930) | `references/decision_letter_attachments.md` (yeni) | 8.111 → 5.876 |
| `PD6` | academic-paper-reviewer | #684 criteria binding (213), Cross-Model Reviewer Track (243), Sprint Contract Hard Gate (208) — işaretçiyle değiştirildi | `shared/references/review_criteria_consumer_protocol.md` + `shared/cross_model_verification.md` + `references/sprint_contract_protocol.md` (mevcut) | ↑ |
| `PD7` | academic-pipeline | opt-in bayrak paragrafları (213), Inquiry Ledger #743 (183), #660/#672 danışma detayı (183+173), Cross-run Adjudication #673 (232) | `references/opt_in_flags.md` (yeni) | 8.127 → 7.467 |
| `PD8` | deep-research | #916 per-source method-weaknesses bloğu (327) | `references/per_source_method_weaknesses.md` (yeni; paket-içi kanonik kopya) | 6.766 → 5.560 |
| `PD9` | 5 skill | `scripts/check_review_form_note_sync.py` PORT-MODE'a alındı: gövde bloğu yoksa kanonik dosya RF-1/RF-3 ile doğrulanır → PASS ("PORT-MODE: body block relocated; canonical file verified") | — | — |

Port-moduna alınan scriptler: `check_review_form_note_sync.py` (5 kopya). Pakette `check_method_weaknesses_sync.py` BULUNMADIĞI için (upstream `scripts/` + `shared/references/per_source_method_weaknesses.md` pakete gömülmedi) portlanacak script yok; PD8 bloğu paket-içi kanonik dosyaya taşındı. Bilinen iz: `check_pipeline_boundary_semantics.py` tam-dosya sha kilitleri paket düzeninde iç-içe ayna kopyayı denote ettiğinden üst düzey SKILL.md değişikliği burnu yakmıyor; `check_tortured_phrase_screening_integration.py` #660 belirteçleri işaretçi özetinde tutuldu (PASS).

## E. Doğrulama

- `tools/validate_package.py`: yamalı dosyalar `manifest.patches.json` kayıtlı md5 ile doğrulanır (drift koruması); diğer her dosya upstream ile bayt-parite bekler.
- Faithful (bayt-parite) varyant gerekirse upstream içeriğiyle `git` üzerinden yeniden üretilebilir.

## AG12 ve M6–M8

Giriş dosyalarındaki yürütme ve gizlilik kuralları eski varsayımlara göre önceliklidir. M8, M2 model seçimi önerisini günceller. Ayrıntılar manifest.patches.json içinde yer alır.
