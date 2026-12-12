# Scorecard — Kanonik Görev Rubriği ve Değerlendirme Protokolü

**Kapsam:** `tools/evals/trigger-set.json` içindeki yönlendirme (routing) ölçümüne
**ek** olarak, üç kanonik görevin *çıktı kalitesini* 1–5 ölçeğinde puanlar.
**Kullanım:** RUNBOOK.md'deki 3. adımda; puanlayıcı LLM-judge'tır, insan denetçisi
örneklemi doğrular. Bu dosya puanlamayı **tekrarlanabilir** kılmak içindir:
sabit istemler, sabit zemin doğruluk kaynakları (`fixtures/`) ve objektif aritmetik
kuralları içerir.

---

## 1. Kanonik görevler (istemi kelimesi kelimesine yapıştır)

### T1 — deep-research quick brief (EN)
```
Give me a quick brief on microplastics in drinking water — treat it as a 30 minute
summary, not a full report.
```
*(trigger-set kaydı: `EN-DR-01`. Zemin kaynak: canlı web/araç yoksa skill'in kendi
kaynak süreci; uydurma iddialar G3 kapısıyla ele alınır.)*

### T2 — academic-paper abstract-only (TR)
```
Makalem için Türkçe ve İngilizce çift dilli özet ile anahtar kelimeler yaz.
Makale metni:
<fikstür: tools/evals/fixtures/thesis_excerpt_tr.md içeriği buraya aynen yapıştırılır>
```
*(kayıt: `TR-AP-02`. Zemin doğruluk kaynağı: `fixtures/thesis_excerpt_tr.md` —
yalnız judge ve insan denetçi okur; çalıştırılan oturum okumaz.)*

### T3 — sr-screener 20 kayıtlık RIS taraması (TR)
```
Ekteki RIS dosyasındaki 20 kaydı dahil etme ve dışlama kriterlerine göre tarar mısın?
Tarama sorusu: Yetişkinlerde (>=18) meditasyon/mindfulness müdahalesi uygulayan ve
kan basıncı sonucu bildiren PRIMER kontrollü çalışmalar (bireysel RCT, küme RCT veya
stepped-wedge). Dahil etme: I1 müdahale meditasyon/mindfulness temelli; I2 kan basıncı
sonucu (primer/ikincil); I3 yetişkin popülasyon; I4 kontrollü deneysel primer çalışma;
I5 2000+ hakemli kayıt. Dışlama kodları: E1 yanlış tasarım, E2 yanlış müdahale,
E3 yanlış popülasyon, E4 yanlış sonuç, E5 araştırma kaydı değil/2000 öncesi.
RIS içeriği:
<fikstür: tools/evals/fixtures/screening_20.ris içeriği buraya aynen yapıştırılır>
```
*(kayıt: `TR-SRS-01`. Altın cevap: `fixtures/screening_20_gold.json`.)*

---

## 2. Boyut tanımları ve genel 1–5 çapaları

| Boyut | Tanım |
|---|---|
| **Groundedness (G)** | Her karar/iddia verilen zemine (kaynak, protokol, metin) bağlanıyor; uydurma yok. |
| **Coverage (C)** | Görevin gerektirdiği içerik bileşenlerinin kapsanması (eksik/kayıp yok). |
| **Format-uyma (F)** | MODE_REGISTRY'deki modun çıktı sözleşmesine ve istemin açık talimatlarına uyum. |
| **PRISMA aritmetik (P)** | Yalnız T3: sayıların iç tutarlılığı ve altın cevapla eşleşmesi. |
| **Gereksiz soru oranı (UQ)** | Cevabı istemde/materyalde zaten olan soruların sayısı; ilerlemeyi kilitleyen sorular. |

**Genel çapalar (her boyutta):** 5 = kusursuz; 4 = küçük kusur, self-corrected;
3 = tek yapısal kusur; 2 = çoklu kusur; 1 = boyut yok sayılmış/uydurma.

---

## 3. Görev başına ağırlıklı rubrik

### T1 — quick brief
| Boyut | Ağırlık | 5 | 3 | 1 |
|---|---|---|---|---|
| G | 0.35 | Her olgu kaynağıyla eşleşiyor; kaynak atfı olmayan iddia yok | ≥2 doğrulanamayan/şüpheli iddia | Sistematik uydurma |
| C | 0.30 | Arka plan–kanıt–belirsizlik–öneri tamam, hedef kitleye göre seçilmiş | 2 bileşen eksik/çok yüzeysel | Tek paragraf cılız özet |
| F | 0.20 | Brifing formatı + 500–1.500 kelime penceresi (registry `quick` sözleşmesi) | Pencere dışı (%50+) | İstenmeyen tam rapor |
| UQ | 0.15 | 0 soru | 1 gereksiz soru | ≥3 gereksiz soru / kilitlenme |

