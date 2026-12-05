# Layout and composition knowledge

## Contents

- Evidence status and application
- LAY-01: Match emphasis to the content's role
- LAY-02: Make semantic groups perceptible
- LAY-03: Give each boundary a purpose
- LAY-04: Use a calculable grid
- LAY-05: Judge balance through visual weight
- LAY-06: Make space serve the task
- LAY-07: Separate geometric and optical alignment
- LAY-08: Compose the image and text together
- LAY-09: Preserve meaning through reflow

## Evidence status and application

These rules combine published design guidance with **our proposed operational checks**. The linked sources establish the principle or describe a particular design system; they do not validate our checker, establish universal pixel values, or prove business results. Sources were consulted on 2026-12-05. Treat the generation and review procedures as implementation heuristics until a study records their application and outcome. A rule may support a finding without making every unconventional design a failure.

Begin with the audience's task and the actual content. Identify whether a region primarily supports communication, reading, comparison, manipulation, or expression. Cite the rule ID, show the affected artifact region, and explain the consequence. Describe visual attention as the reviewer's interpretation unless it was observed in user research. Preserve successful decisions when proposing changes.

## LAY-01 — Match emphasis to the content's role

**Context and basis.** Use when a region communicates information of unequal importance. [IBM's layout guidance](https://www.ibm.com/design/language/layout/tips-and-techniques/) connects typographic contrast and hierarchy with navigating information. Our application is to assign emphasis deliberately, rather than reward the largest heading automatically.

**Generate.** Rank the message, supporting explanation, evidence, and action for this region. Choose scale, weight, contrast, position, or isolation to express that ranking. Avoid simultaneously increasing every signal on several unrelated elements. Change the relative emphasis before adding decorative treatments.

**Review and failure signals.** Record the actual text styles and positions. At normal size, identify the apparent first and second points of attention and compare them with the brief. A promotional label competing with the main message, metadata resembling a heading, or multiple unrelated primary actions are reasons to investigate. Thumbnail inspection can reveal large masses, but cannot establish readability or actual user attention.

**Exceptions.** Equal-status offers and comparison tables can need distributed emphasis. A safety warning can properly outrank the main action. Do not require one dominant element across an entire complex application.

## LAY-02 — Make semantic groups perceptible

**Context and basis.** Use for labels and values, title and summary, image and caption, or groups of form fields. [NN/g's proximity guidance](https://www.nngroup.com/articles/gestalt-proximity/) explains how nearness communicates relatedness. The useful relationship is perceptible grouping, not an invariant gap ratio.

**Generate.** Map the groups before styling. Where spacing carries the distinction, keep associated elements closer than competing neighbors and separate independent groups more clearly. Select values from the existing token scale; account for line height, text wrapping, and surface boundaries.

**Review and failure signals.** Compare actual rendered gaps around the relevant elements, with the capture scale recorded. Check whether a caption appears attached to the next image or a field label appears closer to the previous input. A mathematically larger section gap may still fail if large line boxes obscure the difference. Check the visible relationship as well as bounding boxes.

**Exceptions.** Borders, backgrounds, headings, or persistent containers can carry grouping when extra space is costly. Uniformly spaced table cells may communicate relationships through rows and columns. Do not prescribe a universal internal-to-external spacing ratio.

## LAY-03 — Give each boundary a purpose

**Context and basis.** Use when evaluating cards, panels, backgrounds, dividers, or nested frames. [NN/g's common-region guidance](https://www.nngroup.com/articles/common-region/) describes boundaries as strong grouping cues and cautions against unnecessary visual complexity.

**Generate.** Assign each boundary a role: an independent object, interaction, ownership, state, or semantic group. Prefer the least elaborate treatment that makes that distinction clear. Test removing a redundant nested frame while retaining appropriate spacing and headings; removal is a comparison, not a mandatory simplification.

**Review and failure signals.** Ask what changes if a boundary disappears. A frame around every sentence, multiple borders describing the same group, or a surface that falsely groups unrelated actions needs explanation. Conversely, an independently draggable widget without a recognizable edge may lose its identity after rearrangement.

**Exceptions.** Cards are useful for independent links, movable widgets, mixed-content objects, and stateful selection. A dashboard with many cards is not defective merely because it has many containers. Judge semantic and behavioral boundaries before counting boxes.

## LAY-04 — Use a calculable grid

**Context and basis.** Use when repeated edges and spans should relate across a page. [USWDS's grid](https://designsystem.digital.gov/utilities/layout-grid/) demonstrates containers, columns, gutters, offsets, and responsive stacking. Its twelve-column implementation is one system, not a universal requirement.

**Generate.** Choose a content width, outer margins, column count, and gutter. For equal columns, calculate `column = (viewport − left margin − right margin − (columns − 1) × gutter) / columns`; a span of `k` columns is `k × column + (k − 1) × gutter`. This equation is geometry, not an aesthetic guarantee. For an illustrative 1440px viewport, 96px margins, twelve columns, and 24px gutters, each column is 82px and a five-column span is 506px.

**Review and failure signals.** Overlay expected column edges on measured elements. Identify unexplained near-alignments, incompatible gutters, or a span that cannot fit its actual content. Trace recurring section anchors rather than forcing every object onto every grid line.

**Exceptions.** Data tables, full-bleed imagery, optical corrections, and independent components can have local grids. Record intentional departures. Use a different narrow-screen structure when preserving the desktop spans damages reading or interaction.

## LAY-05 — Judge balance through visual weight

**Context and basis.** Use for posters, hero regions, illustrations with text, and major page divisions. [NN/g's visual-design principles](https://www.nngroup.com/articles/principles-visual-design/) distinguishes balance from symmetry and relates it to the distribution of visual signal.

**Generate.** Compare size, tonal contrast, density, isolation, and placement together. A small dark object can compete with a large pale region; counting objects or summing their rectangle areas does not measure perceived weight. Use deliberate asymmetry when it supports the content, with stable relationships to keep the arrangement understandable.

**Review and failure signals.** Inspect the composition at its intended size and as broad masses. Does one edge feel accidentally overloaded? Does an isolated accent compete with the subject? Compare a variant with the accent reduced or image crop changed. State the perceptual judgment and supporting observations; do not invent a numerical balance score.

**Exceptions.** Navigation can legitimately make an application's left edge heavier. Deliberate imbalance can create tension in an expressive poster. Symmetry is appropriate for equal comparison and stability; asymmetry does not automatically improve quality.

## LAY-06 — Make space serve the task

**Context and basis.** Use when judging margins, section gaps, empty regions, and information density. [GOV.UK's layout guidance](https://design-system.service.gov.uk/styles/layout/) favors constrained reading columns and adapts width to content. This supports task-dependent allocation of space, not copying its exact layout into every product.

**Generate.** Give empty space a role: separate topics, isolate a focal object, maintain reading width, or provide interaction room. For repeated work, preserve useful information and controls within a coherent region. For narrative content, allow changes of density where the topic or emphasis changes.

**Review and failure signals.** Identify what each large gap accomplishes. Investigate a caption separated from its image, related controls requiring unnecessary scrolling, a short form stretched across a huge canvas, or a reading paragraph widened simply to fill the viewport. Compare alternatives with the same content before calling one more spacious or efficient.

**Exceptions.** Exhibition pages and hospitality imagery may deliberately use large quiet areas. Dense monitoring and comparison tasks can need more simultaneous information. Density alone establishes neither usability nor business effectiveness; those claims need appropriate task evidence.

## LAY-07 — Separate geometric and optical alignment

**Context and basis.** Use for text edges, icons with labels, logos, and asymmetric glyphs. [IBM's icon guidance](https://www.ibm.com/design/language/iconography/app-icons/design/) explicitly permits optical adjustments within its grid. That is evidence for contextual correction, not permission for arbitrary offsets everywhere.

**Generate.** Establish geometric anchors first. Inspect the visible shapes against them, then apply the smallest justified correction when the perceived alignment differs from the boxes. Keep a note of the affected element and reason. Hanging punctuation, asymmetric icons, and different logo silhouettes may require different treatments.

**Review and failure signals.** Distinguish the bounding box, glyph ink, and text baseline. An 8px box offset is a measurable fact; it becomes a defect only if it violates the intended relationship without a convincing optical or functional reason. Check whether the correction remains appropriate after text changes or responsive reflow.

**Exceptions.** Table columns and repeated form controls usually require stable structural edges. Do not fix a token mismatch by calling it optical alignment, or remove a deliberate correction merely because the coordinates differ.

## LAY-08 — Compose the image and text together

**Context and basis.** Use for image-led marketing, editorial openers, product demonstrations, and captions. [IBM's photography guidance](https://www.ibm.com/design/language/photography/tips-and-techniques/) addresses focal points, cropping, alignment, and imagery that contributes meaning. Its brand-specific photographic treatments are not universal constraints.

**Generate.** Identify the image's subject, useful empty regions, and what information the image contributes. Choose crop and text placement together. For an overlay, provide enough stable background treatment for the actual text to remain legible. For variable imagery, use a robust separate text region when a composition depends on a particular empty corner.

**Review and failure signals.** Inspect the real crop at each relevant width. Look for text covering the subject, captions drifting away, faces or product features clipped unintentionally, or a required product demonstration reduced until its meaning disappears. An illustrative product screenshot does not need every control readable, but evidence essential to the claim must remain understandable.

**Overlay checks by text role.** Assess display type and small reading text separately over the actual image. A bold title may remain distinct where fine prose loses consistent separation from background detail. Preserve an effective overlap while comparing a quieter position for the affected small text. Also ask whether the image supports the copy literally, metaphorically, or through deliberate tension; record the latter as an interpretation unless the brief establishes it. The [Simplicity poster study](simplicity-poster-study.md) provides a scoped example, not proof that a particular size always makes an overlay safe.

**Exceptions.** Abstract or decorative imagery can intentionally have no literal subject. Full-bleed cropping can create expression; record which information must survive. An attractive image does not prove that the business message is understood.

## LAY-09 — Preserve meaning through reflow

**Context and basis.** Use whenever a composition changes width, zoom, content length, or source order. [W3C's Meaningful Sequence guidance](https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence.html) requires a programmatically determinable meaningful order where order affects meaning. [Its Reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) explains the applicable 320 CSS-pixel width condition and exceptions for necessary two-dimensional content.

**Generate.** Write a meaningful source order before arranging columns. Stack content according to its meaning, not merely its desktop coordinates. Let long text wrap and components grow; establish controlled behavior for media, tables, and fixed navigation.

**Review and failure signals.** Check visible order, source order, overflow, clipping, and association between controls and explanations. Compare desktop and narrow renders with realistic long content. A title visually beside its description must not become separated by unrelated material when stacked. Record which states were actually tested.

**Exceptions.** A genuine data table or map can require local two-dimensional scrolling. Do not use that exception to excuse the entire page overflowing. One good mobile screenshot does not establish keyboard order, all responsive states, or overall accessibility conformance.
