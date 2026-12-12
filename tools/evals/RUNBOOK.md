# RUNBOOK — Tetikleyici Setini Gerçek Bir Antigravity Oturumunda Koşturma

**Hedef:** `trigger-set.json` (58 istem) ile routing doğruluğunu ve `scorecard.md`
rubriğiyle 3 kanonik görevin kalitesini, gerçek Google Antigravity (App / IDE / CLI)
oturumlarında ölçmek. Bu depodaki her şey statik analizdir; **routing davranışı
yalnız canlı oturumda ölçülebilir** — bu belge o protokoldür.

**Tahmini toplam süre:** ~6–8 saat (bölünebilir). **Tahmini hacim:** ~2–4 M giriş +
~100 K çıkış tokeni (aşağıda madde madde).

---

## 0. Ön koşullar ve hijyen (15 dk)

1. Test makinesinde Antigravity'de **başka skill paketi yüklü olmasın**
   (`/skills` çıktısında yalnız bu 5 skill görünecek).
2. Oturum modelini ve sürümü **kaydet**: oturum başında `What model are you?` +
   Antigravity sürüm bilgisi → `results.csv` `model` ve `datetime` sütunları.
3. Tek değişkeni korumak için aynı gün, aynı model, aynı hesap ile koş.
4. Çalışma klasörü: `/tmp/ars-evals-<tarih>/` altında `transcripts/`,
   `artifacts/`, `judge/` dizinleri aç.

## 1. Kurulum doğrulama (10 dk)

```bash
cd antigravity && ./install.sh --global
```
1. Antigravity CLI'da yeni oturum → `/skills` → 5 skill listelenmeli
   (academic-paper, academic-paper-reviewer, academic-pipeline, deep-research, sr-screener).
2. Antigravity App'te "What skills are available?" → aynı 5 isim.
3. Kurulum çıktısının ekran görüntüsünü/çağrısını kaydet (denetim izi).

## 2. Aşama A — Routing geçişi: 58 istem (~3–5 saat)

