# Evaluation rubric and finding format

This is an authored review rubric, not a numerical industry standard. Apply the knowledge modules before judging a render. An agent's confidence or agreement with another agent is not evidence of design quality.

## Select the task

Record the audience, content priority, primary task, medium, and known project constraints. Separate four questions: visual craft, usability, accessibility criterion checks, and business effectiveness. A screenshot can support craft observations and some visible issues; it cannot establish conversion, task completion rates, keyboard behavior, or complete accessibility conformance.

Use `strong`, `needs attention`, `intentional exception`, or `not assessed` for each applicable dimension. Avoid an overall score that hides a blocking defect or turns preferences into requirements.

## Observable craft checks

| Dimension and knowledge | Strong evidence | Investigate or correct | Preserve exceptions |
|---|---|---|---|
| Hierarchy — LAY-01, T01 | Message, explanation, and action have recognizable roles | Supporting labels compete with the main message; heading levels are indistinguishable in context | Equal metrics and comparison columns need distributed emphasis |
| Grouping — LAY-02/03 | Labels, values, captions, and actions belong to understandable groups | A caption appears attached to other content; a boundary implies the wrong group | Independent widgets may each need a border |
| Grid and alignment — LAY-04/07 | Recurring anchors are explainable and consistent | Unexplained near-alignments undermine a repeated relationship | Media frames, glyph ink, and interior content can use different intentional edges |
| Balance and space — LAY-05/06 | Visual masses and quiet regions support the brief | Accidental empty gaps separate dependencies; incidental accents dominate | Expressive tension and dense operational layouts can both be appropriate |
| Reading typography — T02/03/04 | Body measure, leading, weight, and wrapping work together | Very long prose lines, collisions, clipping, unreadable fine strokes, damaged phrases | Short labels and controlled display compositions have different requirements |
| Image relationship — LAY-08 | Crop preserves the meaningful subject and captions remain associated | Essential subject or text is obscured; image demonstrates nothing relevant to the claim | Decorative imagery can serve an explicit expressive role |
| Sequence — EDS-01/03 | Recurring roles stay stable while emphasis follows the story | Arbitrary alternation, unexplained style changes, or a monotonous treatment hiding priorities | Repeated product tasks often benefit from uniform presentation |
| Adaptation — LAY-09, T06/07 | Changed width/content preserves order and content | Lost text, detached labels, page-level overflow, inaccessible actions | Necessary local scrolling for a data table is distinct from prose overflow |
| Legibility and color — T05/08 | Required text remains distinguishable; status has visible non-color cues | Required contrast fails or color alone carries an important state | Apply the exact criterion's exceptions; do not exempt ordinary helper text |

"Strong" means the examined evidence supports the intended relationship at the recorded state. It is not proof of universal suitability or business success. Mark missing mobile, interaction, or font-load states as not assessed.

## Severity and confidence

- **Blocking:** observed loss of necessary content or action, or failure of an applicable mandatory project requirement. State the exact requirement and tested conditions. Do not assert universal WCAG conformance or failure from an incomplete check.
- **Major:** a supported composition problem substantially obscures an important relationship or reading task. Explain the consequence and competing evidence.
- **Minor:** a local inconsistency or refinement with limited impact.
- **Preference:** a viable art-direction choice with a trade-off; present an alternative rather than treating it as an error.

Confidence describes evidence quality, not how strongly the reviewer dislikes something. High confidence requires directly inspectable facts and a clear applicable requirement or relationship; uncertain interpretations remain provisional. A measured offset alone does not establish severity.

## Finding record

For each material finding record:
1. ID and exact region/selector.
2. Observed fact and measurement method.
3. Rule ID and applicable context.
4. Diagnosis and its effect on the brief.
5. Severity, confidence, and counterevidence.
6. A concrete correction or comparison.
7. Verification state after the correction.

Example structure: "F03, image region: the crop removes the part of the object named in the adjacent explanation (visual inspection). Apply LAY-08 to compare a wider crop. Major communication concern; verify whether this is the intended object before editing." This is an illustrative scenario, not an observed website defect.

Group overlapping findings by root cause; do not count color, size, and placement changes as three separate issues when they all repair the same hierarchy failure. Preserve at least the material strengths when they exist; never invent praise or force criticism quotas.

## Review sequence

Inspect the render and brief before reading the builder's justification. Measure only what is needed to settle a finding. After a first judgment, consider the builder's constraints and intentional exceptions. Use a separate agent where available; label a self-review honestly.

For repairs, change the smallest relevant set of properties, keep the content comparable, render again if supported, and check the affected relationship plus any directly implicated adaptation. Stop optional testing once the concrete risk is resolved. If rendering is blocked, mark proposed repairs unverified.

Ask the user only for genuine unresolved trade-offs, after showing the alternatives. Record their actual decision and scope. Do not call an untested design "approved" or silently turn a personal preference into a universal rule.
