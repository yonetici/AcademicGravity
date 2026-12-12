# Hızlı Başlangıç / Quickstart (10 dakika)

> Gizli bir hakemlik dosyasını yüklemeden önce derginin yapay zekâ iznini ve veri işleme koşullarını doğrulayın. İlk denemede sentetik metin kullanın.

**Beş adımda kurun, altıncı adımda sorun giderin.**
*Five steps to install, the sixth one is troubleshooting. Port v1.2.0 · upstream v3.24.5.*

---

**1) Zip'i açın / Unzip the archive** — İndirdiğiniz zip'i bir klasöre çıkarın.
Kökte `README.md`, `INSTALL.md` ve `install.sh` görmelisiniz; 5 skill klasörü
(`academic-paper`, `academic-paper-reviewer`, `academic-pipeline`, `deep-research`,
`sr-screener`) yanlarında durur.
*Extract the zip into a folder; the root should contain `README.md`, `INSTALL.md`, `install.sh` and the five skill folders.*

**2) Tek komutla kurun / Install with one command (önerilen / recommended)** —
Terminali açın, zip'i açtığınız klasöre gidin ve şunu çalıştırın:
*Open a terminal, change into the extracted folder and run:*

```bash
chmod +x install.sh && ./install.sh --global
```

Bu, skill'leri `~/.gemini/config/skills/` altına kurar; Antigravity App, IDE ve
CLI'ın tümünde her projede görünür. *(Installs to `~/.gemini/config/skills/`;
visible in the Antigravity App, IDE and CLI in every project.)*

> ⚠️ **`--workspace` uyarısı / workspace warning:** `--workspace` skill'leri
> **bulunduğunuz dizine** (`pwd`) kurar — zip klasörüne değil! Yalnızca tek bir
> projede istiyorsanız **önce** `cd /projenizin/kökü` yapın, **sonra**
> `/paketin/tam/yolu/install.sh --workspace` çalıştırın.
> *`--workspace` installs into the CURRENT directory — `cd` into your project first, then run it there.*

**3) Antigravity'yi yeniden başlatın / Restart Antigravity** — App, IDE veya
CLI'ı kapatıp açın; yeni skill'ler yeniden başlatmadan listelenmeyebilir.
*Quit and reopen the App/IDE/CLI so newly installed skills are picked up.*

**4) Kurulumu doğrulayın / Verify the install** — CLI'da `/skills` yazın;
5 skill listelenmelidir. App'te şunu sorun: *"What skills are available?"*
(*Type `/skills` in the CLI — all five should be listed; in the App, ask the same in words.*)

**5) İlk brifinizi alın / Get your first brief** — Şunu yazın (İngilizcesi
güvenilirdir): *"Do a quick research brief on retrieval-augmented generation"*
→ `deep-research` (quick modu, 500–1.500 kelime) devreye girer.
Türkçe denemek isterseniz skill'i adıyla çağırın: *"Use the deep-research skill:
X konusunda hızlı bir araştırma brifi hazırla."* Daha fazla örnek:
`EXAMPLES-PROMPTS.md`. *(English prompts auto-trigger reliably; for Turkish,
anchor the skill by name as shown. See `EXAMPLES-PROMPTS.md` for three prompts per skill.)*

**6) Takıldınız mı? / Troubleshooting** —

| Belirti / Symptom | Yol / Where to go |
|---|---|
| Skill listede yok / skill not listed | Kurulum hedefini kontrol edin: `ls ~/.gemini/config/skills/` — ayrıntı `INSTALL.md` §4 |
| Tetiklenmiyor / doesn't trigger | Skill adını açıkça kullanın: `/deep-research` veya "Use the deep-research skill: …" |
| Script hatası / script errors | `python3 --version` → 3.10+ olmalı; eksikse opsiyonel katmanlar sessizce geriler (çekirdek akış Python'suz çalışır) |
| Kaldırmak istiyorum / uninstall | `INSTALL.md` §5 (global: `~/.gemini/config/skills/`, workspace: `<proje>/.agents/skills/`) |
| Yazma koruması / write guard | Opsiyonel hook'lar: `hooks/INSTALL-HOOKS.md` |

---

Bu paketin ne yaptığının özeti için `README.md`, kurulum ayrıntıları için
`INSTALL.md`, sürüm ve port notları için `PORT_NOTES.md`'ye bakın.
*See `README.md` for what the package does, `INSTALL.md` for install details and `PORT_NOTES.md` for version/port notes.*
