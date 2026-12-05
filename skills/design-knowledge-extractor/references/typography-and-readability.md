# Typography, readability, and contrast

## Contents

- T01: Establish roles before choosing sizes
- T02: Tune measure, leading, and size together
- T03: Judge the rendered font, including spacing and fallbacks
- T04: Compose line breaks without depending on one string
- T05: Preserve legibility while reducing emphasis
- T06: Reflow the hierarchy at narrow widths and enlarged text
- T07: Allow users to override text spacing
- T08: Give color a defined informational role

## How to use this knowledge

Primary guidance was checked on 2026-12-05. The generation actions, diagnostic questions, and short scenarios below are proposed applications of that guidance. Scenarios illustrate decisions; they are not tested outcomes or evidence from named websites. Record the actual artifact and result when using a rule.

Distinguish **craft heuristics** from **accessibility requirements**. A type scale, preferred reading measure, or fashionable font weight is not universally correct. Identify the project's conformance target when reporting WCAG findings; an individual criterion check does not establish whole-site conformance. Use the cited W3C criteria for the exact requirement and exceptions.

For each finding, retain the text role, content, selector/region, viewport, font actually rendered, declared size/weight/line height/tracking, block width, observed wrapping, and background. A CSS declaration alone does not establish which font painted the text or whether a line is readable. State unavailable evidence instead of guessing.

## T01 — Establish roles before choosing sizes

**Scope/type:** Craft heuristic for reading pages, marketing compositions, and product interfaces. **Rationale:** a reader needs to distinguish structure from content; typographic variation should communicate those roles. Carbon demonstrates separate productive and expressive type sets, with styles combining several properties and selected according to layout context. Its distinction is a useful model, not a requirement to adopt IBM's values. [Source: Carbon typography](https://www.carbondesignsystem.com/building-blocks/foundations/typography/overview).

**Generate:** Identify the page statement, section headings, body, labels, and supporting information. Assign a small, repeatable set of styles to those roles. Establish distinctions using size, weight, placement, and spacing together. Test important content in context before expanding the scale; do not choose a fixed heading/body ratio merely because a reference used it.

**Review:** Compare equally ranked headings across sections and differently ranked text within each section. Flag a mismatch when, for example, a decorative label dominates the task heading or several nearly identical styles imply distinctions that the content does not contain. Explain the competing elements and the effect on the stated task.

**Exception:** Equal-priority metrics may intentionally share emphasis. An editorial opener can make typography an image, while a form needs more compact distinctions.

**Illustrative comparison:** Strong: review instructions, section titles, and field labels have distinct jobs. Weak: every label is a display headline. Intentional exception: one oversized section number establishes a publication's chapter identity.

## T02 — Tune measure, leading, and size together

