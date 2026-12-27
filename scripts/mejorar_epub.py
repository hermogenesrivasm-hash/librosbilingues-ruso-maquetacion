#!/usr/bin/env python3
"""Mejora un EPUB bilingüe ya hecho: añade portada 1680x2140, estilo e-ink,
portadilla, «Cómo usar» y glosario, y (opcional) fuente PT Serif.
Uso: python3 mejorar_epub.py ENTRADA.epub SALIDA.epub
Ponga en la misma carpeta: portada.jpg, estilo.css, portadilla.html, como_usar.html, glosario.html
(y opcionalmente PTSerif-Regular/Italic/Bold/BoldItalic.ttf). No se envía nada a Internet."""
import sys,os,re,zipfile,posixpath
from lxml import etree
src,dst=sys.argv[1:3]; here=os.path.dirname(os.path.abspath(__file__))
rd=lambda n,m='rb':open(os.path.join(here,n),m).read()
OPF='http://www.idpf.org/2007/opf'; DC='http://purl.org/dc/elements/1.1/'
z=zipfile.ZipFile(src); files={n:z.read(n) for n in z.namelist()}
cont=etree.fromstring(files['META-INF/container.xml'])
opfp=cont.find('.//{*}rootfile').get('full-path'); base=posixpath.dirname(opfp)
J=lambda n:posixpath.join(base,n) if base else n
opf=etree.fromstring(files[opfp]); man=opf.find('{%s}manifest'%OPF); spine=opf.find('{%s}spine'%OPF)
def item(i,h,mt,props=None):
    e=etree.SubElement(man,'{%s}item'%OPF,id=i,href=h); e.set('media-type',mt)
    if props:e.set('properties',props)
    return e
def page(body,title,lang='es'):
    return ('<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" lang="%s" xml:lang="%s"><head><meta charset="utf-8"/><title>%s</title><link rel="stylesheet" type="text/css" href="estilo.css"/></head><body>%s</body></html>'%(lang,lang,title,body)).encode()
# estilo (se suma al existente; el nuevo va al final de cada página mediante enlace extra)
files[J('estilo.css')]=rd('estilo.css'); item('estilo_css','estilo.css','text/css')
# fuentes
fonts=[f for f in ('PTSerif-Regular','PTSerif-Italic','PTSerif-Bold','PTSerif-BoldItalic') if os.path.exists(os.path.join(here,f+'.ttf'))]
ff=''
for f in fonts:
    files[J('fonts/%s.ttf'%f)]=rd(f+'.ttf'); item('f_'+f,'fonts/%s.ttf'%f,'font/ttf')
    ff+='@font-face{font-family:"PT Serif";src:url(fonts/%s.ttf);font-weight:%s;font-style:%s}'%(f,'bold' if 'Bold' in f else 'normal','italic' if 'Italic' in f else 'normal')
files[J('estilo.css')]=(ff.encode()+files[J('estilo.css')])
# portada
files[J('images/cover.jpg')]=rd('portada.jpg'); item('cover_img','images/cover.jpg','image/jpeg','cover-image')
files[J('cover.xhtml')]=('<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops"><head><title>Portada</title><style>html,body{margin:0;padding:0}svg{display:block}</style></head><body epub:type="cover"><svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" version="1.1" width="100%" height="100%" viewBox="0 0 1680 2140" preserveAspectRatio="xMidYMid meet"><image width="1680" height="2140" xlink:href="images/cover.jpg"/></svg></body></html>').encode()
item('cover_x','cover.xhtml','application/xhtml+xml','svg')
meta=opf.find('{%s}metadata'%OPF); etree.SubElement(meta,'{%s}meta'%OPF,name='cover',content='cover_img')
# páginas nuevas
files[J('portadilla.xhtml')]=page(rd('portadilla.html','r' ) if False else open(os.path.join(here,'portadilla.html'),encoding='utf8').read(),'Portadilla'); item('portadilla','portadilla.xhtml','application/xhtml+xml')
files[J('como_usar.xhtml')]=page(open(os.path.join(here,'como_usar.html'),encoding='utf8').read(),'Cómo usar este libro'); item('comousar','como_usar.xhtml','application/xhtml+xml')
files[J('glosario.xhtml')]=page(open(os.path.join(here,'glosario.html'),encoding='utf8').read(),'Glosario'); item('glosario','glosario.xhtml','application/xhtml+xml')
# spine: portada, portadilla, cómo usar al principio; glosario al final
def ir(i):return etree.Element('{%s}itemref'%OPF,idref=i)
for k,i in enumerate(('cover_x','portadilla','comousar')): spine.insert(k,ir(i))
spine.append(ir('glosario'))
# enlazar el estilo nuevo en todas las páginas de contenido y fijar fuente de cuerpo
for it in man.findall('{%s}item'%OPF):
    if it.get('media-type')=='application/xhtml+xml' and it.get('id') not in ('cover_x','portadilla','comousar','glosario') and 'nav' not in (it.get('properties') or ''):
        n=J(it.get('href')); s=files[n].decode('utf8')
        if 'estilo.css' not in s: s=s.replace('</head>','<link rel="stylesheet" type="text/css" href="estilo.css"/></head>',1)
        files[n]=s.encode('utf8')
# nav y ncx
for it in man.findall('{%s}item'%OPF):
    if 'nav' in (it.get('properties') or ''):
        n=J(it.get('href')); s=files[n].decode('utf8')
        s=s.replace('<ol>','<ol><li><a href="cover.xhtml">Portada</a></li><li><a href="como_usar.xhtml">Cómo usar este libro</a></li>',1).replace('</ol>','<li><a href="glosario.xhtml">Glosario</a></li></ol>',1)
        files[n]=s.encode('utf8')
files[opfp]=etree.tostring(opf,xml_declaration=True,encoding='utf-8')
with zipfile.ZipFile(dst,'w') as o:
    o.writestr('mimetype','application/epub+zip',compress_type=zipfile.ZIP_STORED)
    for n,d in files.items():
        if n!='mimetype':o.writestr(n,d,compress_type=zipfile.ZIP_DEFLATED)
print('Listo:',dst)
