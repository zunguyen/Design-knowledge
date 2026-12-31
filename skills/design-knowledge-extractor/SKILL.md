---
name: design-knowledge-extractor
description: Reverse-engineer and critique graphic design, posters, Swiss and editorial layouts, website screenshots and product interfaces. Use when asked why a composition works, to measure grid, typography, spacing and balance, annotate visual references with evidence-linked notes, or extract reusable design principles and conditional rules.
---

# Design Knowledge Extractor

Apply design knowledge to a concrete artifact, explain the relationships that work, and make supported corrections. Turn useful reference studies and feedback into conditional rules. Follow the user's current scope and requested response length; do the inspection before giving an explanation.

## Inputs and resources

Accept URLs, screenshots, design files, source code, expert explanations, or concrete designer feedback. Establish the audience, content priority, medium, and primary task from available context. Proceed with labeled assumptions when details are missing; ask only when a missing answer materially changes the work.

Load the substantive knowledge before evaluating or generating a design:

| Resource | Read and apply when |
|---|---|
| [Layout and composition: LAY-01–09](references/layout-and-composition.md) | Every layout review: hierarchy, grouping, grid, balance, density, optical alignment, image relationships, adaptation |
| [Typography and readability: T01–08](references/typography-and-readability.md) | Text appears: roles, measure/leading, font metrics, wrapping, contrast, resizing, spacing overrides, color semantics |
| [Editorial and Swiss: EDS-01–03](references/editorial-and-swiss.md) | Studying or creating editorial pacing, modular composition, baseline rhythm, or Swiss references |
| [Evaluation rubric](references/evaluation-rubric.md) | Every review: evidence, severity, exceptions, and correction format |
| [Evidence and rule records](references/evidence-and-rules.md) | Reporting measurements or retaining a new reusable rule |
| [Measurement methods](references/measurement-method.md) | Measuring a browser render or annotating an existing screenshot; scripts and limitations are documented here |
| [Annotated review format](references/annotated-review-format.md) | Presenting a visual reference with external notes, precise leader lines, evidence links, and observed alignment guides |
| [Observed reference studies](references/reference-studies.md) | Selecting inspected examples and their linked region measurements |
| [Architecture programme breakdown](references/architecture-programme-study.md) | Reverse-engineering an editorial reference into decisions, explanations, scoped patterns, and exceptions |
| [Simplicity poster breakdown](references/simplicity-poster-study.md) | Studying image-led hierarchy, image voids, different requirements for display/body overlays, and justified-copy refinement |
| [Source guide](references/source-guide.md) | Selecting sources or assessing the limits of gallery descriptions |
| [Open-source tool map](references/open-source-tools.md) | Selecting an authoring, capture, or automated accessibility tool for a missing capability |
| [Review and transfer](references/review-and-transfer.md) | Delegating independent critique, testing changed content, or recording user decisions |

Treat the knowledge as sourced principles plus authored operational heuristics. Its examples and numeric starting points are not universal aesthetic requirements. Load [Recorded evaluations](references/evaluation-results.md) and the [independent artifact review](references/evaluation-artifact-review.md) only when auditing this skill's validation history, after making an independent judgment of any bundled evaluation case.

Use authorized tools already available. This skill grants no new tools or access. Prefer a supported connector for design files; follow the environment's browser, browsing, and file-saving rules. Do not install dependencies or require accounts merely to begin an analysis.

## Choose the work

- **Evaluate:** inspect the actual render, apply the relevant knowledge, preserve strengths, prioritize supported findings, then render and recheck authorized repairs. Do not deliver only a research plan.
- **Study / reverse-engineer:** inspect the reference, explain why specific relationships may work, measure useful evidence, and extract scoped rule cards with exceptions. Prioritize this mode when the user wants to learn from good layouts or grow design knowledge.
- **Generate or transfer:** translate the brief into content roles, grouping, grid, type roles, and image relationships using the knowledge. Create a concrete artifact, then apply the same evaluation process. Change content or width to test whether a reference relationship transfers.

Use the following workflow for the selected work. Skip stages that do not serve the user's request; a small review does not require a full corpus study.

For reverse-engineering, connect **visible decision → evidence → design principle → plausible effect → reusable instruction → exception**. Go beyond naming hierarchy, alignment, or whitespace. Explain what each relationship does for this particular content and what changing it would alter. Use a proposed counterfactual when helpful, clearly labeling it as unrendered unless actually produced. Explain what to preserve before suggesting refinements; strong references do not need a quota of faults. Treat source articles as foundations for reasoning and the inspected artifact as evidence of its specific decisions. Expand the existing knowledge with scoped examples or useful exceptions instead of duplicating a rule for every reference. A request to deepen design knowledge calls for analysis and retained knowledge; propose additional software only when the user asks for that work.

For a supplied visual, default to an annotated board following [Annotated review format](references/annotated-review-format.md), unless the user requests prose only. Preserve the source image, put explanatory notes outside the artwork, and connect each note to its exact region. Use a small number of meaningful callouts; do not replace analysis with labels such as "main text" or "nice whitespace."

## Workflow

### 1. Define one design question

Choose a bounded question such as "Can readers distinguish the headline, explanation, and action?" or "Does this caption belong perceptually to its figure?" State the success criterion in terms of the content and audience. Translate vague quality requests into inspectable relationships; do not invent a universal aesthetic score.

