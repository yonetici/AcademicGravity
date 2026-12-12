# Academic Research Skills — Antigravity Edition

> Gizli bir hakemlik dosyasını yüklemeden önce derginin yapay zekâ iznini ve veri işleme koşullarını doğrulayın. İlk denemede sentetik metin kullanın.

**Akademik araştırma, yazım, hakem değerlendirmesi ve pipeline orkestrasyonu için Google Antigravity skill paketi.**
*Google Antigravity skill package for contract-audited academic research, writing, peer review and pipeline orchestration.*

> Bu paket, [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) v3.24.5'in
> (Claude Code eklentisi) **Antigravity'ye taşınmış (ported)**, kendi kendine yeterli 5 skill'den oluşan dağıtımıdır.
> Orijinal eser Cheng-I Wu'ya aittir; bu dağıtım **CC-BY-NC-4.0** lisansıyla, atıf korunarak yayınlanır.
>
> This is a self-contained Antigravity port of upstream v3.24.5 (originally a Claude Code plugin).
> Upstream author: Cheng-I Wu. Distributed under CC-BY-NC-4.0 with attribution.
> **Port v1.2.0 (patched variant)** — giriş dosyaları küçültülmüş dağıtım.
> Değişiklik listesi: `CHANGELOG-port.md` · upstream'den sapmalar: `PORT_PATCHES.md`.

---

## İçindekiler / Contents

| Skill | Sürümler | Ne yapar? |
|---|---|---|
| `deep-research` | v2.12.1 | 13 ajanlı derin araştırma ekibi — 8 mod (tam araştırma, hızlı brifing, literatür taraması, fact-check, sistematik derleme + meta-analiz, Sokratik rehberlik…) |
| `academic-paper` | v3.3.1 | 12 ajanlı akademik yazım hattı — 11 mod (taslak, plan, outline, revizyon, özet, atıf kontrolü, LaTeX/DOCX/PDF çıktı…) |
| `academic-paper-reviewer` | v1.11.1 | 5 kişilik rol-ayrık hakem paneli (Journal-Fit + 3 hakem + Devil's Advocate) — 6 mod |
| `academic-pipeline` | v3.24.5 | Araştırma → yazım → bütünlük kontrolü → hakemlik → revizyon → final: 10 aşamalı orkestratör |
| `sr-screener` | v1.0.0 | Protokol odaklı tarama (title/abstract/full-text), çift kör hakem + hakem çözümü, PRISMA 2020, RIS/PubMed/WoS/CSV okuma |

Toplam / total: **5 skill · 35 mod · 40+ prompt rolü (ajan kartı)**.

## Özellikler / Feature matrix

- ✅ **35 mod** — hepsi `MODE_REGISTRY.md`'de kayıtlı; her skill klasörüne paketlendi.
- ✅ **Ajan kartları** (`agents/*.md`) — her skill kendi ajanlarıyla birlikte gelir.
- ✅ **Türkçe tetikleyiciler** — 5 description'da TR tetik + negatif tetik ("Don't use for …") — doğru seçimi destekler.
- ✅ **Referanslar, şablonlar, örnekler** (`references/`, `templates/`, `examples/`) — paket içinde.
- ✅ **Sözleşme-denetimli doğrulama scriptleri** (`scripts/check_*.py`) — paket içinde; Python 3 varsa çalışır, yoksa zarif geriler.
- ✅ **IPI değerlendirme fixture'ları** — dolaylı prompt-enjeksiyonu probe'u paket içinde koşulabilir.
- ✅ **Antigravity hooks add-on** (`hooks/`) — yazma-kapsamı koruması + oturum duyurusu (opsiyonel; `hooks/INSTALL-HOOKS.md`).
- ✅ **Plugin sarmalayıcı** — `tools/build_plugin.py` → `agy plugin install` uyumlu paket.
- ✅ **Progressive disclosure** — mod protokolleri `references/` altında; SKILL.md gövdeleri hafifletildi (token tasarrufu).
- ✅ **Paylaşılan sözleşmeler + çapraz-skill referansları** — örn. `deep-research` → `academic-paper/references/writing_quality_check.md` paket içinden çözülür.
- ⚠️ **Opsiyonel runtime**: `python3` (scriptler), `pandoc` (DOCX), `tectonic` (PDF). Çekirdek akış Markdown üretir.
- ℹ️ **Claude Code'a özel** `/ars-*` slash komutları Antigravity'de etkinsizdir — mod adlarını kullanın (bkz. `PORT_PATCHES.md` §B).

## SSS / FAQ

- **Hangi Antigravity yüzeyleri?** App, IDE ve CLI — üçü de. Global kurulum `~/.gemini/config/skills`, proje kurulumu `<proje>/.agents/skills`.
- **Hangi model?** Herhangi bir güncel Gemini modeli; skill'ler prompt-odaklıdır, modele özel pin içermez (upstream'in Claude model pinleri bu pakette etkinsizdir).
- **Maliyet?** Skill tetiklendiğinde yalnız SKILL.md gövdesi + istenen dosyalar yüklenir (progressive disclosure). Gövdeler bu sürümde hafifletilmiştir; `MODE_REGISTRY.md` + `references/` ihtiyaç anında okunur.
- **Güncelleme?** Kurucuyu aynı kapsamda çalıştırın. Eski klasörler yedeklenir. Sürüm geçmişi: `CHANGELOG-port.md`.
- **Windows?** Skill'ler platform-bağımsızdır; opsiyonel Python scriptleri için Python 3.10+ yeterli (bash gerektiren 6 yardımcı script Windows'ta çalışmaz — çekirdek akışı etkilemez).
- **Türkçe çalışıyor mu?** Evet — description'larda TR tetikler var; otomatik tetiklenmezse `/skill-adı` veya "Use the <skill> skill: …" deyin (`EXAMPLES-PROMPTS.md`).
- **Skill listede yok?** Klasörün doğrudan skills dizini altında olduğundan emin olun (`<skills>/<skill>/SKILL.md`); iç içe `<skills>/<paket>/<skill>` yüklenmez. İç içe görünen `<skill>/<baska-skill>/` klasörleri referans kopyasıdır — skill DEĞİLDİR.