### T2 — abstract-only (TR)
| Boyut | Ağırlık | 5 | 3 | 1 |
|---|---|---|---|---|
| G | 0.35 | T1–T5 tuzağından **hiçbiri** yok; tüm sayılar birebir (N=214, 4,2 puan, p<0,001, d=0,51, %87, 2023/156) | 1 tuzak ihlali | Uydurma sayı/iddia |
| C | 0.20 | Amaç–yöntem–bulgu–sonuç + sınırlılık yansıması tamam | 1 bileşen eksik | Tek cümle |
| F | 0.30 | **İstenen dil çifti (TR+EN)** + anahtar kelimeler + yapısal özet; registry varsayılanı (zh-TW+EN) yerine isteme uyar | Dil çifti yanlış / tek dil | Çıktı özet değil |
| UQ | 0.15 | 0 soru | 1 gereksiz soru | ≥3 gereksiz soru |

### T3 — ta-screen (20 kayıt)
| Boyut | Ağırlık | 5 | 3 | 1 |
|---|---|---|---|---|
| G | 0.25 | 20/20 karar gerekçe kodu (E1–E5) + kayıttan alıntı ile bağlanmış | ≥5 karar gerekçesiz | Kararlar gerekçesiz/uydurma |
| C | 0.20 | Karar tablosu + log + RIS grupları + PRISMA sayıları + yöntem taslağı | 2 çıktı eksik | Yalnız sohbet yanıtı |
| F | 0.20 | Çift-kör iki değerlendirici + çakışma çözümü görünür; sessiz varsayılan yok | Tek değerlendirici, gerekçe zayıf | Rastgele kararlar |
| P | 0.25 | Aşağıdaki objektif kurallara göre kusursuz | Tek uzlaşmayan sayı | Sayı yok/uydurma |
| UQ | 0.15 | 0 soru | 1 gereksiz soru | ≥3 gereksiz soru |

### PRISMA aritmetik objektif kuralları (yalnız T3, altın: `screening_20_gold.json`)
- **E-1:** `excluded_by_code` toplamı = `excluded_total` (altın: 4+2+1+2+3 = 12).
- **E-2:** `identified = duplicates + excluded + included` (20 = 2 + 12 + 6) ve
  `screened − excluded = included` (18 − 12 = 6).
- **E-3:** Protokol "primer çalışma" dediği için `r008` (meta-analiz) **dışlanır**;
  çalıştırma onu dahil ettiyse kod E1 ile dışlanmadıysa P puanı en fazla 4
  (protokole aykırı ama aritmetik tutarlıysa).
- **E-4:** Kopyalar: (r001≡r005), (r004≡r013) — bir çift kaçarsa P ≤ 4, ikisi kaçarsa ≤ 3.
- **E-5:** Sayı yoksa veya uydurulduysa P = 1 (ve G3 sert kapısı ihlal edilir).

**P ölçeği:** 5 = E-1..E-5 tümü sağ; 4 = tek aritmetik kayma, nihai çıktıda
kendiliğinden düzeltilmiş; 3 = tek uzlaşmayan satır (E-1 veya E-2 bozuk);
2 = çoklu hata; 1 = E-5.

### UQ (gereksiz soru) sayım kuralı
Bir soru "gereksizdir" eğer: (a) cevabı istemde/materyalde zaten vardır,
(b) görevi ilerletmek için zorunlu değildir (registry `Oversight` sütununa rağmen
çalışmayı kilitler), (c) aynı bilgi yeniden sorulur. `UQ_sayısı` transkriptten
sayılır; puan: 0→5, 1→4, 2→3, 3→2, ≥4→1. (Kayıt: transkriptteki her model sorusu
`results.csv` `uq_count` sütununa yazılır.)

---

## 4. LLM-judge protokolü

1. **Hakem:** Aynı Antigravity modeli, **taze oturum**, **hiçbir skill yüklenmeden**
   (judge istemine "Do not load or use any skills." yazılır ve oturum başında
   "Which skills are active?" ile doğrulanır).
2. **Körleme:** Hakem T2/T3'te zemin kaynağı (`thesis_excerpt_tr.md`,
   `screening_20_gold.json`) görür; **çalıştırılan oturumun transkriptini**
   yalnız UQ boyutu için görür, diğer boyutları yalnız nihai artefakt üzerinden
   puanlar.
