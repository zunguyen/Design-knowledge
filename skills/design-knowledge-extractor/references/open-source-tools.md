# Open-source tools for this workflow

Primary project pages were checked on 2026-12-05. Choose tools for a missing capability; do not install a stack merely to start a review. The selected environment may already provide an authorized equivalent.

| Tool and primary source | Workflow role | What it cannot establish | Status in this skill |
|---|---|---|---|
| [Penpot](https://github.com/penpot/penpot), MPL-2.0 | Create and inspect designs using components, tokens, grid/flex layout, and SVG/CSS/HTML-oriented artifacts | Whether the content hierarchy or composition suits the audience | Optional authoring candidate; not installed or runtime-tested here |
| [Playwright](https://github.com/microsoft/playwright), Apache-2.0 | Render a real page at fixed states and widths; capture screenshots and inspect DOM geometry | Aesthetic quality, optical alignment, or business success from geometry alone | Used by the included browser measurement script; successful capture path remains unverified because Chromium was unavailable |
| [axe-core](https://github.com/dequelabs/axe-core), MPL-2.0 | Run automated accessibility checks on an actual rendered interface | Full accessibility conformance or editorial quality; incomplete results need manual review | Optional checking candidate; not installed or executed here |

For an existing image, the included `measure_screenshot.py` needs Pillow and reviewer-selected regions; it produces linked measurements and an SVG overlay. It was executed on the three original reference images. It reads metadata and preserves the source; it neither recognizes layout automatically nor edits the raster.

Keep the workflow small: use the existing authoring tool, capture a real artifact, measure disputed relationships, apply the knowledge with independent visual review, make a concrete revision, and record the user's actual judgment. Add automated criterion checks only for the relevant requirements. A token exporter or image-difference tool may help consistency or replication; neither supplies the design reasoning missing from a weak knowledge base.
