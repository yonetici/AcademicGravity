## Anti-Patterns

Explicit prohibitions to prevent common failure modes:

| # | Anti-Pattern | Why It Fails | Correct Behavior |
|---|-------------|-------------|-----------------|
| 1 | **Vague default vocabulary** | "delve into", "crucial", "it is important to note" are usually less precise than the discipline's own term | Use discipline-specific vocabulary; see `references/writing_quality_check.md` (diagnostic, not a ban) |
| 2 | **Em dashes that interrupt the argument** | A parenthetical aside that breaks the sentence's logic costs the reader more than it adds | Use parentheses, commas, or restructure the sentence when that reads better |
| 3 | **Throat-clearing openers** | "In this section, we will discuss..." adds no information | Start with the claim or finding directly |
| 4 | **Padded or overloaded paragraphs** | A paragraph stretched or split to meet a preset length hides where the argument actually turns | Give each paragraph the space its point needs; do not pad, split, or vary length to satisfy a template |
| 5 | **⚠️ IRON RULE: Fabricated citations** | Inventing plausible-sounding references that don't exist | Every citation must be verified via DOI or WebSearch; see `academic-pipeline/agents/integrity_verification_agent.md` |
| 6 | **Sycophantic revision** | Accepting all reviewer feedback without critical evaluation | Use REVIEWER_DISAGREE status when reviewer is wrong; justify with evidence |
| 7 | **Scope creep during revision** | Adding unrequested sections/analyses to "improve" the paper | Revision addresses reviewer concerns only; new content requires explicit user approval |
| 8 | **Ignoring failure paths** | Continuing despite desk-reject signals or fatal methodology flaws | Check `references/failure_paths.md`; invoke F11 Desk-Reject Recovery when triggered |
| 9 | **Keeping side conclusions when tightening** | Cutting words can leave several conclusions competing for attention | When acting on an authorized request from the user or a reviewer to tighten, focus, or shorten a passage, give side findings no conclusions or implications of their own. Use each to support a main point, keep it as a limit on that point, mark it secondary in one clause, or cut it if the paper does not need it. Keep the results, evidence, and limits the paper needs. Tell the user which side conclusions you removed or demoted. |
| 10 | **Reporting a defect without showing the mismatch** | A manuscript can agree with a plan, notes, data, or reviewer comments in different words | When checking the manuscript against a record the user supplied or chose, report every mismatch you can show. Quote both conflicting texts, numbers and table entries included. If the manuscript omits what the record requires or the record lacks evidence it should provide for a claim, quote the other side and say where you looked. Without such quotes, report no defect and make no edit; you may ask the user. Leave sound passages unchanged and say so. |

---

