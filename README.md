# AcademicGravity

Google Antigravity için akademik araştırma, makale yazımı, hakem simülasyonu, kayıt eleme ve uçtan uca proje yönetimi. Paket beş beceri ve 35 mod içerir. Türkçe istekleri destekler.

## İlk kullanım

İki dağıtımdan birini seçin. Aynı becerileri iki kez kurmayın.

- **Plugin** ZIP dosyasını açın. Üst klasörde `agy plugin validate --strict ./academic-research-skills` ve ardından `agy plugin install ./academic-research-skills` çalıştırın. Bu seçenek oturum duyurusunu ve yazma denetimini içerir.
- **Antigravity** ZIP dosyasını açın. Proje kökünde `/paketin/tam/yolu/install.sh --workspace` çalıştırın. Tüm projeler için `--global` seçeneğini kullanın. [Kurulum ve kaldırma](antigravity/INSTALL.md)

Yeni bir oturumda `/skills` listesini kontrol edin. İlk deneme için “Tezimin literatür bölümünü yazmadan önce hangi kaynaklara ihtiyaç duyduğunu sor” yazın. Yazım becerisi kaynakları sormalıdır. [Diğer örnekler](antigravity/EXAMPLES-PROMPTS.md)

Gizli makaleleri paylaşmadan önce dergi politikasını ve veri işleme iznini doğrulayın. Simüle edilmiş roller bağımsız insan hakemlerin yerini tutmaz. Kancalar ayrıştırma hatasında işleme izin verebilir.

## Kaynaktan üretim

Python 3.13, Git, Bash, zip ve unzip gerekir. Kaynak depo büyük, tekrarlı dağıtım klasörlerini derleme sırasında oluşturur. Alt modül belirli bir kaynak commit’ine sabitlenmiştir.

```bash
git submodule update --init
python3.13 -m venv .venv313
.venv313/bin/python -m pip install -r requirements.txt
REQUIRE_AGY=1 tools/run_all_tests.sh
```

CLI bulunmayan CI ortamında `tools/run_all_tests.sh` platform doğrulamasını atladığını bildirir. Sürüm adayında katı doğrulama zorunlu tutulur. İsteğe bağlı kaynak testleri için aynı ortama `pytest` ve `upstream/requirements-dev.txt` bağımlılıklarını kurup `--with-upstream-pytest` ekleyin.

[Denetim sonuçları](audit/release-v12.md) · [Canlı kabul protokolü](tools/evals/RUNBOOK.md) · [Değişiklikler](antigravity/CHANGELOG-port.md)

## Kaynak ve lisans

Cheng-I Wu'nun [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) projesinin değiştirilmiş Antigravity uyarlaması. [CC BY-NC 4.0](LICENSE) kapsamında atıf ve ticari olmayan kullanım koşulları geçerlidir. [Kaynak beyanı](NOTICE.md)
