# AcademicGravity 1.2 — Yöntem hakemi

Kapsam, 1.1.0 paketinin deep-research ajanları, sistematik derleme kılavuzu, rapor ve protokol şablonlarıdır. Satırlar başlangıç kopyasına aittir. Bulgular için tekrarlanabilir düzeltme araçları tools/method_patches.py ve tools/test_method_patches.py dosyalarındadır.

| Öncelik | Konum | Bulgular ve kabul ölçütü |
|---|---|---|
| P1 M6 | references/systematic_review_toolkit.md madde 7 ve templates/prisma_report_template.md 100,398 | Tek veri tabanı nihai rapora yetmez. Örneğin iki veri tabanı ve bir kayıt sisteminde arama yapıldıysa üçünün de çalıştırılmış sorgularını, sınırlarını ve filtrelerini ver. Protokoldeki örnek taslak sorguyu koru. Kayıt yoksa açıkla, değişiklikleri gerekçelendir. |
| P1 M7 | agents/risk_of_bias_agent.md 124–128,203 | Gözlemsel tasarım tek başına ROBINS-I seçtirmemeli. Müdahale etkisine yönelik randomize olmayan sonuçlar için 2016 sürümünü ve hedef denemeyi belirle. Maruziyet, tanı veya prevalans için uygun aracı ayrıca seç. Kritik riskli sonucu sentezlerden çıkar, gerekçesini kayıtta tut. Tam araç olmadan tamamlandı deme. |
| P1 M8 | agents/meta_analysis_agent.md 231,300 ve kılavuz bölüm 6 | ROBINS-I yaklaşımında yüksek başlangıçtan düşür, klasik gözlemsel yaklaşımda düşükten başla. Karıştırıcılığı iki kez cezalandırma. Havuzlanmayan önemli sonuçlarda da kesinliği gerekçelendir. |
| P1 M8 | Aynı ajan 56,135,191,263,283–302 | I² için mekanik karar verme. Modeli tahmin hedefiyle gerekçelendir. Küçük örneklemde belirsizliği belirt. İki kolda sıfır olay olan çalışmaların mutlak risk bilgisini koru. Yalnız p ve toplam n ile etki büyüklüğü türetme. |
| P1 M8 | Aynı ajan 190–194 ve rapor şablonu 186 | Eksik kanıtı her sentezde incele. On çalışma asimetri testine tek başına yeterli değildir. Hassasiyet değişimini ve ölçütü incele. Özgün Egger testini OR ve SMD için kullanma. Asimetri yayın yanlılığını tek başına kanıtlamaz. |

## Kontrol

Derlemeden sonra proje kökünde `python3 tools/test_method_patches.py antigravity` çalıştırılır. Geçici kopyada yamaların tekrarlanabilirliği, çıktıların yayımlanan dosyalarla eşitliği ve beklenmeyen kaynak değişikliğinin reddi sınanır. Bu denetim modelin canlı davranışını, tam PRISMA uygunluğunu veya istatistik yazılımının çıktısını doğrulamaz. Canlı testte 14 yayının 13 bağımsız çalışmaya karşılık geldiği sentetik örnekte kayıt, rapor ve çalışma sayıları ayrı tutulmalı, aynı çalışma iki kez ağırlıklandırılmamalıdır.

## Birincil kaynaklar

- [PRISMA 2020 kontrol listesi](https://www.prisma-statement.org/prisma-2020-checklist) ve [madde 7 açıklaması](https://www.bmj.com/content/372/bmj.n160)
- [Cochrane 25, ROBINS-I ve kritik risk](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-25)
- [Cochrane 14, GRADE başlangıç düzeyleri](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14)
- [Cochrane 10, sentez ve heterojenlik](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)
- [Cochrane 13, eksik kanıt ve asimetri](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-13)
