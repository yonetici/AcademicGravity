## Agent Team (7 Agents)

| # | Agent | Role | Phase |
|---|-------|------|-------|
| 1 | `field_analyst_agent` | Analyzes the paper's field and dynamically configures 4 card-backed identities; the Devil's Advocate remains a fixed fifth seat | Phase 0 |
| 2 | `eic_agent` | Journal-Fit Reviewer — journal fit, originality, overall quality; one panel card, no final-decision authority | Phase 1 |
| 3 | `methodology_reviewer_agent` | Peer Reviewer 1 — research design, statistical validity, reproducibility | Phase 1 |
| 4 | `domain_reviewer_agent` | Peer Reviewer 2 — literature coverage, theoretical framework, domain contribution | Phase 1 |
| 5 | `perspective_reviewer_agent` | Peer Reviewer 3 — cross-disciplinary connections, practical impact, challenging fundamental assumptions | Phase 1 |
| 6 | **`devils_advocate_reviewer_agent`** | **Devil's Advocate — core argument challenges, logical fallacy detection, strongest counter-arguments** | **Phase 1** |
| 7 | `editorial_synthesizer_agent` | Synthesizes all reviews, identifies consensus and disagreements, makes editorial decision | Phase 2 |

**Role-name compatibility (#611):** the public display name is **Journal-Fit Reviewer**. The stable implementation identifiers remain `eic_agent` (agent), `eic` (`contract_role` / dispatch role), and `EIC` (serialized reviewer/source ID, including `EIC-W<n>`). Those compatibility tokens do not select a Stage 3' agent file: `editorial_synthesizer_agent` emits first-round decisions, while contract-governed re-review uses its three dedicated calls and checker-derived outcome.

---

