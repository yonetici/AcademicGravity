# AcademicGravity

[English](README.md) · **Türkçe** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Italiano](README.it.md)

**Google Antigravity için beş akademik araştırma becerisi**

Bir araştırma sorusu, kayıt listesi veya taslakla başlayın. Tek bir görevi seçebilir ya da makalenizi her aşamada kontrol ederek revizyona kadar ilerleyebilirsiniz.

[**v1.4.0**](https://github.com/yonetici/AcademicGravity/releases/tag/v1.4.0) · [Doğrulama](audit/release-v14.md) · [Canlı Kontrol](tools/evals/LIVE-QUICKCHECK.md) · [Örnekler](antigravity/EXAMPLES-PROMPTS.md) · [Değişiklikler](antigravity/CHANGELOG-port.md) · [Katkı](CONTRIBUTING.md)

| Beceri|Ne zaman kullanılır? |
|---|---|
| `deep-research` | Kanıtları karşılaştırmak, iddiaları doğrulamak ve sistematik derleme planlamak için. |
| `sr-screener` | Kayıtları uygunluk ölçütlerine göre taramak ve dışlama nedenlerini belgelemek için. |
| `academic-paper` | Makale planı hazırlamak, atıfları kontrol etmek veya hakemlere yanıt yazmak için. |
| `academic-paper-reviewer` | Hakem değerlendirmesini simüle etmek ve revizyonları kontrol etmek için. |
| `academic-pipeline` | Araştırma, yazım, değerlendirme ve revizyon aşamalarını birlikte yönetmek için. |

## Neden upstream yerine AcademicGravity?

| Özellik | Upstream (`academic-research-skills`) | AcademicGravity (v1.4.0) |
|---|---|---|
| Platform uyumu | Claude Code eklenti düzeni | 5 bağımsız Antigravity becerisi + katı `agy plugin validate` |
| Güvenlik kancaları | Claude Code hooks | Antigravity `SessionStart` uyarısı + `PreToolUse` yazma koruması |
| Giriş token yükü | 5 `SKILL.md` toplam ~30 bin kelime | Aşamalı yükleme ile ~13 bin kelime (tümü < 24 KB / 5 bin kelime) |
| Metodoloji ve etik | Upstream tabanı | Literatür destekli ROBINS-I, REML/HK, GRADE, sıfır-hücre + GDPR/KVKK onay kapıları |
| Çok dilli tetikleme | Ağırlıklı İngilizce | Yerleşik Türkçe tetikleyiciler + 5 dilde README + çakışma önleyici negatif tetikler |
| Sürüm doğrulaması | Upstream pytest | 172 otomatik paket kontrolü + 58 istemli statik yönlendirme + SHA-256 özetleri |

## Bir paket seçip kurun

Tek bir ZIP indirip açın. Eklenti, oturum duyurusu ve yazma denetimi içerir. Tek proje için bağımsız becerileri seçebilirsiniz. Eklenti komutlarını açılan klasörün bulunduğu üst dizinde çalıştırın.

### [Eklenti · ZIP](https://github.com/yonetici/AcademicGravity/releases/download/v1.4.0/academic-research-skills-plugin-v1.4.0.zip)

```bash
agy plugin validate --strict ./academic-research-skills
agy plugin install ./academic-research-skills
```

### [Bağımsız beceriler · ZIP](https://github.com/yonetici/AcademicGravity/releases/download/v1.4.0/academic-research-skills-antigravity-v1.4.0.zip)

Proje kökünde örnek yolu kurulum betiğinin gerçek yoluyla değiştirin. Tüm projeler için `--global` kullanın.

```bash
bash /path/to/academicgravity/install.sh --workspace
```

## İlk deneme

Yeni oturumda `/skills` listesini kontrol edin. Kurgusal bir konuyla deneyin.

> Öğrencilerin not alma yöntemleri üzerine bir literatür bölümü planlamak için academic-paper kullan. Yazmaya başlamadan önce elimde hangi kaynakların olduğunu sor.

İlk yanıtta kaynaklarınız sorulmalı. Başka bir beceri açılırsa beceri ve mod adını açıkça belirtin.

## Test kapsamı

Paket, arşiv açılmadan önce ve sonra 172 kontrolden ve katı CLI doğrulamasından geçti. 58 statik istem 35 modu kapsıyor. Canlı model doğruluğu henüz ölçülmedi.

Her atfı doğrulayın. Simüle edilen hakemler bağımsız insan hakemlerin yerini tutmaz. Gizli makaleleri paylaşmadan önce izin alın. Yazma denetimi ayrıştırma hatalarında işleme izin verebilir.

## Kaynaktan derleme

Klonlanan depoda Python 3.13, Git, Bash, zip, unzip ve Antigravity CLI kullanın.

```bash
git submodule update --init
python3.13 -m venv .venv313
.venv313/bin/python -m pip install -r requirements.txt
REQUIRE_AGY=1 tools/run_all_tests.sh
```

## Lisans ve atıf

Cheng-I Wu’nun şu projesinden uyarlanmıştır — [academic-research-skills](https://github.com/Imbad0202/academic-research-skills). Atıf zorunludur. Yalnızca ticari olmayan kullanıma izin verilir. [CC BY-NC 4.0](LICENSE) · [NOTICE](NOTICE.md)
