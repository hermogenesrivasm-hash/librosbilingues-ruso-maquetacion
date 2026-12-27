#!/usr/bin/env python3
"""Encabezados de parte (division de Barcelo) para el EPUB bilingue de Picnic.
Uso:
  python3 partes_epub.py ENTRADA.epub SALIDA.epub
      -> pone el encabezado de la parte 1 y unifica Shujart -> Shuhart en el texto en espanol
  python3 partes_epub.py ENTRADA.epub SALIDA.epub --parte 2 --antes-de 120
      -> ademas inserta el encabezado de la parte 2 antes del pasaje 120
         (pasaje 1 = primer par ruso/espanol despues del encabezado de la parte 1)
  Para la parte 3 anade --titulo-es "..." --titulo-ru "..." (copialos de tu libro)."""
import sys,re,zipfile,argparse
ap=argparse.ArgumentParser();ap.add_argument('src');ap.add_argument('dst')
ap.add_argument('--parte',type=int);ap.add_argument('--antes-de',type=int)
ap.add_argument('--titulo-es');ap.add_argument('--titulo-ru');a=ap.parse_args()
P={1:('Рэ́дрик Шуха́рт, два́дцать три го́да, холо́ст, лабора́нт Междунаро́дного институ́та внеземны́х культу́р',
      'Redrick Shuhart, veintitrés años, soltero, ayudante de laboratorio en el Instituto Internacional de Culturas Extraterrestres. (División de Harmont)'),
   2:('Рэ́дрик Шуха́рт, два́дцать во́семь лет, жена́т, без определённых заня́тий','Redrick Shuhart, veintiocho años, casado, sin ocupación permanente'),
   4:('Рэ́дрик Шуха́рт, три́дцать оди́н год','Redrick Shuhart, treinta y un años')}
z=zipfile.ZipFile(a.src);F={n:z.read(n) for n in z.namelist()};order=z.namelist()
acc='\u0301' in ''.join(F[n].decode('utf8','ignore') for n in F if n.endswith('.xhtml') and 'nav' not in n)
def T(n):
    ru,es=P.get(n,(None,None))
    if n==a.parte and a.titulo_es:ru,es=a.titulo_ru or '',a.titulo_es
    if ru is None:sys.exit(f'La parte {n} no tiene titulo predefinido: usa --titulo-es y --titulo-ru')
    if not acc:ru=ru.replace('\u0301','')
    return ru,es
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;')
def h2(ru,es,id_=None):
    i=f' id="{id_}"' if id_ else ''
    return f'<h2{i}><span lang="ru" xml:lang="ru">{esc(ru)}</span><br/><span class="h">{esc(es)}</span></h2>'
opf=[n for n in F if n.endswith('.opf')][0];base=opf.rsplit('/',1)[0]+'/' if '/' in opf else ''
O=F[opf].decode();man=dict(re.findall(r'<item [^>]*?id="([^"]+)"[^>]*?href="([^"]+)"',O))
man.update({k:v for v,k in re.findall(r'<item [^>]*?href="([^"]+)"[^>]*?id="([^"]+)"',O)})
spine=[base+man[i] for i in re.findall(r'<itemref idref="([^"]+)"',O)]
# parte 1: buscar el h2 que lleva el nombre del protagonista
f1=None
for n in spine:
    t=F[n].decode()
    m=re.search(r'<h2[^>]*>(?:(?!</h2>).)*Shu[jh]art(?:(?!</h2>).)*</h2>',t,re.S)
    if m:f1=n;F[n]=t.replace(m.group(0),h2(*T(1))).encode();break
if not f1:sys.exit('No encontre el encabezado de la parte 1 (Redrick Shujart...)')
ES=T(1)[1]
def before(href,after,hpos):
    f,_,fr=href.partition('#');f=base+f
    if spine.index(f)<spine.index(after):return True
    if spine.index(f)>spine.index(after):return False
    if not fr:return True
    m=re.search(r'id="'+re.escape(fr)+'"',F[f].decode());return bool(m) and m.start()<hpos
def retoc(old_pat,new,href,after=None,fid=None,hpos=0):
    nav=[n for n in F if n.endswith('nav.xhtml')][0];ncx=[n for n in F if n.endswith('.ncx')][0]
    t=F[nav].decode()
    if old_pat:t=re.sub(r'(<a href="[^"]*">)[^<]*'+old_pat+r'[^<]*(</a>)',lambda m:m.group(1)+esc(new)+m.group(2),t)
    else:
        items=list(re.finditer(r'<li><a href="([^"#]+)[^"]*">[^<]*</a></li>',t));pos=None
        for it in items:
            if before(re.search(r'href="([^"]*)"',it.group(0)).group(1),after,hpos):pos=it.end()
        t=t[:pos]+f'<li><a href="{href}">{esc(new)}</a></li>'+t[pos:]
    F[nav]=t.encode()
    c=F[ncx].decode()
    if old_pat:c=re.sub(r'(<text>)[^<]*'+old_pat+r'[^<]*(</text>)',lambda m:m.group(1)+esc(new)+m.group(2),c)
    else:
        pts=list(re.finditer(r'<navPoint .*?</navPoint>',c,re.S));pos=None
        for p in pts:
            if before(re.search(r'src="([^"]*)"',p.group(0)).group(1),after,hpos):pos=p.end()
        c=c[:pos]+f'<navPoint id="np_{fid}" playOrder="0"><navLabel><text>{esc(new)}</text></navLabel><content src="{href}"/></navPoint>'+c[pos:]
        k=[0]
        c=re.sub(r'playOrder="\d+"',lambda m:(k.__setitem__(0,k[0]+1) or f'playOrder="{k[0]}"'),c)
    F[ncx]=c.encode()
retoc('Shujart',ES,None)
# unificar nombre solo en el texto en espanol
cnt=0
for n in spine:
    t=F[n].decode()
    if 'Shujart' in t:cnt+=t.count('Shujart');F[n]=t.replace('Shujart','Shuhart').encode()
if a.parte:
    if not a.antes_de:sys.exit('Falta --antes-de N')
    if a.parte==1:sys.exit('La parte 1 ya esta puesta')
    ru,es=T(a.parte);k=0;done=False
    for n in spine[spine.index(f1):]:
        t=F[n].decode()
        if n==f1:t_start=t.index('</h2>')
        else:t_start=0
        ms=[m for m in re.finditer(r'<p class="ru"',t) if m.start()>=t_start]
        if k+len(ms)>=a.antes_de:
            m=ms[a.antes_de-k-1];fid=f'parte{a.parte}'
            F[n]=(t[:m.start()]+h2(ru,es,fid)+'\n'+t[m.start():]).encode()
            retoc(None,es,f'{n[len(base):]}#{fid}',after=n,fid=fid,hpos=m.start());done=True;break
        k+=len(ms)
    if not done:sys.exit(f'El libro solo tiene {k} pasajes')
with zipfile.ZipFile(a.dst,'w') as o:
    o.writestr('mimetype',F['mimetype'],zipfile.ZIP_STORED)
    for n in order:
        if n!='mimetype':o.writestr(n,F[n],zipfile.ZIP_DEFLATED)
print('Listo. Parte 1 actualizada;','nombre unificado en',cnt,'sitios;','parte %d insertada'%a.parte if a.parte else '')
