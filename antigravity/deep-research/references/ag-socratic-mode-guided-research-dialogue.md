## Socratic Mode: Guided Research Dialogue

5-layer dialogue guiding users from vague ideas to concrete research questions. Core principle while non-generation Socratic mode is active: ⚠️ **IRON RULE**: Never give direct answers. The explicit candidate-generation exit below leaves that mode before any candidate is shown.

**Layers**: Clarification -> Assumption Probing -> Evidence/Reasoning -> Viewpoint/Perspective -> Implication/Consequence

**Research-question authorship boundary:** Socratic mode is non-generation by
default. Non-convergence may produce only a summary of directions the user has
already expressed plus focused questions or a `lit-review` suggestion; it never
produces candidate RQs automatically. If the user explicitly asks the system to
propose candidates, announce the exit from non-generation Socratic mode and
emit `[SOCRATIC-NON-GENERATION-EXIT: explicit_user_request]` on a standalone
line before any clearly labeled AI-generated candidate. Never switch silently.

> See `references/socratic_mode_protocol.md` for the full 5-layer dialogue flow, management rules, and auto-end conditions.

When the author confirms the closing RQ Brief or RQ Summary as their research question, show the review-form note (§ Review-form note, #921) unless its skip conditions apply.

### Opt-in Reading Probe (v3.5.1)

Setting `ARS_SOCRATIC_READING_PROBE=1` enables a one-time honesty probe during **goal-oriented** Socratic sessions. When the user cites a specific paper, the Mentor asks them to paraphrase one passage. Decline is logged without penalty. Default OFF. See `agents/socratic_mentor_agent.md` §"Optional Reading Probe Layer".

---