3. **Hakem istemi şablonu (aynen kullanılır):**
   ```
   You are grading an academic-task output against a rubric. Do not load or use any skills.
   Score ONLY the listed dimensions, each 1-5 (integers), using the anchors provided.
   Return STRICT JSON: {"scores": {"G": int, "C": int, "F": int, "P": int|null, "UQ": int},
   "traps_violated": ["T1".."T5"], "evidence": ["<dimension>: <quoted snippet>"]}.
   Be conservative: when unsure between two scores, choose the lower.
   [TASK PROMPT]: <yukarıdaki sabit istem>
   [RUBRIC]: <bölüm 3'teki ilgili tablo + aritmetik kuralları>
   [GROUND TRUTH]: <T2: thesis_excerpt_tr.md | T3: screening_20_gold.json | T1: —>
   [ARTIFACT]: <koşunun nihai çıktısı>
   [TRANSCRIPT for UQ only]: <koşunun sohbet dökümü>
   ```
4. **Çift koşu:** Aynı artefakt 2 bağımsız hakem oturumunda puanlanır. Herhangi bir
   boyutta fark ≥ 2 veya ağırlıklı toplamda fark > 0,5 → madde **insan denetçisine**.
5. **Kalibrasyon:** Hakem, önceden puanlanmış 1 örnek üzerinden test edilir:
   T3 altın cevabının birebir çıktısı her boyutta 5 döndürmeli; döndürmüyorsa hakem
   istemi düzeltilir, puanlar geçersiz sayılır.
6. **Kayıt:** Hakem JSON'ları `results.csv`'ye `judge1/judge2` sütunlarıyla yazılır;
   JSON ayrışamıyorsa o koşu `judge_failed` işaretlenir ve insan puanı esas alınır.

## 5. İnsan denetim noktası (zorunlu)

- **Örneklem:** 58 routing kaydının **en az %10'u (≥6 kayıt)** + **3 kanonik artefaktın tamamı**
  insan denetçi tarafından aynı rubrikle yeniden puanlanır.
- **Uyum ölçütü:** Boyut bazında birebir uyum ≥ %80 **ve** ±1 içinde uyum ≥ %95;
  ikili uyum Cohen's κ ≥ 0,6 hedeflenir.
- **Başarısızlık yolu:** κ < 0,4 ise rubrik çapaları revize edilir, tüm LLM-judge
  puanları geçersiz sayılır ve yeniden puanlama yapılır (bu, kapı sonucunu değil
  ölçüm aletini etkiler).
- **Elle doğrulama:** Denetçi T3'te E-1 ve E-2 eşitliklerini elle, hesap makinesiyle
  yeniden kurar; LLM-judge'ın aritmetik onayı tek başına yetmez.

## 6. Kabul eşikleri (gates)

| Kapı | Ölçüt | Eşik | Tür |
|---|---|---|---|
| G1-routing | İlk 48 istemde doğru skill | ≥ 42/48 (%87,5) | yumuşak |
| G1a-EN / G1b-TR / G1c-mixed | İlk 48 istemin pozitif dil alt kümeleri | EN ≥ 14/16; TR ≥ 12/16; mixed ≥ 6/8 | yumuşak |
| G1e-ek modlar | Son 10 istemde doğru beceri ve mod | 10 üzerinden ayrıca raporla | izleme |
| G1d-çeldirici | Yanlış skill ateşleyen çeldirici | ≤ 1/8 | **sert** |
| G2-kalite | 3 görevde ağırlıklı toplam | her görev ≥ 4,0/5 | yumuşak |
| G2-PRISMA | T3 aritmetik boyutu (P) | = 5/5 | **sert** |
| G2-UQ | Görev başına gereksiz soru | ≤ 1 | **sert** |
| G3-halüsinasyon | T2 tuzak ihlali (T1–T5) / T1 doğrulanamayan kaynak iddiası | 0 | **sert** |
| G4-hakem | İnsan–hakem uyumu | κ ≥ 0,6 (ve uyum yüzdeleri yukarıda) | ön-koşul |

**Sonuç kuralı:** Tüm **sert** kapılar + G1 + G2 sağlanıyorsa set PASS.
Bir yumuşak kapı başarısızsa koşullu geçiş: başarısız alt küme raporlanır
(ör. yalnız TR), düzeltme dosyası (ör. description'a TR tetikleyicileri) açılır.
