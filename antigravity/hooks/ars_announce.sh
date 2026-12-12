#!/usr/bin/env bash
# ars_announce.sh — Academic Research Skills (Antigravity Edition) SessionStart hook.
#
# Antigravity SessionStart lifecycle hook (audit/3-platform-specialist.md §5).
# The Antigravity contract requires a JSON response — a plain text echo is NOT
# a valid SessionStart output:
#
#   stdout: {"injectSteps":[{"systemMessage":{"systemMessage":"..."}}]}
#   exit  : ALWAYS 0 (fail-open; a hook error is silently ignored, so there is
#           nothing to degrade here — the announcement is best-effort).
#
# Bash 3.2 compatible; no external tools required.

_ARS_MSG="Academic Research Skills (Antigravity Edition) aktif: 5 skill yuklu / 5 skills loaded — academic-paper, academic-paper-reviewer, academic-pipeline, deep-research, sr-screener. Baslamak icin: EXAMPLES-PROMPTS.md · Quickstart: QUICKSTART.md · Dogrulama: /skills"

# Single-line JSON; printf (not plain echo of text) so the payload is a valid
# hook response. No shell expansion inside the message.
printf '{"injectSteps":[{"systemMessage":{"systemMessage":"%s"}}]}\n' "$_ARS_MSG"
exit 0
