#!/usr/bin/env python3
"""Capture a rendered page and bounded, source-linked layout measurements.

Requires Python 3.10+, Playwright, and an installed Chromium browser.
It produces evidence, not an aesthetic score. See references/measurement-method.md.
"""

import argparse
from datetime import datetime, timezone
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import struct
import sys
from urllib.parse import urlparse


DEFAULT_SELECTOR = (
    "h1,h2,h3,p,blockquote,figure,img,button,a[href],"
    "[role=button],main,section,nav,header,footer,label,input,select,textarea"
)

MEASURE = r"""({selectors, pairs, maxElements, fullPage}) => {
  const round = n => Math.round(n * 1000) / 1000;
  const rect = r => ({x: round(r.x), y: round(r.y), width: round(r.width),
      height: round(r.height), top: round(r.top), right: round(r.right),
      bottom: round(r.bottom), left: round(r.left)});
  const visible = el => {
    const s = getComputedStyle(el), r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && s.display !== 'none' &&
      s.visibility !== 'hidden' && s.visibility !== 'collapse' && Number(s.opacity) > 0;
  };
  const inViewport = r => r.right > 0 && r.bottom > 0 && r.left < innerWidth && r.top < innerHeight;
  const selectorFor = el => {
    if (el.hasAttribute('data-review-id')) {
      const v = '[data-review-id=' + JSON.stringify(el.getAttribute('data-review-id')) + ']';
      if (document.querySelectorAll(v).length === 1) return {value:v,kind:'data-review-id'};
    }
    if (el.id) {
      const v = '#' + CSS.escape(el.id);
      if (document.querySelectorAll(v).length === 1) return {value:v,kind:'id'};
    }
    const path=[];
    while (el && el.nodeType === 1) {
      let part=el.tagName.toLowerCase();
      const parent=el.parentElement;
      if (parent) {
        const same=[...parent.children].filter(n=>n.tagName===el.tagName);
        if (same.length > 1) part+=':nth-of-type('+(same.indexOf(el)+1)+')';
      }
      path.unshift(part);
      const candidate=path.join(' > ');
      if (document.querySelectorAll(candidate).length===1) return {value:candidate,kind:'structural-path'};
      el=parent;
    }
    return {value:path.join(' > '),kind:'structural-path'};
  };
  const warnings=[], candidates=[], seen=new Set();
  const add = selector => {
    let matches;
    try { matches=document.querySelectorAll(selector); }
    catch (e) { warnings.push('Invalid selector: '+selector); return; }
    for (const el of matches) {
      if (!seen.has(el)) {seen.add(el);candidates.push(el);}
    }
  };
  // Explicit pairs receive priority, so their anchors are retained in bounded output.
  for (const pair of pairs) for (const selector of pair) add(selector);
  for (const selector of selectors) add(selector);
  const retained=candidates.filter(el=>visible(el) && (fullPage || inViewport(el.getBoundingClientRect())));
  const truncated=retained.length > maxElements;
  if (truncated) warnings.push('Element limit reached; choose narrower selectors or raise --max-elements.');
  const selected=retained.slice(0,maxElements), elementMap=new Map();
  const elements=selected.map((el,i)=>{
    const s=getComputedStyle(el), r=el.getBoundingClientRect();
    const id='E'+String(i+1).padStart(3,'0');
    elementMap.set(el,id);
    const anchor=selectorFor(el);
    return {
      evidence_id:id, selector:anchor.value, selector_kind:anchor.kind,
      tag:el.tagName.toLowerCase(), role:el.getAttribute('role'),
      text:(el.innerText || el.getAttribute('alt') || '').replace(/\s+/g,' ').trim().slice(0,180),
      method:'getBoundingClientRect + getComputedStyle', unit:'CSS px',
      viewport_box:rect(r), document_box:rect({x:r.x+scrollX,y:r.y+scrollY,
        width:r.width,height:r.height,top:r.top+scrollY,right:r.right+scrollX,
        bottom:r.bottom+scrollY,left:r.left+scrollX}),
      in_viewport:inViewport(r),
      typography:{font_family:s.fontFamily,font_size:s.fontSize,font_weight:s.fontWeight,
        font_style:s.fontStyle,line_height:s.lineHeight,letter_spacing:s.letterSpacing,
        text_align:s.textAlign,text_transform:s.textTransform,white_space:s.whiteSpace,
        overflow_wrap:s.overflowWrap,word_break:s.wordBreak},
      spacing:{margin_top:s.marginTop,margin_right:s.marginRight,margin_bottom:s.marginBottom,
        margin_left:s.marginLeft,padding_top:s.paddingTop,padding_right:s.paddingRight,
        padding_bottom:s.paddingBottom,padding_left:s.paddingLeft,row_gap:s.rowGap,column_gap:s.columnGap},
      layout:{display:s.display,position:s.position,box_sizing:s.boxSizing,overflow_x:s.overflowX,
        overflow_y:s.overflowY,grid_template_columns:s.gridTemplateColumns,
        grid_template_rows:s.gridTemplateRows,flex_direction:s.flexDirection,
        align_items:s.alignItems,justify_content:s.justifyContent,transform:s.transform},
      paint:{color:s.color,background_color:s.backgroundColor,opacity:s.opacity,
        border_top_width:s.borderTopWidth,border_right_width:s.borderRightWidth,
        border_bottom_width:s.borderBottomWidth,border_left_width:s.borderLeftWidth,
        border_color:s.borderColor,border_radius:s.borderRadius,box_shadow:s.boxShadow},
      state:{focused:el===document.activeElement,disabled:('disabled' in el)?el.disabled:null,
        aria_expanded:el.getAttribute('aria-expanded'),aria_selected:el.getAttribute('aria-selected')},
      overflow:{scroll_width:el.scrollWidth,client_width:el.clientWidth,
        scroll_height:el.scrollHeight,client_height:el.clientHeight},
      image:el instanceof HTMLImageElement ? {complete:el.complete,natural_width:el.naturalWidth,
        natural_height:el.naturalHeight,object_fit:s.objectFit,object_position:s.objectPosition}:null
    };
  });
  const relationships=pairs.map((pair,i)=>{
    const base={evidence_id:'R'+String(i+1).padStart(3,'0'),requested_selectors:pair,
      method:'requested pair: differences between rendered border boxes',unit:'CSS px'};
    let a,b;
    try {
      const aa=document.querySelectorAll(pair[0]),bb=document.querySelectorAll(pair[1]);
      if (aa.length!==1 || bb.length!==1) return {...base,status:'unavailable',reason:'Each pair selector must match exactly one element.'};
      [a,b]=[aa[0],bb[0]];
    } catch(e) {return {...base,status:'unavailable',reason:'Invalid selector.'};}
    if (!elementMap.has(a)||!elementMap.has(b)) return {...base,status:'unavailable',reason:'Pair element hidden, outside captured viewport, or omitted by element cap.'};
    const x=a.getBoundingClientRect(),y=b.getBoundingClientRect();
    const horizontalOverlap=Math.max(0,Math.min(x.right,y.right)-Math.max(x.left,y.left));
    const verticalOverlap=Math.max(0,Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top));
    let stripGap=null;
    if (horizontalOverlap>0 && y.top>=x.bottom) stripGap={axis:'vertical',from:'a.bottom',to:'b.top',value:round(y.top-x.bottom)};
    else if (verticalOverlap>0 && y.left>=x.right) stripGap={axis:'horizontal',from:'a.right',to:'b.left',value:round(y.left-x.right)};
    return {...base,status:'measured',elements:[elementMap.get(a),elementMap.get(b)],
      left_edge_delta:round(y.left-x.left),top_edge_delta:round(y.top-x.top),
      signed_vertical_gap_b_after_a:round(y.top-x.bottom),
      signed_horizontal_gap_b_after_a:round(y.left-x.right),
      overlap_area_css_px_squared:round(horizontalOverlap*verticalOverlap),
      gap_in_shared_strip:stripGap,
      interpretation:'Geometry only; no semantic grouping, perceptual balance, or quality inferred.'};
  });
  return {elements,relationships,warnings,truncated,candidate_count:retained.length,
    page:{title:document.title,url:location.href,viewport:{width:innerWidth,height:innerHeight},
      document:{width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight},
      scroll:{x:scrollX,y:scrollY},device_pixel_ratio:devicePixelRatio,
      ready_state:document.readyState,font_status:document.fonts?document.fonts.status:'unavailable'}};
}"""


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Local HTML path, file URL, or explicitly authorized HTTP(S) URL")
    parser.add_argument("--output", required=True, type=Path, help="New output directory; existing reports are not overwritten")
    parser.add_argument("--width", type=int, default=1440)
    parser.add_argument("--height", type=int, default=1000)
    parser.add_argument("--dpr", type=float, default=1)
    parser.add_argument("--state", default="initial page load", help="Human-readable state label, not proof of interaction coverage")
    parser.add_argument("--selector", action="append", help="CSS selector to inspect; repeat to select multiple sets")
    parser.add_argument("--pair", nargs=2, action="append", default=[], metavar=("A", "B"), help="Measure the two uniquely selected border boxes")
    parser.add_argument("--max-elements", type=int, default=60)
    parser.add_argument("--full-page", action="store_true")
    parser.add_argument("--allow-network", action="store_true", help="Allow network only for the explicitly requested source and its assets")
    parser.add_argument("--browser-executable", help="Optional installed Chromium executable path")
    parser.add_argument("--color-scheme", choices=["light", "dark", "no-preference"], default="light")
    parser.add_argument("--timeout-ms", type=int, default=15000)
    return parser.parse_args()


