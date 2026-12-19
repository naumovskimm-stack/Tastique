import os
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
import os, json
P = HERE + 'design/'

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Pinyon+Script&display=swap">'
BASECSS = 'body{margin:0}\na{color:#8E2F23}a:hover{color:#6B2219}\ninput::placeholder,textarea::placeholder{color:#7A644A}\n'

def head(title, css=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
{BASECSS}{css}</style>
</helmet>
'''

ROOT = '<div style="width: 390px; height: 844px; box-sizing: border-box; background: #F1E6CC; box-shadow: inset 0 0 90px rgba(120,80,30,0.28); font-family: \'EB Garamond\', Georgia, serif; color: #3A2716; display: flex; flex-direction: column; position: relative; overflow: hidden">\n'

def overlay(bottom=10):
    return f'''  <div aria-hidden="true" style="position: absolute; left: 10px; right: 10px; top: 10px; bottom: {bottom}px; border: 1px solid #A8865A; outline: 1px solid #A8865A; outline-offset: -5px; border-radius: 3px; pointer-events: none; z-index: 5"></div>
  <svg aria-hidden="true" width="390" height="844" style="position: absolute; left: 0; top: 0; pointer-events: none; opacity: 0.4; mix-blend-mode: multiply; z-index: 5"><filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" stitchTiles="stitch"></feTurbulence><feColorMatrix values="0 0 0 0 0.45 0 0 0 0 0.32 0 0 0 0 0.16 0 0 0 0.32 0"></feColorMatrix></filter><rect width="390" height="844" filter="url(#paper)"></rect></svg>
'''

def tail(script, props='{"$preview":{"width":390,"height":844}}'):
    return f'''</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{script}
</script>
</body>
</html>
'''

ORN = '<svg width="150" height="14" viewBox="0 0 150 14" aria-hidden="true" style="display: block"><path d="M0 7h56M94 7h56" stroke="#A8813F" stroke-width="1"></path><path d="M75 1.5c-7 0-11 5.5-17 5.5 6 0 10 5.5 17 5.5s11-5.5 17-5.5c-6 0-10-5.5-17-5.5z" fill="none" stroke="#A8813F" stroke-width="1"></path><circle cx="75" cy="7" r="1.8" fill="#A8813F"></circle></svg>'

ICON = {
 'book': '<path d="M4 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4zM20 4h-6a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h6z"></path>',
 'cart': '<path d="M3 5h2l2 11h11l2-8H6.5"></path><circle cx="9" cy="20" r="1.3"></circle><circle cx="17" cy="20" r="1.3"></circle>',
 'jar': '<path d="M7 3h10v3H7zM6 6h12v13a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2zM9 12h6"></path>',
}
def nav(active):
    out = '  <nav style="position: absolute; left: 0; right: 0; bottom: 0; height: 76px; background: #4A3220; border-top: 3px double #A8813F; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); z-index: 6">\n'
    for key, label, href in [('book','Recipes','Main.dc.html'),('cart','Market list','Shopping.dc.html'),('jar','Pantry','Pantry.dc.html')]:
        on = href == active
        col = '#F6E2B0' if on else '#D7C3A0'
        under = 'border-bottom: 1px solid #F6E2B0; padding-bottom: 1px' if on else ''
        out += f'    <a href="{href}" style="display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 3px; text-decoration: none; color: {col}; font-family: \'Playfair Display\', serif; font-style: italic; font-size: 14px; font-weight: {600 if on else 400}">\n      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[key]}</svg><span style="{under}">{label}</span></a>\n'
    return out + '  </nav>\n'

BACK = lambda href, label='Back': f'<a href="{href}" aria-label="{label}" style="width: 44px; height: 44px; display: flex; align-items: center; justify-content: center; color: #3A2716"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"></path></svg></a>'
H1 = 'margin: 0; font-family: \'Playfair Display\', serif; font-weight: 700; color: #3A2716; letter-spacing: 0.2px'
SC = 'font-size: 13px; font-variant: small-caps; letter-spacing: 1.6px; text-transform: lowercase; color: #8E2F23; font-weight: 600'
CARD = 'background: #F8F0DC; border: 1px solid #C9AE84; border-radius: 6px; box-shadow: 2px 3px 8px rgba(90,60,25,0.12)'
BTN = 'flex-shrink: 0; height: 52px; border-radius: 6px; background: #8E2F23; color: #FBF1DC; border: 0; display: flex; align-items: center; justify-content: center; text-decoration: none; font-family: \'Playfair Display\', serif; font-size: 17px; font-weight: 600; box-shadow: inset 0 0 0 3px #8E2F23, inset 0 0 0 4px #D9A98F; cursor: pointer'
BTN2 = 'flex-shrink: 0; height: 52px; border-radius: 6px; background: transparent; color: #3A2716; border: 1px solid #8A6A45; display: flex; align-items: center; justify-content: center; text-decoration: none; font-family: \'Playfair Display\', serif; font-size: 16px; font-weight: 600; cursor: pointer'

def dish(kind_expr, w, h):
    return f'<div style="width: {w}px; height: {h}px"><dc-import name="Dish" kind="{kind_expr}" hint-size="{w}px,{h}px"></dc-import></div>'


import re
FILTERS = ('<defs>'
 '<filter id="rbWash" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB">'
 '<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4" result="t"></feTurbulence>'
 '<feDisplacementMap in="SourceGraphic" in2="t" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"></feDisplacementMap>'
 '<feGaussianBlur in="d" stdDeviation="0.8" result="b"></feGaussianBlur>'
 '<feTurbulence type="fractalNoise" baseFrequency="0.5" numOctaves="3" seed="11" result="g"></feTurbulence>'
 '<feColorMatrix in="g" type="saturate" values="0" result="gs"></feColorMatrix>'
 '<feComponentTransfer in="gs" result="gm"><feFuncR type="linear" slope="0.32" intercept="0.76"></feFuncR><feFuncG type="linear" slope="0.32" intercept="0.76"></feFuncG><feFuncB type="linear" slope="0.32" intercept="0.76"></feFuncB><feFuncA type="linear" slope="0" intercept="1"></feFuncA></feComponentTransfer>'
 '<feBlend in="b" in2="gm" mode="multiply" result="m"></feBlend>'
 '<feComposite in="m" in2="b" operator="in"></feComposite></filter>'
 '<filter id="rbSketch" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.08" numOctaves="2" seed="7" result="t"></feTurbulence><feDisplacementMap in="SourceGraphic" in2="t" scale="2.6" xChannelSelector="R" yChannelSelector="G"></feDisplacementMap></filter>'
 '<filter id="rbBloom" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="3" seed="2" result="t"></feTurbulence><feDisplacementMap in="SourceGraphic" in2="t" scale="26" xChannelSelector="R" yChannelSelector="G" result="d"></feDisplacementMap><feGaussianBlur in="d" stdDeviation="4"></feGaussianBlur></filter>'
 '</defs>')

def _wash(svg):
    def edge(m):
        w = float(m.group(1))
        return f'stroke="#5B3A1E" stroke-opacity="0.32" stroke-width="{w*1.8:.1f}"'
    svg = re.sub(r'stroke="#4A3523" stroke-width="([\d.]+)"', edge, svg)
    return svg.replace('stroke="#4A3523"', 'stroke="#5B3A1E" stroke-opacity="0.32"')

def _lines(svg):
    svg = re.sub(r'fill="[^"]*"', 'fill="none"', svg)
    svg = re.sub(r'stroke="(?!#4A3523)[^"]*"', 'stroke="none"', svg)
    svg = re.sub(r'stroke-width="[\d.]+"', 'stroke-width="0.8"', svg)
    return svg.replace('stroke="#4A3523"', 'stroke="#4A3523" stroke-opacity="0.55"')

def paint(svg, bloom=None, cx=100, cy=90, rx=90, ry=60):
    out = ''
    if bloom:
        out += (f'<g filter="url(#rbBloom)" opacity="0.4"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{bloom}"></ellipse>'
                f'<ellipse cx="{cx+rx*0.55:.0f}" cy="{cy-ry*0.5:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.3:.0f}" fill="{bloom}" opacity="0.7"></ellipse></g>')
    return out + f'<g filter="url(#rbWash)">{_wash(svg)}</g><g filter="url(#rbSketch)">{_lines(svg)}</g>'

files = {}

# ---------------- Dish ----------------
INK = 'stroke="#4A3523" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"'
def plate(cx=100, cy=112, rx=88, ry=34):
    return f'<ellipse cx="{cx+3}" cy="{cy+8}" rx="{rx}" ry="{ry}" fill="#6B4A2A" opacity="0.16"></ellipse><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#EFE4CB" {INK}></ellipse><ellipse cx="{cx}" cy="{cy-3}" rx="{rx-20}" ry="{ry-9}" fill="#F8F1E1" stroke="#4A3523" stroke-width="0.9" opacity="0.9"></ellipse><path d="M{cx-rx+10} {cy+6} q{rx-10} {ry-2} {2*rx-20} 0" fill="none" stroke="#4A3523" stroke-width="0.6" opacity="0.5"></path>'

pan = ''
for i in range(4):
    y = 104 - i * 11
    pan += f'<path d="M44 {y} A56 16 0 0 0 156 {y} v7 A56 16 0 0 1 44 {y+7} z" fill="#BF8238" {INK}></path><ellipse cx="100" cy="{y}" rx="56" ry="16" fill="#DDA75C" {INK}></ellipse>'
PANCAKES = plate() + pan + '<path d="M70 66 q30 10 58 0 q2 12 -6 22 q-2 -10 -10 -12 q-6 14 -12 2 q-8 8 -14 -2 q-10 4 -16 -10z" fill="#A45A1C" opacity="0.75" ' + INK.replace('1.6','0.8') + '></path><rect x="90" y="52" width="22" height="13" rx="3" fill="#F6E39A" ' + INK + ' transform="rotate(-8 101 58)"></rect><circle cx="62" cy="122" r="5" fill="#3E3F6B" ' + INK.replace('1.6','1') + '></circle><circle cx="72" cy="128" r="5" fill="#4B4C7A" ' + INK.replace('1.6','1') + '></circle><circle cx="140" cy="124" r="5" fill="#3E3F6B" ' + INK.replace('1.6','1') + '></circle><path d="M150 118 q8 -6 14 -2 q-6 6 -14 2z" fill="#6E8A3E" ' + INK.replace('1.6','0.9') + '></path>'

SHAK = '<ellipse cx="98" cy="104" rx="76" ry="38" fill="#6B4A2A" opacity="0.16"></ellipse><path d="M160 84 l34 -10 q5 -1 6 4 q1 5 -4 6 l-32 12z" fill="#3A2E2A" ' + INK + '></path><ellipse cx="94" cy="92" rx="72" ry="40" fill="#2F2724" ' + INK + '></ellipse><ellipse cx="94" cy="89" rx="62" ry="32" fill="#B8432E" stroke="#4A3523" stroke-width="1"></ellipse><path d="M48 92 q10 -10 22 -4 M110 112 q14 -2 22 -12 M60 104 q8 4 16 0" fill="none" stroke="#D86A45" stroke-width="3" stroke-linecap="round" opacity="0.8"></path>'
for (x, y) in [(70, 80), (112, 76), (96, 104)]:
    SHAK += f'<path d="M{x-17} {y} q2 -12 17 -12 q16 0 18 11 q1 12 -18 13 q-18 0 -17 -12z" fill="#FBF6EA" stroke="#4A3523" stroke-width="1"></path><circle cx="{x+1}" cy="{y}" r="7" fill="#E9A62A" stroke="#4A3523" stroke-width="1"></circle><circle cx="{x-1}" cy="{y-2}" r="2" fill="#F7D37A"></circle>'
SHAK += ''.join(f'<path d="M{x} {y} q4 -5 8 -1 q-4 5 -8 1z" fill="#5E7F31" stroke="#3D4F22" stroke-width="0.6"></path>' for (x, y) in [(52, 86), (132, 90), (84, 64), (124, 104), (64, 108), (142, 78)])

BOWL = '<ellipse cx="103" cy="140" rx="64" ry="12" fill="#6B4A2A" opacity="0.18"></ellipse><path d="M30 80 Q32 142 100 142 Q168 142 170 80 Z" fill="#6F8FA3" ' + INK + '></path><path d="M44 104 q56 26 112 0" fill="none" stroke="#F2EAD6" stroke-width="2" opacity="0.7"></path><path d="M52 116 q48 20 96 0" fill="none" stroke="#F2EAD6" stroke-width="1.2" opacity="0.6"></path><ellipse cx="100" cy="80" rx="70" ry="16" fill="#EFE4CB" ' + INK + '></ellipse><path d="M36 80 q10 -22 40 -18 q10 -8 28 -6 q34 -2 58 22 q-60 14 -126 2z" fill="#F7F1E2" ' + INK.replace('1.6','1') + '></path>'
for (x, y, r) in [(70, 64, -15), (86, 60, 10), (100, 66, -5), (78, 72, 20)]:
    BOWL += f'<rect x="{x-11}" y="{y-4}" width="22" height="8" rx="4" fill="#A9642E" stroke="#4A3523" stroke-width="1" transform="rotate({r} {x} {y})"></rect>'
for (x, y) in [(124, 66), (140, 72), (130, 78)]:
    BOWL += f'<circle cx="{x}" cy="{y}" r="7" fill="#9DBE6A" stroke="#4A3523" stroke-width="1"></circle><circle cx="{x}" cy="{y}" r="4" fill="#D8E8B0"></circle>'
BOWL += '<path d="M64 58 q14 6 24 0 q12 -6 22 4" fill="none" stroke="#FBF8F0" stroke-width="3" stroke-linecap="round"></path><path d="M108 74 l8 -6 M112 62 l6 4" stroke="#5E7F31" stroke-width="2" stroke-linecap="round"></path>'

PASTA = plate() + '<ellipse cx="100" cy="100" rx="52" ry="22" fill="#F1DFB2" stroke="#4A3523" stroke-width="0.8"></ellipse>'
for i, d in enumerate(['M62 102 q20 -26 50 -12 q24 12 -4 22 q-26 8 -34 -8', 'M70 96 q26 -14 48 2 q14 12 -10 16', 'M78 108 q-6 -20 22 -22 q30 -2 30 14', 'M66 92 q30 -12 56 4', 'M86 114 q20 6 40 -8']):
    PASTA += f'<path d="{d}" fill="none" stroke="#4A3523" stroke-width="6" stroke-linecap="round" opacity="0.9"></path><path d="{d}" fill="none" stroke="#E9C66C" stroke-width="4.2" stroke-linecap="round"></path>'
for (x, y) in [(76, 86), (118, 92), (100, 110), (132, 104)]:
    PASTA += f'<path d="M{x-8} {y} q0 -10 8 -10 q8 0 8 10z" fill="#A78463" stroke="#4A3523" stroke-width="1"></path><rect x="{x-3}" y="{y}" width="6" height="6" fill="#D9C2A0" stroke="#4A3523" stroke-width="1"></rect>'
PASTA += ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#5E7F31"></circle>' for (x, y) in [(90, 92), (108, 86), (84, 104), (122, 112), (112, 100), (96, 116)])
PASTA += '<path d="M106 76 q6 -4 10 0 M100 80 q4 -6 2 -10" fill="none" stroke="#B8A890" stroke-width="1" opacity="0.7"></path>'

SALMON = plate(100, 112, 92, 34) + '<path d="M50 100 q4 -24 48 -22 q40 2 52 18 q-4 18 -50 18 q-46 0 -50 -14z" fill="#E28C6C" ' + INK + '></path>' + ''.join(f'<path d="M{x} 84 q6 14 0 28" fill="none" stroke="#F6C1A6" stroke-width="2"></path>' for x in [70, 86, 102, 118, 132]) + '<path d="M52 100 q48 10 96 -2" fill="none" stroke="#B4583D" stroke-width="1"></path>'
for (x, y) in [(150, 118), (136, 128), (160, 106)]:
    SALMON += f'<ellipse cx="{x}" cy="{y}" rx="12" ry="9" fill="#E2BE63" stroke="#4A3523" stroke-width="1.2"></ellipse><path d="M{x-5} {y-3} q4 -3 8 0" fill="none" stroke="#F6E2A6" stroke-width="1.6"></path>'
SALMON += '<path d="M40 122 l26 -2 q-8 14 -26 2z" fill="#EFD24A" ' + INK.replace('1.6','1.2') + '></path><path d="M46 121 l14 -1" stroke="#F8EBA0" stroke-width="1"></path><path d="M78 74 q10 -14 24 -16 M84 70 l-4 -6 M90 66 l-2 -7 M96 62 l1 -7" fill="none" stroke="#4F6E2C" stroke-width="1.6" stroke-linecap="round"></path>'

BREAD = '<ellipse cx="102" cy="136" rx="86" ry="12" fill="#6B4A2A" opacity="0.18"></ellipse><rect x="16" y="104" width="160" height="26" rx="6" fill="#B88A55" ' + INK + '></rect><path d="M176 112 h16 q6 0 6 6 q0 6 -6 6 h-16" fill="#B88A55" ' + INK + '></path><path d="M24 116 h140 M30 122 h120" stroke="#8C6237" stroke-width="0.8"></path><path d="M30 104 q-2 -46 52 -48 q54 2 52 48z" fill="#A9682F" ' + INK + '></path><path d="M44 78 q36 -22 76 0" fill="none" stroke="#D9A45A" stroke-width="5" stroke-linecap="round"></path><path d="M44 78 q36 -22 76 0" fill="none" stroke="#4A3523" stroke-width="0.8"></path><path d="M40 92 q4 -6 10 -2 M112 94 q6 -6 12 -2" stroke="#7A4A20" stroke-width="1" fill="none"></path><rect x="136" y="62" width="20" height="44" rx="5" fill="#E9C98A" stroke="#7A4A20" stroke-width="3" transform="rotate(12 146 84)"></rect><rect x="154" y="66" width="18" height="40" rx="5" fill="#EBCE92" stroke="#7A4A20" stroke-width="3" transform="rotate(20 163 86)"></rect><circle cx="144" cy="80" r="1.4" fill="#7A4A20"></circle><circle cx="148" cy="92" r="1.4" fill="#7A4A20"></circle><path d="M28 56 q20 22 58 18 q-4 8 -18 10 q-28 2 -42 -24z" fill="#EFD068" ' + INK.replace('1.6','1.3') + '></path><path d="M28 56 l-4 -6" stroke="#4A3523" stroke-width="2" stroke-linecap="round"></path>'

KINDS_RAW = {'pancakes': PANCAKES, 'shakshuka': SHAK, 'bowl': BOWL, 'pasta': PASTA, 'salmon': SALMON, 'bread': BREAD}
KINDS = {'pancakes': paint(PANCAKES, '#E9B866'), 'shakshuka': paint(SHAK, '#D9785A'), 'bowl': paint(BOWL, '#9DB8C6'), 'pasta': paint(PASTA, '#C9B27A'), 'salmon': paint(SALMON, '#E7A486'), 'bread': paint(BREAD, '#D8B46A')}
dish_body = ''
for k, svg in KINDS.items():
    dish_body += f'''  <sc-if value="{{{{ is_{k} }}}}" hint-placeholder-val="{{{{ false }}}}">
    <svg viewBox="0 0 200 160" width="100%" height="100%" preserveAspectRatio="xMidYMid meet" role="img" aria-label="{k} illustration">{svg}</svg>
  </sc-if>
'''
files['Dish.dc.html'] = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Dish illustration</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; position: relative">
  <svg width="0" height="0" aria-hidden="true" style="position: absolute">{FILTERS}</svg>
{dish_body}</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"kind":{{"editor":"enum","options":["pancakes","shakshuka","bowl","pasta","salmon","bread"],"default":"pancakes"}},"$preview":{{"width":240,"height":192}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    const k = this.props.kind ?? 'pancakes';
    return {{ is_pancakes: k === 'pancakes', is_shakshuka: k === 'shakshuka', is_bowl: k === 'bowl', is_pasta: k === 'pasta', is_salmon: k === 'salmon', is_bread: k === 'bread' }};
  }}
}}
</script>
</body>
</html>
'''

RECIPES_JS = r"""[
      { title: 'Fluffy buttermilk pancakes', cat: 'Breakfast', kind: 'pancakes', time: '25 min', src: 'Instagram', tags: ['Quick', 'Vegetarian'], ing: 'flour sugar kefir buttermilk eggs butter', canMake: true },
      { title: 'Shakshuka', cat: 'Breakfast', kind: 'shakshuka', time: '30 min', src: 'TikTok', tags: ['One pan', 'Vegetarian'], ing: 'eggs tomatoes pepper onion', canMake: true },
      { title: 'Chicken shawarma bowl', cat: 'Lunch', kind: 'bowl', time: '40 min', src: 'YouTube', tags: ['High protein'], ing: 'chicken rice yogurt garlic cucumber', canMake: false },
      { title: 'Creamy mushroom pasta', cat: 'Dinner', kind: 'pasta', time: '30 min', src: 'a food blog', tags: ['Quick', 'Vegetarian'], ing: 'pasta mushrooms cream garlic parmesan', canMake: false },
      { title: 'Oven salmon with potatoes', cat: 'Dinner', kind: 'salmon', time: '45 min', src: 'Facebook', tags: ['Oven'], ing: 'salmon potatoes lemon dill', canMake: false },
      { title: 'Banana bread', cat: 'Desserts', kind: 'bread', time: '70 min', src: 'Pinterest', tags: ['Oven', 'Vegetarian'], ing: 'bananas flour sugar eggs butter', canMake: false }
    ]"""

# ---------------- Main ----------------
files['Main.dc.html'] = head('My recipe book') + ROOT + f'''  <div style="padding: 30px 26px 6px; display: flex; align-items: flex-start; justify-content: space-between">
    <div>
      <div style="font-family: 'Pinyon Script', cursive; font-size: 26px; color: #8E2F23; line-height: 1">My kitchen</div>
      <h1 style="{H1}; font-size: 32px; line-height: 1.1">Recipe Book</h1>
    </div>
    <a href="Settings.dc.html" aria-label="Settings" style="width: 44px; height: 44px; border-radius: 22px; display: flex; align-items: center; justify-content: center; color: #3A2716; border: 1px solid #A8865A">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="3"></circle><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"></path></svg>
    </a>
  </div>
  <div style="padding: 0 26px 8px">{ORN}</div>
  <div style="padding: 0 26px 12px">
    <label style="display: flex; align-items: center; gap: 10px; height: 46px; border-bottom: 1px solid #8A6A45">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#6B5137" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4"></path></svg>
      <span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Search recipes</span>
      <input type="text" value="{{{{ q }}}}" onChange="{{{{ onQ }}}}" placeholder="Search by name, ingredient or tag" style="flex: 1; border: 0; outline: none; font: inherit; font-size: 17px; font-style: italic; background: transparent; color: #3A2716; min-width: 0">
    </label>
  </div>
  <div style="display: flex; gap: 6px; padding: 2px 26px 12px; overflow-x: auto; scrollbar-width: none">
    <sc-for list="{{{{ cats }}}}" as="c" hint-placeholder-count="5">
      <button type="button" onClick="{{{{ c.pick }}}}" style="flex: none; height: 40px; padding: 0 14px; border-radius: 3px; border: 1px solid #8A6A45; background: {{{{ c.bg }}}}; color: {{{{ c.fg }}}}; font-family: 'Playfair Display', serif; font-size: 15px; font-style: italic; cursor: pointer">{{{{ c.c }}}}</button>
    </sc-for>
  </div>
  <p style="margin: 0; padding: 0 26px 10px; font-size: 15px; font-style: italic; color: #6B5137">{{{{ countText }}}}</p>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 22px 80px; margin-bottom: 92px; display: flex; flex-direction: column; gap: 14px">
    <sc-for list="{{{{ list }}}}" as="r" hint-placeholder-count="4">
      <a href="Recipe.dc.html" style="display: flex; gap: 14px; align-items: center; padding: 12px; {CARD}; text-decoration: none; color: #3A2716">
        <div style="flex: none; width: 92px; height: 92px; border-radius: 50%; background: #F3E6C8; border: 1px solid #A8865A; outline: 1px solid #A8865A; outline-offset: 3px; display: flex; align-items: center; justify-content: center">{dish('{{ r.kind }}', 80, 64)}</div>
        <div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px">
          <span style="{SC}">{{{{ r.cat }}}}</span>
          <span style="font-family: 'Playfair Display', serif; font-size: 18px; font-weight: 600; line-height: 1.2">{{{{ r.title }}}}</span>
          <span style="font-size: 15px; font-style: italic; color: #6B5137">{{{{ r.time }}}} · from {{{{ r.src }}}}</span>
          <div style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: 4px; align-items: center">
            <sc-if value="{{{{ r.canMake }}}}" hint-placeholder-val="{{{{ false }}}}">
              <span style="font-size: 12px; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; padding: 2px 6px; border: 1.5px solid #4F6136; color: #4F6136; border-radius: 3px; transform: rotate(-3deg)">Can make now</span>
            </sc-if>
            <sc-for list="{{{{ r.tagList }}}}" as="t" hint-placeholder-count="2">
              <span style="font-size: 14px; color: #6B5137">· {{{{ t.t }}}}</span>
            </sc-for>
          </div>
        </div>
      </a>
    </sc-for>
    <sc-if value="{{{{ empty }}}}" hint-placeholder-val="{{{{ false }}}}">
      <p style="margin: 24px 0; text-align: center; color: #6B5137; font-size: 17px; font-style: italic">No recipes match.</p>
    </sc-if>
  </div>
  <a href="Share.dc.html" style="position: absolute; right: 22px; bottom: 96px; z-index: 6; padding: 0 22px; gap: 8px; {BTN}; border-radius: 28px; box-shadow: inset 0 0 0 3px #8E2F23, inset 0 0 0 4px #D9A98F, 0 6px 16px rgba(74,40,20,0.3)">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"></path></svg>Add a recipe</a>
''' + overlay(86) + nav('Main.dc.html') + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { cat: 'All', q: '' }; }
  renderVals() {
    const all = """ + RECIPES_JS + r""";
    const q = this.state.q.trim().toLowerCase();
    const list = all
      .filter(r => (this.state.cat === 'All' || r.cat === this.state.cat) && (!q || (r.title + ' ' + r.tags.join(' ') + ' ' + r.ing).toLowerCase().includes(q)))
      .map(r => ({ ...r, tagList: r.tags.map(t => ({ t })) }));
    const cats = ['All', 'Breakfast', 'Lunch', 'Dinner', 'Desserts'].map(c => {
      const on = c === this.state.cat;
      return { c, pick: () => this.setState({ cat: c }), bg: on ? '#3A2716' : 'transparent', fg: on ? '#F6E8C8' : '#3A2716' };
    });
    const n = list.length, can = list.filter(r => r.canMake).length;
    return {
      cats, list, q: this.state.q,
      onQ: e => this.setState({ q: e.target.value }),
      empty: n === 0,
      countText: n + (n === 1 ? ' recipe' : ' recipes') + (can ? ' · ' + can + ' you can make tonight' : '')
    };
  }
}""")

# ---------------- Share ----------------
files['Share.dc.html'] = head('Add a recipe') + ROOT + f'''  <div style="padding: 18px 16px 0; display: flex">{BACK('Main.dc.html', 'Close')}</div>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 26px 28px; display: flex; flex-direction: column; gap: 16px">
    <div>
      <div style="font-family: 'Pinyon Script', cursive; font-size: 26px; color: #8E2F23; line-height: 1">from anywhere</div>
      <h1 style="{H1}; font-size: 30px">Add a Recipe</h1>
      <div style="margin-top: 8px">{ORN}</div>
    </div>
    <label style="display: flex; flex-direction: column; gap: 6px">
      <span style="{SC}">Paste a link</span>
      <span style="display: flex; gap: 8px">
        <input type="url" value="{{{{ link }}}}" onChange="{{{{ onLink }}}}" placeholder="https://…" style="flex: 1; min-width: 0; height: 48px; box-sizing: border-box; padding: 0 12px; border: 1px solid #8A6A45; border-radius: 4px; background: #FBF4E2; font: inherit; font-size: 16px; color: #3A2716">
        <button type="button" onClick="{{{{ read }}}}" style="flex: none; padding: 0 16px; {BTN}; height: 48px; font-size: 15px">Read</button>
      </span>
    </label>
    <div>
      <p style="margin: 0 0 8px; font-size: 15px; font-style: italic; color: #6B5137">Works with any page that has the recipe written on it. Try one:</p>
      <div style="display: flex; flex-wrap: wrap; gap: 6px">
        <sc-for list="{{{{ srcs }}}}" as="s" hint-placeholder-count="6">
          <button type="button" onClick="{{{{ s.pick }}}}" style="height: 36px; padding: 0 12px; border-radius: 18px; border: 1px solid #8A6A45; background: {{{{ s.bg }}}}; color: {{{{ s.fg }}}}; font: inherit; font-size: 15px; cursor: pointer">{{{{ s.n }}}}</button>
        </sc-for>
      </div>
      <p style="margin: 10px 0 0; font-size: 15px; color: #6B5137; line-height: 1.4">Or tap <em>Share</em> in any app and choose <em>Recipe Book</em>.</p>
    </div>
    <sc-if value="{{{{ auto }}}}" hint-placeholder-val="{{{{ true }}}}">
      <div style="padding: 14px 16px; {CARD}">
        <ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px">
          <sc-for list="{{{{ steps }}}}" as="s" hint-placeholder-count="5">
            <li style="display: flex; gap: 10px; align-items: flex-start">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#4F6136" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex: none; margin-top: 3px"><path d="M5 12l5 5 9-10"></path></svg>
              <span style="display: flex; flex-direction: column">
                <span style="font-size: 17px; font-weight: 600">{{{{ s.t }}}}</span>
                <span style="font-size: 15px; font-style: italic; color: #6B5137; line-height: 1.35">{{{{ s.d }}}}</span>
              </span>
            </li>
          </sc-for>
        </ol>
      </div>
      <div style="padding: 14px 16px; border: 1px dashed #8E2F23; border-radius: 6px; background: #F6E3CF; display: flex; flex-direction: column; gap: 10px">
        <div style="font-family: 'Playfair Display', serif; font-size: 18px; font-weight: 700; color: #6B2219">One ingredient needs you</div>
        <div style="font-size: 16px; line-height: 1.4">Buttermilk may be hard to find here. Choose what to use instead.</div>
        <a href="Substitute.dc.html" style="{BTN}">Choose a substitute</a>
      </div>
      <button type="button" onClick="{{{{ toPaste }}}}" style="align-self: flex-start; min-height: 44px; padding: 0; background: none; border: 0; font: inherit; font-size: 16px; font-style: italic; color: #8E2F23; text-decoration: underline; cursor: pointer">Link didn’t work? Paste the recipe text instead</button>
    </sc-if>
    <sc-if value="{{{{ paste }}}}" hint-placeholder-val="{{{{ false }}}}">
      <p style="margin: 0; font-size: 16px; line-height: 1.45">Some sites block reading. Copy the recipe text or caption there and paste it below.</p>
      <label style="display: flex; flex-direction: column; gap: 6px">
        <span style="{SC}">Recipe text</span>
        <textarea placeholder="Paste the recipe here…" style="height: 200px; box-sizing: border-box; padding: 10px 12px; border: 1px solid #8A6A45; border-radius: 4px; background: #FBF4E2 repeating-linear-gradient(transparent 0 27px, #D9C6A2 27px 28px); line-height: 28px; font: inherit; font-size: 17px; resize: none"></textarea>
      </label>
      <button type="button" onClick="{{{{ toAuto }}}}" style="{BTN}">Read this recipe</button>
      <p style="margin: 0; font-size: 14px; font-style: italic; color: #6B5137">Recipes only spoken in a video will come in a later version.</p>
    </sc-if>
  </div>
''' + overlay(10) + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { mode: 'auto', src: 0, link: '' }; }
  renderVals() {
    const S = [
      ['Instagram', 'https://www.instagram.com/reel/…', 'post caption'],
      ['TikTok', 'https://www.tiktok.com/@…/video/…', 'video description'],
      ['YouTube', 'https://youtu.be/…', 'video description'],
      ['Facebook', 'https://www.facebook.com/…', 'post text'],
      ['Pinterest', 'https://pin.it/…', 'linked recipe page'],
      ['Any website', 'https://www.someblog.com/pancakes', 'recipe page']
    ];
    const cur = S[this.state.src];
    return {
      link: this.state.link || cur[1],
      onLink: e => this.setState({ link: e.target.value }),
      read: () => this.setState({ mode: 'auto' }),
      srcs: S.map((s, i) => ({ n: s[0], pick: () => this.setState({ src: i, link: '', mode: 'auto' }), bg: i === this.state.src ? '#3A2716' : 'transparent', fg: i === this.state.src ? '#F6E8C8' : '#3A2716' })),
      auto: this.state.mode === 'auto', paste: this.state.mode === 'paste',
      toPaste: () => this.setState({ mode: 'paste' }), toAuto: () => this.setState({ mode: 'auto' }),
      steps: [
        { t: 'Read from ' + cur[0], d: 'Found the recipe in the ' + cur[2] },
        { t: '9 ingredients, 6 steps', d: 'Quantities and cooking times picked out' },
        { t: 'Converted to grams and ml', d: '2 cups flour → 250 g · 3 tbsp butter → 45 g · 350 °F → 175 °C' },
        { t: 'Filed under Breakfast', d: 'Quick · Vegetarian · Stovetop' },
        { t: 'Picture added', d: 'Taken from the post, or drawn if there is none' }
      ]
    };
  }
}""")

