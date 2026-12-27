#!/usr/bin/env python3
"""Pone acentos (tildes de estrés) al ruso de un EPUB bilingüe.
Acentúa solo los bloques con lang="ru" (o clase ru); el español no se toca.
Uso: python3 acentuar_epub.py ENTRADA.epub SALIDA.epub
Requisitos: pip install silero-stress lxml   (la 1.ª vez descarga el modelo)
Todo se ejecuta en tu equipo."""
import sys,re,zipfile,posixpath
from lxml import etree
from silero_stress import load_accentor
acc=load_accentor()
VOW='аеёиоуыэюяАЕЁИОУЫЭЮЯ'
OVR={'все','всех','ноздрей','небытие'}   # palabras que Silero acentúa mal; añade las tuyas
X='http://www.w3.org/1999/xhtml'; XL='{http://www.w3.org/XML/1998/namespace}lang'
def stress(txt):
    if not re.search('[а-яё]',txt,re.I):return txt
    out=acc(txt,put_stress=True,put_yo=True)
    # '+' va delante de la vocal acentuada -> vocal + U+0301; sin marcar monosílabos ni ё
    def fix(m):
        v=m.group(1)
        return v if v in 'ёЁ' else v+'\u0301'
    out=re.sub(r'\+(['+VOW+'])',fix,out)
    # revertir palabras de OVR
    def rv(m):
        w=m.group(0);b=w.replace('\u0301','')
        return b if b.lower() in OVR else w
    out=re.sub(r'[А-Яа-яЁё\u0301]+',rv,out)
    # monosílabos: quitar acento (se cuentan las vocales de la palabra entera)
    def mono(m):
        w=m.group(0)
        return w.replace('\u0301','') if len(re.findall('['+VOW+']',w))<2 else w
    out=re.sub(r'[А-Яа-яЁё\u0301]+',mono,out)
    return out
def lang(e):
    while e is not None:
        l=e.get(XL) or e.get('lang')
        if l:return l
        e=e.getparent()
def proc(e):
    if e.text:e.text=stress(e.text)
    for c in e:
        if isinstance(c.tag,str):proc(c)
        if c.tail:c.tail=stress(c.tail)
zin=zipfile.ZipFile(sys.argv[1]);zo=zipfile.ZipFile(sys.argv[2],'w')
zo.writestr('mimetype','application/epub+zip',compress_type=zipfile.ZIP_STORED)
n=0
for i in zin.infolist():
    if i.filename=='mimetype':continue
    d=zin.read(i.filename)
    if i.filename.endswith('.xhtml') and not i.filename.endswith('nav.xhtml'):
        t=etree.fromstring(d)
        for p in t.iter('{%s}p'%X,'{%s}h1'%X,'{%s}h2'%X,'{%s}h3'%X):
            if (lang(p) or '').startswith('ru'):
                proc(p);n+=1
        d=etree.tostring(t,xml_declaration=True,encoding='utf-8')
    zo.writestr(i.filename,d,compress_type=zipfile.ZIP_DEFLATED)
zo.close();print('Bloques en ruso acentuados:',n)
