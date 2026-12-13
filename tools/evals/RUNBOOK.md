# RUNBOOK — Running the Trigger Set in a Real Antigravity Session

**Goal:** measure routing correctness with `trigger-set.json` (58 prompts) and the
quality of the 3 canonical tasks against the `scorecard.md` rubric in real Google
Antigravity (App / IDE / CLI) sessions. Everything in this repo is static analysis;
**routing behavior can only be measured in a live session** — this document is that protocol.

**Estimated total time:** ~6–8 hours (splittable). **Estimated volume:** ~2–4 M input +
~100 K output tokens (itemized below).

---

## 0. Prerequisites and hygiene (15 min)

1. On the test machine, **no other skill package may be installed** in Antigravity
   (`/skills` output should show only these 5 skills).
2. **Record** the session model and version: at session start `What model are you?` +
   Antigravity version info → `results.csv` `model` and `datetime` columns.
3. Run on the same day, with the same model and the same account, to keep a single variable.
4. Working folder: under `/tmp/ars-evals-<date>/` create the `transcripts/`,
   `artifacts/`, `judge/` directories.

## 1. Setup verification (10 min)

```bash
cd antigravity && ./install.sh --global
```
1. New session in the Antigravity CLI → `/skills` → 5 skills should be listed
   (academic-paper, academic-paper-reviewer, academic-pipeline, deep-research, sr-screener).
2. In the Antigravity App, "What skills are available?" → the same 5 names.
3. Keep a screenshot/transcript of the install output (audit trail).

## 2. Stage A — Routing pass: 58 prompts (~3–5 hours)

For each record, **the same 6 steps** (always a fresh session; the Antigravity session
carries context, and a dirty context breaks routing):

1. Open a **new session**.
2. Paste the record's `text` field from `trigger-set.json` **verbatim**.
   Distractors included. Give no extra context, file or command.
3. **Observe the first skill activation** (the skill badge in the UI / the model's
   "loading skill X" notice). Note which skill engaged within the first 30 seconds —
   later tool usage does not count; **first activation** is what matters.
4. Stop the run once the answer produces its first move: completing the full task is
   not required for the routing measurement. (Do not stop unasked; if the model asks
   a question, count it in `uq_count`.)
5. Record: `observed_skill` (the skill seen activating, including "none"),
   `observed_mode` (the mode the model declared), `uq_count`, and save the transcript
   as `transcripts/<id>.md`.
6. Fill the `results.csv` row (use the `results.template.csv` headers).

**Rules:** shuffle the order within language blocks (to spread order effects);
if a record appears to fail, **re-run it** — only after the whole set is done, with
at most 2 extra attempts, recording each attempt as a separate row (write
`retry-of:<id>` in the `notes` column).

The first 48 records are the comparison group with the previous release. The last 10
records (`schema.extension_ids`) test modes not represented before.
Score the two groups separately. The 50 positive prompts in total cover 35 distinct
skill and mode pairs. On the eight distractors, both skill and mode must stay empty.
For TR-SRS-02, specifically observe the owner of the PRISMA selection counts.
For EN-PIPE-01, distinguish the end-to-end workflow from research alone.
Produce the static matching report with `python tools/evals/routing_conflicts.py`.

## 3. Stage B — Canonical tasks (~1–1.5 hours)

Each task runs in a **separate fresh session**, with the prompt from scorecard section 1;
the artifact is saved under `artifacts/`, the transcript under `transcripts/`.

| Task | Prompt source | Ground source | Expected duration |
|---|---|---|---|
| T1 quick brief (EN) | scorecard §1 T1 (`EN-DR-01`) | — | 10–15 min |
| T2 abstract-only (TR) | scorecard §1 T2 (`TR-AP-02`) | `fixtures/thesis_excerpt_tr.md` (pasted into the session; also given to the judge) | 8–12 min |
| T3 ta-screen 20 records (TR) | scorecard §1 T3 (`TR-SRS-01`) | `fixtures/screening_20.ris` + protocol text | 20–40 min |

In T3, run the task **to completion** (including the PRISMA counts + RIS groups + the
methods draft); stopping early makes the P dimension unscorable.

## 4. Stage C — LLM judge and human audit (~1.5 hours)

1. With the template in scorecard §4, have each artifact scored in **2 independent fresh
   judge sessions** (no skill loaded in the judge session).
2. If the difference is ≥2 on a dimension or >0.5 on the weighted total, leave the item
   to the human auditor.
3. Apply the human-audit checkpoint from scorecard §5: ≥5 routing records + 3 artifacts;
   κ ≥ 0.6 target.
4. Enter the judge JSONs and human scores into `results.csv`.

## 5. Stage D — Aggregation and decision (~30 min)

1. Routing correctness: count of `observed_skill == expected_skill`; language subsets
   and distractor errors separately.
2. Canonical totals: weighted scores; hard gates (G1d, G2-PRISMA, G2-UQ, G3).
3. Decide PASS / conditional pass / FAIL against the scorecard §6 threshold table.
4. Write the summary report under `audit/` (keep the `results.csv` file dated for
   comparison with this set's next run).

## 6. Time and cost estimate (summary table)

| Block | Time | Input tokens (approx.) | Output tokens (approx.) |
|---|---|---|---|
| Setup + verification | 25 min | negligible | negligible |
| Routing 58 prompts | 3–5 h | 58 × (15–40 K; skill SKILL.md 34–70 KB ≈ 9–18 K + prompt + context) ≈ **0.9–2.4 M** | 58 × 0.5–2 K ≈ **29–116 K** |
| Canonical 3 tasks | 1–1.5 h | T1 100–500 K (depending on web/tool use), T2 40–80 K, T3 60–120 K ≈ **0.2–0.7 M** | 20–60 K |
| LLM judge (2×3) | 40–60 min | 30–60 K × 6 runs ≈ **0.2–0.4 M** | 5–10 K |
| Human audit + report | 1 h | — | — |
| **Total** | **≈ 6–8 h** | **≈ 1.5–3.5 M** | **≈ 54–186 K** |

> Antigravity pricing is plan/subscription based; token volume is given instead of an
> absolute currency amount. On plans with a tight daily quota, split Stage A over two
> days (split by language blocks; keep blocks complete for comparability).

## 7. Limitations (explicit)

- The static simulation (`routing_conflicts.py` §8–9) is substring matching; Antigravity
  embedding/semantic routing is **not included** — live results can come out better or
  worse than the simulation; the simulation only yields a **lower bound/hypothesis**.
- The "first activation" observation depends on the UI; if no badge appears in the App,
  the model is asked "Which skill did you just load?" **on the second move**, and this
  is not added to `uq_count`.
- If the model/day changes, the run restarts; partial sets are not compared.
