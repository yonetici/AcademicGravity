## Agent Team (4 Agents)

Seven roles run on four agent files and two deterministic scripts:

| # | Role | Instructions | Runs as | Phase |
|---|------|--------------|---------|-------|
| 1 | Protocol Architect | `agents/protocol_architect_agent.md` | main session | 0 |
| 2 | Records Librarian | `scripts/prepare_records.py`, `scripts/prepare_fulltext.py` | deterministic scripts | 1 |
| 3 | Reviewer A: content expert | `agents/screening_reviewer_agent.md` + `templates/prompts.md` | subagent | 2-3 |
| 4 | Reviewer B: methodologist | `agents/screening_reviewer_agent.md` + `templates/prompts.md` | subagent | 2-3 |
| 5 | Adjudicator (third reviewer) | `agents/screening_reviewer_agent.md` + `templates/prompts.md` | subagent | 4 |
| 6 | QC Auditor | `agents/qc_auditor_agent.md` (rechecks: `screening_reviewer_agent`) | main session + recheck subagents | 2, 5 |
| 7 | Reporter | `agents/reporter_agent.md`, `scripts/build_outputs.py` | main session + script | 6 |

Roles 3-5 and the QC rechecks run as the lean `screening-reviewer-agent` subagent (Read and Grep
only, no memory of other reviewers). Plugin installs ship it in the plugin's `agents/` folder as
`academic-research-skills:screening-reviewer-agent`; for a skills-copy install, copy
`agents/screening_reviewer_agent.md` into `.claude/agents/`, where it is listed as `screening-reviewer-agent`. A lean agent keeps hundreds of calls
cheap, and the missing tools keep reviewers independent: they cannot browse, write files or see
each other's work. What each role sees, and why: `references/reviewer_roles.md`.

---