**Scope/type:** Craft heuristic primarily for sustained reading; adapt to script, font, and content. **Rationale:** line length and line spacing jointly affect how a block can be followed. USWDS suggests 45–90 characters for most text lines and approximately 66 for long passages, while allowing departures for short content. It treats line height as part of text density rather than an independent decoration. These are useful starting points, not pass/fail limits for every paragraph. [Source: USWDS typography](https://designsystem.digital.gov/components/typography/).

**Generate:** Set a comfortable reading size in the chosen font; constrain the text column independently of the outer page grid. Adjust leading with the actual measure and paragraph length. Give display headings their own treatment rather than copying body leading. Preserve enough vertical space for the actual glyphs and accents.

**Review:** Inspect several ordinary lines, not only the shortest line or a heading. Look for difficult returns across very wide prose, colliding lines, a block so loose that lines feel unrelated, or repeated single-word lines. Record size, line height, width, and actual content before proposing a correction.

**Justified paragraphs:** Inspect uneven word spacing instead of treating justification itself as a defect. [Butterick's Practical Typography](https://practicaltypography.com/justified-text.html) explains the spacing adjustment, recommends hyphenation, and distinguishes professional page composition from simpler text engines. Compare a ragged-right setting or refine the justified composition. In the [Simplicity poster study](simplicity-poster-study.md), expanded gaps are visible; the source alignment settings are unknown.

**Exception:** Captions, navigation, poetry, and short labels do not share the requirements of long prose. WCAG 1.4.8's 80-character/40-CJK mechanism belongs to **Level AAA**, not a general AA maximum; it concerns available presentation adjustment rather than forcing those authored defaults. [Source: SC 1.4.8](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html).

**Illustrative comparison:** Strong: an article has a readable text column beside its wider image. Weak: its body inherits the full desktop hero width. Intentional exception: a short single-line caption spans the image.

## T03 — Judge the rendered font, including spacing and fallbacks

**Scope/type:** Craft heuristic whenever typefaces, weights, or environments change. **Rationale:** nominal size alone is an incomplete comparison. Lowercase proportions differ between fonts, and a fallback can change apparent size and fit. [Source: MDN font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-size-adjust). Optical sizing, when supported by the font, can also alter glyph construction for different sizes. [Source: MDN font-optical-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-optical-sizing).

**Generate:** Choose typography using representative headings, paragraphs, numbers, punctuation, and the actual languages required. Check the font at its intended size and weight. Inspect both loaded and fallback states. Adjust tracking at the role level only after seeing its effect; negative letter spacing reduces inter-character space and can crowd forms, while positive spacing separates them. [Source: MDN letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing).

**Review:** Look for ambiguous characters, disappearing fine strokes, crowded letter combinations, accented glyphs touching adjacent lines, changed line counts after font loading, and a numeric value that appears weaker than its label. Distinguish a font-loading failure from an intentional art direction. Inspect actual glyphs before blaming the token scale.

**Exception:** A delicate display face may work at a large size but require a sturdier companion for small controls. Script-specific joining behavior can make tracking unsuitable.

**Illustrative comparison:** Strong: a chosen face remains clear in a compact performance table. Weak: a thin headline style is reused for every 12px label. Intentional exception: a large expressive title uses a fine stroke while body text stays robust.

## T04 — Compose line breaks without depending on one string

**Scope/type:** Craft and robustness heuristic for headlines, labels, cards, and localized text. **Rationale:** translation changes both string length and glyph geometry; short source strings can be especially fragile inside restricted containers. Flexible layout is safer than fitting one sentence tightly into a graphic. [Source: W3C Internationalization, text size in translation](https://www.w3.org/International/articles/article-text-size.en.html).

**Generate:** Test realistic short and long content, including Vietnamese accents where relevant. Choose a width and wrapping strategy that preserve phrase meaning. Use deliberate hard breaks only for controlled content whose target sizes are checked. CSS wrapping controls such as balanced heading lines may help, but browser support and the actual text still need inspection. [Source: MDN text-wrap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap).

**Review:** Look for stranded words that weaken a title, broken names, clipped labels, control overlap, a heading pushed to many lines, or a supporting paragraph visually larger than the statement it explains. Inspect multiple widths around the point where wrapping changes, rather than only one wide and one narrow screenshot. Identify whether changing the copy, measure, size, or arrangement best addresses the problem.

**Exception:** Poetry and deliberate typographic compositions can depend on fixed line breaks. Truncation may be appropriate for repeated records when full content remains discoverable; it is a poor substitute for displaying essential instructions.

**Illustrative comparison:** Strong: a longer review-cycle name wraps without hiding its status. Weak: the name is reduced to tiny text to maintain one line. Intentional exception: an ellipsized table entry opens an accessible detail view.

## T05 — Preserve legibility while reducing emphasis

**Scope/type:** WCAG criterion check plus a separate craft judgment. SC 1.4.3 **AA** requires text/background contrast of at least **4.5:1**, or **3:1 for large text**. Large means at least 18pt regular or 14pt bold, or equivalent size for the relevant script. Exceptions include text in inactive controls, purely decorative/incidental text as defined by the criterion, and logos. Ordinary helper text is not exempt merely because it is secondary. [Source: SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

**Generate:** Use the project's semantic text roles. Reduce emphasis through a combination of weight, size, position, and spacing while retaining required contrast. Evaluate over the actual background; transparency, imagery, and gradients can make the effective pairing differ from two isolated palette swatches.

**Review:** Record the foreground, background or sampled region, size, weight, state, ratio, and relevant exception. Do not round an insufficient ratio up to a passing value. If a background cannot be resolved reliably, mark the result for manual inspection. After checking contrast, inspect whether the intended hierarchy still reads; passing contrast alone does not establish hierarchy.

**Exception:** An inactive control can be outside this criterion, but do not extend that exemption to nearby explanatory text or an active control made visually quiet.

**Illustrative comparison:** Strong: quiet metadata stays legible. Weak: light gray helper text disappears into a cream surface. Intentional exception: decorative background lettering carries no information.

## T06 — Reflow the hierarchy at narrow widths and enlarged text

**Scope/type:** Responsive craft plus specific WCAG checks. SC 1.4.4 **AA** covers text enlargement up to **200%** without losing content or functionality, except captions and images of text. [Source: SC 1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html). SC 1.4.10 **AA** requires vertical-scrolling content to work at a width equivalent to **320 CSS px** without two-dimensional scrolling or information/function loss; horizontal-scrolling content uses an equivalent height of 256 CSS px. Necessary two-dimensional content has exceptions. [Source: SC 1.4.10](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html).

**Generate:** Preserve reading priority while allowing columns, alignment, and display sizes to change. Stack supporting information in an intelligible order. Let containers grow with text; do not retain desktop heights by clipping content or indiscriminately shrinking every style.

**Review:** Test the actual rendered page at relevant narrow widths and with a supported text-resizing mechanism. Check labels, menus, actions, headings, and their relationships. A screenshot at 320px is evidence for that viewport, not proof that a 200% resize test was run. Record the settings separately.

**Failure signals:** Horizontal prose scrolling, hidden instructions, overlapping labels, inaccessible actions, or a formerly secondary heading becoming visually dominant after reflow.

**Exception:** A data table may require two-dimensional layout; that does not exempt the surrounding form or automatically exempt text within every cell.

**Illustrative comparison:** Strong: desktop columns become ordered reading groups. Weak: a three-column layout squeezes each word into a narrow strip. Intentional exception: a properly contained comparison table retains horizontal scrolling.

## T07 — Allow users to override text spacing

**Scope/type:** SC 1.4.12 **AA**, for supported markup properties. It checks that content and functionality survive these user settings together: line height at least **1.5×** font size, paragraph spacing at least **2×**, letter spacing at least **0.12×**, and word spacing at least **0.16×**, without changing other style properties. These are **override-test values, not mandatory authored defaults**. Languages/scripts that do not use a property apply the relevant subset. [Source: SC 1.4.12](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html).

**Generate:** Use content-driven heights and layouts that can accommodate text growth. Avoid clipping that silently removes labels or instructions. Keep a compact default if it suits the task, while allowing the required adaptation.

**Review:** Apply the actual override settings and inspect the resulting render. Check text inside buttons, badges, tabs, alerts, inputs, and navigation as well as paragraphs. Record any content loss, overlap that hides information, or inaccessible action, including the affected element and capture.

**Exception:** A language-specific spacing property can be inapplicable; inconvenience to an authored composition is not itself an exception.

**Illustrative comparison:** Strong: a compact control grows to contain an expanded label. Weak: a fixed-height clipped label loses its final line. Intentional exception: the untouched default retains tighter leading while the override remains usable.

## T08 — Give color a defined informational role

**Scope/type:** Craft heuristic plus SC 1.4.1 **Level A**. Color must not be the only visual means of conveying information or indicating required action. Use additional visible distinctions appropriate to the content. [Source: SC 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html).

**Generate:** Define what accent, status, link, and secondary text colors mean before applying them. Pair states with labels, icons, patterns, or other discernible cues. Decide whether visual intensity should announce an action, a warning, or a subject in the composition. This is a proposed craft decision, not a universal limit of one accent per page.

**Review:** Enumerate prominent uses of color and the meanings they imply. Check whether a warning, selection, and decorative accent are unnecessarily competing. Inspect whether the meaning survives losing the hue distinction. A grayscale preview can expose questions but does not replace testing color requirements or understanding the content. Keep aesthetic competition separate from a criterion failure.

**Exception:** An artwork may legitimately use many saturated colors; a categorical chart may require several equally important hues. Preserve its subject and add appropriate non-color identification instead of forcing a monochrome palette.

**Illustrative comparison:** Strong: a review status says “Needs changes” alongside its color. Weak: three unlabeled colored dots represent different outcomes. Intentional exception: a vivid editorial image is surrounded by quiet interface elements without changing the image itself.

## Reporting a finding

Write the evidence, rule ID, diagnosis, and proposed correction together. For example: “T04: at this viewport the cycle name is clipped after two lines; expanding the container preserves the full title and keeps the status adjacent.” Follow with the actual screenshot/selector and capture conditions. Distinguish this observed loss from a preference such as making a headline more dramatic.

Do not infer a failed business outcome, reader performance improvement, or original designer intention from these checks. Preserve a successful exception when it serves the brief and survives the relevant requirements. New compositions still need rendered inspection and, where the claim concerns people completing a task, suitable user evidence.
