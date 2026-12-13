# Verification of v1.1.0 for v1.2 preparation

macOS, Python 3.13.14, upstream 3.24.5 (`8eb86695f62632743b369bca8857c5b69bf86ace`). The source, tooling and distribution were copied into a temporary folder. The results below cover only the initial version.

| Check | Observation |
| --- | --- |
| `bash tools/run_all_tests.sh` | 7 stages, exit code 0. 157/157 in the build and in the reopened ZIP. |
| Previously delivered standard ZIP | Extracted into a separate folder. 157/157 with `tools/validate_package.py --root`. |
| Original and new copies of both ZIP types | Python ZipFile.testzip() found no errors in any of the four archives. All file contents identical. Plugin 3308 entries. Standard ZIP original 3782, rebuilt 3787 entries. |
| `scripts/run_indirect_prompt_injection_probe.py validate-assets` | 5/5 PASS both in the build and in the original ZIP extraction. Eight scenarios and 32 prompts per run. |
| academic-paper probe `materialize --output-dir` | 32 prompts generated. Manifest SHA-256 `648badf418ad5d35d83f6eae487f670af4ad348b02692855b88e460076d69d68`. dispatch_authorized=false. |

No P0 discrepancy. One P2 package-cleanliness finding exists. When the probe is run before packaging, five extra empty `scripts/__pycache__/` folders enter the archive. Exclude nested cache paths too. The original install.sh mode is 0711; 0755 is recommended for multi-user distributions.

The word threshold of the 157 checks is 7500. Only one of the five bodies meets the 5000 target. The trigger set's 48 examples were structurally validated. Live routing, the model's resistance to injections and the optional upstream pytest were not measured with this run.

## Run log of the initial version

The temporary directory path was replaced with <TEMP>.

