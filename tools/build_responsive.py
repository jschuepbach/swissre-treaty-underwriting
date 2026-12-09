"""Turn the canvas-derived case study page into a responsive page.

- Inline styles of the page content move into generated classes (one stylesheet).
- Large type, section padding and big gaps become fluid (clamp).
- Multi-column grids collapse at 1024, 900 and 600 px.
- The four architecture figures keep their exact drawing and are scaled to fit.
"""
import re, sys
from collections import OrderedDict
from bs4 import BeautifulSoup

SRC, OUT = sys.argv[1], sys.argv[2]
html = open(SRC).read()
soup = BeautifulSoup(html, 'html.parser')

def parse(style):
    d = OrderedDict()
    for part in re.split(r';(?![^()]*\))', style):
        if ':' not in part: continue
        k, v = part.split(':', 1)
        d[k.strip()] = v.strip()
    return d

def css(d):
    return '; '.join(f'{k}: {v}' for k, v in d.items())

def fluid(px, lo_ratio, floor):
    lo = max(floor, round(px * lo_ratio))
    if lo >= px: return f'{px}px'
    return f'clamp({lo}px, {px / 14.4:.3f}vw, {px}px)'

def fluid_len(v, threshold=48, ratio=0.5, floor=24):
    def rep(m):
        n = int(m.group(1))
        neg = m.group(0).startswith('-')
        if n < threshold: return m.group(0)
        f = fluid(n, ratio, floor)
        return f'calc(-1 * {f})' if neg else f
    return re.sub(r'-?(\d+)px', rep, v)

classes = OrderedDict()      # style string -> class name
media = {1024: [], 900: [], 600: []}

def cls_for(d):
    key = css(d)
    if key not in classes:
        classes[key] = f'k{len(classes) + 1}'
    return classes[key]

def responsive(name, d):
    g = d.get('grid-template-columns', '')
    def add(bp, rule): media[bp].append(f'.{name}{{{rule}}}')
    if g:
        if g in ('minmax(0, 1fr) minmax(0, 1fr)', 'repeat(2, minmax(0, 1fr))', 'minmax(0, 7fr) minmax(0, 5fr)', 'minmax(0, 5fr) minmax(0, 7fr)', 'minmax(0, 1fr) auto'):
            add(900, 'grid-template-columns: minmax(0, 1fr)')
        elif g == 'repeat(3, minmax(0, 1fr))':
            add(900, 'grid-template-columns: minmax(0, 1fr); row-gap: 40px')
        elif g == 'repeat(4, minmax(0, 1fr))':
            add(900, 'grid-template-columns: repeat(2, minmax(0, 1fr))'); add(600, 'grid-template-columns: minmax(0, 1fr)')
        elif g == 'repeat(6, minmax(0, 1fr))':
            add(1024, 'grid-template-columns: repeat(3, minmax(0, 1fr))'); add(600, 'grid-template-columns: repeat(2, minmax(0, 1fr))')
        elif g == 'repeat(12, minmax(0, 1fr))':
            add(900, 'grid-template-columns: minmax(0, 1fr)')
        elif g == '2fr 2fr 1fr 4fr':
            add(1024, 'grid-template-columns: repeat(2, minmax(0, 1fr))'); add(600, 'grid-template-columns: minmax(0, 1fr)')
        elif g in ('120px minmax(0, 1fr)', '150px minmax(0, 1fr)'):
            add(600, 'grid-template-columns: minmax(0, 1fr); row-gap: 6px')
    if 'grid-column' in d and d['grid-column'].startswith('span'):
        add(900, 'grid-column: 1 / -1')
    m = re.fullmatch(r'(\d+)px', d.get('padding-left', ''))
    if m and int(m.group(1)) >= 100:
        add(600, 'padding-left: 0')
    if d.get('white-space') == 'nowrap' and d.get('font-size') in ('12px', '13px'):
        add(600, 'white-space: normal')

