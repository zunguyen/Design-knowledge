# Annotated reference boards

Use this format to reverse-engineer an available visual reference. Make the original and its explanation readable together: source artwork, outside notes, precise leader lines, and a few useful guides. Deliver a static review artifact, not an app or extension. Honor a request for prose only or a different format.

## Compose the board

1. Preserve the original file and its aspect ratio. Embed it as an unchanged source image on a larger neutral canvas. Add annotations as separate vector or document elements; never generatively redraw the evidence.
2. Select approximately four to seven high-value relationships. Prefer explaining how the design works before identifying material refinements. There is no required number of faults or overall aesthetic grade.
3. Place notes outside the artwork. Choose one or two note columns according to the source's shape. Give the image enough space to inspect its relevant details; split a crowded board rather than shrinking every note.
4. Connect each note to its exact region using a thin leader line, arrow, or short bracket. Put the endpoint at a relevant feature or its boundary. Route through quiet areas and minimize crossings. Keep explanatory text and number labels off the original copy.
5. Add only guides that support a stated finding. Label them as observed alignments, manual estimates, or measured geometry. A handful of coincident edges does not establish the designer's original grid.
6. Use written labels such as **Works**, **Refine**, or **Question** where useful. Color may reinforce the distinction but must not be its only carrier. Keep annotation styling subordinate to the reference.

## Write notes that teach

Each note needs a visible decision and an explanation of its contribution. Avoid feature labels that do not explain a relationship. Keep the board concise; retain the complete chain in its linked note record.

| Record field | Required content |
|---|---|
| Note and evidence IDs | Stable note ID plus exact region IDs, target coordinates, or source selectors |
| Observation | What can actually be seen; include a value only when it is measured or explicitly estimated |
| Principle | Applicable knowledge ID and, where useful, a link to its published foundation |
| Plausible effect | How the relationship may support this content; distinguish interpretation from observed behavior |
| Transfer instruction | What a designer could try in a comparable context |
| Exception or check | What would make that instruction unsuitable or require reinspection |
| Status | Strength, proposed refinement, or unresolved interpretation; state whether a comparison was rendered |

For example: **"Copy follows the silhouette. The two upper-right groups occupy pale space above the arm, giving small text a quieter background. Try locating supporting copy around the subject's open areas; recheck when the crop or content changes. LAY-08."** This describes a relationship. "Text on the right" only names a feature.

For refinements, identify the affected role and preserve successful exceptions. A large headline can remain distinct over an image while small prose needs a quieter background. Do not convert that local finding into a rule banning all text/image overlap. Treat material, creator intention, symbolism, attention, and business effects as unknown or interpretations unless independently established.

## Preserve sources and coordinate meaning

Keep two kinds of source separate:

- **Artwork provenance:** original URL or supplied filename, author when known, original dimensions, capture/retrieval date when known, and a source hash or stable file link. An unknown author, URL, medium, or intended output size stays unknown.
- **Principle foundations:** the articles or documentation supporting hierarchy, typography, grouping, and other concepts. These sources support the reasoning; they are not automatically the artwork's creators or endorsements of the review.

Store target points and regions in the original image coordinate system. If the original is placed at board position `(left, top)` with uniform scale `s`, map a source point `(x, y)` to `(left + s*x, top + s*y)`. Apply the same transform to all region bounds and guides. Do not stretch the source independently on each axis or relabel image pixels as CSS pixels.

Record manual edge uncertainty with measurements; derived gaps inherit uncertainty from both edges. Distinguish a bounding rectangle from filled image area, glyph ink from font size, and estimated alignment from source layout settings. Keep measurements in a sidecar when the full record would crowd the board.

## Render, inspect, and retain

Use [the annotation renderer](../scripts/render_annotation_board.py) with a reviewed note specification; the [poster annotation specification](../assets/reference-studies/simplicity-poster/annotations.json) is a concrete example. The renderer is a composition aid, not an automatic design critic or detector. Its SVG path uses Python's standard library; optional PDF output requires ReportLab and Pillow. Follow its current `--help` for arguments and the example for the supported schema. Rendering capability does not establish a validated design judgment.

```bash
python3 scripts/render_annotation_board.py \
  assets/reference-studies/simplicity-poster/annotations.json \
  --output /path/to/new-review-directory --pdf
```

Use a new output directory. The renderer writes `annotated-review.svg`, an evidence receipt, and optionally `annotated-review.pdf`; it does not overwrite a populated directory. Author note lines and routes explicitly, in board units, and keep targets/guides in source-image pixels. The SVG embeds the original image bytes; the PDF embeds its decoded image without redrawing. Check dimensions before supplying a specification: PDF output verifies them with Pillow, while the standard-library SVG path checks the optional source hash and trusts the supplied dimensions. Render the PDF or SVG to PNG using an available document renderer for the preview. Inspect any fallback font for changed fit.

Inspect the rendered board, not only the specification. Confirm that every endpoint reaches its intended feature, note text is readable, no notes clip or collide, guides match the source, and the image remains complete and undistorted. Check source links in the delivered format. If an independent reviewer is available, give them the artwork and board without an answer key, then address concrete discrepancies.

Deliver an image preview and a zoomable or editable file when supported. Retain the original source, note specification, region measurements, and cited knowledge alongside the study so later feedback can update a specific note. Record user judgments only when supplied. Keep proposed corrections and transfer lessons provisional until they have actually been tried and reviewed.

## Executed example

On 2026-12-05, the poster specification produced an SVG, a PDF, and a rendered PNG. A separate reviewer inspected the board and original; this led to moving the negative-space endpoint into a pale opening and routing refinement leaders above the small text instead of through it. This checks one authored board and its source-coordinate mapping. It does not validate automatic placement, a different layout, audience response, or the proposed poster corrections.