def write_overlay(data, path):
    """Write a separate, transparent measurement diagram; never modify the screenshot."""
    width, height = data["screenshot"]["width"], data["screenshot"]["height"]
    boxes = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             '<title>Measured element border boxes; coordinates in CSS pixels</title>']
    for element in data["elements"]:
        box = element["document_box" if data["capture"]["full_page"] else "viewport_box"]
        label = escape(element["evidence_id"])
        x,y,w,h=(box[k] for k in ("x","y","width","height"))
        boxes.append(f'<g id="{label}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#b54735" stroke-width="1"/>')
        boxes.append(f'<text x="{max(0,x)+3}" y="{max(0,y)+12}" font-family="sans-serif" font-size="11" fill="#b54735">{label}</text></g>')
    boxes.append('</svg>')
    path.write_text('\n'.join(boxes), encoding='utf-8')


def main():
    args=arguments()
    if min(args.width,args.height,args.max_elements,args.timeout_ms)<=0 or args.dpr<=0:
        raise SystemExit('Dimensions, device scale, timeout, and element limit must be positive.')
    output=args.output.expanduser().resolve()
    if any((output/name).exists() for name in ('measurements.json','screenshot.png','overlay.svg')):
        raise SystemExit('Output already contains capture artifacts. Choose a new directory.')
    output.mkdir(parents=True,exist_ok=True)
    source=args.source
    parsed=urlparse(source)
    local_path=None
    if not parsed.scheme:
        local_path=Path(source).expanduser().resolve(strict=True)
        source=local_path.as_uri()
    elif parsed.scheme not in ('file','http','https'):
        raise SystemExit('Only local paths and file/HTTP(S) URLs are accepted.')
    if parsed.scheme in ('http','https') and not args.allow_network:
        raise SystemExit('Remote source requires --allow-network and prior authorization for this URL.')
    report={
        'schema_version':1,'status':'unavailable','captured_at':datetime.now(timezone.utc).isoformat(),
        'source':source,'source_file_sha256':sha256(local_path.read_bytes()).hexdigest() if local_path else None,
        'capture':{'requested_viewport':{'width':args.width,'height':args.height},'requested_dpr':args.dpr,
          'full_page':args.full_page,'state_label':args.state,'color_scheme':args.color_scheme,
          'reduced_motion':'reduce','animations':'disabled','screenshot_scale':'css',
          'network_allowed':args.allow_network,'interaction_steps':[]},
        'elements':[],'relationships':[],'warnings':[],
        'limits':[
          'Border-box geometry is measured; optical alignment, hierarchy, and quality require visual review.',
          'Computed font-family lists are CSS declarations, not proof of which font rendered every glyph.',
          'Only this capture and initial state are observed; no interaction or accessibility audit is implied.',
          'Shadow DOM, iframe contents, pseudo-elements, canvas internals, and obscured text are not fully inspected.',
          'Color values alone do not establish contrast against layered images or translucent surfaces.',
          'The SVG is a separate diagram; the screenshot remains unedited.'
        ]}
    try:
        from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
        with sync_playwright() as p:
            launch={'headless':True}
            if args.browser_executable:
                launch['executable_path']=args.browser_executable
            browser=p.chromium.launch(**launch)
            report['browser']={'engine':'chromium','version':browser.version}
            context=browser.new_context(viewport={'width':args.width,'height':args.height},
                device_scale_factor=args.dpr,reduced_motion='reduce',color_scheme=args.color_scheme,
                locale='en-US',timezone_id='UTC')
            if not args.allow_network:
                context.route('**/*',lambda route: route.abort() if urlparse(route.request.url).scheme in ('http','https') else route.continue_())
            page=context.new_page()
            page.set_default_timeout(args.timeout_ms)
            page.on('requestfailed',lambda request: report['warnings'].append('Request failed: '+request.url[:250]+'; '+str(request.failure)))
            try:
                page.goto(source,wait_until='load',timeout=args.timeout_ms)
            except PlaywrightTimeout:
                report['warnings'].append('Load timed out; capture may be incomplete.')
            page.add_style_tag(content='*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}html{scroll-behavior:auto!important}')
            readiness=page.evaluate("""async timeout => {
              const fontReady=document.fonts?document.fonts.ready.then(()=>true):Promise.resolve(false);
              const ready=Promise.all([fontReady,...[...document.images].map(i=>i.complete?Promise.resolve(true):new Promise(resolve=>{i.addEventListener('load',()=>resolve(true),{once:true});i.addEventListener('error',()=>resolve(false),{once:true})}))]);
              const loaded=await Promise.race([ready,new Promise(resolve=>setTimeout(()=>resolve(null),timeout))]);
              return {timed_out:loaded===null,fonts:document.fonts?document.fonts.status:'unavailable',
                images:[...document.images].map(i=>({src:i.currentSrc||i.src,complete:i.complete,width:i.naturalWidth,height:i.naturalHeight}))};
            }""",args.timeout_ms)
            report['readiness']=readiness
            if readiness['timed_out']:
                report['warnings'].append('Fonts/images readiness timed out.')
            if any(not i['complete'] or i['width']==0 for i in readiness['images']):
                report['warnings'].append('One or more images unavailable or not decoded.')
            page.evaluate('scrollTo(0,0)')
            page.evaluate('() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))')
            selectors=args.selector or (["[data-review-id]"] if page.locator('[data-review-id]').count() else [DEFAULT_SELECTOR])
            report['capture']['selectors']=selectors
            measured=page.evaluate(MEASURE,{'selectors':selectors,'pairs':args.pair,'maxElements':args.max_elements,'fullPage':args.full_page})
            report['warnings'].extend(measured.pop('warnings'))
            report.update(measured)
            screenshot_path=output/'screenshot.png'
            page.screenshot(path=str(screenshot_path),full_page=args.full_page,animations='disabled',caret='hide',scale='css')
            raw=screenshot_path.read_bytes()
            width,height=struct.unpack('>II',raw[16:24])
            report['screenshot']={'file':'screenshot.png','width':width,'height':height,'unit':'CSS px',
                'sha256':sha256(raw).hexdigest(),'coordinate_origin':'document' if args.full_page else 'viewport'}
            for element in report['elements']:
                element['artifact_links']={'screenshot':'screenshot.png',
                    'overlay':'overlay.svg#'+element['evidence_id']}
            for relationship in report['relationships']:
                relationship['artifact_links']=['overlay.svg#'+eid for eid in relationship.get('elements',[])]
            report['status']='partial' if report['warnings'] else 'captured'
            if not report['elements']:
                report['warnings'].append('No visible elements matched the selection in the captured area.')
                report['status']='partial'
            write_overlay(report,output/'overlay.svg')
            context.close()
            browser.close()
    except Exception as exc:
        report['status']='unavailable'
        report['error']=str(exc)
    (output/'measurements.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':report['status'],'output':str(output),'elements':len(report['elements']),
                      'relationships':len(report['relationships']),'warnings':len(report['warnings'])}))
    if report['status']=='unavailable':
        print(report.get('error','Capture unavailable'),file=sys.stderr)
        return 1
    return 0


if __name__=='__main__':
    sys.exit(main())
