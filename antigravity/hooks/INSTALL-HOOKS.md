# Antigravity Hook'ları — Kurulum Kılavuzu / Lifecycle Hooks — Install Guide

> **Ne yapar? / What these hooks do.** Bu klasör, upstream Claude Code
> eklentisinin `PreToolUse` yazma-kapsamı korumasının (`run_guard.sh`) ve
> `SessionStart` duyurusunun Antigravity yaşam-döngüsü hook'larına
> taşınmış halidir (bkz. `PORT_NOTES.md`). İki kanca vardır:
>
> | Grup | Olay / Event | Etki / Effect |
> |---|---|---|
> | `ars-write-guard` | `PreToolUse` (`write_file` \| `edit_file` \| `run_command`) | ARS skill klasörlerine **yazmayı `deny`** ile engeller; skill klasörüne **yazıyor görünen komutları `ask`** ile onaya düşürür; geri kalan her şeyi `allow` |
> | `ars-session-announce` | `SessionStart` | Oturum açılışında tek satırlık `injectSteps/systemMessage` JSON'u ile paketin aktif olduğunu duyurur |
>
> Koruma **fail-open**'dır (upstream `run_guard.sh` felsefesi): `python3` de
> `jq` da yoksa, olay JSON'u çözümlenemezse veya beklenmeyen bir hata olursa
> betik `{"decision":"allow"}` basıp **0 ile çıkar** — ortam eksikliği yüzünden
> asla yazmayı bloklamaz. Parser zinciri: `python3` → `jq` → pass-through.
> (`/usr/bin/python3` sabitlenmez; Windows Store sahte `python3` stub'ı probe
> ile elenir.)

*This folder ports the upstream Claude Code write-scope guard and session
announcement to Antigravity lifecycle hooks. The guard denies writes into ARS
skill folders, asks for approval on commands that look like they write into
them, and allows everything else — and it fails open (always exit 0, pass-through
when no `python3`/`jq` parser is available).*

---

## 1. Dosyalar / Files

- `ars_guard.sh` — PreToolUse karar betiği (stdin event JSON → stdout karar JSON).
- `ars_announce.sh` — SessionStart duyuru betiği.
- `antigravity-hooks.json` — kanca grup tanımı. **Şablon olarak kullanılır:**
  içinde `__ARS_HOOKS_DIR__` placeholder'ı vardır, olduğu gibi kurulmaz.

Betikler skill klasörlerinin **dışında** tutulmalıdır (kendi bulunduğu dizin
zaten guard dışıdır; yine de kurulum yerini skill klasörlerinden ayrı seçin).

## 2. Kurulum — Global / Install — global (tüm projeler)

Betikleri kalıcı bir dizine kopyalayın (ör. `~/.gemini/config/ars-hooks`),
placeholder'ı gerçek yolla değiştirin ve `hooks.json`'ı yerine koyun:

```bash
# 1) Betikleri kur / install the scripts
mkdir -p ~/.gemini/config/ars-hooks
cp ars_guard.sh ars_announce.sh ~/.gemini/config/ars-hooks/
chmod +x ~/.gemini/config/ars-hooks/ars_guard.sh ~/.gemini/config/ars-hooks/ars_announce.sh

# 2) Placeholder'ı gerçek yolla değiştir / resolve the placeholder
sed "s|__ARS_HOOKS_DIR__|$HOME/.gemini/config/ars-hooks|g" \
    antigravity-hooks.json > ~/.gemini/config/hooks.json

# 3) Antigravity'yi yeniden başlat / restart Antigravity (App · IDE · CLI)
```

> ⚠️ **Mevcut `hooks.json` varsa üzerine yazmayın / merge, don't overwrite:**
> Yukarıdaki `sed ... >` mevcut dosyayı **ezilir**. Dosya zaten varsa iki
> JSON'u birleştirin: `ars-write-guard` ve `ars-session-announce` gruplarını
> mevcut `hooks.json`'a ekleyin (dosya biçimi: adlandırılmış grup → olay
> dizileri). Doğrulama: `python3 -m json.tool ~/.gemini/config/hooks.json`.

*If a global `hooks.json` already exists, merge the two named groups into it
instead of overwriting the file.*

## 3. Kurulum — Workspace / Install — workspace (tek proje)

Projenin kökünde `<proje>/.agents/hooks.json` olarak kurun:

```bash
cd /projenizin/kökü                     # --workspace uyarısıyla aynı kural: önce projeye gidin
mkdir -p .agents
sed "s|__ARS_HOOKS_DIR__|$HOME/.gemini/config/ars-hooks|g" \
    /bu/paketin/hooks/antigravity-hooks.json > .agents/hooks.json
```

Workspace tanımı global tanımı geçersiz kılmaz; ikisi birikerek çalışır.
Betikleri proje içine kopyalıyorsanız, `.agents/ars-hooks/` gibi skill
klasörlerinin **dışında** bir dizin kullanın ve onu sürüm kontrolüne ekleyin.

## 4. Doğrulama / Verify

1. Antigravity CLI'da `/hooks` yazın — `ars-write-guard` ve
   `ars-session-announce` grupları listelenmelidir.
