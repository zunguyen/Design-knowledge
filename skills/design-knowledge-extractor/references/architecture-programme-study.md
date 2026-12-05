# S04 — Architecture programme: reverse-engineering a good layout

## Artifact and scope

User-supplied image `IMG_6902.jpeg`, inspected on 2026-12-05. Preserve the [unchanged original](../assets/reference-studies/architecture-programme/source.jpeg), [manually estimated regions](../assets/reference-studies/architecture-programme/regions.json), [calculated measurements](../assets/reference-studies/architecture-programme/measurements.json), and [separate overlay](../assets/reference-studies/architecture-programme/overlay.svg). Native dimensions: **724×516 image pixels**. Boundary estimates: typically ±2 image pixels per edge; differences between two edges have approximately ±4 uncertainty. CSS scale, capture date, exact font, original font sizes, source grid, interactions, and mobile behavior are unknown.

The visible text suggests an architecture lecture programme. Assume the task is finding a date, identifying a speaker and venue, and reading context; this was not supplied as a verified project brief. Exclude the outer black surround and browser chrome from analysis of webpage margins. The second entry ends at the captured viewport boundary, which does not establish a clipping defect.

## Decisions, explanations, and knowledge to retain

| Observed decision and evidence | Why it may work here | Reusable instruction and check | Exception / what not to copy literally |
|---|---|---|---|
| **Separate information roles.** E002 date starts near x31, E004 event heading near x105, E009 organizer near x478. E011 repeats the left-side arrangement. | Date scanning, event reading, and institutional identity have distinct positions. A date can be found separately while remaining associated with its entry. | For recurring programme content, assign stable anchors to different information roles. Keep the date attached to its event after reflow. Apply LAY-01/04 and T01. | This is not a requirement for three columns on every screen. A compact product form may need a single reading flow. |
| **Vary widths while sharing an edge.** E004 heading, E005 portrait, E007 description, and E008 links start near x105. Portrait width is approximately 119 image px; prose width approximately 240. | The narrow photograph gives the entry a distinct shape, while the wider paragraph accommodates reading. The shared edge keeps the group coherent. | Establish an anchor, then assign related spans according to content roles. Inspect whether the image retains its subject and the text retains a comfortable measure. Apply LAY-02/04/08. | The approximate 1:2 relationship is specific to this capture. A panoramic image or detailed product demonstration may need a different span. |
| **Keep an open field beside dense content.** E007 prose occupies a constrained left column; E009 institution anchors the upper right with open space below. | The composition separates programme identity from event detail and gives the dense entry visual room. This is a craft interpretation, not measured user attention. | Give large empty areas an explainable role: separation, emphasis, or protection of reading width. Compare the task served before changing density. Apply LAY-05/06. | Dense operational comparison may need more simultaneous information. No optimal whitespace percentage is established. |
| **Repeat a small visual vocabulary.** E003 and E011 show highlighted metadata; E006 echoes yellow beneath the portrait; E010 separates entries with a thin rule. | Recurring treatments make content roles recognizable while leaving the photo and text to carry most of the composition. Only a partial second entry is visible. | Repeat a treatment for a meaningful role, allowing deliberate related exceptions. Review the complete sequence before claiming successful pacing. Apply LAY-03, T08, EDS-01. | Yellow is not a universal requirement or an action color here. Do not infer that every highlighted object is interactive. |

These are scoped applications of existing knowledge, not four newly proven universal laws. Use the linked regions to distinguish observations from the explanations above.

## Reasoning through a counterfactual

**Proposed, not rendered:** widening the prose to occupy the large open area would change its line length and block proportions, and might reduce separation between the event and institution depending on the resulting reflow and spacing. That thought experiment explains why retaining the reading column is a plausible choice. It does not prove that every wider alternative would fail; a wider variant could be deliberately re-typeset and evaluated for a different task.

Likewise, making portrait and paragraph widths identical would remove the present span contrast. Uniform widths may be appropriate elsewhere. The lesson is to understand what a relationship contributes before reproducing or replacing it.

## What to check without inventing faults

1. **Small text at its intended scale.** The caption is barely decipherable in this supplied raster; that does not establish inadequate live-site font size. Inspect actual-size rendering, then adjust size, measure, and leading together if necessary. T02/03/05.
2. **Longer metadata at narrow widths.** The next highlighted line is visibly longer. Test wrapping and date association in a real narrow layout. No responsive failure was observed here. LAY-09, T04/06.
3. **Browse versus read.** The full portrait and paragraph allocate substantial space to one event. That supports an editorial entry; shorter previews are a candidate comparison only if scanning many events is the primary task. LAY-06, EDS-01.

No major composition defect was verified. The top-right circular mark's purpose is unknown; do not label it a broken navigation control from appearance alone.

## Foundations and source attribution

- [IBM Design Language — layout techniques](https://www.ibm.com/design/language/layout/tips-and-techniques/): hierarchy, editorial rhythm, alignment, and whitespace. Its principles support the explanation; it did not evaluate this screenshot.
- [Nielsen Norman Group — proximity](https://www.nngroup.com/articles/gestalt-proximity/): grouping related information through spatial relationships.
- [Swiss cultural source — Swiss Style](https://www.aboutswitzerland.eda.admin.ch/en/swiss-style-forever-the-story-of-a-graphic-design-tradition): historical characteristics including asymmetry, restrained color, sans-serif type, photography, and varied grid traditions. Calling this reference Swiss-influenced is our visual interpretation, not verified authorship or provenance.
- [USWDS — typography](https://designsystem.digital.gov/components/typography/): connected decisions about text size, measure, and leading. Its numerical suggestions are not measurements of this artifact.

## Validation and human judgment

The original image was visually inspected and twelve reviewer-selected regions produced seven calculated pair records. A separate fresh-context reviewer inspected the image and the knowledge without receiving the primary review's diagnosis. It independently supported the date rail, shared alignment, related widths, and open space, and identified small-text verification, narrow adaptation, and programme density as useful checks. Agreement is not user-performance evidence.

No replica, rendered counterfactual, changed-content transfer, live-site test, or user study was executed. The user clarified that the purpose is reverse-engineering why layouts work and improving the existing knowledge; no preference between full-entry reading and compact programme browsing was selected. Retain these interpretations as candidates and preserve that distinction.
