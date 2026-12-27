#!/usr/bin/env python3
"""Añade marcadores al índice cada N pares ruso-español del texto principal.
Uso: python3 marcadores_epub.py ENTRADA.epub SALIDA.epub [N=25] [archivo=OEBPS/c2.xhtml]
Requisito: pip install lxml. Se ejecuta en tu equipo."""
import sys,re,zipfile
from lxml import etree
src,dst=sys.argv[1:3];N=int(sys.argv[3]) if len(sys.argv)>3 else 25
tgt=sys.argv[4] if len(sys.argv)>4 else 'OEBPS/c2.xhtml'
X='http://www.w3.org/1999/xhtml'
z=zipfile.ZipFile(src);f={n:z.read(n) for n in z.namelist()}
t=etree.fromstring(f[tgt]);ru=[p for p in t.iter('{%s}p'%X) if p.get('class')=='ru']
marks=[]
for i in range(0,len(ru),N):
    ru[i].set('id','m%d'%(i//N+1));marks.append((i+1,min(i+N,len(ru)),'m%d'%(i//N+1)))
f[tgt]=etree.tostring(t,xml_declaration=True,encoding='utf-8')
base=tgt.split('/')[-1];lab=lambda a,b:'Pasajes %d–%d'%(a,b)
nav=f['OEBPS/nav.xhtml'].decode('utf8')
sub='<ol>'+''.join('<li><a href="%s#%s">%s</a></li>'%(base,m,lab(a,b)) for a,b,m in marks)+'</ol>'
nav,k=re.subn(r'(<li><a href="%s">[^<]*</a>)(</li>)'%re.escape(base),lambda m:m.group(1)+sub+m.group(2),nav,count=1)
assert k==1,'No encontré la entrada del texto principal en nav.xhtml'
f['OEBPS/nav.xhtml']=nav.encode('utf8')
# toc.ncx (lectores antiguos): añadir al final
if 'OEBPS/toc.ncx' in f:
    n=f['OEBPS/toc.ncx'].decode('utf8');po=len(re.findall('<navPoint',n))
    extra=''.join('<navPoint id="mk%s" playOrder="%d"><navLabel><text>%s</text></navLabel><content src="%s#%s"/></navPoint>'%(m,po+1+j,lab(a,b),base,m) for j,(a,b,m) in enumerate(marks))
    f['OEBPS/toc.ncx']=n.replace('</navMap>',extra+'</navMap>').encode('utf8')
with zipfile.ZipFile(dst,'w') as o:
    o.writestr('mimetype','application/epub+zip',compress_type=zipfile.ZIP_STORED)
    for n,d in f.items():
        if n!='mimetype':o.writestr(n,d,compress_type=zipfile.ZIP_DEFLATED)
print('Marcadores añadidos:',len(marks))