# ---------------- Substitute ----------------
files['Substitute.dc.html'] = head('Ingredient check') + ROOT + f'''  <div style="padding: 18px 16px 0; display: flex">{BACK('Share.dc.html')}</div>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 26px 16px; display: flex; flex-direction: column; gap: 14px">
    <div>
      <span style="{SC}">Ingredient check · 1 of 1</span>
      <h1 style="{H1}; font-size: 28px; line-height: 1.15; margin-top: 4px">Buttermilk may be hard to find here</h1>
      <div style="margin-top: 10px">{ORN}</div>
      <p style="margin: 10px 0 0; font-size: 17px; line-height: 1.45">The recipe needs <strong>480 ml</strong> <em style="color: #6B5137">(originally 2 cups)</em>. What will you use?</p>
    </div>
    <div role="radiogroup" aria-label="Substitute for buttermilk" style="display: flex; flex-direction: column; gap: 10px">
      <sc-for list="{{{{ opts }}}}" as="o" hint-placeholder-count="4">
        <button type="button" role="radio" aria-checked="{{{{ o.on }}}}" onClick="{{{{ o.pick }}}}" style="display: flex; align-items: center; gap: 12px; text-align: left; padding: 12px 14px; border-radius: 6px; border: 1.5px solid {{{{ o.bd }}}}; background: {{{{ o.bg }}}}; font: inherit; color: #3A2716; cursor: pointer">
          <span style="flex: none; width: 22px; height: 22px; border-radius: 11px; border: 1.5px solid #8A6A45; display: flex; align-items: center; justify-content: center; box-sizing: border-box"><span style="width: 10px; height: 10px; border-radius: 5px; background: {{{{ o.fill }}}}"></span></span>
          <span style="display: flex; flex-direction: column">
            <span style="font-family: 'Playfair Display', serif; font-size: 17px; font-weight: 600">{{{{ o.t }}}}</span>
            <span style="font-size: 15px; font-style: italic; color: #6B5137">{{{{ o.d }}}}</span>
          </span>
        </button>
      </sc-for>
      <label style="display: flex; flex-direction: column; gap: 4px; padding-top: 4px">
        <span style="{SC}">Or write your own</span>
        <input type="text" placeholder="e.g. sour milk" style="height: 44px; border: 0; border-bottom: 1px solid #8A6A45; background: transparent; font: inherit; font-size: 17px; font-style: italic; outline: none">
      </label>
    </div>
    <p style="margin: 0; font-size: 15px; font-style: italic; color: #6B5137; line-height: 1.4">This change is for this recipe only. The original ingredient stays noted on the page.</p>
  </div>
  <div style="padding: 10px 26px 26px; display: flex; flex-direction: column; gap: 4px">
    <a href="Recipe.dc.html" style="{BTN}">Save to my book</a>
    <a href="Recipe.dc.html" style="min-height: 44px; display: flex; align-items: center; justify-content: center; font-size: 16px; font-style: italic">I can get buttermilk, keep it</a>
  </div>
''' + overlay(10) + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { pick: 0 }; }
  renderVals() {
    const list = [
      { t: 'Kefir', d: '480 ml, the same amount' },
      { t: 'Plain yogurt and milk', d: '240 g yogurt + 240 ml milk, stirred' },
      { t: 'Milk and lemon juice', d: '465 ml milk + 15 ml lemon juice, rest 10 min' },
      { t: 'Sour cream and water', d: '320 g sour cream + 160 ml water' }
    ];
    return { opts: list.map((o, i) => { const on = i === this.state.pick; return { ...o, on: on ? 'true' : 'false', pick: () => this.setState({ pick: i }), bd: on ? '#8E2F23' : '#C9AE84', bg: on ? '#F8F0DC' : 'transparent', fill: on ? '#8E2F23' : 'transparent' }; }) };
  }
}""")

# ---------------- Recipe ----------------
RIBBON = '<svg width="230" height="54" viewBox="0 0 230 54" aria-hidden="true" style="display: block; margin: 0 auto"><path d="M8 16 h26 v26 h-26 l8 -13z" fill="#7A2619"></path><path d="M222 16 h-26 v26 h26 l-8 -13z" fill="#7A2619"></path><path d="M34 42 l12 6 v-6z M196 42 l-12 6 v-6z" fill="#4F160E"></path><rect x="28" y="8" width="174" height="34" rx="2" fill="#8E2F23"></rect><rect x="32" y="12" width="166" height="26" fill="none" stroke="#D9A98F" stroke-width="0.8"></rect></svg>'
files['Recipe.dc.html'] = head('Recipe') + ROOT + f'''  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding-bottom: 20px">
    <div style="padding: 18px 18px 0; display: flex; align-items: center; justify-content: space-between">
      {BACK('Main.dc.html', 'Back to recipes')}
      <div role="group" aria-label="Recipe language" style="display: flex; border: 1px solid #8A6A45; border-radius: 4px; overflow: hidden">
        <button type="button" onClick="{{{{ toEn }}}}" aria-pressed="{{{{ enOn }}}}" style="height: 40px; min-width: 48px; border: 0; background: {{{{ enBg }}}}; color: {{{{ enFg }}}}; font-family: 'Playfair Display', serif; font-size: 14px; font-weight: 600; cursor: pointer">EN</button>
        <button type="button" onClick="{{{{ toMk }}}}" aria-pressed="{{{{ mkOn }}}}" style="height: 40px; min-width: 48px; border: 0; border-left: 1px solid #8A6A45; background: {{{{ mkBg }}}}; color: {{{{ mkFg }}}}; font-family: 'Playfair Display', serif; font-size: 14px; font-weight: 600; cursor: pointer">MK</button>
      </div>
    </div>
    <div style="margin: 0 auto; width: 290px; height: 196px; border-radius: 50%; background: #F6EBCF; border: 1px solid #A8865A; outline: 1px solid #A8865A; outline-offset: 5px; display: flex; align-items: center; justify-content: center; box-shadow: inset 0 0 30px rgba(140,100,50,0.18)">{dish('pancakes', 240, 180)}</div>
    <div style="position: relative; margin-top: 18px">
      {RIBBON}
      <div style="position: absolute; left: 0; right: 0; top: 7px; text-align: center; font-family: {{{{ t.bannerFont }}}}; font-size: {{{{ t.bannerSize }}}}; color: #FBF1DC; line-height: 36px">{{{{ t.banner }}}}</div>
    </div>
    <div style="padding: 8px 26px 0; display: flex; flex-direction: column; gap: 12px">
      <h1 style="{H1}; font-size: 28px; line-height: 1.15; text-align: center">{{{{ t.title }}}}</h1>
      <div style="display: flex; justify-content: center; flex-wrap: wrap; gap: 6px 14px; font-size: 16px; font-style: italic; color: #6B5137">
        <span>{{{{ t.cat }}}}</span><span>25 min</span><span>{{{{ t.portions }}}}</span><span>{{{{ t.pan }}}}</span>
      </div>
      <div style="display: flex; justify-content: center">{ORN}</div>
      <a href="https://www.instagram.com/" style="align-self: center; min-height: 44px; display: flex; align-items: center; gap: 6px; font-size: 16px; font-style: italic">{{{{ t.orig }}}}
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"></path></svg></a>
      <h2 style="margin: 4px 0 0; font-family: 'Playfair Display', serif; font-size: 22px; font-variant: small-caps; letter-spacing: 1px">{{{{ t.ingH }}}}</h2>
      <ul style="list-style: none; margin: 0; padding: 0">
        <sc-for list="{{{{ ing }}}}" as="i" hint-placeholder-count="9">
          <li style="display: flex; align-items: baseline; gap: 6px; padding: 7px 0; border-bottom: 1px solid #D9C6A2">
            <span style="display: flex; flex-direction: column">
              <span style="font-size: 17px">{{{{ i.n }}}}</span>
              <sc-if value="{{{{ i.sub }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="font-size: 14px; font-style: italic; color: #8E2F23">{{{{ t.subNote }}}}</span></sc-if>
            </span>
            <span aria-hidden="true" style="flex: 1; border-bottom: 1px dotted #A8865A; transform: translateY(-4px)"></span>
            <span style="text-align: right; flex: none">
              <span style="display: block; font-size: 17px; font-weight: 600">{{{{ i.a }}}}</span>
              <span style="display: block; font-size: 13px; font-style: italic; color: #6B5137">{{{{ i.o }}}}</span>
            </span>
          </li>
        </sc-for>
      </ul>
      <h2 style="margin: 8px 0 0; font-family: 'Playfair Display', serif; font-size: 22px; font-variant: small-caps; letter-spacing: 1px">{{{{ t.stepH }}}}</h2>
      <ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 14px">
        <sc-for list="{{{{ steps }}}}" as="s" hint-placeholder-count="6">
          <li style="display: flex; gap: 12px">
            <span style="flex: none; width: 30px; font-family: 'Playfair Display', serif; font-style: italic; font-size: 26px; line-height: 1; color: #8E2F23">{{{{ s.n }}}}</span>
            <span style="display: flex; flex-direction: column; gap: 6px">
              <span style="font-size: 17px; line-height: 1.5">{{{{ s.x }}}}</span>
              <sc-if value="{{{{ s.timer }}}}" hint-placeholder-val="{{{{ false }}}}">
                <span style="align-self: flex-start; font-size: 14px; font-style: italic; padding: 2px 10px; border: 1px solid #4F6136; border-radius: 12px; color: #3E4D2A">Timer · {{{{ s.timer }}}}</span>
              </sc-if>
            </span>
          </li>
        </sc-for>
      </ol>
      <h2 style="margin: 8px 0 0; font-family: 'Playfair Display', serif; font-size: 22px; font-variant: small-caps; letter-spacing: 1px">{{{{ t.notesH }}}}</h2>
      <label style="display: block">
        <span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Notes</span>
        <textarea placeholder="{{{{ t.notesPh }}}}" style="width: 100%; height: 112px; box-sizing: border-box; padding: 0 4px; border: 0; background: repeating-linear-gradient(transparent 0 27px, #D9C6A2 27px 28px); line-height: 28px; font-family: 'EB Garamond', serif; font-size: 17px; font-style: italic; color: #3A2716; resize: none; outline: none"></textarea>
      </label>
    </div>
  </div>
  <div style="padding: 12px 22px 24px; border-top: 1px solid #C9AE84; background: #EFE2C3; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; position: relative; z-index: 6">
    <a href="Shopping.dc.html" style="{BTN2}">{{{{ t.shop }}}}</a>
    <a href="Cook.dc.html" style="{BTN}">{{{{ t.cook }}}}</a>
  </div>
''' + overlay(10) + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { mk: false }; }
  renderVals() {
    const mk = this.state.mk;
    const T = mk ? {
      banner: 'Рецепт', bannerFont: "'Playfair Display', serif", bannerSize: '22px', cat: 'Појадок', title: 'Меки американски палачинки', portions: '4 порции', pan: 'Тава 170–180 °C',
      orig: 'Зачувано од Instagram · отвори', ingH: 'Состојки', stepH: 'Постапка', subNote: 'наместо матеница', notesH: 'Белешки', notesPh: 'Вашите белешки…',
      shop: 'Во листата', cook: 'Готвење'
    } : {
      banner: 'Recipe', bannerFont: "'Pinyon Script', cursive", bannerSize: '30px', cat: 'Breakfast', title: 'Fluffy Buttermilk Pancakes', portions: '4 portions', pan: 'Pan 170–180 °C',
      orig: 'Saved from Instagram · open original', ingH: 'Ingredients', stepH: 'Directions', subNote: 'in place of buttermilk', notesH: 'Notes', notesPh: 'Your notes…',
      shop: 'Add to list', cook: 'Cook mode'
    };
    const ing = [
      ['Plain flour', 'Брашно', '250 g', '2 cups'],
      ['Sugar', 'Шеќер', '25 g', '2 tbsp'],
      ['Baking powder', 'Прашок за пециво', '8 g', '2 tsp'],
      ['Baking soda', 'Сода бикарбона', '3 g', '½ tsp'],
      ['Salt', 'Сол', '3 g', '½ tsp'],
      ['Kefir', 'Кефир', '480 ml', '2 cups', true],
      ['Eggs', 'Јајца', '2 (≈ 110 g)', '2 large'],
      ['Butter, melted', 'Путер, растопен', '45 g', '3 tbsp'],
      ['Oil for the pan', 'Масло за тавата', '15 ml', '1 tbsp']
    ].map(r => ({ n: mk ? r[1] : r[0], a: r[2], o: (mk ? 'беше ' : 'was ') + r[3], sub: !!r[4] }));
    const en = [
      'Whisk the flour, sugar, baking powder, baking soda and salt in a large bowl.',
      'In another bowl, whisk the kefir, eggs and melted butter.',
      'Pour the wet mix into the dry and stir until just combined. A few lumps are fine. Rest 5 minutes.',
      'Heat a pan over medium heat (about 170–180 °C) and brush with oil.',
      'Pour about 60 ml of batter per pancake. Cook until bubbles form, 2–3 minutes, flip, and cook 1–2 minutes more.',
      'Keep warm in the oven at 90 °C while you cook the rest.'
    ];
    const mkS = [
      'Во голема чинија измешајте брашно, шеќер, прашок за пециво, сода и сол.',
      'Во друга чинија изматете кефир, јајца и растопен путер.',
      'Истурете ја течната смеса во сувата и мешајте само додека не се соедини. Неколку грутки се во ред. Оставете 5 минути.',
      'Загрејте тава на средна температура (околу 170–180 °C) и намачкајте со масло.',
      'Истурете околу 60 ml смеса за палачинка. Печете додека не се појават меурчиња, 2–3 минути, свртете и печете уште 1–2 минути.',
      'Чувајте ги топли во рерна на 90 °C додека ги печете останатите.'
    ];
    const timers = [null, null, '5:00', null, '3:00', null];
    return {
      t: T, ing,
      steps: (mk ? mkS : en).map((x, k) => ({ n: ['i', 'ii', 'iii', 'iv', 'v', 'vi'][k], x, timer: timers[k] })),
      toEn: () => this.setState({ mk: false }), toMk: () => this.setState({ mk: true }),
      enOn: mk ? 'false' : 'true', mkOn: mk ? 'true' : 'false',
      enBg: mk ? 'transparent' : '#3A2716', enFg: mk ? '#3A2716' : '#F6E8C8',
      mkBg: mk ? '#3A2716' : 'transparent', mkFg: mk ? '#F6E8C8' : '#3A2716'
    };
  }
}""")

