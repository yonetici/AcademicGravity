# Örnek İstemler / Example Prompts

**Her skill için üçer hazır istem — kopyalayın, konuyu kendinizinkiyle değiştirin.**
*Three ready-made prompts per skill — copy them and swap in your own topic.*

> Otomatik seçim modele bağlıdır. Gerekirse beceriyi ve modu adıyla belirtin.


---

## deep-research — derin araştırma / deep research

1. **EN:** "Do a quick research brief on retrieval-augmented generation."
   **TR:** "Use the deep-research skill: retrieval-augmented generation konusunda
   10 dakikalık hızlı bir araştırma brifi hazırla." *(quick modu / mode)*
2. **EN:** "Run a systematic review with meta-analysis on spaced repetition in
   medical education."
   **TR:** "Use the deep-research skill: tıp eğitiminde aralıklı tekrar (spaced
   repetition) konusunda sistematik derleme + meta-analiz yürüt." *(systematic-review)*
3. **EN:** "Guide my research — I'm not sure what to research about LLM agents."
   **TR:** "Use the deep-research skill: araştırma konumda bana Sokratik rehberlik
   et; LLM ajanları konusunda ne araştıracağıma karar veremiyorum." *(socratic)*

## academic-paper — akademik yazım / academic writing

1. **EN:** "Write a paper on X using the evidence map I collected."
   **TR:** "Use the academic-paper skill: topladığım kanıt haritasına dayanarak
   X konusunda makale taslağı yaz." *(full)*
2. **EN:** "Just need an outline for my paper on Y."
   **TR:** "Use the academic-paper skill: Y konulu makalem için yalnızca
   ayrıntılı bir outline çıkar." *(outline-only)*
3. **EN:** "Revise this draft incorporating the reviewer feedback below."
   **TR:** "Use the academic-paper skill: bu taslağı, aşağıdaki hakem geri
   bildirimlerini işleyerek revize et ve point-by-point yanıt mektubu üret." *(revision)*

## academic-paper-reviewer — hakem paneli / reviewer panel

1. **EN:** "Review my paper:" (+ makale metnini yapıştırın / paste the manuscript).
   **TR:** "Use the academic-paper-reviewer skill: aşağıdaki özeti/parçayı beş
   kişilik hakem paneliyle değerlendir." (+ metin / with text) *(full)*
2. **EN:** "Check journal fit: is this paper suitable for [journal]?"
   **TR:** "Use the academic-paper-reviewer skill: bu makaleyi [hedef dergi]
   için uygunluk (journal-fit) taramasından geçir." *(quick / Journal-Fit)*
3. **EN:** "Act as devil's advocate on my argument in section 3."
   **TR:** "Use the academic-paper-reviewer skill: 3. bölümdeki argümanıma
   şeytanın avukatı (devil's advocate) olarak saldır." *(full — Devil's Advocate rolü / role)*

## academic-pipeline — araştırmadan makaleye / research to paper

1. **EN:** "Run the full pipeline from research question to final paper on Z."
   **TR:** "Use the academic-pipeline skill: Z konusunda araştırma sorusundan
   nihai makaleye kadar tüm hattı yürüt." *(Stage 1 RESEARCH → 6 PROCESS SUMMARY)*
2. **EN:** "Continue the pipeline from the integrity-check stage."
   **TR:** "Use the academic-pipeline skill: hattı bütünlük kontrolü aşamasından
   sürdür." *(Stage 2.5 INTEGRITY'den giriş / mid-entry)*
3. **EN:** "Run the pipeline in mid-entry mode with this existing draft."
   **TR:** "Use the academic-pipeline skill: bu mevcut taslakla orta-giriş
   (mid-entry) modunda çalış." *(Stage 4 REVISE'ye kadar desteklenir / supported)*

## sr-screener — sistematik tarama / systematic screening

1. **EN:** "Screen these records against my inclusion criteria" (+ RIS/CSV dosyası).
   **TR:** "Use the sr-screener skill: bu kayıtları dahil etme kriterlerime göre
   tara." (+ dosya / with file) *(ta-screen)*
2. **EN:** "Turn my PROSPERO protocol into confirmed eligibility rules."
   **TR:** "Use the sr-screener skill: PROSPERO protokolümü onaylı eleme
   kurallarına dönüştür." *(protocol)*
3. **EN:** "Resolve the screening conflicts and produce the PRISMA flow."
   **TR:** "Use the sr-screener skill: tarama çatışmalarını hakem çözümüyle
   sonuçlandır ve PRISMA 2020 akışını üret." *(adjudicate + report)*

---

Tam mod tanımları, tetik ifadeleri ve denetim (oversight) düzeyleri için her
skill klasöründeki `MODE_REGISTRY.md`'ye bakın.
*For full mode definitions, triggers and oversight levels, see `MODE_REGISTRY.md` inside each skill folder.*

## Benzer istekleri ayırt etme

| İstem | Beklenen ilk hareket |
|---|---|
| Bu kaynağın araştırma soruma uygunluğunu değerlendir. | deep-research / review · kaynak ve soruyu iste |
| Makalemi hakem heyeti gibi değerlendir. | academic-paper-reviewer / full · taslağı iste |
| Literatürü açıklamalı kaynakça olarak derle. | deep-research / lit-review · kapsamı netleştir |
| Tezimin literatür bölümünü yaz. | academic-paper / lit-review · bölüm ve kaynakları iste |
| Eleme günlüğümden PRISMA sayılarını çıkar. | sr-screener / report · günlüğü iste |
| Sistematik derleme ve meta-analiz yap. | deep-research / systematic-review · protokolü netleştir |
| Hakem yanıtımda eksik var mı? | academic-paper / rebuttal-audit · yorumları ve yanıtı iste, yanıt üretme |
