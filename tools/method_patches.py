"""Checked post-build corrections, including vendored deep-research copies."""
import json
from pathlib import Path

PATCH_RATIONALES = {
    "M6": "PRISMA 2020 item 7 covers every search source in the final report (BMJ n160).",
    "M7": "Restrict ROBINS-I 2016 to intervention results and handle critical bias (Cochrane ch. 25).",
    "M8": "Prevent double counting in GRADE and unsupported synthesis decisions (Cochrane chs. 6, 10, 13, 14).",
}

SEARCH = "Document the exact queries, filters and limits for every database, register and website searched"
GRADE = "Start HIGH for RCTs and the ROBINS-I pathway, LOW for conventional observational evidence without ROBINS-I. Account for confounding once and justify each change per outcome, including unpooled outcomes."
EDITS = {
    "templates/prisma_report_template.md": (["M6", "M7", "M8"], [
        ("Present the complete search strategy for at least one database", SEARCH + " in Appendix A"),
        ("Search strategies for other databases", "Full strategies for all search sources"),
        ("Complete search strategies for all databases", SEARCH + " (verbatim export)"),
        ("ROBINS-I for non-randomized /", "ROBINS-I 2016 for non-randomized intervention effects /"),
        ("Statistical test: [Egger's / Peter's / trim-and-fill]", "Asymmetry test if justified: [method, assumptions or reason omitted]. Trim-and-fill is exploratory sensitivity analysis only."),
    ]),
    "templates/prisma_protocol_template.md": (["M7", "M8"], [
        ("Non-randomized studies: ROBINS-I", "Non-randomized intervention effects: ROBINS-I"),
        ("funnel plot + Egger's test if ≥ 10 studies", "compare protocols with reports. Consider asymmetry tests only with ≥10 studies, varying precision and an appropriate effect measure"),
    ]),
    "references/systematic_review_toolkit.md": (["M6", "M7", "M8"], [
        ("Present the complete search strategy for at least one database, including any filters and limits", SEARCH),
        ("Provide registration information including register name and registration number, and a link to the protocol", "Report registration and protocol access or explicitly state absence. Explain amendments and reasons"),
        ("Study is too problematic to provide useful evidence", "Document the affected result and exclude it from all syntheses"),
        ("Proceed with pooling; report I²", "Check clinical and methodological comparability before pooling"),
        ("Proceed with pooling; investigate sources", "Investigate sources and justify pooling independently of I²"),
        ("| Non-randomized studies | LOW (⊕⊕◯◯) |", "| Non-randomized intervention studies assessed with ROBINS-I | HIGH before bias assessment |\n| Conventional observational evidence without ROBINS-I | LOW (⊕⊕◯◯) |\n\n" + GRADE),
        ("Unexplained heterogeneity (I² > 50%, different directions of effect)", "Meaningful unexplained variation in effects, without a fixed I² threshold"),
        ("Funnel plot asymmetry, small study effects, known unpublished trials", "Credible evidence of selective non-reporting after considering alternative explanations"),
    ]),
    "agents/risk_of_bias_agent.md": (["M7"], [
        ("ROBINS-I (non-randomized studies)", "ROBINS-I (non-randomized intervention effects)"),
        ("ROBINS-I for non-randomized studies.", "ROBINS-I 2016 for non-randomized intervention effects. Define the target trial, estimand, outcome and time point. Use the official instrument and its skip logic. Without the full instrument or evidence, mark the assessment incomplete. Document Critical results but exclude them from every synthesis."),
        ("└── No → Use ROBINS-I\n    ├── Cohort study → ROBINS-I\n    ├── Case-control → ROBINS-I\n    ├── Before-after → ROBINS-I\n    └── Interrupted time series → ROBINS-I (with adaptations)", "└── No → Non-randomized intervention effect?\n    ├── Yes → ROBINS-I 2016 with design-specific guidance\n    └── No → Select a question-specific instrument for exposure, prognosis, prevalence or diagnosis"),
        ("Most higher education research is non-randomized → default to ROBINS-I", "Choose by research question and design, including in education"),
        ("Assess the quantitative component using RoB 2 or ROBINS-I", "Select an appropriate instrument for the quantitative question"),
        ("answer every signaling question sequentially", "answer each applicable signaling question following the instrument routing"),
        ("All signaling questions answered (no skipped questions)", "All applicable questions answered and structural skips documented"),
    ]),
    "agents/meta_analysis_agent.md": (["M8"], [
        ("(I² > 90% with no identifiable moderator)", "(assess comparability independently of I²)"),
        ("When I² > 40%:", "Explore heterogeneity as prespecified, without a fixed I² cutoff:"),
        ("p-values + sample sizes", "fully specified tests with known direction and design"),
        ("Always (qualitative assessment) | ≥ 10", "Descriptive, interpret cautiously | No universal minimum"),
        ("Continuous outcomes | ≥ 10", "Original Egger only for suitable measures such as MD, avoid SMD and OR | ≥ 10 with varying precision"),
        ("Peter's test", "Peters' test"),
        ("Estimate adjusted effect after imputing \"missing\" studies", "Exploratory sensitivity analysis only"),
        ("For each outcome, start at HIGH (if RCTs) or LOW (if observational) and rate down or up.", GRADE),
        ("I² > 50%, unexplained; point estimates vary widely", "Important unexplained differences in direction or magnitude, no automatic I² cutoff"),
        ("Funnel plot asymmetry, small study effects", "Credible non-reporting bias after assessing competing explanations for asymmetry"),
        ("Publication bias assessed (if ≥ 10 studies) | Add funnel plot + statistical test", "Missing evidence assessed for every synthesis | Compare protocols and reports. Consider asymmetry tests only with ≥10 studies, varying precision and a suitable metric"),
        ("Prefer random-effects (REML or Paule-Mandel) with a Hartung-Knapp (or Kenward-Roger) confidence interval; use fixed-effect ONLY with a documented justification that between-study variance is truly zero (IntHout 2014; Cochrane Handbook 10.10.4)", "Choose the model by estimand and assumptions before examining heterogeneity tests. With few studies, tau² is uncertain. Compare interval methods when appropriate, as Hartung-Knapp intervals can be unstable (Cochrane Handbook ch. 10)."),
        ("Exclude studies with zero events in both arms from standard meta-analysis", "Double-zero studies do not inform conventional RR or OR estimates. Retain them in the review and assess their relevance to absolute risks"),
        ("Consider Peto OR method for rare events", "Restrict Peto OR to rare events, modest effects and similar arm sizes"),
        ("Convert p-value + sample size to approximate effect size (see Borenstein et al., 2009)", "A p-value and total sample size alone are insufficient. Derive only with verified test, design, direction and required inputs. Otherwise request data or report narratively"),
        ("If pooling across designs: start with observational evidence at LOW GRADE, RCT evidence at HIGH", "Grade each body of evidence using the pathway above"),
        ("Report design-stratified and combined estimates", "Report stratified estimates. Combine only with compatible estimands and a prespecified justification"),
    ]),
}

def apply(dist: Path) -> dict[str, list[str]]:
    records = json.loads((dist / "manifest.patches.json").read_text(encoding="utf-8"))["files"]
    changed = {}
    pending = {}
    for folder in [dist / "deep-research", *sorted(dist.glob("*/deep-research"))]:
        for suffix, (ids, edits) in EDITS.items():
            if suffix.startswith("templates/") and folder == dist / "deep-research/deep-research" and not (folder / suffix).exists():
                continue
            path = folder / suffix
            rel = path.relative_to(dist).as_posix()
            original = value = path.read_text(encoding="utf-8")
            for old, new in edits:
                if value.count(new) == 1 and old not in value:
                    continue
                if value.count(old) != 1 or new in value:
                    raise ValueError(f"Methodology anchor drift in {rel}: {old}")
                value = value.replace(old, new)
            if value != original:
                pending[path] = value
            changed[rel] = sorted(set(records.get(rel, {}).get("patches", [])) | set(ids))
    for path, value in pending.items():
        path.write_text(value, encoding="utf-8")
    return changed