# ---------------- Cook ----------------
COOKCSS = '''@keyframes whisk{0%,100%{transform:rotate(-16deg)}50%{transform:rotate(16deg)}}
@keyframes swirl{to{transform:rotate(360deg)}}
@keyframes ripple{0%{transform:scale(0.4);opacity:0.9}100%{transform:scale(2.2);opacity:0}}
@keyframes grain{0%{transform:translateY(0);opacity:1}100%{transform:translateY(22px);opacity:0}}
@keyframes flick{0%,100%{transform:scaleY(1)}50%{transform:scaleY(1.3)}}
@keyframes tilt{0%,15%{transform:rotate(0)}40%,70%{transform:rotate(-38deg)}100%{transform:rotate(0)}}
@keyframes stream{0%,38%{transform:scaleY(0)}45%,68%{transform:scaleY(1)}75%,100%{transform:scaleY(0)}}
@keyframes spread{0%,40%{transform:scale(0.2);opacity:0}70%,100%{transform:scale(1);opacity:1}}
@keyframes glow{0%,100%{opacity:0.55}50%{opacity:1}}
@keyframes rise{0%{transform:translateY(6px);opacity:0}50%{opacity:0.8}100%{transform:translateY(-14px);opacity:0}}
@media (prefers-reduced-motion: reduce){.mv{animation:none !important}}
'''
I2 = 'stroke="#4A3523" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
ANIM = {
 'whisk': f'<ellipse cx="110" cy="112" rx="70" ry="10" fill="#6B4A2A" opacity="0.15"></ellipse><ellipse cx="110" cy="72" rx="66" ry="14" fill="#EFE4CB" {I2}></ellipse><ellipse cx="110" cy="74" rx="54" ry="9" fill="#EBCB8C"></ellipse><g class="mv" style="transform-origin: 112px 76px; animation: whisk 0.9s ease-in-out infinite"><path d="M126,30 C105.0,45.2 97.0,79.2 109.2,88.8 C124.6,87.2 135.8,54.0 126,30" fill="none" stroke="#7D868C" stroke-width="2.4" stroke-linejoin="round"></path><path d="M126,30 C110.8,46.9 102.1,80.7 109.2,88.8 C119.5,85.7 130.0,52.3 126,30" fill="none" stroke="#7D868C" stroke-width="2.4" stroke-linejoin="round"></path><path d="M126,30 C116.1,48.4 106.9,82.1 109.2,88.8 C114.7,84.3 124.7,50.8 126,30" fill="none" stroke="#7D868C" stroke-width="2.4" stroke-linejoin="round"></path><path d="M128.2,22.3 L133.1,5.0" stroke="#4A3523" stroke-width="9" stroke-linecap="round"></path><path d="M128.2,22.3 L133.1,5.0" stroke="#A9763F" stroke-width="7" stroke-linecap="round"></path><path d="M126,30 L128.2,22.3" stroke="#9AA3A8" stroke-width="8" stroke-linecap="round"></path></g><path d="M44 72 q2 40 66 40 q64 0 66 -40z" fill="#C4D3DB" {I2}></path><path d="M44 72 A66 14 0 0 0 176 72 Z" fill="#EFE4CB"></path><path d="M56 73 A54 9 0 0 0 164 73 Z" fill="#EBCB8C"></path><path d="M44 72 A66 14 0 0 0 176 72" fill="none" {I2}></path><ellipse class="mv" cx="112" cy="76" rx="10" ry="2.2" fill="none" stroke="#C9A05A" stroke-width="1.2" style="transform-origin: 112px 76px; animation: ripple 1.8s ease-out infinite"></ellipse>',
 'rest': f'<ellipse cx="110" cy="116" rx="46" ry="7" fill="#6B4A2A" opacity="0.15"></ellipse><path d="M78 14 h64 M78 114 h64" {I2}></path><path d="M84 16 q0 34 26 50 q-26 16 -26 46 h52 q0 -30 -26 -46 q26 -16 26 -50z" fill="#F3EAD6" {I2}></path><path d="M94 34 q16 16 32 0 q-6 16 -16 22 q-10 -6 -16 -22z" fill="#D9B46A"></path><path d="M92 110 q18 -22 36 0z" fill="#D9B46A"></path><circle class="mv" cx="110" cy="70" r="2" fill="#B8913F" style="animation: grain 1.1s linear infinite"></circle><circle class="mv" cx="110" cy="70" r="2" fill="#B8913F" style="animation: grain 1.1s linear 0.55s infinite"></circle>',
 'heat': f'<g class="mv" style="transform-origin: 110px 112px; animation: flick 0.6s ease-in-out infinite"><path d="M80 112 q4 -12 0 -20 q10 8 8 20z M104 112 q6 -16 0 -26 q14 10 10 26z M130 112 q4 -12 0 -20 q10 8 8 20z" fill="#E08A2E"></path><path d="M106 112 q3 -8 0 -14 q7 6 5 14z" fill="#F4C65A"></path></g><path d="M60 114 h100" stroke="#4A3523" stroke-width="3" stroke-linecap="round"></path><ellipse cx="110" cy="78" rx="62" ry="14" fill="#2F2724" {I2}></ellipse><path d="M48 78 q2 10 62 10 q60 0 62 -10" fill="none" {I2}></path><path d="M172 76 l38 -8" stroke="#3A2E2A" stroke-width="7" stroke-linecap="round"></path><path class="mv" d="M92 60 q-6 -8 0 -16 M110 58 q-6 -8 0 -16 M128 60 q-6 -8 0 -16" fill="none" stroke="#A8865A" stroke-width="1.6" stroke-linecap="round" style="animation: rise 1.8s ease-out infinite"></path>',
 'pour': f'<ellipse cx="96" cy="110" rx="60" ry="12" fill="#2F2724" {I2}></ellipse><ellipse class="mv" cx="96" cy="108" rx="34" ry="6" fill="#E9C27A" style="transform-origin: 96px 108px; animation: spread 2.6s ease-out infinite"></ellipse><rect class="mv" x="93" y="50" width="6" height="58" rx="3" fill="#E9C27A" style="transform-origin: 96px 50px; animation: stream 2.6s ease-in-out infinite"></rect><g class="mv" style="transform-origin: 150px 60px; animation: tilt 2.6s ease-in-out infinite"><path d="M120 22 h46 l-4 54 q-1 8 -9 8 h-20 q-8 0 -9 -8z" fill="#F3EAD6" {I2}></path><path d="M120 22 l-20 22 l16 2" fill="#F3EAD6" {I2}></path><path d="M166 34 q18 0 16 18 q-2 14 -18 12" fill="none" {I2}></path><path d="M123 40 h40 l-2 34 q-1 6 -7 6 h-22 q-6 0 -7 -6z" fill="#E9C27A"></path></g>',
 'oven': f'<rect x="56" y="12" width="108" height="104" rx="6" fill="#4A3220" {I2}></rect><rect x="64" y="20" width="92" height="12" rx="3" fill="#6B4A2A"></rect><circle cx="74" cy="26" r="3" fill="#E9D3A5"></circle><circle cx="88" cy="26" r="3" fill="#E9D3A5"></circle><rect x="68" y="42" width="84" height="62" rx="4" fill="#2F2724" stroke="#A8813F" stroke-width="1.5"></rect><rect class="mv" x="72" y="46" width="76" height="54" rx="3" fill="#E08A2E" style="animation: glow 2.2s ease-in-out infinite"></rect><path d="M84 88 h52" stroke="#3A2716" stroke-width="2"></path><ellipse cx="110" cy="82" rx="22" ry="5" fill="#D9A45A" stroke="#4A3523" stroke-width="1"></ellipse><path d="M76 40 h68" stroke="#A8813F" stroke-width="3" stroke-linecap="round"></path>',
}
anim_markup = f'      <svg width="0" height="0" aria-hidden="true" style="position: absolute">{FILTERS}</svg>\n'
for k, svg in ANIM.items():
    anim_markup += f'''      <sc-if value="{{{{ a_{k} }}}}" hint-placeholder-val="{{{{ false }}}}">
        <svg viewBox="0 0 220 130" width="300" height="177" role="img" aria-label="{k} animation">{paint(svg, '#D9B46A', 110, 70, 100, 50)}</svg>
      </sc-if>
'''
files['Cook.dc.html'] = head('Cook mode', COOKCSS) + ROOT + f'''  <div style="padding: 18px 18px 0 12px; display: flex; align-items: center; justify-content: space-between">
    <a href="Recipe.dc.html" style="height: 44px; padding: 0 12px; display: flex; align-items: center; gap: 6px; color: #3A2716; text-decoration: none; font-size: 17px; font-style: italic">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg>Close</a>
    <span style="font-size: 15px; font-style: italic; color: #6B5137">Screen stays on</span>
  </div>
  <div style="padding: 6px 28px 0">
    <div style="display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 6px">
      <sc-for list="{{{{ bars }}}}" as="b" hint-placeholder-count="6"><span style="height: 3px; background: {{{{ b.c }}}}"></span></sc-for>
    </div>
    <p style="margin: 12px 0 0; {SC}">Step {{{{ roman }}}} of six</p>
  </div>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 6px 28px 10px; display: flex; flex-direction: column; gap: 14px">
    <p style="margin: 0; font-family: 'Playfair Display', serif; font-size: 25px; font-weight: 600; line-height: 1.3">{{{{ text }}}}</p>
    <sc-if value="{{{{ hasIng }}}}" hint-placeholder-val="{{{{ true }}}}">
      <p style="margin: 0; font-size: 17px; font-style: italic; color: #6B5137">{{{{ ingText }}}}</p>
    </sc-if>
    <sc-if value="{{{{ hasTimer }}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="padding: 10px 16px; {CARD}; display: flex; align-items: center; justify-content: space-between; gap: 12px">
        <div>
          <div style="font-size: 15px; font-style: italic; color: #6B5137">{{{{ timerLabel }}}}</div>
          <div style="font-family: 'Playfair Display', serif; font-size: 40px; font-weight: 700; font-variant-numeric: tabular-nums; line-height: 1.1">{{{{ clock }}}}</div>
        </div>
        <button type="button" onClick="{{{{ toggle }}}}" style="padding: 0 22px; {BTN}">{{{{ btn }}}}</button>
      </div>
    </sc-if>
    <div style="align-self: center; display: flex; flex-direction: column; align-items: center; gap: 2px">
{anim_markup}      <span style="font-family: 'Pinyon Script', cursive; font-size: 22px; color: #8E2F23">{{{{ actLabel }}}}</span>
    </div>
  </div>
  <div style="padding: 10px 26px 26px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; position: relative; z-index: 6">
    <button type="button" onClick="{{{{ prev }}}}" style="{BTN2}; height: 58px">Back</button>
    <button type="button" onClick="{{{{ next }}}}" style="{BTN}; height: 58px">{{{{ nextLabel }}}}</button>
  </div>
''' + overlay(10) + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { s: 4, left: null, running: false }; }
  steps() {
    return [
      { x: 'Whisk the flour, sugar, baking powder, baking soda and salt in a large bowl.', ing: 'Flour 250 g · Sugar 25 g · Baking powder 8 g · Soda 3 g · Salt 3 g', a: 'whisk', al: 'whisking' },
      { x: 'In another bowl, whisk the kefir, eggs and melted butter.', ing: 'Kefir 480 ml · Eggs 2 · Butter 45 g', a: 'whisk', al: 'whisking' },
      { x: 'Pour the wet mix into the dry and stir until just combined. Let the batter rest.', ing: '', t: 300, tl: 'Rest the batter', a: 'rest', al: 'resting' },
      { x: 'Heat a pan over medium heat, about 170–180 °C, and brush with oil.', ing: 'Oil 15 ml', a: 'heat', al: 'heating the pan' },
      { x: 'Pour about 60 ml of batter per pancake. Flip when bubbles form.', ing: '', t: 180, tl: 'First side', a: 'pour', al: 'pouring the batter' },
      { x: 'Keep warm in the oven at 90 °C while you cook the rest.', ing: '', a: 'oven', al: 'keeping warm' }
    ];
  }
  componentWillUnmount() { clearInterval(this.iv); }
  go(d) { clearInterval(this.iv); this.setState({ s: Math.max(0, Math.min(5, this.state.s + d)), left: null, running: false }); }
  toggle(total) {
    if (this.state.running) { clearInterval(this.iv); this.setState({ running: false }); return; }
    const start = this.state.left == null || this.state.left <= 0 ? total : this.state.left;
    this.setState({ running: true, left: start });
    this.iv = setInterval(() => { const l = this.state.left - 1; if (l <= 0) { clearInterval(this.iv); this.setState({ left: 0, running: false }); } else this.setState({ left: l }); }, 1000);
  }
  renderVals() {
    const st = this.steps(), s = this.state.s, cur = st[s];
    const left = this.state.left == null ? (cur.t || 0) : this.state.left;
    return {
      roman: ['i', 'ii', 'iii', 'iv', 'v', 'vi'][s], text: cur.x,
      bars: st.map((_, i) => ({ c: i <= s ? '#8E2F23' : '#D2BE98' })),
      hasIng: !!cur.ing, ingText: cur.ing,
      hasTimer: !!cur.t, timerLabel: cur.tl || '',
      clock: String(Math.floor(left / 60)).padStart(2, '0') + ':' + String(left % 60).padStart(2, '0'),
      btn: this.state.running ? 'Pause' : (this.state.left === 0 ? 'Again' : 'Start'),
      toggle: () => this.toggle(cur.t),
      a_whisk: cur.a === 'whisk', a_rest: cur.a === 'rest', a_heat: cur.a === 'heat', a_pour: cur.a === 'pour', a_oven: cur.a === 'oven',
      actLabel: cur.al,
      prev: () => this.go(-1), next: () => this.go(1), nextLabel: s === 5 ? 'Done' : 'Next'
    };
  }
}""")

# ---------------- Shopping ----------------
files['Shopping.dc.html'] = head('Market list') + ROOT + f'''  <div style="padding: 30px 26px 4px; display: flex; align-items: flex-start; justify-content: space-between">
    <div>
      <div style="font-family: 'Pinyon Script', cursive; font-size: 26px; color: #8E2F23; line-height: 1">for the market</div>
      <h1 style="{H1}; font-size: 30px">Shopping List</h1>
    </div>
    <button type="button" aria-label="Share list" style="width: 44px; height: 44px; border-radius: 22px; border: 1px solid #A8865A; background: transparent; color: #3A2716; display: flex; align-items: center; justify-content: center; cursor: pointer">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 14v5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-5"></path></svg>
    </button>
  </div>
  <div style="padding: 4px 26px 6px">{ORN}</div>
  <p style="margin: 0; padding: 0 26px 6px; font-size: 16px; font-style: italic; color: #6B5137">For Pancakes, Mushroom pasta and Banana bread</p>
  <label style="margin: 0 26px 4px; min-height: 44px; display: flex; align-items: center; justify-content: space-between; gap: 12px; font-size: 16px">
    Hide what’s in my pantry
    <input type="checkbox" checked="{{{{ hide }}}}" onChange="{{{{ toggleHide }}}}" style="width: 22px; height: 22px; accent-color: #8E2F23">
  </label>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 26px 16px; margin-bottom: 92px; display: flex; flex-direction: column; gap: 14px">
    <sc-for list="{{{{ groups }}}}" as="g" hint-placeholder-count="3">
      <section>
        <h2 style="margin: 0 0 2px; font-family: 'Playfair Display', serif; font-size: 19px; font-style: italic; font-weight: 600; color: #8E2F23">{{{{ g.name }}}}</h2>
        <ul style="list-style: none; margin: 0; padding: 0">
          <sc-for list="{{{{ g.items }}}}" as="i" hint-placeholder-count="3">
            <li style="border-bottom: 1px solid #D9C6A2">
              <label style="display: flex; align-items: center; gap: 12px; padding: 8px 0; min-height: 44px; box-sizing: border-box; cursor: pointer">
                <input type="checkbox" checked="{{{{ i.done }}}}" onChange="{{{{ i.toggle }}}}" style="flex: none; width: 20px; height: 20px; accent-color: #8E2F23">
                <span style="flex: 1; display: flex; flex-direction: column; opacity: {{{{ i.op }}}}">
                  <span style="font-size: 17px; text-decoration: {{{{ i.deco }}}}">{{{{ i.n }}}}</span>
                  <span style="font-size: 14px; font-style: italic; color: #6B5137">{{{{ i.from }}}}</span>
                </span>
                <span style="font-size: 17px; font-weight: 600; opacity: {{{{ i.op }}}}">{{{{ i.a }}}}</span>
              </label>
            </li>
          </sc-for>
        </ul>
      </section>
    </sc-for>
  </div>
''' + overlay(86) + nav('Shopping.dc.html') + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { done: { 'Kefir': true }, hide: true }; }
  renderVals() {
    const data = [
      ['Fruit & vegetables', [['Bananas', '3 (≈ 360 g)', 'Banana bread'], ['Mushrooms', '400 g', 'Mushroom pasta'], ['Garlic', '3 cloves', 'Mushroom pasta'], ['Parsley', '20 g', 'Mushroom pasta']]],
      ['Dairy & eggs', [['Eggs', '5', 'Pancakes 2 + Banana bread 3'], ['Butter', '160 g', 'Pancakes 45 g + Banana bread 115 g'], ['Kefir', '480 ml', 'Pancakes'], ['Cooking cream', '200 ml', 'Mushroom pasta'], ['Parmesan', '50 g', 'Mushroom pasta', true]]],
      ['Baking & dry goods', [['Plain flour', '500 g', 'Pancakes 250 g + Banana bread 250 g', true], ['Sugar', '125 g', 'Pancakes 25 g + Banana bread 100 g', true], ['Pasta (penne)', '400 g', 'Mushroom pasta'], ['Baking soda', '8 g', 'Pancakes 3 g + Banana bread 5 g', true]]]
    ];
    const hide = this.state.hide;
    const groups = data.map(([name, rows]) => ({ name, items: rows.filter(r => !(hide && r[3])).map(r => {
      const done = !!this.state.done[r[0]];
      return { n: r[0], a: r[1], from: r[2], done, op: done ? '0.72' : '1', deco: done ? 'line-through' : 'none', toggle: () => this.setState({ done: { ...this.state.done, [r[0]]: !done } }) };
    }) })).filter(g => g.items.length);
    return { groups, hide, toggleHide: () => this.setState({ hide: !hide }) };
  }
}""")

