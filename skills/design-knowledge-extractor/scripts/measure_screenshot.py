#!/usr/bin/env python3
"""Measure supplied regions in an existing screenshot without modifying its pixels.

Coordinates come from a reviewer, not image recognition. Requires Pillow for
reading image metadata. Outputs measurements.json and a separate overlay.svg.
"""

import argparse
from datetime import datetime, timezone
from hashlib import sha256
from html import escape
import json
import math
import os
from pathlib import Path
import re
import sys


def number(value, field):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(field+' must be a finite number.')
    return value


def build_report(image_path, supplied, source_url):
    from PIL import Image
    raw=image_path.read_bytes()
    with Image.open(image_path) as image:
        width,height=image.size
        image_format=image.format
        orientation=image.getexif().get(274,1)
    if orientation!=1:
        raise ValueError('Image has non-default EXIF orientation. Supply an image with known displayed pixel coordinates; this tool does not rotate images.')
    regions=[]
    by_id={}
    for region in supplied.get('regions',[]):
        eid=region.get('id','')
        if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]*',eid) or eid in by_id:
            raise ValueError('Region IDs must be unique, nonempty simple identifiers.')
        box=region['box']
        x,y,w,h=(number(box[k],eid+'.'+k) for k in ('x','y','width','height'))
        if min(x,y)<0 or min(w,h)<=0 or x+w>width or y+h>height:
            raise ValueError(eid+' lies outside the source image or has non-positive dimensions.')
        method=region.get('method')
        if method not in ('manual-estimate','user-provided-coordinates'):
            raise ValueError(eid+' must state manual-estimate or user-provided-coordinates.')
        uncertainty=region.get('uncertainty_px')
        if uncertainty is not None and number(uncertainty,eid+'.uncertainty_px')<0:
            raise ValueError('Uncertainty cannot be negative.')
        record={
            'evidence_id':eid,'label':region.get('label',eid),'method':method,
            'unit':'source image px','coordinate_origin':'top-left of original image',
            'box':{'x':x,'y':y,'width':w,'height':h,'left':x,'top':y,'right':x+w,'bottom':y+h},
            'edge_uncertainty_px':uncertainty,
            'normalized':{'x_percent':round(x/width*100,1),'y_percent':round(y/height*100,1),
                'width_percent':round(w/width*100,1),'height_percent':round(h/height*100,1)},
            'notes':region.get('notes',''),'cropped_by_source':bool(region.get('cropped_by_source',False)),
            'artifact_links':{'source_image':image_path.name,'overlay':'overlay.svg#'+eid}
        }
        regions.append(record)
        by_id[eid]=record
    if not regions:
        raise ValueError('Supply at least one region; this tool does not detect regions automatically.')
    relationships=[]
    for i,pair in enumerate(supplied.get('pairs',[]),1):
        if len(pair)!=2 or any(e not in by_id for e in pair):
            raise ValueError('Each pair must reference two IDs in this same source image.')
        a,b=(by_id[e] for e in pair)
        aa,bb=a['box'],b['box']
        x_overlap=max(0,min(aa['right'],bb['right'])-max(aa['left'],bb['left']))
        y_overlap=max(0,min(aa['bottom'],bb['bottom'])-max(aa['top'],bb['top']))
        gap=None
        if x_overlap>0 and bb['top']>=aa['bottom']:
            gap={'axis':'vertical','from':'a.bottom','to':'b.top','value':bb['top']-aa['bottom']}
        elif y_overlap>0 and bb['left']>=aa['right']:
            gap={'axis':'horizontal','from':'a.right','to':'b.left','value':bb['left']-aa['right']}
        uncertainty=None if a['edge_uncertainty_px'] is None or b['edge_uncertainty_px'] is None else a['edge_uncertainty_px']+b['edge_uncertainty_px']
        relationships.append({'evidence_id':'R'+str(i).zfill(3),'elements':pair,
            'method':'calculated from reviewer-supplied region edges','unit':'source image px',
            'left_edge_delta':bb['left']-aa['left'],'signed_vertical_gap_b_after_a':bb['top']-aa['bottom'],
            'overlap_area_image_px_squared':x_overlap*y_overlap,'gap_in_shared_strip':gap,
            'edge_difference_uncertainty_px':uncertainty,
            'interpretation':'Estimated geometry, not CSS values, semantic grouping, or perceptual quality.',
            'artifact_links':['overlay.svg#'+e for e in pair]})
    return {'schema_version':1,'status':'measured-from-supplied-regions',
        'recorded_at':datetime.now(timezone.utc).isoformat(),
        'source':{'file':str(image_path),'url':source_url,'sha256':sha256(raw).hexdigest(),
            'width':width,'height':height,'format':image_format,'exif_orientation':orientation,
            'capture_date':supplied.get('capture_date'),'retrieved_date':supplied.get('retrieved_date'),
            'css_viewport':None,'device_scale_factor':None,
            'representation':supplied.get('representation','source screenshot'),
            'notes':supplied.get('source_notes','')},
        'regions':regions,'relationships':relationships,
        'limits':['Regions were supplied by a reviewer; boundaries were not detected automatically.',
          'Image pixels must not be treated as CSS pixels without a verified scale.',
          'Normalized positions refer to this image, including its crop, not the full original page.',
          'Uncertainty is a reviewer estimate per edge, not a statistical confidence interval.',
          'The original image is read only. The SVG is a separate annotation diagram.']}


