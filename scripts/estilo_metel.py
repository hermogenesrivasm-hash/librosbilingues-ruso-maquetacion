#!/usr/bin/env python3
"""Cambia el estilo de un EPUB bilingüe al de «Метель»: ruso normal, español en cursiva
más pequeño, gris y con barra vertical a la izquierda.
Uso: python3 estilo_metel.py ENTRADA.epub SALIDA.epub   (no se necesita nada más que Python)"""
import sys,re,zipfile
CSS='''
html,body{margin:0;padding:0}
body{font-family:"PT Serif",serif;line-height:1.5;margin:0 3%;color:#000}
h1,h2,h3{font-weight:700;page-break-after:avoid;break-after:avoid}
h1{text-align:center;font-size:2.2em;margin:1.2em 0 .2em}
h2{text-align:center;font-size:1.25em;margin:1.4em 0 1.2em}
h3{font-size:1.05em;margin:1.4em 0 .4em;border-bottom:1px solid #777;padding-bottom:.15em}
p.ru{margin:1.1em 0 0;font-size:1.1em;line-height:1.55;font-weight:400;font-style:normal;text-align:left;text-indent:0;padding-left:0;color:#000;page-break-after:avoid;break-after:avoid}
p.es{margin:.15em 0 .85em 0;font-size:.9em;line-height:1.45;font-style:italic;font-weight:400;color:#333;border-left:2px solid #777;padding-left:.6em;text-align:left;text-indent:0;page-break-inside:avoid;break-inside:avoid}
.small{font-size:.88em;line-height:1.45}
.tp{padding-top:22%;text-align:center}
.tp p{margin:.3em 0;border:0;padding:0;font-style:normal;color:#000;font-size:1em}
.tp .au{font-size:1.15em;letter-spacing:.2em;margin-bottom:2.2em}
.tp .t1{font-size:2.6em;font-weight:700;letter-spacing:.03em;margin:0}
.tp .t2{font-size:1.4em;font-style:italic;margin:.3em 0 1.4em}
a.nr{color:#000;text-decoration:underline;text-decoration-style:dotted;-webkit-tap-highlight-color:transparent}
a.nr:link,a.nr:visited,a.nr:hover,a.nr:active,a.nr:focus{color:#000;background:transparent;outline:none}
div.entry{margin:.55em 0;font-size:.95em}
aside,aside p{margin:.3em 0;border:0;padding:0;font-style:normal;color:#000;font-size:.95em}
.back{text-decoration:none;color:#000}
nav ol{list-style:none;padding-left:0}nav li{margin:.5em 0}
'''
src,dst=sys.argv[1:3];z=zipfile.ZipFile(src);n=0
with zipfile.ZipFile(dst,'w') as o:
    o.writestr('mimetype','application/epub+zip',compress_type=zipfile.ZIP_STORED)
    for i in z.infolist():
        if i.filename=='mimetype':continue
        d=z.read(i.filename)
        if i.filename.endswith('estilo.css'):
            s=d.decode('utf8');ff=''.join(re.findall(r'@font-face\{[^}]*\}',s))
            d=(ff+CSS).encode('utf8');n+=1
        o.writestr(i.filename,d,compress_type=zipfile.ZIP_DEFLATED)
print('Estilo cambiado en %d archivo(s) estilo.css'%n)
