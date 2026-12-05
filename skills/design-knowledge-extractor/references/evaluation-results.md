# Recorded evaluations

**Date:** 2026-12-05. This record describes executed checks and limits, not a claim of expert-level reliability. Read it after independently evaluating the bundled cases, so expected findings do not contaminate a fresh review.

## What was previously missing

The first version had an extraction workflow, rule templates, and broad composition hypotheses. It lacked a substantial knowledge base, visually inspected worked studies, executed linked measurements, and an independent review of rendered layouts. Earlier text-only exercises mirrored existing examples; they did not validate visual judgment. Do not cite those exercises as evidence that the evaluator works.

## Implementation at the initial evaluation

- Twenty scoped rules: nine layout/composition, eight typography/readability, three editorial/Swiss. Each includes a source basis, generation action, observable review check, and exception. These rules combine published principles with authored heuristics.
- Three original reference images inspected: Linear and Intercom through Refero, and an Awwwards-hosted Casa Momo presentation. See [reference studies](reference-studies.md).
- Image metadata, manually supplied regions, calculated relationships, and separate SVG overlays preserved for all three references. Native dimensions and SHA-256 hashes identify the unchanged images.
- An independent agent applied the knowledge to five original rendered layout states. The detailed [review](evaluation-artifact-review.md) retains findings and limitations.

## Measurement execution

The screenshot script was run on the three saved originals: **20 supplied regions, eight requested relationships**. Linear's two requested vertical gaps were 47±8 and 135±8 image px. Intercom's requested gaps were 19±8 vertical and 140±8, 130±8, 130±8 horizontal image px. Casa Momo's description-to-action gap was 23±10; its diagonal brand-word pair correctly had no shared-strip gap. Manual edge uncertainty was carried through as the sum for differences. Unknown capture dates, CSS viewport, and device scale stayed unknown. Cropped frames and the presentation-composite caveat were retained.

An out-of-bounds region was rejected without generating a report. The successful runs verify metadata/coordinate handling and portable evidence links. They do not establish automated boundary recognition, correct aesthetic judgment, or CSS geometry.

The browser script's Python/embedded JavaScript syntax, CLI, and missing-browser path were checked. Missing Chromium produced `status: unavailable`, zero measurements, and no screenshot. Its official browser download was denied. The successful browser capture path has **not** been executed. No live mobile/desktop verification, text-resize test, spacing-override test, or interaction test is claimed.

## Independent rendered review

### Setup

The creating agent authored comparable A/B editorial layouts and a product-comparison layout C in SVG, then rendered five PNGs with sharp: A wide/narrow, B wide/narrow, C wide. The narrow versions were separately authored compositions. These are not tests of media queries. The [brief](../assets/cases/brief.json) supplied reading and comparison tasks, including the functional fact that C's cards were independent movable widgets. The [manifest](../assets/cases/manifest.json) identifies the artifacts.

A fresh-context agent received the skill, raw brief, and images. It was asked to perform a normal design review, not to reproduce expected answers. It received no builder diagnosis, creation rationale, prior review, or evaluation history. It viewed all five PNGs before inspecting SVG attributes. The skill's relevant knowledge contained normal principles and examples; these were available as intended. The reviewer did not edit the proposals.

### Observed result

| Criterion for this small exercise | Actual reviewer result | Interpretation |
|---|---|---|
| Identify visible content loss | Found clipped title/prose and the off-canvas figure in A narrow; classified as blocking for that static composition | Detected the concrete adaptation failure without claiming a live CSS test |
| Identify weak required text | Found the pale description/body; calculated 2.22568:1 and 2.72953:1 from opaque authored color pairs | Connected visible faintness to T05 and reproducible palette evidence; did not claim overall conformance |
| Evaluate reading measure with leading | Compared A's 98–119 characters and 18/22 type/baseline increments with B's 52–66 and 18/29 | Used T02 contextually instead of treating a character limit as a universal law |
| Detect wrong association | Found A's caption beside its introduction while the figure sat in the other column | Applied LAY-02/08 and acknowledged the caption wording partly recovers the association |
| Preserve justified repetition | Preserved C's equal independent cards and table; did not demand a single dominant metric | Useful evidence against an indiscriminate anti-card or editorial-only review rule |
| Distinguish interior alignment | Recognized C's status text/header alignment despite a seven-unit badge-container inset | Useful exception reasoning under LAY-07 |
| Compare concrete alternatives | Preferred B's editorial layout and explained which relationships improved | A completed comparison of pre-existing alternatives, not an executed post-review repair loop |
| Retain uncertainty | Marked interactions, source order, responsive implementation, other content, and human outcomes unknown | Avoided extending screenshot evidence beyond its scope |

### Limits and next meaningful checks

This is **one independent reviewer on a small, deliberately constructed set**, not a calibrated benchmark, proof of human agreement, or validation of all twenty rules. The cases exercise a subset of the knowledge; they do not establish multi-page editorial pacing, historical Swiss fidelity, sophisticated art direction, variable photography, non-Latin typography, or robust original generation.

B was created before the independent review; no claim is made that the reviewer implemented or verified a repair afterward. No literal reconstruction of a source website was completed. No user preference was recorded as approved. Broader real-project reviews and a working browser capture environment remain the next useful checks. Do not repeat easy cases to inflate a pass count.
