# Measurement methods

Choose the method according to available evidence. Use `scripts/measure_layout.py` for actual browser geometry and `scripts/measure_screenshot.py` for reviewer-supplied regions in an existing image. Neither script produces an aesthetic score or an automatic quality judgment.

## Existing screenshot with manual regions

Use the screenshot method when the original image is available but source CSS or a browser capture is not. Inspect the image first and record selected region coordinates in its native pixels. Supply a JSON file containing regions and optional requested pairs:

```json
{
  "capture_date": null,
  "retrieved_date": "2026-12-05",
  "regions": [
    {"id":"E001","label":"headline","box":{"x":158,"y":279,"width":792,"height":112},"method":"manual-estimate","uncertainty_px":4},
    {"id":"E002","label":"supporting copy","box":{"x":160,"y":438,"width":510,"height":16},"method":"manual-estimate","uncertainty_px":4}
  ],
  "pairs": [["E001","E002"]]
}
```

Run `python3 scripts/measure_screenshot.py /path/reference.jpg --regions /path/regions.json --output /path/review/image-study`. Add `--source-url` only for a verified source. The tool requires Pillow, reads the image dimensions and hash, validates that regions fit, calculates normalized positions and requested pair relationships, and writes `measurements.json` plus a separate transparent `overlay.svg`. It never changes the original image or detects regions automatically. Both the coordinates and uncertainty come from the reviewer.

Coordinates remain **source image pixels**, not CSS pixels. Unknown CSS viewport, device scale, and capture date stay unknown. Record a crop using `cropped_by_source: true` and a note; do not interpret the visible box as the entire element. `uncertainty_px` describes the reviewer's approximate uncertainty for each edge, not a statistical confidence interval. A gap between two edges with ±4-pixel estimates is recorded with ±8-pixel uncertainty. The SVG labels the evidence and relationship IDs; JSON links them to the source and corresponding overlay anchors.

If moving the evidence files, rerun against the final source path or update the file links without changing measurements or provenance. Keep the original image with its sidecars. The tool rejects non-default EXIF orientation rather than silently rotating the source and changing its coordinate system.

## Browser capture

The browser method needs Python 3.10+, the `playwright` package, and an installed Chromium browser. It never installs dependencies, logs into a site, or changes source files.


Choose a fixed viewport and one state. Prefer `data-review-id` attributes on an owned prototype so findings remain anchored after minor edits; otherwise use explicit CSS selectors. Without explicit selection, the tool uses `data-review-id` elements if present, or a bounded set of semantic elements. It captures at most 60 visible elements by default.

```bash
python3 scripts/measure_layout.py /absolute/path/prototype.html \
  --output /absolute/path/review/desktop \
  --width 1440 --height 1000 \
  --pair '#headline' '#summary' \
  --pair '#summary' '#next-section'

python3 scripts/measure_layout.py /absolute/path/prototype.html \
  --output /absolute/path/review/mobile \
  --width 375 --height 900 \
  --selector '[data-review-id]' \
  --state 'initial page load with long title'
```

Use a new output directory for every capture. The source must already contain the intended content/state; `--state` is a label, not an instruction to perform interactions. Supply `--allow-network` only for an authorized HTTP(S) source or required remote assets. Local captures block HTTP(S) requests by default. An optional `--browser-executable` identifies an existing Chromium binary; the tool also respects Playwright's browser-location environment settings.

The tool waits for fonts/images within a bounded timeout, disables CSS animation/transition, requests reduced motion, returns to the top, and captures after two animation frames. It records timeouts and failed assets. This produces a static inspection state; it does not test motion quality or interaction sequences.

## Evidence and coordinates

- `screenshot.png`: unedited browser capture. `scale="css"` makes one output image pixel correspond to one CSS pixel even when device scale differs. The report records the requested and actual viewport, device pixel ratio, browser version, and screenshot hash.
- `measurements.json`: capture status, source, state, element IDs, selectors, border boxes, computed typography, spacing, layout, paint values, selected element states, and overflow dimensions.
- `overlay.svg`: a separate transparent diagram of measured boxes, with an anchor for each evidence ID. It does not modify the screenshot. Each element's JSON links to the screenshot and its SVG anchor.

For a viewport capture, use `viewport_box`; for `--full-page`, use `document_box`. Full-page screenshots need care with lazy assets and sticky/fixed elements. Evidence IDs are local to one capture; use the source, capture directory, and selector to relate records across viewports. Structural selectors can change after source edits.

Only explicit `--pair A B` requests produce pair measurements. Each selector must identify exactly one retained element. The report records edge deltas, signed separations, and overlap area. A nonnegative gap is identified as a shared-strip gap only when the boxes overlap on the perpendicular axis. A missing, hidden, ambiguous, out-of-frame, or capped element yields `unavailable`, never an invented measurement. A signed negative distance alone is not proof of a layout error.

Computed margins are style values; the distance between boxes is rendered geometry and can differ because of margin collapsing, transforms, grid/flex placement, and line boxes. Neither border boxes nor ratios establish optical alignment or perceptual hierarchy. Font-family declarations do not prove which font rendered every glyph. Color strings alone cannot establish contrast against photos, opacity, or layered backgrounds.

## Required visual review

Inspect the screenshot before drawing conclusions. Check crop, loading state, text clipping, overlays, long content, and viewport coverage. Connect findings to a design rule and user task; preserve deliberate exceptions. The script does not inspect shadow DOM, iframe internals, pseudo-elements, or canvas contents comprehensively, and is not an accessibility audit.

## Verification status

On 2026-12-05, the screenshot method was executed on the original 1600×1000 Linear reference image supplied from Refero, using reviewer-estimated regions. Native dimensions and the unchanged source hash were verified; requested gaps calculated to 47±8 and 135±8 image pixels. Crop metadata and unknown CSS scale were retained. An out-of-bounds region was rejected without producing a measurement report. This verifies image metadata/coordinate handling, not the correctness of a design judgment or automated boundary detection.

For the browser method, syntax, argument handling, and the missing-browser failure path were exercised. A missing browser produced `status: unavailable`, zero measurements, and no screenshot. Local Chromium was absent and its official download returned an access denial, so the successful capture path has **not** been executed in this environment. Do not describe this script as fully runtime-validated until a real desktop/mobile run and visual inspection succeed. Keep this limitation distinct from the completed measurement of reviewer-supplied image regions.

## Primary API references

- [Playwright Python screenshots](https://playwright.dev/python/docs/screenshots) — screenshot capture and full-page scope.
- [Playwright Page API](https://playwright.dev/python/docs/api/class-page) — evaluation and screenshot options, including CSS scale and animation handling.
- [MDN: getBoundingClientRect](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect) — border-box geometry relative to the viewport.
- [MDN: getComputedStyle](https://developer.mozilla.org/en-US/docs/Web/API/Window/getComputedStyle) — resolved style values and their limits.
