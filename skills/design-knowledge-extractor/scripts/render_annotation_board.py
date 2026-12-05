#!/usr/bin/env python3
"""Compose an unchanged source image and manually positioned vector annotations.

SVG needs only Python's standard library. --pdf additionally uses ReportLab and
Pillow. Text lines and routes are authored explicitly: this is a diagram renderer,
not boundary detection, automatic layout, or a design-quality evaluator.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import html
import json
import math
import mimetypes
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("spec", type=Path)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--pdf", action="store_true")
    args = ap.parse_args()
    spec_path = args.spec.resolve()
    data = json.loads(spec_path.read_text())
    output = args.output.resolve()
    if output.exists() and any(output.iterdir()):
        raise ValueError("Use a new or empty output directory.")
    art = data["artwork"]
    source = (spec_path.parent / art["source"]).resolve()
    raw = source.read_bytes()
    source_hash = hashlib.sha256(raw).hexdigest()
    if art.get("sha256") and art["sha256"] != source_hash:
        raise ValueError("The source hash differs from the inspected artifact.")
    sw, sh = art["source_width"], art["source_height"]
    if sw <= 0 or sh <= 0 or art["width"] <= 0:
        raise ValueError("Source dimensions and display width must be positive.")
    scale = art["width"] / sw
    ah = sh * scale
    ax, ay = art["x"], art["y"]
    width, height = data["width"], data["height"]
    if ax < 0 or ay < 0 or ax + art["width"] > width or ay + ah > height:
        raise ValueError("Artwork does not fit the board.")
    for note in data["notes"]:
        x, y = note["target"]
        if not (0 <= x <= sw and 0 <= y <= sh):
            raise ValueError(f"Out-of-bounds target: {note['id']}")
        box = note["box"]
        if not (box[0] + box[2] <= ax or box[0] >= ax + art["width"] or
                box[1] + box[3] <= ay or box[1] >= ay + ah):
            raise ValueError(f"Note overlaps the artwork: {note['id']}")
        if min(box) < 0 or box[0] + box[2] > width or box[1] + box[3] > height:
            raise ValueError(f"Note does not fit the board: {note['id']}")
    output.mkdir(parents=True, exist_ok=True)
    svg = []
    esc = lambda s: html.escape(str(s), quote=True)
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}">')
    svg.append(f'<title>{esc(data["title"])}</title><desc>{esc(data["description"])}</desc>')
    svg.append('<style>text{font-family:"Liberation Sans",Arial,sans-serif}</style>')
    c = None
    if args.pdf:
        from reportlab.pdfgen import canvas
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.lib.utils import ImageReader
        from PIL import Image
        with Image.open(source) as img:
            if img.size != (sw, sh):
                raise ValueError("Declared dimensions differ from source dimensions.")
        fonts = Path("/usr/share/fonts/truetype/liberation")
        if (fonts / "LiberationSans-Regular.ttf").exists():
            pdfmetrics.registerFont(TTFont("Board", str(fonts / "LiberationSans-Regular.ttf")))
            pdfmetrics.registerFont(TTFont("BoardBold", str(fonts / "LiberationSans-Bold.ttf")))
            regular, bold = "Board", "BoardBold"
        else:
            regular, bold = "Helvetica", "Helvetica-Bold"
        c = canvas.Canvas(str(output / "annotated-review.pdf"), pagesize=(width / 2, height / 2))
        c.setTitle(data["title"])
        c.setAuthor("Design Knowledge Extractor")
        c.setSubject(data["description"])
        c.scale(0.5, 0.5)

    def color(hex_value):
        return tuple(int(hex_value[i:i+2], 16) / 255 for i in (1, 3, 5))

    def rect(x, y, w, h, fill):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')
        if c:
            c.setFillColorRGB(*color(fill))
            c.rect(x, height-y-h, w, h, stroke=0, fill=1)

    def line(points, stroke, thickness=1, dash=None):
        coords = " ".join(f"{x},{y}" for x, y in points)
        dashed = f' stroke-dasharray="{dash}"' if dash else ""
        svg.append(f'<polyline points="{coords}" fill="none" stroke="{stroke}" stroke-width="{thickness}" stroke-linejoin="round"{dashed}/>')
        if c:
            c.setStrokeColorRGB(*color(stroke))
            c.setLineWidth(thickness)
            c.setDash([float(x) for x in dash.split()] if dash else [])
            path = c.beginPath()
            path.moveTo(points[0][0], height-points[0][1])
            for x, y in points[1:]:
                path.lineTo(x, height-y)
            c.drawPath(path)
            c.setDash([])

    def text(x, y, value, size=20, weight=False, fill="#20252A", url=None):
        if url:
            svg.append(f'<a xlink:href="{esc(url)}">')
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if weight else 400}" fill="{fill}">{esc(value)}</text>')
        if url:
            svg.append('</a>')
        if c:
            c.setFillColorRGB(*color(fill))
            font = bold if weight else regular
            c.setFont(font, size)
            c.drawString(x, height-y, value)
            if url:
                tw = pdfmetrics.stringWidth(value, font, size)
                c.linkURL(url, (x, height-y-3, x+tw, height-y+size), relative=1, thickness=0)

    rect(0, 0, width, height, data.get("background", "#EAE9E5"))
    for item in data["header"]:
        text(**item)
    margin = data.get("margin", 55)
    header_rule_y = data.get("header_rule_y", 150)
    line([(margin, header_rule_y), (width-margin, header_rule_y)], "#C6C8C6", 1)
    mime = mimetypes.guess_type(source.name)[0] or "application/octet-stream"
    encoded = base64.b64encode(raw).decode()
    svg.append(f'<image id="source-artwork" x="{ax}" y="{ay}" width="{art["width"]}" height="{ah}" preserveAspectRatio="xMidYMid meet" xlink:href="data:{mime};base64,{encoded}"/>')
    if c:
        c.drawImage(ImageReader(str(source)), ax, height-ay-ah, art["width"], ah, mask="auto")

    for guide in data.get("guides", []):
        pts = [(ax+x*scale, ay+y*scale) for x, y in guide["points"]]
        line(pts, guide.get("color", "#C98D82"), 0.9, "5 5")
        if guide.get("label"):
            text(**guide["label"])

    for note in data["notes"]:
        tone = "#9B5A2C" if note["status"] == "refine" else "#334650"
        tx, ty = note["target"]
        target = (ax+tx*scale, ay+ty*scale)
        pts = [tuple(p) for p in note["route"]] + [target]
        line(pts, tone, 1.5)
        prev = pts[-2]
        angle = math.atan2(target[1]-prev[1], target[0]-prev[0])
        wing = []
        for delta in (-0.42, 0.42):
            wing.append((target[0]-9*math.cos(angle+delta), target[1]-9*math.sin(angle+delta)))
        line([wing[0], target, wing[1]], tone, 1.5)
        x, y, w, h = note["box"]
        svg.append(f'<g id="{esc(note["id"])}"><title>{esc(note["principle"])}</title><desc>{esc(note["evidence"])}</desc>')
        text(x, y+13, f'{note["number"]:02d}  {note["status"].upper()}', 13, True, tone)
        cursor = y + 45
        for title_line in note["heading"]:
            text(x, cursor, title_line, 23, True)
            cursor += 27
        cursor += 5
        for body_line in note["body"]:
            text(x, cursor, body_line, 20)
            cursor += 27
        cursor += 10
        text(x, cursor, note["reference_label"], 13, False, "#59636A", note.get("reference_url"))
        if cursor > y+h:
            raise ValueError(f'Note text exceeds declared box: {note["id"]}')
        svg.append('</g>')

    for item in data.get("extra_text", []):
        text(**item)
    footer_rule_y = data.get("footer_rule_y", height-120)
    line([(margin, footer_rule_y), (width-margin, footer_rule_y)], "#C6C8C6", 1)
    for item in data["footer"]:
        text(**item)
    svg.append('</svg>')
    (output / "annotated-review.svg").write_text("\n".join(svg))
    if c:
        c.showPage()
        c.save()
    receipt = {
        "source_sha256": source_hash,
        "source_dimensions_px": [sw, sh],
        "artwork_display_scale": scale,
        "notes": [{"id": n["id"], "source_target_px": n["target"], "evidence": n["evidence"], "principle": n["principle"], "status": n["status"]} for n in data["notes"]],
        "method": "Reviewer-authored coordinates and interpretations; original source embedded without redrawing; vector annotations separate.",
        "pdf_created": bool(c),
        "visual_review": "Required after rendering; not performed by this script.",
    }
    (output / "annotation-receipt.json").write_text(json.dumps(receipt, indent=2)+"\n")
    print(json.dumps({"output": str(output), "notes": len(data["notes"]), "pdf": bool(c), "source_sha256": source_hash}))


if __name__ == "__main__":
    main()
