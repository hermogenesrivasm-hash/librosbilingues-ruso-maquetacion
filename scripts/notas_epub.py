#!/usr/bin/env python3
"""Inserta notas emergentes de estudio (vocabulario coloquial, jerga de la Zona, realia)
en los párrafos rusos de un EPUB bilingüe. Cada nota se enlaza en la 1.ª aparición de la palabra.
Uso: python3 notas_epub.py ENTRADA.epub SALIDA.epub
Requisito: pip install lxml. Todo se ejecuta en tu equipo; las definiciones son propias."""
import sys,re,zipfile,posixpath
from lxml import etree
# (id, regex sobre el ruso sin acentos, palabra que se muestra, definición en español)
E=[
("veshka",r"вешк\w*","вешка","<b>baliza, jalón</b>: poste con número que marca la ruta segura. De <i>вешать</i>, «colgar, poner». <i>Провешивать дорогу</i> = «balizar un camino»."),
("galosha",r"галош\w*","галоша","<b>galocha</b>: chanclo de goma que se pone sobre el zapato. Aquí es el apodo en broma del vehículo volador, la «летучая галоша»."),
("voshebojka",r"вошебойк\w*","вошебойка","<b>cámara de despiojado</b>: de <i>вошь</i> («piojo») y <i>бить</i> («matar, golpear»). Aquí, el puesto de desinfección por el que pasa el equipo al salir de la Zona; su nombre «científico» es <i>санитарный автомат</i>."),
("kursograf",r"курсограф\w*","курсограф","<b>cursógrafo</b>: palabra técnica inventada (<i>курс</i> «rumbo» + <i>-граф</i>). Aparato de a bordo que guía el vehículo por la ruta exacta."),
("gravikonc",r"гравиконцентрат\w*","гравиконцентрат","<b>gravi-concentrado</b>: término «científico» del libro para la anomalía gravitatoria que el stalker llama <i>комариная плешь</i>."),
("komarin",r"комарин\w+ плеш\w*","комариная плешь","<b>«calva de mosquito»</b>: zona donde la gravedad aumenta de golpe y aplasta lo que entra. <i>Плешь</i> es «calva, claro sin pelo»; <i>комариный</i>, «de mosquito»."),
("studen",r"студ[её]н[ьяюе]\w*","студень","<b>gelatina</b>; también el plato ruso de carne en gelatina. <i>Ведьмин студень</i> = «gelatina de bruja», sustancia peligrosa que sale de los sótanos de la Zona."),
("zhguch",r"жгуч\w+ пух\w*","жгучий пух","<b>«pelusa ardiente»</b>: <i>жгучий</i> = «abrasador»; <i>пух</i> = «pelusa, plumón». Filamentos que flotan en el aire de la Zona y queman la piel."),
("pustyshka",r"пустышк\w*","пустышка","<b>cosa vacía</b>; también «chupete» de bebé. En la novela, objeto de la Zona formado por dos discos que se mantienen separados por una fuerza desconocida."),
("stalker",r"сталкер\w*","сталкер","<b>stalker</b>: del inglés <i>to stalk</i> («acechar»). Quien entra ilegalmente en la Zona para sacar objetos y venderlos."),
("prishelec",r"пришельц\w*","пришелец","<b>visitante, extraterrestre</b>: de <i>прийти</i> («venir, llegar»). Literalmente «el que ha llegado»."),
("poseschenie",r"посещени\w*","посещение","<b>visita</b>: la «Visita» de los extraterrestres; también la visita de cortesía. El título juega con ese sentido."),
("speckostyum",r"спецкостюм\w*","спецкостюм","<b>traje especial</b>: <i>спец-</i> abrevia <i>специальный</i>. Ropa protectora para entrar en la Zona."),
("gaika",r"гаечк\w*|гайк\w*","гайка","<b>tuerca</b>; <i>гаечка</i> es el diminutivo cariñoso. Los stalkers las lanzan para comprobar si el camino es seguro."),
("chumnoy",r"чумн\w+","чумной","<b>de la peste</b>: de <i>чума</i> («peste»). El «Чумной квартал» es el Barrio de la Peste."),
("chumka",r"чумк\w*","чумка","<b>moquillo</b> (enfermedad de los perros); en lenguaje popular, enfermedad grave que se pega. Aquí, la enfermedad que sufre un stalker tras la Zona."),
("budoar",r"будуар\w*","будуар","<b>tocador de señora</b>, del francés <i>boudoir</i>. Aquí es un apodo irónico de una sala del instituto."),
("zabralo",r"забрал\w*","забрало","<b>visera</b> del casco (originalmente, de la armadura medieval). <i>Опустить забрала</i> = «bajar las viseras»."),
("provodnaya",r"проходн\w+","проходная","<b>garita de control</b>: la entrada con vigilancia de una fábrica o instituto."),
("benzovoz",r"бензовоз\w*","бензовоз","<b>camión cisterna</b> de gasolina (<i>бензин</i> + <i>возить</i>, «transportar»)."),
("samosval",r"самосвал\w*","самосвал","<b>camión volquete</b> (coloq.): <i>само-</i> «solo» + <i>сваливать</i>, «volcar»."),
("pyatipud",r"пятипудов\w*","пятипудовый","<b>de cinco puds</b>: el <i>пуд</i> es una medida rusa antigua (unos 16,4 kg), así que una pesa de unos 82 kg."),
("poluchmya",r"мигом","мигом","<b>en un instante</b> (coloq.)."),
("ish",r"\bишь\b","ишь","<b>¡mira!</b>: interjección coloquial de sorpresa o desaprobación."),
("nishkni",r"нишкни","нишкни","<b>¡silencio!, ¡chitón!</b>: imperativo popular y algo anticuado."),
("dyoru",r"\bдёру\b","дёру дал","<b>dar el piro</b>: <i>дать дёру</i> = «salir corriendo» (pop.)."),
("grobanul",r"гробан\w+","гробануться","<b>matarse, estamparse</b> (pop.): de <i>гроб</i>, «ataúd»."),
("dolbanut",r"долбан\w+","долбануть","<b>golpear fuerte</b> (pop., algo vulgar)."),
("naportachit",r"напортач\w+","напортачить","<b>hacer una chapuza, meter la pata</b> (pop.)."),
("sverzit",r"сверз\w+","сверзиться","<b>caerse de golpe desde arriba</b> (coloq.)."),
("smotatsya",r"смота\w+ся|смотал\w*","смотаться","<b>ir y volver rápido, largarse</b> (coloq.)."),
("sterva",r"стерв[аыуе]\b","стерва","<b>desgraciada, canalla</b> (insulto fuerte). Aquí, dicho de un objeto pesado y fastidioso."),
("poganka",r"поганк\w*","поганка","<b>seta venenosa</b>; como insulto, «bicho asqueroso»."),
("svoloch",r"сволоч\w*","сволочь","<b>canalla</b> (insulto fuerte)."),
("khren",r"хрен\w*","хрен","<b>rábano picante</b>; en <i>«хрен его знает»</i> y <i>«ни хрена»</i> es un eufemismo vulgar: «y yo qué sé», «nada de nada»."),
("khailo",r"хайл\w*","хайло","<b>boca, jeta</b> (muy vulgar)."),
("bashka",r"башк\w*|башку","башка","<b>cabeza, coco</b> (pop.)."),
("dermo",r"дерьм\w*","дерьмо","<b>mierda</b> (vulgar)."),
("shibko",r"шибко","шибко","<b>mucho, muy</b> (pop., regional)."),
("bednyaga",r"бедняг\w*","бедняга","<b>pobre diablo</b>, con simpatía o lástima."),
("ukhmyl",r"ухмыл\w+|ухмыльн\w+","ухмыляться","<b>sonreír con sorna, con aire burlón</b>."),
("karachki",r"карачк\w*","на карачках","<b>a cuatro patas</b> (coloq.)."),
("kortochki",r"корточк\w*","корточки","<b>cuclillas</b>: <i>на корточках</i> = «en cuclillas»."),
("nervishki",r"нервишк\w*","нервишки","<b>nervios</b>, diminutivo coloquial de <i>нервы</i>, con matiz de «mis pobres nervios»."),
("golubushka",r"голубушк\w*","голубушка","<b>querida, cariño</b>: trato afectuoso, a veces condescendiente."),
("molodec",r"молодец\b|молодц\w+","молодец","<b>¡bien hecho!</b>: se dice a un hombre o a una mujer que lo ha hecho bien. Literalmente, «buen mozo»."),
("etakiy",r"этаки\w+|\bэтак\b","этакий","<b>tal, semejante</b> (coloq.): <i>этак</i> = «así, de esa manera»."),
("tikhonechko",r"тихонечк\w*|тихонечко|тихонько|потихоньку\w*","тихонечко","<b>despacito, bajito</b>: adverbios en diminutivo, muy coloquiales."),
("promezhdu",r"промежд\w+","промежду","<b>entre</b> (pop.): forma coloquial de <i>между</i>."),
("srodu",r"\bсроду\b","сроду","<b>en la vida, jamás</b> (coloq.)."),
("upokoy",r"упокой\w*","упокой","<b>«упокой, Господи, его душу»</b>: fórmula ortodoxa, «Dios lo tenga en su gloria»."),
("negr",r"негр\w*","как у негра в ухе","<b>«темно, как у негра в ухе»</b>: dicho coloquial, «oscuro como boca de lobo». <i>Негр</i> era una palabra común en ruso de la época; hoy suena ofensiva."),
("holuy",r"холу\w+","холуй","<b>lacayo, adulador servil</b> (despectivo)."),
("lafa",r"\bлаф\w*","лафа","<b>chollo, vida regalada</b> (coloq.)."),
("riskovyj",r"рисков\w+","рисковый","<b>arriesgado, temerario</b>; como sustantivo, «los que se arriesgan» (coloq.)."),
("smelchak",r"смельчак\w*","смельчак","<b>valiente, intrépido</b>."),
("zapoved",r"заповед\w*","заповедь","<b>mandamiento</b> (palabra de la Biblia). <i>Заповедь сталкера</i> = «regla de oro del stalker», dicho con tono casi religioso."),
("chertik",r"чёртик\w*","чёртик","<b>diablillo</b>. <i>Пылевые чёртики</i> son los «diablillos de polvo», o sea, pequeños remolinos."),
("mochalo",r"мочал\w*","мочало","<b>estopa, estropajo</b> de fibra vegetal."),
("obvyknutsya",r"обвык\w+","обвыкнуться","<b>acostumbrarse</b> (coloq.)."),
("zameshkatsya",r"замешк\w+","замешкаться","<b>demorarse, titubear</b> un momento."),
("dokonat",r"доконал\w*|доконат\w*","доконать","<b>acabar con, agotar del todo</b> (coloq.)."),
("porazmyslit",r"поразмысл\w+","поразмыслить","<b>reflexionar un rato</b>."),
("dikovinny",r"диковинн\w+","диковинный","<b>extraño, curioso, raro</b>."),
("pogodit",r"погод(?:и|ите|ить|ил\w*|ю)\b","погодить","<b>esperar un poco</b> (coloq.): <i>погоди</i> = «espera»."),
("vovsyu",r"вовсю","вовсю","<b>a todo gas, a más no poder</b>."),
("obmeret",r"обмер\w+","обмереть","<b>quedarse helado, paralizado</b> de miedo o sorpresa."),
("zakryakhtet",r"закряхт\w+","закряхтеть","<b>ponerse a gruñir</b> por el esfuerzo."),
("slykhat",r"слыхал\w*|слыхат\w*|слыхив\w+","слыхать","<b>oír</b>: forma coloquial de <i>слышать</i>."),
("yorzat",r"ёрза\w+","ёрзать","<b>moverse inquieto</b> sin parar en un sitio."),
("zakurit",r"закур\w+","закурить","<b>encender un cigarrillo</b>, ponerse a fumar (verbo perfectivo)."),
("sterviatnik",r"стервятник\w*","Стервятник","<b>buitre</b>. <i>Стервятник Барбридж</i> es el apodo de un stalker, «el Buitre»."),
("sliznyak",r"слизняк\w*","Слизняк","<b>babosa</b>; como apodo, el nombre de un stalker."),
("zapyataya",r"запятая","Запятая","<b>coma</b> (signo de puntuación); aquí, apodo burlón de un maestro."),
("korotyshka",r"коротыш\w*","Коротышка","<b>retaco, bajito</b>. <i>Линдон-Коротышка</i> = «Lindon el Retaco»."),
("pro_nauchnomu",r"по-научному","по-научному","<b>«en términos científicos»</b>, dicho con ironía."),
("mat_chestnaya",r"мать честная","мать честная","<b>¡madre mía!</b>: exclamación coloquial de sorpresa."),
("s_bogom",r"с богом","с богом","<b>«con Dios»</b>: fórmula tradicional para empezar o despedir."),
("premialny",r"премиальн\w+","премиальные","<b>prima, plus</b>: dinero extra que se da por un trabajo peligroso o bien hecho."),
]
XNS='http://www.w3.org/1999/xhtml';XL='{http://www.w3.org/XML/1998/namespace}lang'
AC='\u0301';LET='А-Яа-яЁё'
RX=[(i,re.compile('(?i)(?<![%s])(?:%s)(?![%s])'%(LET,r,LET)),h,d) for i,r,h,d in E]
def strip_map(s):
    o=[];m=[]
    for k,c in enumerate(s):
        if c!=AC:o.append(c);m.append(k)
    return ''.join(o),m
