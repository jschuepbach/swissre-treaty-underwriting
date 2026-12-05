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
style = soup.find('style')
base = style.string
base = base.replace('.stage{display:flex;justify-content:center;overflow-x:hidden}', '.stage{overflow-x:clip}')
base = base.replace('.canvas{width:1440px;zoom:var(--z)}', '.canvas{width:100%}')
base += '\n.fig-fit{width:100%;overflow:hidden}\n.fig-fit>figure{transform-origin:0 0}\nimg{max-width:100%}\n.ghost,a[href^="mailto:"]{white-space:nowrap}\nspan:has(>.ghost){flex-wrap:wrap}\n'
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
            "function fit(){ [].forEach.call(document.querySelectorAll('.fig-fit'), function(w){ var f=w.firstElementChild; if(!f) return; var z=Math.min(1, w.clientWidth/1120); f.style.zoom=z; }); }")
        sc.string = sc.string.replace("place();\n    if(push)", "place(); fit();\n    if(push)")

open(OUT, 'w').write(str(soup))
print('classes', len(classes), {k: len(v) for k, v in media.items()})
