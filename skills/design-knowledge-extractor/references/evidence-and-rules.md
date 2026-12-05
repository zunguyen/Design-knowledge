# Evidence and rule records

## Evidence ledger

Use a stable source ID such as S01 and observation IDs such as E01. Link each finding to an actual source artifact, section, selector, design-node ID, or image region. A source URL alone is insufficient to reproduce a pixel measurement.

| Field | Record |
|---|---|
| Source | Original URL/file and gallery entry where relevant |
| Artifact | Actual screenshot/design export/version; do not invent a link |
| Context | Audience, task, medium, section, state, capture date |
| Coordinates | Viewport CSS px or image dimensions; scale if verified |
| Anchor | Selector, node ID, page number, or rectangle in image pixels |
| Evidence type | observed / tool-measured / source-reported / estimated |
| Value | Value and unit, or "unknown" |
| Method | Tool and property; manual image boundary; quotation/statement |
| Limit | Crop, font loading, animation, missing mobile state, etc. |

Keep observation, explanation, and rule separate. "The image occupies 60% of this viewport" can be measured. "It attracts attention first" is a visual interpretation unless supported by suitable observation of users. "Use a dominant image" is a proposed decision with a context.

For numerical relationships, include the formula and comparable inputs. Do not calculate authoritative ratios from uncertain screenshot boundaries; label uncertainty and avoid false precision. Geometric area is not perceptual weight.

## Rule card

Use this structure; omit non-applicable fields with an explanation. This is a template, not an existing validated rule.

```yaml
id: L-001
name: Short name describing a decision
kind: heuristic # principle / pattern / project-constraint / preference
status: candidate # candidate / transfer-tested / project-approved / rejected / superseded
scope:
  task: Describe the communication or interaction goal
  contexts: []
evidence:
  - source_id: S01
    observation_ids: [E01]
    artifact_anchor: Actual region, selector, or node
    method: observed
observation: What is present, without inferred intention
interpretation: Why it may work; make uncertainty explicit
rule: When context X, try decision Y to support goal Z
generation:
  - Action that changes the composition
review:
  - Observable check and its relevant evidence
exceptions:
  - Context where a different approach is justified
transfer:
  planned_case: Different content or state
  execution: not-run
  artifact: null
  outcome: unknown
human_decision:
  status: not-requested
  scope: null
  reasoning: null
```

A candidate can remain useful without becoming mandatory. "Transfer-tested" describes documented execution, not universal validity. "Project-approved" requires an actual human decision and does not prove business effectiveness.

## Worked example using synthetic evidence

The following is a teaching fixture, not a measurement of a real website.

Assume a supplied design export reports E01: a title-to-summary gap of 8 CSS px, and E02: a gap to the next independent section of 24 CSS px. Both are from the same fixed viewport. The between-section/within-group ratio is 24/8 = 3.

Observation: the two gaps differ. Interpretation: the stronger separation may help distinguish related text from a new topic. Candidate rule: when spacing carries the grouping, keep related items perceptually closer than independent groups, while checking line height and existing backgrounds.

Generation: identify semantic groups first; choose their internal and external spacing from the project's token scale. Review: examine the render with decorative borders removed to see whether grouping still reads clearly. Exception: an interactive card or strongly differentiated surface may establish grouping through other cues. Transfer exercise: try the rule in a reading layout and a dense settings form, comparing both with their previous versions.

Do not save "section gaps must be 24px" or "always use a 3:1 ratio." Those are properties of the fixture. No transfer has been executed here.