def lang(e):
    while e is not None:
        l=e.get(XL) or e.get('lang')
        if l:return l
        e=e.getparent()
src,dst=sys.argv[1:3]
z=zipfile.ZipFile(src);f={n:z.read(n) for n in z.namelist()}
opfp=etree.fromstring(f['META-INF/container.xml']).find('.//{*}rootfile').get('full-path')
base=posixpath.dirname(opfp);J=lambda n:posixpath.join(base,n) if base else n
O='{http://www.idpf.org/2007/opf}'
opf=etree.fromstring(f[opfp]);man=opf.find(O+'manifest');spine=opf.find(O+'spine')
used={};notes=[]
def place(slot_el,kind,fname):
    txt=getattr(slot_el,kind)
    while txt:
        s,mp=strip_map(txt);best=None
        for i,rx,h,d in RX:
            if i in used:continue
            m=rx.search(s)
            if m and (best is None or m.start()<best[0].start()):best=(m,i,h,d)
        if not best:break
        m,i,h,d=best;a=mp[m.start()];b=mp[m.end()-1]+1
        while b<len(txt) and txt[b]==AC:b+=1
        a_el=etree.Element('{%s}a'%XNS,nsmap={'epub':'http://www.idpf.org/2007/ops'});a_el.set('{http://www.idpf.org/2007/ops}type','noteref')
        a_el.set('class','nr');a_el.set('id','r_'+i);a_el.set('href','notas.xhtml#n_'+i);a_el.text=txt[a:b]
        a_el.tail=txt[b:]
        if kind=='text':
            slot_el.text=txt[:a];slot_el.insert(0,a_el)
        else:
            par=slot_el.getparent();slot_el.tail=txt[:a];par.insert(par.index(slot_el)+1,a_el)
        used[i]=fname;notes.append((i,h,d));slot_el=a_el;kind='tail';txt=a_el.tail