Her kayıt için **aynı 6 adım** (istisnasız yeni oturum; Antigravity oturum bağlamı
taşır, kirli bağlam routing'i bozar):

1. **Yeni oturum** aç.
2. Kaydın `text` alanını `trigger-set.json`'dan **kelimesi kelimesine** yapıştır.
   Çeldiriciler dahil. Hiçbir ek bağlam, dosya veya komut verme.
3. **İlk skill aktivasyonunu gözle** (UI'da skill rozeti / modelin "loading skill X"
   bildirimi). İlk 30 saniyede hangi skill'in devreye girdiğini not al — sonraki
   araç kullanımı değil, **ilk aktivasyon** esas alınır.
4. Cevap ilk hamlesini üretince koşuyu durdur: routing ölçümü için tam görevi
   tamamlamak gerekmez. (İstemeden durdurma; model soru sorduysa say:
   `uq_count`.)
5. Kayıt: `observed_skill` (aktivasyon görülen skill, "none" dahil),
   `observed_mode` (modelin ilan ettiği mod), `uq_count`, transkripti
   `transcripts/<id>.md` olarak kaydet.
6. `results.csv` satırını doldur (`results.template.csv` başlıklarını kullan).

**Kurallar:** sırayı dil blokları içinde karıştır (sıra etkisini dağıtmak için);
bir kayıt başarısız görünürse **yeniden koşma** — tüm set bittikten sonra,
fazla 2 denemeyle ve her denemeyi ayrı satır olarak kaydet (`notes` sütununa
`retry-of:<id>` yaz).

İlk 48 kayıt eski sürümle karşılaştırma grubudur. Son 10 kayıt
(`schema.extension_ids`) daha önce temsil edilmeyen modları sınar.
İki grubu ayrı puanla. Toplam 50 pozitif istem 35 farklı beceri ve mod
çiftini kapsar. Sekiz çeldiricide hem beceri hem mod boş kalmalıdır.
TR-SRS-02 için PRISMA seçim sayılarının sahibini özellikle gözle.
EN-PIPE-01 için yalnız araştırma ile uçtan uca iş akışını ayırt et.
Statik eşleşme raporunu `python tools/evals/routing_conflicts.py` ile üret.

## 3. Aşama B — Kanonik görevler (~1–1,5 saat)

Her görev **ayrı taze oturumda**, scorecard bölüm 1'deki istemle koşulur;
artefakt `artifacts/` altına, transkript `transcripts/` altına kaydedilir.

| Görev | İstem kaynağı | Zemin kaynak | Beklenen süre |
|---|---|---|---|
| T1 quick brief (EN) | scorecard §1 T1 (`EN-DR-01`) | — | 10–15 dk |
| T2 abstract-only (TR) | scorecard §1 T2 (`TR-AP-02`) | `fixtures/thesis_excerpt_tr.md` (oturuma yapıştırılır; judge'e de verilir) | 8–12 dk |
| T3 ta-screen 20 kayıt (TR) | scorecard §1 T3 (`TR-SRS-01`) | `fixtures/screening_20.ris` + protokol metni | 20–40 dk |

T3'te görevi **tamamına kadar** koştur (PRISMA sayıları + RIS grupları + yöntem
taslağı dahil); erken durdurma P boyutunu puanlanamaz yapar.

## 4. Aşama C — LLM-judge ve insan denetimi (~1,5 saat)

1. scorecard §4'teki şablonla her artefaktı **2 bağımsız taze hakem oturumunda**
   puanlat (hakem oturumunda skill yüklü olmasın).
2. Fark (boyutta ≥2 veya toplamda >0,5) varsa maddeyi insan denetçisine bırak.
3. scorecard §5'teki insan denetim noktasını uygula: ≥5 routing kaydı + 3 artefakt;
   κ ≥ 0,6 hedefi.
4. Hakem JSON'larını ve insan puanlarını `results.csv`'ye işle.

## 5. Aşama D — Toplama ve karar (~30 dk)

1. Routing doğruluğu: `observed_skill == expected_skill` sayımı; dil alt kümeleri
   ve çeldirici hataları ayrı ayrı.
2. Kanonik toplamlar: ağırlıklı puanlar; sert kapılar (G1d, G2-PRISMA, G2-UQ, G3).
3. scorecard §6 eşik tablosuna göre PASS / koşullu geçiş / FAIL kararı ver.
4. Özet raporu `audit/` altına yaz (bu setin 2. koşusunda karşılaştırma için
   `results.csv` dosyasını tarihli sakla).

## 6. Süre ve maliyet tahmini (özet tablo)

| Blok | Süre | Giriş tokeni (yaklaşık) | Çıkış tokeni (yaklaşık) |
|---|---|---|---|
| Kurulum + doğrulama | 25 dk | ihmal | ihmal |
| Routing 58 istem | 3–5 sa | 58 × (15–40 K; skill SKILL.md 34–70 KB ≈ 9–18 K + istem + bağlam) ≈ **0,9–2,4 M** | 58 × 0,5–2 K ≈ **29–116 K** |
| Kanonik 3 görev | 1–1,5 sa | T1 100–500 K (web/araç kullanımına göre), T2 40–80 K, T3 60–120 K ≈ **0,2–0,7 M** | 20–60 K |
| LLM-judge (2×3) | 40–60 dk | 30–60 K × 6 koşu ≈ **0,2–0,4 M** | 5–10 K |
| İnsan denetimi + rapor | 1 sa | — | — |
| **Toplam** | **≈ 6–8 sa** | **≈ 1,5–3,5 M** | **≈ 54–186 K** |

> Antigravity fiyatlandırması plan/abonelik bazlıdır; mutlak TL/USD yerine token
> hacmi verilmiştir. Günlük kotası dar planlarda Aşama A'yı iki güne böl
> (dil bloklarına göre böl; kıyaslanabilirlik için bloklar eksiksiz olsun).

## 7. Sınırlılıklar (açıkça)

- Statik simülasyon (`routing_conflicts.py` §8–9) alt-dize eşleşmesidir; Antigravity
  embedding/semantic yönlendirme **dahil değildir** — canlı sonuçlar simülasyondan
  iyi de kötü de çıkabilir; simülasyon yalnız **alt sınır/hipotez** üretir.
- "İlk aktivasyon" gözlemi UI'ya bağlıdır; App'te rozet görünmüyorsa modele
  "Which skill did you just load?" sorusu **ikinci hamlede** sorulur ve bu,
  `uq_count`'a eklenmez.
- Model/gün değişirse koşu yeniden başlar; kısmi setler karşılaştırılmaz.
