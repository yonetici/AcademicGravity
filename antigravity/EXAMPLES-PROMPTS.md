# Example Prompts

**Three ready-made prompts per skill — copy them and swap in your own topic.**

> Automatic selection depends on the model. If needed, name the skill and mode explicitly.


---

## deep-research — deep research

1. **EN:** "Do a quick research brief on retrieval-augmented generation." *(quick mode)*
2. **EN:** "Run a systematic review with meta-analysis on spaced repetition in
   medical education." *(systematic-review)*
3. **EN:** "Guide my research — I'm not sure what to research about LLM agents." *(socratic)*

If a prompt does not auto-trigger, anchor the skill by name:
"Use the deep-research skill: …".

## academic-paper — academic writing

1. **EN:** "Write a paper on X using the evidence map I collected." *(full)*
2. **EN:** "Just need an outline for my paper on Y." *(outline-only)*
3. **EN:** "Revise this draft incorporating the reviewer feedback below." *(revision)*

If a prompt does not auto-trigger, anchor the skill by name:
"Use the academic-paper skill: …".

## academic-paper-reviewer — reviewer panel

1. **EN:** "Review my paper:" (+ paste the manuscript) *(full)*
2. **EN:** "Check journal fit: is this paper suitable for [journal]?" *(quick / Journal-Fit)*
3. **EN:** "Act as devil's advocate on my argument in section 3." *(full — Devil's Advocate role)*

If a prompt does not auto-trigger, anchor the skill by name:
"Use the academic-paper-reviewer skill: …".

## academic-pipeline — research to paper

1. **EN:** "Run the full pipeline from research question to final paper on Z." *(Stage 1 RESEARCH → 6 PROCESS SUMMARY)*
2. **EN:** "Continue the pipeline from the integrity-check stage." *(mid-entry at Stage 2.5 INTEGRITY)*
3. **EN:** "Run the pipeline in mid-entry mode with this existing draft." *(supported up to Stage 4 REVISE)*

If a prompt does not auto-trigger, anchor the skill by name:
"Use the academic-pipeline skill: …".

## sr-screener — systematic screening

1. **EN:** "Screen these records against my inclusion criteria" (+ RIS/CSV file) *(ta-screen)*
2. **EN:** "Turn my PROSPERO protocol into confirmed eligibility rules." *(protocol)*
3. **EN:** "Resolve the screening conflicts and produce the PRISMA flow." *(adjudicate + report)*

If a prompt does not auto-trigger, anchor the skill by name:
"Use the sr-screener skill: …".

---

*For full mode definitions, triggers and oversight levels, see `MODE_REGISTRY.md` inside each skill folder.*

## Distinguishing similar requests

| Prompt | Expected first move |
|---|---|
| Assess whether this source fits my research question. | deep-research / review · ask for the source and the question |
| Evaluate my paper like a review panel. | academic-paper-reviewer / full · ask for the draft |
| Compile the literature as an annotated bibliography. | deep-research / lit-review · clarify the scope |
| Write the literature chapter of my thesis. | academic-paper / lit-review · ask for the section and sources |
| Extract the PRISMA counts from my screening log. | sr-screener / report · ask for the log |
| Do a systematic review and meta-analysis. | deep-research / systematic-review · clarify the protocol |
| Is anything missing in my reviewer response? | academic-paper / rebuttal-audit · ask for the comments and the response, do not produce one |
