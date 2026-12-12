## Related Skills

| Skill | Relationship |
|-------|-------------|
| `academic-paper` | Upstream (provides paper) + Downstream (receives revision roadmap) |
| `deep-research` | Upstream (provides research foundation) |
| `tw-hei-intelligence` | Auxiliary (verifies higher education data accuracy) |
| `academic-pipeline` | Orchestrated by (Stage 3 + Stage 3') |

---

## v3.6.2 Sprint Contract Hard Gate

All reviewer modes that ship with contracts run two-call Phase 1 (paper-content-blind) + Phase 2 (paper-visible) orchestration under Schema 13.2 sprint contracts; `scripts/check_phase_conformance.py` and `scripts/check_panel_synthesis.py` enforce conformance and the DA-CRITICAL terminal gate around synthesis. The full hard-gate protocol — per-mode contracts, the reduced `methodology_focus` panel, and the reserved modes — is `references/sprint_contract_protocol.md`.

---