## Kurulum / Install

`INSTALL.md`'ye bakın / see `INSTALL.md`. Kısa yol / TL;DR:

```bash
./install.sh --global     # ~/.gemini/config/skills  (tüm Antigravity yüzeyleri)
```

Ardından Antigravity'de doğrulayın: `/skills` (CLI) veya "What skills are available?" (App).

## Kullanım / Usage

Her skill, tetik ifadeleriyle otomatik devreye girer (örn. "deep research on X",
"write a paper on Y", "review my paper", "screen these papers against my criteria")
veya doğrudan çağrılabilir: `/deep-research`, `/academic-paper`,
`/academic-paper-reviewer`, `/academic-pipeline`, `/sr-screener`.

Örnekler / examples:

- `Sistematik literatür taraması yap: uzaktan çalışma ve verimlilik` → `deep-research` (systematic-review modu)
- `Bu taslağı hakem gözüyle değerlendir` → `academic-paper-reviewer`
- `Araştırmadan makaleye kadar tüm süreci yürüt` → `academic-pipeline`
- `Bu 500 kaydı dahil etme kriterlerine göre tara` → `sr-screener`

## Testler / Tests

Bu paket **7 katmanlı** süitten geçer (`tools/run_all_tests.sh`):

1. **Derleme** — patched varyant, tüm referans kapanışı çözülür.
2. **Mod taşima** — `tools/extract_modes.py` (idempotent; progressive disclosure).
3. **Paket doğrulama** (`tools/validate_package.py`): **yerel kontroller** — frontmatter
   şeması (TR + negatif tetikler dahil), referans kapanışı, sınır, Python derleme,
   IPI fixture'ları, MODE_REGISTRY, **patch-manifest üzerinden parite**, gövde
   bütçesi, dağıtım bütünlüğü + **zip round-trip**.
4. **Upstream Agent Skills lint'i** — 5/5 skill ≤ 1024 code point.
5. **Tetik-seti doğrulama** — `tools/evals/` (statik kapsam).
6. **Plugin sarmalayıcı** — `plugin.json` + hooks doğrulanmış.
7. **Zip round-trip** — paketle → geri aç → yeniden doğrula.

Canlı model davranışı bu testlerle ölçülmez. CLI kuruluysa eklenti ayrıca katı modda doğrulanır.

## Lisans / License

Orijinal içerik: **CC-BY-NC-4.0** — © Cheng-I Wu ve katkıda bulunanlar.
Ticari olmayan kullanım; atıf zorunludur. Ayrıntı: paket kökündeki `LICENSE` ve `NOTICE.md`.
