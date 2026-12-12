# Kurulum — Google Antigravity (App · IDE · CLI)

*Install guide for the Antigravity Edition of Academic Research Skills.*

## 1. Gereksinimler / Requirements

- **Google Antigravity** (App, IDE veya CLI) — kurulu ve hesabınıza giriş yapılmış.
- Skill dosyaları bu pakette: 5 klasör (`academic-paper`, `academic-paper-reviewer`,
  `academic-pipeline`, `deep-research`, `sr-screener`) + `install.sh`.
- *Opsiyonel* (bazı özellikler için): `python3` (doğrulama scriptleri),
  `pandoc` (DOCX çıktı), `tectonic` (PDF çıktı). Hiçbiri zorunlu değil —
  çekirdek akış Python'suz çalışır ve eksik araçlarda zarif şekilde geriler.

## 2. Kurulum / Install

### A) Betikle / with the installer (önerilen / recommended)

```bash
cd /paketin/tam/yolu            # this package's directory
chmod +x install.sh
./install.sh --global             # tüm projeler / all projects
# veya / or
cd /projenizin/kökü
/paketin/tam/yolu/install.sh --workspace # sadece şu proje / current project only
# tek skill / single skill:
/paketin/tam/yolu/install.sh --global --only deep-research,sr-screener
```

- **Global kapsam**: `~/.gemini/config/skills/<skill>/` — Antigravity App, IDE ve CLI'ın tümünde her projede görünür.
- **Workspace kapsam**: `<proje>/.agents/skills/<skill>/` — yalnızca o proje için; sürüm kontrolüne eklenebilir.

### B) Elle / manual

5 skill klasörünü hedef dizine kopyalayın:

```bash
mkdir -p ~/.gemini/config/skills
cp -R deep-research academic-paper academic-paper-reviewer academic-pipeline sr-screener \
      ~/.gemini/config/skills/
```

> **Not / Note:** Skill klasörleri kendi kendine yeterlidir — ek bir `shared/` veya
> script klasörü kopyalamanız gerekmez. Antigravity skill başına klasör yükler;
> tüm kaynak yolları SKILL.md'e göre paket içinden çözülür.

## 3. Doğrulama / Verify

1. **Antigravity CLI**: yeni oturum açın → `/skills` yazın → 5 skill listelenmelidir:
   `academic-paper`, `academic-paper-reviewer`, `academic-pipeline`, `deep-research`, `sr-screener`.
2. **Antigravity App**: "What skills are available?" diye sorun.
3. **Duman testi / smoke test**:
   - `Do a quick research brief on retrieval-augmented generation` → `deep-research` (quick modu) tetiklenir.
   - `Review my paper` (+ bir metin) → `academic-paper-reviewer` tetiklenir.

## 4. Sorun giderme / Troubleshooting

| Belirti | Çözüm |
|---|---|
| `/skills` listede yok | Klasörün **doğrudan** skills dizini altında olduğundan emin olun: `<skills>/<skill>/SKILL.md`. İç içe klasör (`<skills>/<paketi>/<skill>`) çalışmaz. |
| Skill tetiklenmiyor | Skill adını açıkça kullanın: `/deep-research …` ya da "use the deep-research skill …". |
| Script hataları | `python3 --version` ile Python 3'ün (3.10+) varlığını doğrulayın. Gerekli paketler için aşağıya bakın. |
| DOCX/PDF çıkmıyor | `pandoc` / `tectonic` kurun; kurulu değilse skill Markdown üretir ve dönüştürme talimatı verir (upstream davranışı). |

**Python bağımlılıkları (opsiyonel özellikler için):**

```bash
python3 -m pip install pyyaml jsonschema ruamel-yaml openpyxl pypdf defusedxml
# Doğrulama:
python3 -c "import yaml, jsonschema, ruamel.yaml, openpyxl, pypdf, defusedxml; print('OK')"
```

> **Not / Note:** Bağımlılıklar kurulu değilse skill'lerin çekirdek akışı çalışmaya devam eder;
> yalnızca bazı doğrulama scriptleri düşer. Eksik paket gören scriptler genelde
> `Missing dependency: … pip install …` mesajı verir.

**zip'ten çıkarma / extracting:**

```bash
unzip academic-research-skills-antigravity-v1.2.0.zip -d ars && cd ars
```

> **Workspace kurulum uyarısı / workspace scope warning:** `/paketin/tam/yolu/install.sh --workspace`
> skill'leri **o an bulunduğunuz dizindeki** `.agents/skills/` altına kurar (pwd bağımlı).
> Paketin açıldığı klasörden değil, **kendi proje kökünüzden** çalıştırın.

## 5. Kaldırma / Uninstall

İlgili skill klasörlerini silin:

```bash
rm -rf ~/.gemini/config/skills/{academic-paper,academic-paper-reviewer,academic-pipeline,deep-research,sr-screener}
```

Güncellemede eski klasörler hedefin bir üst dizininde `.academicgravity-backup.XXXXXX` altında saklanır. Geri almak için oturumu kapatın ve yeni klasörleri yedektekilerle değiştirin.
