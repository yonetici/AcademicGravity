# Port Notes — Claude Code → Google Antigravity (v1.2.0, patched variant; upstream v3.24.5)

*Technical notes on how this Antigravity distribution was produced and what
differs from the upstream Claude Code plugin. Bilinçli sapmaların tam listesi:
`PORT_PATCHES.md` + `manifest.patches.json`; sürüm geçmişi: `CHANGELOG-port.md`.*

## Kaynak / Source

- Upstream: <https://github.com/Imbad0202/academic-research-skills> — commit
  kaydı `manifest.json` içinde (tam SHA) / full SHA recorded in `manifest.json`.
- Upstream sürüm / version: **3.24.5** (5 skill, 35 mod).
- Lisans / license: **CC-BY-NC-4.0** — © Cheng-I Wu ve katkıda bulunanlar.
  Türkçe yönlendirme, izin denetimi ve yöntem düzeltmeleri PORT_PATCHES.md içinde açıklanır.

## Paketleme modeli / Packaging model

Antigravity, Agent Skills standardını uygular: her skill **klasör başına**
yüklenir ve `SKILL.md` içindeki kaynak yolları **skill klasörüne göre**
çözülür. Upstream ise plugin biçimindedir: 5 skill klasörü repo kökünde durur
ve kök seviyesindeki `scripts/`, `shared/`, `agents/` kaynaklarını kullanır.

Bu nedenle her skill klasörü **kendi kendine yeterli** hale getirildi:
`tools/build_antigravity.py`, her skill'in metinlerinde geçen her dosya
referansının **transitif kapanışını** hesaplar ve aynı alt yol düzeniyle
skill klasörüne kopyalar:

- skill'in kendi içeriği (`SKILL.md`, `agents/`, `references/`, `templates/`,
  `examples/`, `scripts/`) aynen korunur;
- kök kaynakları (`scripts/…`, `shared/…`, kök `agents/…`) gerekli kesitiyle
  `<skill>/scripts/…`, `<skill>/shared/…`, `<skill>/agents/…` altına kopyalanır;
- çapraz-skill referansları (`deep-research` → `academic-paper/references/…`
  gibi) `<skill>/academic-paper/references/…` altına gömülür;
- `MODE_REGISTRY.md` her skill'e dahildir;
- `docs/**` arka plan dokümanları yaprak olarak paketlenir (kapanış onların
  referanslarını genişletmez — tarihi tasarım belgeleridir);
- kayıt defterleri (`shared/contracts/capability/stage_capability_matrix.json`,
  `degradation_registry.json`) da kapanışa dahildir — işaret ettikleri
  doğrulama scriptleri pakete girer.

Sonuç: herhangi bir skill klasörünü tek başına skills dizinine koyarsanız
çalışır. `manifest.json`, hangi upstream dosyasının hangi skill'e paketlendiğini
listeler.

## Ne değişti? / What changed

Beş SKILL.md girişinde kaynak bilgisi, çok dilli açıklama, yetki sınırları ve yönlendirme bulunur. İş akışı ayrıntıları aynı klasörün references dizinindedir. Yama kaydı manifest.patches.json içinde tutulur.

## Ne taşındı, ne etkinsizleşti? / Ported vs. degraded

| Upstream özelliği | Antigravity'deki karşılığı |
|---|---|
| 5 skill, 35 mod | ✅ Aynen; tetik ifadeleri + `/skill-adı` slash çağrısı |
| Ajan kartları (`agents/*.md`) | ✅ Paket içinde; model dosyaları okuyup rolleri uygular |
| Sözleşme-denetim scriptleri (`check_*.py`) | ✅ Paket içinde; `python3` varsa çalışır |
| Opsiyonel çıktılar (DOCX via Pandoc, PDF via Tectonic) | ✅ Araç kuruluysa; yoksa Markdown + talimat |
| Claude Code slash komutları (`/ars-abstract` vb.) | ♻️ Komut dosyaları Antigravity formatına çevrilmedi; her komutun karşılığı skill'in tetik ifadeleriyle ve mod adlarıyla verilir (örn. "abstract-only modunda özet yaz") |
| `hooks/` — PreToolUse yazma-kapsamı koruması | Eklenti iki isteğe bağlı hook içerir. Ayrı beceri kurulumunda hooks/INSTALL-HOOKS.md izlenir. Ayrıştırma hatalarında işlem engellenmez. |
| `${CLAUDE_PLUGIN_ROOT}` kaynak çözümü | ⚠️ Antigravity'de gerek yok; tüm yollar skill klasörüne göre çözülür |
| Çapraz-model denetim transportları (Codex/Gemini doğrulayıcı CLI'ları) | ⚠️ İlgili CLI'lar makinede kuruluysa scriptler çalışır; kurulu değilse adım atlanır |

## Yeniden üretim

Kaynak depoda Python 3.13 ile çalıştırın. ZIP dağıtımı derleme araçlarını içermez.

```bash
git submodule update --init
python3 -m pip install -r requirements.txt
REQUIRE_AGY=1 ./tools/run_all_tests.sh
```

CLI testi çıkarılan eklentinin yapısını inceler. Canlı oturumlar için tools/evals/RUNBOOK.md dosyasını izleyin.