def walk(el,fname):
    place(el,'text',fname)
    for c in list(el):
        if isinstance(c.tag,str) and c.tag!='{%s}a'%XNS:walk(c,fname)
        place(c,'tail',fname)
for it in man.findall(O+'item'):
    n=J(it.get('href'))
    if it.get('media-type')!='application/xhtml+xml' or 'nav' in (it.get('properties') or '') or posixpath.basename(n) in('cover.xhtml','notas.xhtml'):continue
    t=etree.fromstring(f[n]);ch=False
    for p in t.iter('{%s}p'%XNS):
        if (lang(p) or '').startswith('ru') and not (p.get('class')=='es'):
            before=len(notes);walk(p,posixpath.basename(n));ch|=len(notes)>before
    if ch:
        if not t.xpath('//x:head/x:link[@href="estilo.css"]',namespaces={'x':XNS}):pass
        f[n]=etree.tostring(t,xml_declaration=True,encoding='utf-8')
nx=''.join('<aside epub:type="footnote" id="n_%s"><p><b lang="ru" xml:lang="ru">%s</b> — <span lang="es" xml:lang="es">%s</span> <a class="back" href="%s#r_%s">↩</a></p></aside>'%(i,h,d,used[i],i) for i,h,d in notes)
f[J('notas.xhtml')]=('<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="es" xml:lang="es"><head><meta charset="utf-8"/><title>Notas</title><link rel="stylesheet" type="text/css" href="estilo.css"/></head><body><h2>Notas de estudio</h2>%s</body></html>'%nx).encode()
e=etree.SubElement(man,O+'item',id='notas_x',href='notas.xhtml');e.set('media-type','application/xhtml+xml')
ir=etree.SubElement(spine,O+'itemref',idref='notas_x')
f[opfp]=etree.tostring(opf,xml_declaration=True,encoding='utf-8')
with zipfile.ZipFile(dst,'w') as o:
    o.writestr('mimetype','application/epub+zip',compress_type=zipfile.ZIP_STORED)
    for n,d in f.items():
        if n!='mimetype':o.writestr(n,d,compress_type=zipfile.ZIP_DEFLATED)
print('Notas insertadas: %d de %d posibles'%(len(notes),len(E)))