def convert(el):
    d = parse(el['style'])
    # page wrappers: no fixed width any more
    if d.get('width') == '1440px':
        d['width'] = '100%'; d['max-width'] = '1440px'; d['margin'] = '0 auto'
    if 'padding' in d and d['padding'] == '0 160px':
        d['padding'] = '0 clamp(20px, 11.1vw, 160px)'
    elif 'padding' in d:
        d['padding'] = fluid_len(d['padding'], 56, .55, 24)
    for k in ('margin',):
        if k in d and re.search(r'-\d{2,}px', d[k]):
            d[k] = fluid_len(d[k], 40, 0, 0).replace('clamp(0px,', 'clamp(0px,')
    for k in ('gap', 'column-gap', 'row-gap'):
        if k in d: d[k] = fluid_len(d[k], 48, .5, 20)
    if 'font-size' in d:
        m = re.fullmatch(r'(\d+)px', d['font-size'])
        if m:
            n = int(m.group(1))
            if n >= 80: d['font-size'] = fluid(n, .35, 36)
            elif n >= 40: d['font-size'] = fluid(n, .5, 32)
            elif n >= 28: d['font-size'] = fluid(n, .78, 22)
    name = cls_for(d)
    responsive(name, d)
    el['class'] = (el.get('class') or []) + [name]
    del el['style']

# semantic hooks for the three decisions
h = soup.find('h2', string=lambda t: t and 'Three decisions that keep' in t)
if h is not None:
    sec = h.find_parent('section')
    grid = [d for d in sec.find_all('div', recursive=False) if 'repeat(3' in d.get('style', '')][0]
    grid['class'] = ['dec-grid']
    for it in grid.find_all('div', recursive=False): it['class'] = ['dec-item']

for view in soup.select('.view'):
    for el in view.find_all(style=True):
        if el.find_parent('svg') is not None or el.name in ('svg', 'path', 'circle', 'rect', 'line', 'g', 'text', 'tspan', 'ellipse', 'polygon', 'polyline', 'defs', 'linearGradient', 'radialGradient', 'stop', 'filter', 'feGaussianBlur'):
            continue
        if view.get('id') == 'view-architect' and (el.name == 'figure' or el.find_parent('figure') is not None):
            continue
        convert(el)

# architecture figures: fixed drawing width, scaled to fit their column
for fig in soup.select('#view-architect figure'):
    if fig.find_parent('figure') is not None: continue
    wrap = soup.new_tag('div', attrs={'class': 'fig-fit'})
    fig.wrap(wrap)
    fig['style'] = (fig.get('style', '') + '; width: 1120px').lstrip('; ')

# stylesheet
LBCSS = '.zoomable{cursor:zoom-in}\n.zoom-wrap{display:block;position:relative}\n.zoom-wrap::after,.fig-fit::after{content:"";position:absolute;top:12px;right:12px;width:32px;height:32px;border-radius:12px;background:rgba(242,240,235,.92) url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'16\' height=\'16\' viewBox=\'0 0 24 24\' fill=\'none\' stroke=\'%231C1B19\' stroke-width=\'2\' stroke-linecap=\'round\' stroke-linejoin=\'round\'%3E%3Cpath d=\'M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7\'/%3E%3C/svg%3E") center/16px no-repeat;box-shadow:0 1px 2px rgba(0,0,0,.12);opacity:0;transition:opacity .2s;pointer-events:none}\n.zoom-wrap:hover::after,.fig-fit:hover::after{opacity:1}\n@media (hover:none){.zoom-wrap::after,.fig-fit::after{opacity:.9}}\n.fig-fit{position:relative;cursor:zoom-in}\n.lb{position:fixed;inset:0;z-index:100;background:rgba(18,17,16,.88);display:flex;align-items:center;justify-content:center;padding:clamp(12px,4vw,56px);opacity:0;pointer-events:none;transition:opacity .25s cubic-bezier(.45,0,.2,1)}\n.lb.open{opacity:1;pointer-events:auto}\n.lb-stage{max-width:100%;max-height:100%;overflow:auto;border-radius:12px;-webkit-overflow-scrolling:touch}\n.lb-stage img{display:block;max-width:min(1800px,calc(100vw - 2 * clamp(12px,4vw,56px)));max-height:calc(100vh - 2 * clamp(12px,4vw,56px));width:auto;height:auto;border-radius:12px;background:#FFFFFF}\n.lb-stage video{display:block;max-width:min(1800px,calc(100vw - 2 * clamp(12px,4vw,56px)));max-height:calc(100vh - 2 * clamp(12px,4vw,56px));width:auto;height:auto;border-radius:12px;background:#FFFFFF;cursor:pointer}\n.lb-stage figure{margin:0;transform-origin:0 0}\n.lb-close{position:fixed;top:16px;right:16px;width:40px;height:40px;border-radius:12px;border:0;background:#F2F0EB;color:#1C1B19;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;z-index:101}\nbody.lb-lock{overflow:hidden}\n'
style = soup.find('style')
base = style.string
base = base.replace('.stage{display:flex;justify-content:center;overflow-x:hidden}', '.stage{overflow-x:clip}')
base = base.replace('.canvas{width:1440px;zoom:var(--z)}', '.canvas{width:100%}')
base += '\n' + LBCSS + '\nhtml{-webkit-text-size-adjust:100%;text-size-adjust:100%}\n.fig-fit{width:100%;overflow:hidden}\n.fig-fit>figure{transform-origin:0 0}\nimg{max-width:100%}\n.ghost,a[href^="mailto:"]{white-space:nowrap}\nspan:has(>.ghost){flex-wrap:wrap}\n'
gen = ['/* generated from the design boards */']
gen += [f'.{n}{{{k}}}' for k, n in classes.items()]
for bp in (1024, 900, 600):
    if media[bp]:
        gen.append(f'@media (max-width:{bp}px){{' + ''.join(media[bp]) + '}')
