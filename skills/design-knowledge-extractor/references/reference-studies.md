# Observed reference studies

## Evidence conditions

These studies include three public image artifacts retrieved on **2026-12-05** and two user-supplied images inspected on the same date: an architecture programme and a simplicity poster. The unchanged source image is preserved beside each record. Original capture dates, display scale, interactions, and audience outcomes are unknown; website CSS/DOM and print-production settings are unverified where applicable. Coordinates below are **native image pixels**. Regions were estimated by a reviewer; the measurement script calculated relationships from those supplied boxes. It did not detect layout boundaries or infer CSS.

Use the original image together with the linked transparent overlay. Each overlay region has the same ID as its JSON record. Uncertainty is an approximate edge estimate, not a statistical interval. These are case observations supporting scoped interpretations, not proof that every decision on the live site is successful.

## S01 — Linear: align meaningful content, then judge the frame

**Artifact:** [Refero entry](https://styles.refero.design/style/90ce5883-bb24-4466-93f7-801cd617b0d1), [original image](../assets/reference-studies/linear/source.jpg), [regions](../assets/reference-studies/linear/regions.json), [measurements](../assets/reference-studies/linear/measurements.json), [overlay](../assets/reference-studies/linear/overlay.svg). Native dimensions: 1600×1000. Region uncertainty: ±4 image px per edge. The product frame is cropped by the supplied image.

**Observed:** a large two-line headline sits above quieter supporting text and a complex product demonstration on a near-black surface. The headline's estimated left edge is x158; supporting text x160; the product frame x140; an interior product mark x161. The visible frame extends outward while the interior content follows the text anchor. The calculated headline-to-support gap is **47±8 image px**; headline-to-frame gap **135±8 image px**.

**Interpretation:** restrained supporting typography distinguishes the statement from explanation, while the demonstration carries detail. The interior alignment gives a reason to preserve the outward frame extension. A reviewer who aligns every outer rectangle would erase a meaningful relationship.

**Apply:** LAY-01, LAY-07, T01. Establish the intended anchor first; compare both the media frame and its interior content. **Check:** small supporting text and product-detail legibility at intended display size. Narrow-screen behavior remains unassessed. Do not infer attention or conversion from the screenshot.

## S02 — Intercom: shared structure can support varied imagery

**Artifact:** [Refero entry](https://styles.refero.design/style/12255b63-e506-4bc1-a4cd-d05487de32f3), [original image](../assets/reference-studies/intercom/source.jpg), [regions](../assets/reference-studies/intercom/regions.json), [measurements](../assets/reference-studies/intercom/measurements.json), [overlay](../assets/reference-studies/intercom/overlay.svg). Native dimensions: 1600×1000. Region uncertainty: ±4 image px. The lower product demonstration is cropped.

**Observed:** a large two-line statement occupies the left, while narrower explanation and two actions occupy the right. A row of six images uses varied heights and silhouettes. The estimated headline-to-support horizontal gap is **140±8 image px**; supporting text-to-actions vertical gap **19±8 image px**. Two selected adjacent image pairs have **130±8 image px** horizontal gaps despite their unequal heights. The screenshot visibly contains a filled black primary button.

**Interpretation:** the strong difference between headline and supporting roles permits an asymmetric arrangement. Repeated horizontal spacing supplies order while differing image proportions supply variation. This is a useful counterexample to forcing every image into an identical card.

**Apply:** LAY-01, LAY-02, LAY-05, EDS-01. Preserve relationships while varying image scale where the content supports it. **Check:** reflow of the separated headline/support/action groups and the meaningful role of each image. Refero's prose about black primary actions conflicts internally; the screenshot establishes this depicted state only, not a universal brand rule.

## S03 — Casa Momo: compose lettering around the subject

**Artifact:** [Awwwards-hosted source](https://assets.awwwards.com/awards/submissions/2026/10/6ace4642b9cc7142819411.png), [original image](../assets/reference-studies/casa-momo/source.png), [regions](../assets/reference-studies/casa-momo/regions.json), [measurements](../assets/reference-studies/casa-momo/measurements.json), [overlay](../assets/reference-studies/casa-momo/overlay.svg). Native dimensions: 1600×1200. Region uncertainty: ±5 image px. This is a **presentation composite**, with a framed room image over a blurred outer background. The inaccessible listing was not used to verify an award or date.

**Observed:** large cream serif lettering places CASA near the upper left and MOMO near the lower right of the room image. Description and booking action occupy the lower left; small navigation sits at the upper right. The estimated inner presentation frame is x107, y229, width1386, height744. The description-to-action gap is **23±10 image px**. The two word regions are diagonal, so the measurement correctly reports no shared-strip gap.

**Interpretation:** the image's architecture and contrasting zones give the lettering specific places to occupy. The diagonal brand arrangement creates a different distribution of emphasis from a conventional text/image split.

**Apply:** LAY-05, LAY-08, T03. Choose crop and text placement together, then retest when the image changes. **Check:** local contrast and small navigation readability against the photograph, plus narrow-screen recomposition. The presentation's outer padding is not evidence of website CSS margins. A striking hospitality image does not establish booking effectiveness.

## S04 — Architecture programme: extract the reasoning behind the composition

See the [worked reverse-engineering study](architecture-programme-study.md) for the user-supplied 724×516 reference. It connects twelve estimated regions to stable content roles, a shared alignment edge, related image/text widths, an open field beside dense content, and repeated metadata treatments. Each interpretation includes a conditional application and an exception. Sources support the principles; the screenshot supports the observed decisions. No literal replica or rendered transfer was executed.

## S05 — Simplicity poster: distinguish display overlap from reading overlap

See the [poster breakdown](simplicity-poster-study.md) for the user-supplied 735×1041 image. It studies a dominant chair-shaped subject and headline, open image areas, repeated text anchors, and different reading conditions for display and small text over the same image. Ten manual regions and six pair relationships support the review. Footer spacing and image/message fit are treated with appropriate uncertainty. No redesign or transfer was executed.

## Transfer records and remaining coverage

The studies demonstrate evidence handling and useful compositional interpretations. They do not validate the whole rule collection. The separate [evaluation record](evaluation-results.md) documents what happened when an independent reviewer applied the knowledge to original rendered cases.

MaxiBestOf listings were readable, but the selected original image could not be retrieved for visual inspection. It is not counted as an inspected study. No faithful full-site reconstruction, interaction review, user study, or production business test has been completed in this collection.
