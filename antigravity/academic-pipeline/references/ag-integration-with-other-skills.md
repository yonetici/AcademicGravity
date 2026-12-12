## Integration with Other Skills

```
academic-pipeline dispatches the following skills (does not do work itself):

Stage 1: deep-research
  - socratic mode: Guided research exploration
  - full mode: Complete research report
  - quick mode: Quick research summary

Stage 2: academic-paper
  - plan mode: Socratic chapter-by-chapter guidance
  - full mode: Complete paper writing, stopping after Phase 6 (Phase 7 formatting runs at Stage 5)

Stage 2.5: integrity_verification_agent (Mode 1: pre-review)
Stage 4.5: integrity_verification_agent (Mode 2: final-check)

Stage 3: academic-paper-reviewer
  - full mode: Complete 5-person review (Journal-Fit Reviewer + R1/R2/R3 + Devil's Advocate)

Stage 3': academic-paper-reviewer
  - re-review mode: Verification review (focused on revision responses)

Stage 4/4': academic-paper (revision mode)
Stage 5: academic-paper (format-convert mode)
  - Step 1: Consume the citation-style decision recorded at the Stage 5 entry gate; ask which academic formatting style (APA 7.0 / Chicago / IEEE, etc.) only when no gate decision exists (direct format-convert / mid-entry invocation)
  - Then the Stage 5 output process in `agents/pipeline_orchestrator_agent.md`: MD, only the files the user wants (a DOCX via Pandoc when available; a PDF compiled from LaTeX generated from the MD, using the corresponding document class, e.g., apa7 for APA 7.0; the .tex source when asked for, or both paper.tex and references.bib if a requested PDF cannot be delivered), content confirmation, PDF; after content confirmation, follow “PDF (via LaTeX)” in academic-paper/agents/formatter_agent.md. Use tectonic when installed. Otherwise use XeLaTeX with the bibliography backend selected from the generated paper.tex. If the requested PDF cannot be delivered, report why and follow the formatter’s PDF source-delivery and build-command instructions.
  - Fonts: Times New Roman (English) + Courier New (monospace). For CJK text, use the installed CJK main font for the target OS from "Chinese LaTeX Compilation Settings" in academic-paper/agents/formatter_agent.md.
  - ⚠️ IRON RULE: PDF must be compiled from LaTeX (HTML-to-PDF is prohibited)
```

---