# ---------------- Pantry ----------------
files['Pantry.dc.html'] = head('Pantry') + ROOT + f'''  <div style="padding: 30px 26px 4px">
    <div style="font-family: 'Pinyon Script', cursive; font-size: 26px; color: #8E2F23; line-height: 1">the larder</div>
    <h1 style="{H1}; font-size: 30px">My Pantry</h1>
    <div style="margin-top: 6px">{ORN}</div>
    <p style="margin: 8px 0 0; font-size: 16px; font-style: italic; color: #6B5137">Tap what you have at home.</p>
  </div>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 10px 26px 16px; margin-bottom: 92px; display: flex; flex-direction: column; gap: 16px">
    <label style="display: flex; align-items: center; gap: 10px; height: 44px; border-bottom: 1px solid #8A6A45">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#6B5137" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"></path></svg>
      <span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Add an item</span>
      <input type="text" placeholder="Add an item" style="flex: 1; border: 0; outline: none; font: inherit; font-size: 17px; font-style: italic; background: transparent; min-width: 0">
    </label>
    <div style="display: flex; flex-wrap: wrap; gap: 6px">
      <sc-for list="{{{{ chips }}}}" as="c" hint-placeholder-count="14">
        <button type="button" aria-pressed="{{{{ c.pressed }}}}" onClick="{{{{ c.toggle }}}}" style="height: 36px; padding: 0 12px; border-radius: 3px; border: 1px solid #8A6A45; background: {{{{ c.bg }}}}; color: {{{{ c.fg }}}}; font: inherit; font-size: 16px; cursor: pointer">{{{{ c.n }}}}</button>
      </sc-for>
    </div>
    <section style="display: flex; flex-direction: column; gap: 8px">
      <h2 style="margin: 0; font-family: 'Playfair Display', serif; font-size: 21px; font-weight: 700">Ready to cook</h2>
      <sc-for list="{{{{ ready }}}}" as="r" hint-placeholder-count="2">
        <a href="Recipe.dc.html" style="display: flex; align-items: center; gap: 12px; padding: 8px 12px; {CARD}; color: #3A2716; text-decoration: none">
          <div style="flex: none; width: 64px; height: 50px">{dish('{{ r.kind }}', 64, 50)}</div>
          <span style="flex: 1; display: flex; flex-direction: column">
            <span style="font-family: 'Playfair Display', serif; font-size: 17px; font-weight: 600">{{{{ r.t }}}}</span>
            <span style="font-size: 15px; font-style: italic; color: #6B5137">{{{{ r.cat }}}} · {{{{ r.time }}}}</span>
          </span>
        </a>
      </sc-for>
      <sc-if value="{{{{ noneReady }}}}" hint-placeholder-val="{{{{ false }}}}"><p style="margin: 0; font-size: 16px; font-style: italic; color: #6B5137">Nothing yet. Add a few things above.</p></sc-if>
    </section>
    <section style="display: flex; flex-direction: column; gap: 8px">
      <h2 style="margin: 0; font-family: 'Playfair Display', serif; font-size: 21px; font-weight: 700">Almost there</h2>
      <sc-for list="{{{{ almost }}}}" as="r" hint-placeholder-count="2">
        <a href="Recipe.dc.html" style="display: flex; align-items: center; gap: 12px; padding: 8px 12px; border: 1px dashed #A8865A; border-radius: 6px; color: #3A2716; text-decoration: none">
          <div style="flex: none; width: 64px; height: 50px; opacity: 0.85">{dish('{{ r.kind }}', 64, 50)}</div>
          <span style="flex: 1; display: flex; flex-direction: column">
            <span style="font-family: 'Playfair Display', serif; font-size: 17px; font-weight: 600">{{{{ r.t }}}}</span>
            <span style="font-size: 15px; font-style: italic; color: #8E2F23">Missing: {{{{ r.miss }}}}</span>
          </span>
        </a>
      </sc-for>
    </section>
  </div>
''' + overlay(86) + nav('Pantry.dc.html') + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { have: { Flour: 1, Sugar: 1, Eggs: 1, Butter: 1, Kefir: 1, Tomatoes: 1, Onion: 1, Pepper: 1, Garlic: 1, Salt: 1, Oil: 1, Pasta: 1 } }; }
  renderVals() {
    const all = ['Flour', 'Sugar', 'Eggs', 'Butter', 'Kefir', 'Salt', 'Oil', 'Tomatoes', 'Onion', 'Pepper', 'Garlic', 'Pasta', 'Cream', 'Mushrooms', 'Bananas', 'Rice', 'Chicken', 'Yogurt', 'Potatoes', 'Lemon', 'Salmon'];
    const have = this.state.have;
    const recipes = [
      { t: 'Fluffy buttermilk pancakes', kind: 'pancakes', cat: 'Breakfast', time: '25 min', need: ['Flour', 'Sugar', 'Kefir', 'Eggs', 'Butter', 'Salt', 'Oil'] },
      { t: 'Shakshuka', kind: 'shakshuka', cat: 'Breakfast', time: '30 min', need: ['Eggs', 'Tomatoes', 'Onion', 'Pepper', 'Garlic', 'Oil'] },
      { t: 'Creamy mushroom pasta', kind: 'pasta', cat: 'Dinner', time: '30 min', need: ['Pasta', 'Mushrooms', 'Cream', 'Garlic', 'Butter'] },
      { t: 'Banana bread', kind: 'bread', cat: 'Desserts', time: '70 min', need: ['Bananas', 'Flour', 'Sugar', 'Eggs', 'Butter'] },
      { t: 'Chicken shawarma bowl', kind: 'bowl', cat: 'Lunch', time: '40 min', need: ['Chicken', 'Rice', 'Yogurt', 'Garlic', 'Lemon'] },
      { t: 'Oven salmon with potatoes', kind: 'salmon', cat: 'Dinner', time: '45 min', need: ['Salmon', 'Potatoes', 'Lemon', 'Oil'] }
    ].map(r => ({ ...r, missing: r.need.filter(n => !have[n]) }));
    const ready = recipes.filter(r => !r.missing.length);
    const almost = recipes.filter(r => r.missing.length && r.missing.length <= 2).map(r => ({ ...r, miss: r.missing.join(', ').toLowerCase() }));
    const chips = all.map(n => { const on = !!have[n]; return { n, pressed: on ? 'true' : 'false', bg: on ? '#4F6136' : 'transparent', fg: on ? '#F6EEDA' : '#3A2716', toggle: () => { const h = { ...this.state.have }; if (h[n]) delete h[n]; else h[n] = 1; this.setState({ have: h }); } }; });
    return { chips, ready, almost, noneReady: !ready.length };
  }
}""")

# ---------------- Settings ----------------
ROW = lambda label, n, first=False: f'<li style="display: flex; justify-content: space-between; padding: 10px 0; font-size: 17px; border-bottom: 1px solid #D9C6A2"><span>{label}</span><span style="font-style: italic; color: #6B5137">{n}</span></li>'
files['Settings.dc.html'] = head('Settings and backup') + ROOT + f'''  <div style="padding: 18px 16px 0; display: flex">{BACK('Main.dc.html', 'Back to recipes')}</div>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 26px 28px; display: flex; flex-direction: column; gap: 20px">
    <div>
      <h1 style="{H1}; font-size: 30px">Settings</h1>
      <div style="margin-top: 6px">{ORN}</div>
    </div>
    <section style="display: flex; flex-direction: column; gap: 8px">
      <h2 style="margin: 0; {SC}">Save recipes in</h2>
      <div role="radiogroup" aria-label="Recipe language" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); border: 1px solid #8A6A45; border-radius: 4px; overflow: hidden">
        <button type="button" role="radio" aria-checked="{{{{ enOn }}}}" onClick="{{{{ toEn }}}}" style="height: 46px; border: 0; background: {{{{ enBg }}}}; color: {{{{ enFg }}}}; font-family: 'Playfair Display', serif; font-size: 16px; cursor: pointer">English</button>
        <button type="button" role="radio" aria-checked="{{{{ mkOn }}}}" onClick="{{{{ toMk }}}}" style="height: 46px; border: 0; border-left: 1px solid #8A6A45; background: {{{{ mkBg }}}}; color: {{{{ mkFg }}}}; font-family: 'Playfair Display', serif; font-size: 16px; cursor: pointer">Македонски</button>
      </div>
      <p style="margin: 0; font-size: 15px; font-style: italic; color: #6B5137">Each recipe can still be switched with its EN / MK button.</p>
    </section>
    <section style="display: flex; flex-direction: column; gap: 6px">
      <h2 style="margin: 0; {SC}">Units</h2>
      <p style="margin: 0; font-size: 17px; line-height: 1.45"><strong>Metric only.</strong> Grams, millilitres and °C. Cups, spoons, ounces and °F are always converted; a pinch stays a pinch.</p>
    </section>
    <section style="display: flex; flex-direction: column; gap: 2px">
      <h2 style="margin: 0; {SC}">Chapters</h2>
      <ul style="list-style: none; margin: 0; padding: 0">{ROW('Breakfast', 2)}{ROW('Lunch', 1)}{ROW('Dinner', 2)}{ROW('Desserts', 1)}</ul>
    </section>
    <section style="display: flex; flex-direction: column; gap: 10px">
      <h2 style="margin: 0; {SC}">Backup</h2>
      <p style="margin: 0; font-size: 17px; line-height: 1.45">Your book lives on this phone. Export a copy to keep it safe or move it to a new phone.</p>
      <button type="button" onClick="{{{{ doExport }}}}" style="{BTN}">Export my recipe book</button>
      <button type="button" style="{BTN2}">Restore from a copy</button>
      <span style="font-size: 15px; font-style: italic; color: #6B5137">{{{{ last }}}}</span>
    </section>
  </div>
''' + overlay(10) + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { mk: false, exported: false }; }
  renderVals() {
    const mk = this.state.mk;
    return {
      toEn: () => this.setState({ mk: false }), toMk: () => this.setState({ mk: true }),
      enOn: mk ? 'false' : 'true', mkOn: mk ? 'true' : 'false',
      enBg: mk ? 'transparent' : '#3A2716', enFg: mk ? '#3A2716' : '#F6E8C8',
      mkBg: mk ? '#3A2716' : 'transparent', mkFg: mk ? '#F6E8C8' : '#3A2716',
      doExport: () => this.setState({ exported: true }),
      last: this.state.exported ? 'Saved just now · 6 recipes' : 'Last copy: 3 days ago'
    };
  }
}""")

for name, txt in files.items():
    open(P + name, 'w').write(txt)

c = json.load(open(P + 'canvas.json'))
c['boards']['Share.dc.html']['title'] = '2 · Add a recipe (any link)'
c['boards']['Dish.dc.html'] = {"x": 1880, "y": 360, "w": 240, "h": 192, "title": "Dish illustrations (shared)"}
if 'Dish.dc.html' not in c['order']: c['order'].append('Dish.dc.html')
c['notes']['tip']['text'] = "Press Play on any screen and click through. Tabs, search, link sources, checkboxes, timers, the EN / MK switch and the Back / Next buttons in cook mode all work.\n\nRecipes and drawings are sample content."
json.dump(c, open(P + 'canvas.json', 'w'))
print({k: len(v) for k, v in files.items()})