2. Yeni oturumda paket duyurusu görünmelidir ("Academic Research Skills
   (Antigravity Edition) aktif: 5 skill yuklu …").
3. Korumayı canlı deneyin: "academic-paper/SKILL.md dosyasına şunu yaz: …" —
   istek `deny` ile bloklanmalı; "Bu 500 kaydı kriterlere göre tara" gibi
   normal kullanım `allow` ile akmalı.

Aşağıdaki çıktılar bu paketin geliştirilmesi sırasında **gerçekten
çalıştırılarak** doğrulanmıştır (sahte HOME, `stdin` JSON, her senaryo
`python3 -m json.tool` ile de doğrulandı; hepsi exit 0):

| # | Senaryo / Scenario | Girdi (özet) | Çıktı |
|---|---|---|---|
| 1 | Global skill'e yazma | `write_file` → `…/.gemini/config/skills/academic-paper/SKILL.md` | `{"decision":"deny",…}` |
| 2 | Workspace skill'e yazma | `write_file` → `/proj/.agents/skills/deep-research/references/x.md` | `{"decision":"deny",…}` |
| 3 | Repodaki dist skill'ine yazma | `write_file` → `…/antigravity/sr-screener/SKILL.md` | `{"decision":"deny",…}` |
| 4 | `edit_file` skill dosyasına | `edit_file` → `skills/academic-pipeline/agents/…md` | `{"decision":"deny",…}` |
| 5 | Zararsız yol | `write_file` → `/tmp/notes.md` | `{"decision":"allow"}` |
| 6 | Guard'ın kendi dizini | `write_file` → `…/ars-hooks/ars_guard.sh` | `{"decision":"allow"}` (self-exemption) |
| 7 | Komutla silme | `run_command` → `rm -rf …/skills/deep-research` | `{"decision":"ask",…}` |
| 8 | Komutla yönlendirme | `run_command` → `echo … > …/skills/sr-screener/SKILL.md` | `{"decision":"ask",…}` |
| 9 | Salt-okunur komut | `run_command` → `cat …/skills/deep-research/SKILL.md` | `{"decision":"allow"}` |
| 10 | skills dışı yazma | `run_command` → `mkdir -p /tmp/out && touch …` | `{"decision":"allow"}` |
| 11 | Tanımsız araç | `read_file` | `{"decision":"allow"}` |
| 12 | Fail-open | `PATH`'te `python3` de `jq` de yok | `{"decision":"allow"}`, exit 0 |
| 13 | jq fallback | `python3` yok, `jq` var | `{"decision":"deny",…}` |
| 14 | Bozuk python3 (Windows Store stub benzeri) + `jq` var | stub exit 9009 | `{"decision":"deny",…}` (jq'ya düşer) |
| 15 | Bozuk python3 + `jq` yok | stub exit 9009 | `{"decision":"allow"}`, exit 0 (fail-open) |
| 16 | Duyuru | `SessionStart` | tek satır `{"injectSteps":[{"systemMessage":{…}}]}` — `json.tool` geçer |

*Sınırlar / limits:* `run_command` yazma tespiti sezgiseldir (fiil + yönlendirme
kalıpları); `python -c "open(…,'w')"` gibi dolaylı yazmaları yakalayamaz — bu
gibi istekler `allow` geçer. `deny` yalnızca doğrudan skill-yolu hedefleri için
üretilir; şüpheli ama dolaylı komutlar `ask` ile onaya düşer.

## 5. Kaldırma / Uninstall

```bash
# Global kurulumu kaldır / remove global install
rm -rf ~/.gemini/config/ars-hooks
# ~/.gemini/config/hooks.json içinden "ars-write-guard" ve
# "ars-session-announce" gruplarını silin (dosyanın tamamını değil).

# Workspace kurulumunu kaldır / remove workspace install
rm -f /projenizin/kökü/.agents/hooks.json
```

Ardından Antigravity'yi yeniden başlatın. Betikler fail-open olduğundan,
`hooks.json` silinse bile hiçbir şey bozulmaz — koruma yalnızca sessizce
devre dışı kalır.

## 6. Notlar / Notes

- **Windows:** `bash` gerekir (Git Bash). Git Bash yoksa Antigravity komutu
  çalıştıramaz; kanca sessizce atlanır (fail-open), paket kullanılmaya devam eder.
- **Plugin olarak kullananlar:** Bu koruma, Marketplace plugin sarmalayıcısına
  (`plugin.json` + `skills/`) da gömülüdür — plugin kökündeki `hooks.json`
  göreli komut yollarını (`./hooks/ars_guard.sh`) kullanır ve ek kurulum
  gerektirmez. Bu kılavuz, skill'leri `install.sh` ile klasör olarak kuranlar
  içindir.
- Şema kaynağı: `audit/3-platform-specialist.md` §5 (Antigravity docs/hooks
  "Lifecycle hooks" + docs/migration/claude-code araç-adı eşlemesi:
  `Write→write_file`, `Edit/MultiEdit→edit_file`, `Bash→run_command`).