def overlay(report):
    width,height=report['source']['width'],report['source']['height']
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<title>Reviewer-estimated regions in original image pixels</title>',
        '<desc>Transparent annotation diagram. Keep with the original, unmodified source image and measurements JSON.</desc>']
    by_id={r['evidence_id']:r for r in report['regions']}
    for region in report['regions']:
        r=region['box']; eid=region['evidence_id']; label=escape(eid+' '+region['label'])
        parts.append(f'<g id="{eid}"><rect x="{r["x"]}" y="{r["y"]}" width="{r["width"]}" height="{r["height"]}" fill="none" stroke="#b54735" stroke-width="2"/>')
        label_y=max(15,r['y']-6)
        parts.append(f'<text x="{r["x"]+3}" y="{label_y}" font-family="sans-serif" font-size="14" fill="#b54735">{label}</text></g>')
    for relation in report['relationships']:
        gap=relation['gap_in_shared_strip']
        if not gap: continue
        a,b=(by_id[e]['box'] for e in relation['elements'])
        rid=relation['evidence_id']; value=gap['value']; error=relation['edge_difference_uncertainty_px']
        label=f'{rid}: {value:g} image px'+(f' ±{error:g}' if error is not None else ' (uncertainty unspecified)')
        if gap['axis']=='vertical':
            x=max(a['left'],b['left'])+12; y1=a['bottom']; y2=b['top']
            line=f'<path d="M{x-5} {y1}H{x+5} M{x} {y1}V{y2} M{x-5} {y2}H{x+5}"/>'
            tx,ty=x+10,(y1+y2)/2+5
        else:
            y=max(a['top'],b['top'])+12;x1=a['right'];x2=b['left']
            line=f'<path d="M{x1} {y-5}V{y+5} M{x1} {y}H{x2} M{x2} {y-5}V{y+5}"/>'
            tx,ty=x1+5,y+20
        parts.append(f'<g id="{rid}" stroke="#386f87" stroke-width="1.5" fill="none">{line}</g>')
        parts.append(f'<text x="{tx}" y="{ty}" font-family="sans-serif" font-size="13" fill="#386f87">{escape(label)}</text>')
    parts.append('</svg>')
    return '\n'.join(parts)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image',type=Path)
    parser.add_argument('--regions',required=True,type=Path,help='JSON with regions, optional pairs and source dates')
    parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--source-url',help='Verified original source URL, if known')
    args=parser.parse_args()
    image=args.image.expanduser().resolve(strict=True)
    output=args.output.expanduser().resolve()
    if any((output/name).exists() for name in ('measurements.json','overlay.svg')):
        raise SystemExit('Choose a new output directory; existing records are not overwritten.')
    try:
        supplied=json.loads(args.regions.read_text(encoding='utf-8'))
        report=build_report(image,supplied,args.source_url)
    except Exception as exc:
        print(str(exc),file=sys.stderr)
        return 1
    output.mkdir(parents=True,exist_ok=True)
    report['source']['relative_path']=os.path.relpath(image,output)
    report['source']['file']=report['source']['relative_path']
    for region in report['regions']:
        region['artifact_links']['source_image']=report['source']['relative_path']
    (output/'measurements.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    (output/'overlay.svg').write_text(overlay(report),encoding='utf-8')
    print(json.dumps({'status':report['status'],'regions':len(report['regions']),
        'relationships':len(report['relationships']),'image_dimensions':[report['source']['width'],report['source']['height']],
        'output':str(output)}))
    return 0


if __name__=='__main__':
    sys.exit(main())
