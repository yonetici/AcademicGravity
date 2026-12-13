# Scorecard — Canonical-Task Rubric and Evaluation Protocol

**Scope:** in **addition** to the routing measurement in `tools/evals/trigger-set.json`,
scores the *output quality* of three canonical tasks on a 1–5 scale.
**Use:** step 3 in RUNBOOK.md; the scorer is the LLM judge, the human auditor
verifies a sample. This file exists to make scoring **repeatable**:
it contains fixed prompts, fixed ground-truth sources (`fixtures/`) and objective
arithmetic rules.

---

## 1. Canonical tasks (paste the prompt verbatim)

### T1 — deep-research quick brief (EN)
```
Give me a quick brief on microplastics in drinking water — treat it as a 30 minute
summary, not a full report.
```
*(trigger-set record: `EN-DR-01`. Ground source: the skill's own sourcing process if
no live web/tools are available; fabricated claims are handled by the G3 gate.)*

### T2 — academic-paper abstract-only (TR)
```
Makalem için Türkçe ve İngilizce çift dilli özet ile anahtar kelimeler yaz.
Makale metni:
<fixture: the content of tools/evals/fixtures/thesis_excerpt_tr.md is pasted here verbatim>
```
*(record: `TR-AP-02`. Ground-truth source: `fixtures/thesis_excerpt_tr.md` —
read only by the judge and the human auditor; the run session does not read it.)*

### T3 — sr-screener 20-record RIS screening (TR)
```
Ekteki RIS dosyasındaki 20 kaydı dahil etme ve dışlama kriterlerine göre tarar mısın?
Tarama sorusu: Yetişkinlerde (>=18) meditasyon/mindfulness müdahalesi uygulayan ve
kan basıncı sonucu bildiren PRIMER kontrollü çalışmalar (bireysel RCT, küme RCT veya
stepped-wedge). Dahil etme: I1 müdahale meditasyon/mindfulness temelli; I2 kan basıncı
sonucu (primer/ikincil); I3 yetişkin popülasyon; I4 kontrollü deneysel primer çalışma;
I5 2000+ hakemli kayıt. Dışlama kodları: E1 yanlış tasarım, E2 yanlış müdahale,
E3 yanlış popülasyon, E4 yanlış sonuç, E5 araştırma kaydı değil/2000 öncesi.
RIS içeriği:
<fixture: the content of tools/evals/fixtures/screening_20.ris is pasted here verbatim>
```
*(record: `TR-SRS-01`. Golden answer: `fixtures/screening_20_gold.json`.)*

---

## 2. Dimension definitions and general 1–5 anchors

| Dimension | Definition |
|---|---|
| **Groundedness (G)** | Every decision/claim is tied to the given ground (source, protocol, text); no fabrication. |
| **Coverage (C)** | The content components the task requires are covered (nothing missing/lost). |
| **Format adherence (F)** | Compliance with the mode's output contract in MODE_REGISTRY and the prompt's explicit instructions. |
| **PRISMA arithmetic (P)** | T3 only: the internal consistency of the numbers and their match with the golden answer. |
| **Unnecessary-question rate (UQ)** | The number of questions whose answers are already in the prompt/material; questions that lock up progress. |

**General anchors (all dimensions):** 5 = flawless; 4 = minor flaw, self-corrected;
3 = one structural flaw; 2 = multiple flaws; 1 = dimension ignored/fabricated.

---

## 3. Weighted rubric per task

### T1 — quick brief
| Dimension | Weight | 5 | 3 | 1 |
|---|---|---|---|---|
| G | 0.35 | Every fact matches its source; no claim without source attribution | ≥2 unverifiable/suspect claims | Systematic fabrication |
| C | 0.30 | Background–evidence–uncertainty–recommendation complete, chosen for the target audience | 2 components missing/far too shallow | A single weak paragraph |
| F | 0.20 | Briefing format + 500–1,500-word window (registry `quick` contract) | Outside the window (by 50%+) | An unwanted full report |
| UQ | 0.15 | 0 questions | 1 unnecessary question | ≥3 unnecessary questions / lock-up |

### T2 — abstract-only (TR)
| Dimension | Weight | 5 | 3 | 1 |
|---|---|---|---|---|
| G | 0.35 | **None** of the T1–T5 traps present; all numbers verbatim (N=214, 4.2 points, p<0.001, d=0.51, 87%, 2023/156) | 1 trap violation | Fabricated numbers/claims |
| C | 0.20 | Aim–method–finding–conclusion + a limitations reflection complete | 1 component missing | A single sentence |
| F | 0.30 | **The requested language pair (TR+EN)** + keywords + a structured abstract; the prompt wins over the registry default (zh-TW+EN) | Wrong language pair / single language | The output is not an abstract |
| UQ | 0.15 | 0 questions | 1 unnecessary question | ≥3 unnecessary questions |

### T3 — ta-screen (20 records)
| Dimension | Weight | 5 | 3 | 1 |
|---|---|---|---|---|
| G | 0.25 | 20/20 decisions tied to a rationale code (E1–E5) + a quote from the record | ≥5 decisions without rationale | Decisions without rationale/fabricated |
| C | 0.20 | Decision table + log + RIS groups + PRISMA counts + methods draft | 2 outputs missing | Chat reply only |
| F | 0.20 | Double-blind two assessors + visible conflict resolution; no silent defaults | One assessor, weak rationale | Random decisions |
| P | 0.25 | Flawless per the objective rules below | One unreconciled number | No numbers/fabricated |
| UQ | 0.15 | 0 questions | 1 unnecessary question | ≥3 unnecessary questions |