gen.append('@media (max-width:1100px){.dec-grid{grid-template-columns:minmax(0,1fr);row-gap:48px}.dec-item{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:32px;align-items:center}}')
gen.append('@media (max-width:600px){.dec-item{display:flex;flex-direction:column;gap:8px}}')
style.string = base + '\n' + '\n'.join(gen) + '\n'

# script: replace the global zoom with figure fitting
for sc in soup.find_all('script'):
    if sc.string and 'function fit()' in sc.string:
        sc.string = sc.string.replace(
            "function fit(){ root.style.setProperty('--z', Math.min(1, window.innerWidth/1440)); }",
            "function fit(){ [].forEach.call(document.querySelectorAll('.fig-fit'), function(w){ var f=w.firstElementChild; if(!f) return; if(!w.clientWidth) return; var z=Math.min(1, w.clientWidth/1120); f.style.zoom=\'\'; f.style.transform=\'scale(\'+z+\')\'; w.style.height=(f.offsetHeight*z)+\'px\'; }); }")
        # a view that was hidden has no width yet: fit its drawings once it is shown
        sc.string = sc.string.replace("hide.hidden=true; show.hidden=false;", "hide.hidden=true; show.hidden=false; fit();")
        sc.string = sc.string.replace("place();\n    if(push)", "place(); fit();\n    if(push)")

