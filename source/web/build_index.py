import os
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
import json, glob, os, sys
src = {os.path.basename(f): open(f).read() for f in glob.glob(HERE + 'screens/*.dc.html')}
js = open(HERE + 'runtime.js').read()
rb = open(HERE + 'rb.js').read()
html = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, viewport-fit=cover">
<title>Tastique</title>
<style>
html,body{margin:0;height:100%;background:#F1E6CC;overflow:hidden;-webkit-tap-highlight-color:transparent}
#app{position:fixed;inset:0}
#app > div{width:100vw !important;height:100vh !important;height:100dvh !important}
#app > div > svg[width="390"]{width:100%;height:100%}
*::-webkit-scrollbar{display:none}
html.dark,html.dark body{background:#17110B}
html.dark #app{filter:invert(0.93) hue-rotate(180deg)}
html.dark #app img,html.dark #app .art,html.dark #app svg:has(> g[filter="url(#rbWash)"]),html.dark #app svg:has(> g > g[filter="url(#rbWash)"]),
html.dark #app .keep,html.dark #app [style*="background: #8E2F23"],html.dark #app nav[style*="#4A3220"]{filter:invert(1) hue-rotate(180deg) brightness(0.92)}
html.dark #app [style*="background: #8E2F23"] img,html.dark #app nav[style*="#4A3220"] svg{filter:none}
img.painted{filter:url(#rbPhoto) sepia(0.18) saturate(0.88) contrast(0.96) brightness(1.02)}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="rbPhoto" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="5" result="t"></feTurbulence><feDisplacementMap in="SourceGraphic" in2="t" scale="4" xChannelSelector="R" yChannelSelector="G" result="d"></feDisplacementMap><feGaussianBlur in="d" stdDeviation="0.6" result="b"></feGaussianBlur><feTurbulence type="fractalNoise" baseFrequency="0.6" numOctaves="3" seed="11" result="g"></feTurbulence><feColorMatrix in="g" type="saturate" values="0" result="gs"></feColorMatrix><feComponentTransfer in="gs" result="gm"><feFuncR type="linear" slope="0.3" intercept="0.78"></feFuncR><feFuncG type="linear" slope="0.3" intercept="0.78"></feFuncG><feFuncB type="linear" slope="0.3" intercept="0.78"></feFuncB><feFuncA type="linear" slope="0" intercept="1"></feFuncA></feComponentTransfer><feBlend in="b" in2="gm" mode="multiply" result="m"></feBlend><feComposite in="m" in2="b" operator="in"></feComposite></filter></svg>
<div id="app"></div>
<script>try{var q=new URLSearchParams(location.search).get('shared');if(q){var m=q.match(/https?:\\/\\/\\S+/);window.__SHARED__=m?m[0]:q;if(!location.hash)location.hash='Share';}}catch(e){}</script>
<script>''' + rb + '''</script>
<script>''' + open(HERE + 'ingart.js').read() + '''</script>
<script>window.__SRC__=''' + json.dumps(src).replace('</', '<\\/') + ''';</script>
<script>''' + js + '''</script>
</body>
</html>'''
out = sys.argv[1]
open(out, 'w').write(html)
print(out, len(html))