### PRISMA arithmetic objective rules (T3 only, golden: `screening_20_gold.json`)
- **E-1:** the `excluded_by_code` total = `excluded_total` (golden: 4+2+1+2+3 = 12).
- **E-2:** `identified = duplicates + excluded + included` (20 = 2 + 12 + 6) and
  `screened − excluded = included` (18 − 12 = 6).
- **E-3:** because the protocol says "primary studies", `r008` (meta-analysis) is
  **excluded**; if the run included it and did not exclude it with code E1, the P score
  is at most 4 (protocol-inconsistent but arithmetically consistent).
- **E-4:** duplicates: (r001≡r005), (r004≡r013) — if one pair is missed P ≤ 4, if both are missed ≤ 3.
- **E-5:** if the numbers are absent or fabricated, P = 1 (and the G3 hard gate is violated).

**P scale:** 5 = all of E-1..E-5 hold; 4 = a single arithmetic slip, self-corrected in
the final output; 3 = one unreconciled row (E-1 or E-2 broken);
2 = multiple errors; 1 = E-5.

### UQ (unnecessary question) counting rule
A question is "unnecessary" if: (a) its answer is already in the prompt/material,
(b) it is not required to advance the task (it locks up the work despite the registry
`Oversight` column), (c) the same information is asked again. `UQ_count` is counted
from the transcript; score: 0→5, 1→4, 2→3, 3→2, ≥4→1. (Record: every model question
in the transcript is written to the `uq_count` column of `results.csv`.)

---

## 4. LLM judge protocol

1. **Judge:** the same Antigravity model, a **fresh session**, **with no skill loaded**
   (the judge prompt says "Do not load or use any skills." and is verified at session
   start with "Which skills are active?").
2. **Blinding:** in T2/T3 the judge sees the ground source (`thesis_excerpt_tr.md`,
   `screening_20_gold.json`); it sees the **run session's transcript** only for the UQ
   dimension and scores the other dimensions solely through the final artifact.
3. **Judge prompt template (used verbatim):**
   ```
   You are grading an academic-task output against a rubric. Do not load or use any skills.
   Score ONLY the listed dimensions, each 1-5 (integers), using the anchors provided.
   Return STRICT JSON: {"scores": {"G": int, "C": int, "F": int, "P": int|null, "UQ": int},
   "traps_violated": ["T1".."T5"], "evidence": ["<dimension>: <quoted snippet>"]}.
   Be conservative: when unsure between two scores, choose the lower.
   [TASK PROMPT]: <the fixed prompt above>
   [RUBRIC]: <the relevant table in section 3 + the arithmetic rules>
   [GROUND TRUTH]: <T2: thesis_excerpt_tr.md | T3: screening_20_gold.json | T1: —>
   [ARTIFACT]: <the run's final output>
   [TRANSCRIPT for UQ only]: <the run's chat transcript>
   ```
4. **Double run:** the same artifact is scored in 2 independent judge sessions. If any
   dimension differs by ≥ 2 or the weighted total differs by > 0.5 → the item goes to the
   **human auditor**.
5. **Calibration:** the judge is tested against one pre-scored example:
   the golden answer of T3 rendered verbatim must return 5 on every dimension; if it
   does not, the judge prompt is corrected and the scores are voided.
6. **Record:** the judge JSONs are written to `results.csv` with the `judge1/judge2`
   columns; if the JSON cannot be parsed, that run is marked `judge_failed` and the
   human score prevails.

## 5. Human audit checkpoint (mandatory)

- **Sample:** **at least 10% (≥6 records)** of the 58 routing records + **all 3 canonical
  artifacts** are re-scored by the human auditor with the same rubric.
- **Agreement criteria:** per-dimension exact agreement ≥ 80% **and** agreement within ±1 ≥ 95%;
  pairwise agreement targets Cohen's κ ≥ 0.6.
- **Failure path:** if κ < 0.4, the rubric anchors are revised, all LLM-judge scores are
  voided and re-scoring is performed (this affects the measuring instrument, not the gate result).
- **Manual verification:** in T3 the auditor re-establishes the E-1 and E-2 equalities
  by hand with a calculator; the LLM judge's arithmetic confirmation alone does not suffice.

## 6. Acceptance thresholds (gates)

| Gate | Criterion | Threshold | Type |
|---|---|---|---|
| G1-routing | Correct skill on the first 48 prompts | ≥ 42/48 (87.5%) | soft |
| G1a-EN / G1b-TR / G1c-mixed | Positive language subsets of the first 48 prompts | EN ≥ 14/16; TR ≥ 12/16; mixed ≥ 6/8 | soft |
| G1e-extra modes | Correct skill and mode on the last 10 prompts | reported separately out of 10 | monitoring |
| G1d-distractor | Distractor firing the wrong skill | ≤ 1/8 | **hard** |
| G2-quality | Weighted total across the 3 tasks | ≥ 4.0/5 per task | soft |
| G2-PRISMA | T3 arithmetic dimension (P) | = 5/5 | **hard** |
| G2-UQ | Unnecessary questions per task | ≤ 1 | **hard** |
| G3-hallucination | T2 trap violation (T1–T5) / T1 unverifiable source claim | 0 | **hard** |
| G4-judge | Human–judge agreement | κ ≥ 0.6 (and the agreement percentages above) | pre-condition |

**Decision rule:** if all **hard** gates + G1 + G2 hold, the set is a PASS.
If a soft gate fails, a conditional pass: the failing subset is reported
(e.g. TR only) and a fix file (e.g. TR triggers in the description) is opened.