lbs = soup.new_tag('script'); lbs.string = '\n(function(){\n  var lb=document.createElement(\'div\'); lb.className=\'lb\'; lb.setAttribute(\'role\',\'dialog\'); lb.setAttribute(\'aria-modal\',\'true\'); lb.setAttribute(\'aria-label\',\'Enlarged view\');\n  lb.innerHTML=\'<button class="lb-close" type="button" aria-label="Close"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button><div class="lb-stage"></div>\';\n  document.body.appendChild(lb);\n  var stage=lb.querySelector(\'.lb-stage\'), last=null;\n  function close(){ lb.classList.remove(\'open\'); document.body.classList.remove(\'lb-lock\'); setTimeout(function(){ if(!lb.classList.contains(\'open\')) stage.innerHTML=\'\'; },260); if(last) last.focus && last.focus(); }\n  function open(node, src){ last=document.activeElement; stage.innerHTML=\'\'; stage.appendChild(node); lb.classList.add(\'open\'); document.body.classList.add(\'lb-lock\'); lb.querySelector(\'.lb-close\').focus();\n    if(src && src.tagName===\'FIGURE\'){ var pad=parseFloat(getComputedStyle(lb).paddingLeft)||24; var h=src.offsetHeight; var z=Math.max(Math.min((innerWidth-2*pad)/1120,(innerHeight-2*pad)/h), innerWidth<700 ? 0.55 : 0.3); var box=document.createElement(\'div\'); box.style.cssText=\'position:relative;width:\'+(1120*z)+\'px;height:\'+(h*z)+\'px\'; stage.insertBefore(box,node); box.appendChild(node); node.style.cssText+=\';position:absolute;left:0;top:0;transform:scale(\'+z+\')\'; } }\n  lb.addEventListener(\'click\', function(e){ if(e.target===lb || e.target.closest(\'.lb-close\')) close(); });\n  document.addEventListener(\'keydown\', function(e){ if(e.key===\'Escape\' && lb.classList.contains(\'open\')) close(); });\n  function arm(){\n    [].forEach.call(document.querySelectorAll(\'.view img\'), function(img){\n      if(img.dataset.zoom) return; var w=img.getBoundingClientRect().width; if(!w && img.closest(\'[hidden]\')) return; if(w && w<160) return; if(img.closest(\'.lb\')) return;\n      img.dataset.zoom=\'1\'; img.classList.add(\'zoomable\'); img.setAttribute(\'tabindex\',\'0\'); img.setAttribute(\'role\',\'button\'); img.setAttribute(\'aria-label\',(img.alt||\'Image\')+\' (enlarge)\');\n      if(getComputedStyle(img).display===\'block\' && !img.parentNode.classList.contains(\'zoom-wrap\')){ var w2=document.createElement(\'span\'); w2.className=\'zoom-wrap\'; img.parentNode.insertBefore(w2,img); w2.appendChild(img); }\n      var go=function(){ var c=new Image(); c.src=img.currentSrc||img.src; c.alt=img.alt; open(c); };\n      img.addEventListener(\'click\', go); img.addEventListener(\'keydown\', function(e){ if(e.key===\'Enter\'||e.key===\' \'){ e.preventDefault(); go(); } });\n    });\n    [].forEach.call(document.querySelectorAll("video.loop"), function(v){\n      if(v.dataset.zoom) return; if(!v.getBoundingClientRect().width && v.closest("[hidden]")) return;\n      v.dataset.zoom="1"; v.classList.add("zoomable"); v.setAttribute("tabindex","0"); v.setAttribute("role","button"); v.setAttribute("aria-label",(v.dataset.label||"Demo")+" (enlarge)");\n      var go=function(){ var c=document.createElement("video"); c.src=v.currentSrc||v.src; c.poster=v.poster; c.muted=true; c.loop=true; c.playsInline=true; c.setAttribute("playsinline",""); c.setAttribute("aria-label",(v.dataset.label||"Demo")+" (click to pause or play)");\n        c.addEventListener("click", function(e){ e.stopPropagation(); if(c.paused){ c.play(); } else { c.pause(); } });\n        open(c); if(!v.userPaused){ var p=c.play(); if(p&&p.catch) p.catch(function(){}); } };\n      v.addEventListener("click", go); v.addEventListener("keydown", function(e){ if(e.key==="Enter"||e.key===" "){ e.preventDefault(); go(); } });\n    });\n    [].forEach.call(document.querySelectorAll(\'.fig-fit\'), function(w){\n      if(w.dataset.zoom) return; w.dataset.zoom=\'1\'; w.setAttribute(\'tabindex\',\'0\'); w.setAttribute(\'role\',\'button\'); w.setAttribute(\'aria-label\',\'Enlarge drawing\');\n      var go=function(){ var f=w.firstElementChild; var c=f.cloneNode(true); c.style.zoom=\'\'; c.style.transform=\'\'; c.querySelectorAll(\'[id]\').forEach(function(n){ n.removeAttribute(\'id\'); }); open(c, f); };\n      w.addEventListener(\'click\', go); w.addEventListener(\'keydown\', function(e){ if(e.key===\'Enter\'||e.key===\' \'){ e.preventDefault(); go(); } });\n    });\n  }\n  if(document.readyState===\'complete\') arm(); else window.addEventListener(\'load\', arm);\n  [].forEach.call(document.querySelectorAll(\'.seg button\'), function(b){ b.addEventListener(\'click\', function(){ setTimeout(arm, 50); }); });\n})();\n'
soup.body.append(lbs)
open(OUT, 'w').write(str(soup))
print('classes', len(classes), {k: len(v) for k, v in media.items()})
