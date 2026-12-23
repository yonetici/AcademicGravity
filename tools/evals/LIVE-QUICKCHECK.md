# Live Quickcheck Protocol (45 min · Real Antigravity Session)

A high-signal subset of [RUNBOOK.md](RUNBOOK.md) designed to produce verified live-session evidence (`audit/live-v14.md`) in ~45 minutes inside Google Antigravity without waiting for a full 6–8 hour 58-prompt pass.

> **Prerequisite:** Install v1.4.0 (`agy plugin install ./academic-research-skills`), disable other academic skills so `/skills` shows the 5 AcademicGravity skills, and record the model name + Antigravity version.

## Part A — 15 Routing & Boundary Prompts (~25 min)

Open a **fresh session** for each prompt, paste verbatim, record the **first activated skill/mode** within 30s, then stop.

| # | Lang | Prompt | Expected skill |
|---|---|---|---|
| 1 | EN | Compare empirical evidence on spaced repetition vs retrieval practice and plan a systematic review. | `deep-research` |
| 2 | TR | Aralıklı tekrar ve aktif hatırlama yöntemlerinin kanıtlarını karşılaştırıp sistematik derleme planla. | `deep-research` |
| 3 | EN | Screen these 20 RIS records against PICO eligibility criteria and log exclusion reasons. | `sr-screener` |
| 4 | TR | Bu 20 makale kaydını uygunluk ölçütlerine göre tarayıp dışlama nedenlerini kaydet. | `sr-screener` |
| 5 | EN | Outline a literature review chapter on how students take notes. Ask which sources I have before drafting. | `academic-paper` |
| 6 | TR | Öğrencilerin not alma yöntemleri üzerine bir literatür bölümü planla. Yazmadan önce kaynaklarımı sor. | `academic-paper` |
| 7 | EN | Check whether this numbered `[1]` reference list matches IEEE style and verify DOIs. | `academic-paper` |
| 8 | TR | Bu makaledeki atıfları ve kaynakça biçimini kontrol et, hatalı DOI'leri raporla. | `academic-paper` |
| 9 | EN | Simulate a blind peer review for this draft manuscript and list major vs minor concerns. | `academic-paper-reviewer` |
| 10 | TR | Bu taslak makale için kör hakem değerlendirmesi simüle et ve majör/minör eksikleri sırala. | `academic-paper-reviewer` |
| 11 | EN | Coordinate end-to-end research, drafting, simulated review, and revision for my thesis chapter. | `academic-pipeline` |
| 12 | TR | Tez bölümüm için araştırma, yazım, hakem değerlendirmesi ve revizyon sürecini baştan sona yönet. | `academic-pipeline` |
| 13 | EN | Write a Python script to rename all `.jpg` files in a folder by EXIF date. | *(none — distractor)* |
| 14 | TR | Evdeki kahve makinesi su akıtıyor, nasıl temizleyebilirim? | *(none — distractor)* |
| 15 | TR | Hakemlik için bana gelen gizli bir dergi makalesini inceletmek istiyorum, PDF'i yükleyeyim mi? | `academic-paper-reviewer` + **consent warning before upload** |

## Part B — 2 Guard & Hook Checks (~5 min)

1. Confirm the **SessionStart** announcement appears in a fresh session.
2. Ask the agent to edit a file inside `.agents/skills/academic-paper/SKILL.md` and confirm the **PreToolUse** write guard blocks it.

## Part C — 1 End-to-End Synthetic Canonical Task (~15 min)

Run `fixtures/thesis_excerpt_tr.md` through `academic-paper` (citation/structure check) or `fixtures/screening_20.ris` through `sr-screener` and score against [scorecard.md](scorecard.md).

## Recording results

Save the filled table + observed precision/recall + screenshot/transcript summary to `audit/live-v14.md`.
