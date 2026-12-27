svg='''<html><head><meta charset="utf-8"></head><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1680" height="2140" viewBox="0 0 1680 2140">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06181c"/><stop offset=".55" stop-color="#0f3a40"/><stop offset="1" stop-color="#05100f"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#9cf2d0" stop-opacity=".55"/><stop offset="1" stop-color="#9cf2d0" stop-opacity="0"/></radialGradient>
<linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#bfeee6" stop-opacity=".55"/><stop offset=".25" stop-color="#d9fff6" stop-opacity=".12"/><stop offset=".8" stop-color="#7fd6c4" stop-opacity=".10"/><stop offset="1" stop-color="#bfeee6" stop-opacity=".5"/></linearGradient>
<linearGradient id="liq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58d9a8" stop-opacity=".55"/><stop offset="1" stop-color="#1b8f78" stop-opacity=".85"/></linearGradient>
</defs>
<rect width="1680" height="2140" fill="url(#bg)"/>
<circle cx="840" cy="1290" r="620" fill="url(#glow)"/>
<g stroke="#2d6f73" stroke-width="3" fill="none" opacity=".55"><path d="M120 900 H520 V1100"/><path d="M1560 960 H1180 V1180"/><path d="M200 1500 Q420 1420 560 1500"/><path d="M1480 1520 Q1260 1440 1120 1520"/></g>
<!-- campana de vidrio -->
<path d="M590 1600 V1090 Q590 860 840 860 Q1090 860 1090 1090 V1600 Z" fill="url(#gl)" stroke="#bfeee6" stroke-width="6" stroke-opacity=".75"/>
<path d="M610 1600 V1300 H1070 V1600 Z" fill="url(#liq)"/>
<path d="M610 1300 Q725 1280 840 1300 T1070 1300" fill="none" stroke="#c9ffe9" stroke-width="5" opacity=".8"/>
<ellipse cx="660" cy="1050" rx="22" ry="150" fill="#ffffff" opacity=".25" transform="rotate(8 660 1050)"/>
<circle cx="760" cy="1450" r="16" fill="#d8fff0" opacity=".6"/><circle cx="880" cy="1400" r="11" fill="#d8fff0" opacity=".6"/><circle cx="820" cy="1520" r="20" fill="#d8fff0" opacity=".5"/><circle cx="960" cy="1480" r="9" fill="#d8fff0" opacity=".6"/>
<!-- pedestal -->
<rect x="540" y="1600" width="600" height="46" rx="8" fill="#16383c" stroke="#7fd6c4" stroke-width="3"/>
<rect x="640" y="1646" width="400" height="64" fill="#0d2528" stroke="#3b8f8a" stroke-width="3"/>
<!-- tubos -->
<g transform="translate(0 -110)"><g fill="none" stroke="#7fd6c4" stroke-width="12" stroke-linecap="round" opacity=".85"><path d="M1090 1480 Q1230 1480 1260 1590 T1340 1690"/><path d="M590 1480 Q450 1480 420 1590 T340 1690"/></g>
<!-- matraces -->
<path d="M1280 1560 h120 v70 l70 120 q10 40 -30 40 h-200 q-40 0 -30 -40 l70 -120 z" fill="url(#liq)" stroke="#bfeee6" stroke-width="5"/>
<path d="M280 1560 h120 v70 l70 120 q10 40 -30 40 h-200 q-40 0 -30 -40 l70 -120 z" fill="url(#liq)" stroke="#bfeee6" stroke-width="5" />
</g>
<rect x="60" y="60" width="1560" height="2020" fill="none" stroke="#7fd6c4" stroke-width="5"/><rect x="85" y="85" width="1510" height="1970" fill="none" stroke="#7fd6c4" stroke-width="2"/>
<text x="840" y="250" text-anchor="middle" font-family="PT Serif" font-size="70" letter-spacing="14" fill="#9cf2d0">А. Р. БЕЛЯЕВ</text>
<text x="840" y="440" text-anchor="middle" font-family="PT Serif" font-weight="700" font-size="150" fill="#eafff8">Голова</text>
<text x="840" y="590" text-anchor="middle" font-family="PT Serif" font-weight="700" font-size="150" fill="#eafff8">профессора</text>
<text x="840" y="740" text-anchor="middle" font-family="PT Serif" font-weight="700" font-size="150" fill="#eafff8">Доуэля</text>
<text x="840" y="1840" text-anchor="middle" font-family="PT Serif" font-style="italic" font-size="68" fill="#9cf2d0">La cabeza del profesor Dowell</text>
<text x="840" y="1925" text-anchor="middle" font-family="PT Serif" font-size="48" fill="#eafff8">Edición bilingüe ruso–español</text>
<text x="840" y="1995" text-anchor="middle" font-family="PT Serif" font-size="42" fill="#9cf2d0">Capítulos 1 a 12</text></svg></body></html>'''
open('cover.html','w',encoding='utf8').write(svg)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1680,'height':2140});pg.goto('file:///home/claude/dow/cover.html');pg.screenshot(path='cover.png');b.close()
from PIL import Image
im=Image.open('cover.png').convert('RGB');print(im.size);im.save('cover.jpg',quality=88)