```text
== [1/7] Rebuild (patched variant) ==
academic-paper: 678 files, 12670 KB
academic-paper-reviewer: 656 files, 12378 KB
academic-pipeline: 654 files, 12417 KB
deep-research: 668 files, 12375 KB
sr-screener: 640 files, 11882 KB

All references resolved. variant=patched port=1.1.0 patched_files=12
== [2/7] Mode extraction (progressive disclosure) ==
PORT-MODE sync-script patch: 5 copy(ies) written (deterministic md5 56cb172f2e40d546a9766f2859eb535e)
== Progressive-disclosure extraction (audit/2-prompt-auditor.md §1.3) ==

[academic-paper]
  applied          OP1 contract protocol -> generator_evaluator_contract_overview.md  (moved 1719 words)
                   body words: 9506 -> 7919
  applied          OP2 revision patch mechanism -> revision_patch_protocol.md (append)  (moved 345 words)
                   body words: 7919 -> 7649
  applied          OP3a review-form-note drop (academic-paper; canonical exists)  (moved 978 words)
                   body words: 7649 -> 6743
  applied          OP4a disclosure contract + acronym check -> mode_selection_guide.md (append)  (moved 74 words)
                   body words: 6743 -> 6721
  applied          OP4b committee-correspondence routing -> mode_selection_guide.md (append)  (moved 125 words)
                   body words: 6721 -> 6651
  applied          OP4c citation-check output rules -> mode_selection_guide.md (append)  (moved 262 words)
                   body words: 6651 -> 6453
  applied          OP4d rebuttal-audit output list -> mode_selection_guide.md (append)  (moved 54 words)
                   body words: 6453 -> 6430

[academic-paper-reviewer]
  applied          OP5 decision-letter attachments + author letter -> decision_letter_attachments.md  (moved 1930 words)
                   body words: 8111 -> 6339
  applied          OP6 #684 criteria binding -> review_criteria_consumer_protocol.md pointer  (moved 213 words)
                   body words: 6339 -> 6185
  applied          OP7 cross-model reviewer track -> cross_model_verification pointer  (moved 243 words)
                   body words: 6185 -> 6027
  applied          OP8 sprint contract hard gate -> sprint_contract_protocol.md pointer  (moved 208 words)
                   body words: 6027 -> 5871

[academic-pipeline]
  applied          OP9 opt-in flag paragraphs -> opt_in_flags.md  (moved 213 words)
                   body words: 8127 -> 7957
  applied          OP10 inquiry branch ledger -> opt_in_flags.md  (moved 183 words)
                   body words: 7957 -> 7840
  applied          OP11 tortured-phrase advisory detail -> opt_in_flags.md  (moved 183 words)
                   body words: 7840 -> 7734
  applied          OP12 cross-document consistency advisory detail -> opt_in_flags.md  (moved 173 words)
                   body words: 7734 -> 7628
  applied          OP13 cross-run adjudication -> opt_in_flags.md  (moved 232 words)
                   body words: 7628 -> 7467

[deep-research]
  applied          OP3b review-form-note drop (deep-research; canonical exists)  (moved 978 words)
                   body words: 6766 -> 5860
  applied          OP14 method-weaknesses block -> per_source_method_weaknesses.md  (moved 327 words)
                   body words: 5860 -> 5560

manifest.patches.json: 15 file record(s) ensured, 9 new patch id(s)
== [3/7] Package validation ==
Validating Antigravity distribution at <TEMP>/antigravity

[0] Build manifests
  PASS  manifest.json present
  PASS  upstream version == version.env
  PASS  port version == version.env (single source)
  PASS  upstream commit is a full SHA
  PASS  manifest lists exactly the 5 skills
  PASS  patch manifest present (variant=patched, patched files=27)
[0b] Distribution completeness
  PASS  dist root has README.md
  PASS  dist root has INSTALL.md
  PASS  dist root has PORT_NOTES.md
  PASS  dist root has PORT_PATCHES.md
  PASS  dist root has install.sh
  PASS  dist root has LICENSE
  PASS  dist root has NOTICE.md
  PASS  dist root has QUICKSTART.md
  PASS  dist root has EXAMPLES-PROMPTS.md
  PASS  dist root has CHANGELOG-port.md
  PASS  Antigravity hooks add-on bundled

[academic-paper]
  PASS  SKILL.md present
  PASS  frontmatter parses as YAML
  PASS  name is 'academic-paper' (standard-safe)
  PASS  description present and non-empty
  PASS  description <= 1024 code points (len=795)
  PASS  Turkish triggers present (['makale', 'tez', 'hakem', 'özet'])
  PASS  negative trigger present (routing disambiguation)
  PASS  license field = CC-BY-NC-4.0
  PASS  custom keys live under metadata:
  PASS  provenance metadata present
  PASS  provenance commit recorded
  PASS  metadata values are all strings (agentskills standard)
  PASS  no stray top-level frontmatter keys
  PASS  port notice appears exactly once
  PASS  notice sits directly after the H1
  PASS  notice carries the upstream commit
  PASS  notice points to MODE_REGISTRY.md
  PASS  notice documents inactive /ars-* surfaces
  PASS  no broken ../shared/ paths (patched)
  PASS  scanned 582 operational files for path references (82 docs/evals leaves skipped)
  PASS  no out-of-skill references (0)
  PASS  all references resolve inside the skill folder (0 broken)
  PASS  all 148 bundled Python files byte-compile
  PASS  IPI probe fixtures bundled (probe runnable)
  PASS  MODE_REGISTRY.md bundled
  PASS  mode registry declares the 35-mode suite
  PASS  parity vs upstream holds (6 patched files verified by manifest)
  PASS  SKILL.md body 6430 words (limit 7500)

[academic-paper-reviewer]
  PASS  SKILL.md present
  PASS  frontmatter parses as YAML
  PASS  name is 'academic-paper-reviewer' (standard-safe)
  PASS  description present and non-empty
  PASS  description <= 1024 code points (len=740)
  PASS  Turkish triggers present (['makale', 'değerlendirme', 'hakem', 'eleme'])
  PASS  negative trigger present (routing disambiguation)
  PASS  license field = CC-BY-NC-4.0
  PASS  custom keys live under metadata:
  PASS  provenance metadata present
  PASS  provenance commit recorded
  PASS  metadata values are all strings (agentskills standard)
  PASS  no stray top-level frontmatter keys
  PASS  port notice appears exactly once
  PASS  notice sits directly after the H1
  PASS  notice carries the upstream commit
  PASS  notice points to MODE_REGISTRY.md
  PASS  notice documents inactive /ars-* surfaces
  PASS  no broken ../shared/ paths (patched)
  PASS  scanned 560 operational files for path references (82 docs/evals leaves skipped)
  PASS  no out-of-skill references (0)
  PASS  all references resolve inside the skill folder (0 broken)
  PASS  all 148 bundled Python files byte-compile
  PASS  IPI probe fixtures bundled (probe runnable)
  PASS  MODE_REGISTRY.md bundled
  PASS  mode registry declares the 35-mode suite
  PASS  parity vs upstream holds (4 patched files verified by manifest)
  PASS  SKILL.md body 5871 words (limit 7500)

[academic-pipeline]
  PASS  SKILL.md present
  PASS  frontmatter parses as YAML
  PASS  name is 'academic-pipeline' (standard-safe)
  PASS  description present and non-empty
  PASS  description <= 1024 code points (len=667)
  PASS  Turkish triggers present (['araştırma', 'makale', 'tez'])
  PASS  negative trigger present (routing disambiguation)
  PASS  license field = CC-BY-NC-4.0
  PASS  custom keys live under metadata:
  PASS  provenance metadata present
  PASS  provenance commit recorded
  PASS  metadata values are all strings (agentskills standard)
  PASS  no stray top-level frontmatter keys
  PASS  port notice appears exactly once
  PASS  notice sits directly after the H1
  PASS  notice carries the upstream commit
  PASS  notice points to MODE_REGISTRY.md
  PASS  notice documents inactive /ars-* surfaces
  PASS  no broken ../shared/ paths (patched)
  PASS  scanned 557 operational files for path references (82 docs/evals leaves skipped)
  PASS  no out-of-skill references (0)
  PASS  all references resolve inside the skill folder (0 broken)
  PASS  all 149 bundled Python files byte-compile
  PASS  IPI probe fixtures bundled (probe runnable)
  PASS  MODE_REGISTRY.md bundled
  PASS  mode registry declares the 35-mode suite
  PASS  parity vs upstream holds (4 patched files verified by manifest)
  PASS  SKILL.md body 7467 words (limit 7500)

[deep-research]
  PASS  SKILL.md present
  PASS  frontmatter parses as YAML
  PASS  name is 'deep-research' (standard-safe)
  PASS  description present and non-empty
  PASS  description <= 1024 code points (len=775)
  PASS  Turkish triggers present (['araştırma', 'tarama', 'brif'])
  PASS  negative trigger present (routing disambiguation)
  PASS  license field = CC-BY-NC-4.0
  PASS  custom keys live under metadata:
  PASS  provenance metadata present
  PASS  provenance commit recorded
  PASS  metadata values are all strings (agentskills standard)
  PASS  no stray top-level frontmatter keys
  PASS  port notice appears exactly once
  PASS  notice sits directly after the H1
  PASS  notice carries the upstream commit
  PASS  notice points to MODE_REGISTRY.md
  PASS  notice documents inactive /ars-* surfaces
  PASS  no broken ../shared/ paths (patched)
  PASS  scanned 572 operational files for path references (82 docs/evals leaves skipped)
  PASS  no out-of-skill references (0)
  PASS  all references resolve inside the skill folder (0 broken)
  PASS  all 148 bundled Python files byte-compile
  PASS  IPI probe fixtures bundled (probe runnable)
  PASS  MODE_REGISTRY.md bundled
  PASS  mode registry declares the 35-mode suite
  PASS  parity vs upstream holds (6 patched files verified by manifest)
  PASS  SKILL.md body 5560 words (limit 7500)

[sr-screener]
  PASS  SKILL.md present
  PASS  frontmatter parses as YAML
  PASS  name is 'sr-screener' (standard-safe)
  PASS  description present and non-empty
  PASS  description <= 1024 code points (len=825)
  PASS  Turkish triggers present (['makale', 'tarama', 'eleme'])
  PASS  negative trigger present (routing disambiguation)
  PASS  license field = CC-BY-NC-4.0
  PASS  custom keys live under metadata:
  PASS  provenance metadata present
  PASS  provenance commit recorded
  PASS  metadata values are all strings (agentskills standard)
  PASS  no stray top-level frontmatter keys
  PASS  port notice appears exactly once
  PASS  notice sits directly after the H1
  PASS  notice carries the upstream commit
  PASS  notice points to MODE_REGISTRY.md
  PASS  notice documents inactive /ars-* surfaces
  PASS  no broken ../shared/ paths (patched)
  PASS  scanned 542 operational files for path references (82 docs/evals leaves skipped)
  PASS  no out-of-skill references (0)
  PASS  all references resolve inside the skill folder (0 broken)
  PASS  all 149 bundled Python files byte-compile
  PASS  IPI probe fixtures bundled (probe runnable)
  PASS  MODE_REGISTRY.md bundled
  PASS  mode registry declares the 35-mode suite
  PASS  parity vs upstream holds (3 patched files verified by manifest)
  PASS  SKILL.md body 4787 words (limit 7500)

===== 157/157 checks passed, 0 failed =====
== [4/7] Upstream description lint ==
deep-research: 775/1024 code points
academic-paper: 795/1024 code points
academic-paper-reviewer: 740/1024 code points
academic-pipeline: 667/1024 code points
sr-screener: 825/1024 code points
== [5/7] Trigger-set validation (evals) ==
{
  "errors": [],
  "info": {
    "total": 48,
    "by_lang": {
      "en": 20,
      "tr": 20,
      "zh-TW": 2,
      "fa": 2,
      "ko": 2,
      "es": 2
    },
    "by_skill": {
      "deep-research": 8,
      "academic-paper": 8,
      "academic-paper-reviewer": 8,
      "academic-pipeline": 8,
      "sr-screener": 8
    },
    "distractors": 8
  }
}
== [6/7] Plugin wrapper ==
plugin dir : <TEMP>/plugin-build/academic-research-skills
skills     : 5/5 SKILL.md
hooks.json : 2 command(s) rewritten (2 placeholder(s) resolved)
zip        : <TEMP>/academic-research-skills-plugin-v1.1.0.zip (20721.8 KB)
unzipped   : 61772.5 KB
verification: OK (5 SKILL.md, plugin.json valid, logo 1:1 >=128px, hooks rewritten)
== [7/7] Zip + round-trip ==
===== 157/157 checks passed, 0 failed =====
zip: <TEMP>/academic-research-skills-antigravity-v1.1.0.zip ( 21M)
ALL TEST LAYERS PASSED
```