When the user supplies a reference, start with it. For a comparative study, use a small, relevant set (normally three references) with variation and a counterexample. A single reference supports a case study, not a universal rule. Distinguish marketing pages, reading experiences, product interfaces, and experiments.

### 2. Inspect and preserve evidence

Inspect the actual supplied artifact. Record the URL or file, capture date, page/section, viewport or image dimensions, device scale if known, interaction state, and evidence ID.

Label every substantive statement as an observation, reported specification, measurement, interpretation, or candidate rule. Give each measurement a unit and method. Preserve source links and stable element or region anchors.

If only webpage text or a gallery's extracted specification is available, analyze that material within its limits. Do not claim to have seen a screenshot, tested interaction, or measured a live layout. Request an image only if visual analysis cannot otherwise proceed.

For websites, use an available authorized inspection tool for rendered geometry and computed styles. Use `scripts/measure_layout.py` only when its browser prerequisites and the source access are available; its successful browser-capture path is not yet validated in the bundled evaluation history. For screenshots, use `scripts/measure_screenshot.py` with manually selected regions to produce metadata, relationships, and a separate SVG overlay. It does not detect boundaries automatically. Read the measurement methods first. Never convert image pixels to CSS pixels without verified scale information. Treat gallery specifications as reported values until independently checked.

### 3. Deconstruct relationships

Apply the loaded knowledge to the primary task and apparent hierarchy. Analyze shared axes, grid spans, typography roles, intra-group and inter-group gaps, image-to-text relationships, density changes, reading sequence, and meaningful boundaries. Select applicable checks; do not demand an editorial hero's hierarchy from a comparison table or impose Swiss styling on every project.

Extract relationships as well as values. Calculate ratios only from comparable measurements in the same capture and unit system. Keep optical alignment, content length, typeface metrics, and responsive reflow in view; identical numbers do not guarantee equivalent perception.

Explain how an observation may contribute to the intended result. Label causal explanations as hypotheses unless supported by appropriate evidence. Do not invent the original designer's intention or measured user attention.

For an evaluation, use the rubric to record the few material findings: exact region, observation/method, applicable rule ID, task consequence, severity/confidence, counterevidence, specific correction, and verification status. Mark missing states as not assessed. An offset is not automatically a defect; check glyph ink, interior content, crop, and purposeful asymmetry. Preserve working relationships while correcting failures.

### 4. Write conditional knowledge

When the task produces new reusable knowledge, use the rule record in references/evidence-and-rules.md. Give the rule a stable ID, scope, source evidence, rationale, generation steps, observable review checks, exceptions, and validation status. A routine review can cite an existing rule without generating another one.

Write rules in the form: "When [context], try [decision] to support [goal]; check [evidence]; reconsider when [exception]."

Distinguish a reusable principle, a compositional pattern, a project constraint, a personal preference, and a source-specific token value. Keep tokens in the project's existing canonical token source. Do not turn one reference's pixel values or the user's preference for restrained visuals into universal design requirements.

Retain only rules that change a design decision. Merge duplicates by purpose and scope; preserve conflicting evidence. Do not mechanically combine every reference into one visual style.

### 5. Review and test transfer

Use references/review-and-transfer.md. Where delegation is available and useful, have a separate agent independently inspect the source artifact and brief before showing it the proposed explanation. Then ask it to challenge applicability and exceptions. Agreement between agents is not proof of quality.

Test the rule or correction with changed content and, where relevant, another viewport or interaction state. A written test plan is not an executed test. Save the before/after artifact and finding IDs when rendering is available; otherwise report the transfer test as not run. Distinguish authored narrow static compositions from executed responsive CSS, and a successful image-coordinate calculation from a validated aesthetic judgment.

Preserve strengths. Classify failures of project requirements separately from disputed visual judgments. Do not label a card, gradient, centered heading, or unusual composition a defect solely because it resembles a trend.

### 6. Capture human judgment and retain knowledge

Present the few decisions that need judgment with evidence and concrete alternatives: accept, revise, reject, or retain as an intentional exception. Ask about specific trade-offs rather than requesting generic approval for routine work.

Record the user's actual reasoning and scope. Never invent their preference or approval. Keep new rules as candidates; record successful transfer tests separately. Only mark a rule approved for a project when the user has approved that scope. Unvalidated rules may be retained as hypotheses.

Save the evidence, rules, and decisions in the user's existing project knowledge location when available, following file-storage instructions. Updating or installing a personal skill must follow the skill-creator workflow. Do not silently rewrite another skill or turn a candidate rule into a mandatory standard.

## Deliverable

Provide the useful artifact or repair plus a concise explanation. Keep detailed evidence in the project record. For a review, include strengths, prioritized findings with linked evidence, concrete changes, and remaining unknowns.

Lead a visual study with the annotated board and a zoomable or editable export when available. Keep original-image provenance distinct from principle citations, label estimated guides, and visually inspect the rendered notes and arrows before delivery. Retain the source, region coordinates, and note records so the analysis can be revised without redrawing the evidence.

For a study, include:

1. What was inspected and what remains unknown.
2. The strongest observations, with evidence and measurement method.
3. Applicable knowledge IDs and any new conditional rule cards with generation and review instructions.
4. Exceptions, counterexamples, and actual validation status.
5. Up to three concrete questions if human judgment is needed.

Honor a request for a few sentences in chat. Keep detailed records in the requested deliverable rather than expanding the answer into a broad design lecture. Describe work as completed only when it was actually performed.
