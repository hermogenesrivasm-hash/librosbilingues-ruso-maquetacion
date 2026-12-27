# Reglas de maquetación

## Formato EPUB
- EPUB 3 hecho a mano: `mimetype` primero y sin comprimir; `nav.xhtml`, `toc.ncx`, `content.opf`.
- **Etiqueta de idioma** en cada párrafo y cada celda de tabla (`lang` y `xml:lang`): `ru`, `es`, `zh-Hans`, `tr`. Comprobar que no queda ningún bloque sin idioma efectivo.
- **Portada** de 1680×2140 px, diseño original (nunca imitar una portada comercial ni usar personajes o marcas).
- **Notas emergentes:** `<a epub:type="noteref" class="nr" id="r_ID" href="notes.xhtml#n_ID">` y `<aside epub:type="footnote" id="n_ID">` con enlace de vuelta (`class="back"`).
- **Fuente:** PT Serif incrustada (Regular, Italic, Bold, BoldItalic) para que los acentos se vean bien en la Boox.
- **Estilo:** ruso en peso normal (1.1em); traducción en cursiva (.9em), gris #333, con barra vertical a la izquierda (`border-left:2px solid #777; padding-left:.6em`).
- Un EPUB por obra. Versión con acentos y sin acentos cuando aplique.

## Contenido
- Texto ruso original, sin modificar.
- **Traducción fiel a la palabra rusa** (el estudiante enlaza palabra con palabra). El contexto histórico y cultural va en la nota.
- Evitar falsos amigos en la lengua de destino (ej. 陪审员 para *заседатель*).
- Definiciones y notas **contrastadas con fuentes rusas de referencia** (MAS, Ushakov, Dal, *Словарь языка Пушкина*, Brockhaus-Efron). No usar diccionarios ru–es en construcción como fuente.
- **Formas antiguas**: marcar palabras arcaicas, poéticas o con otra ortografía actual (gerundios en -шед/-ши, instrumentales en -ою/-ею/-ию, *страстию*, etc.) y añadir nota.
- Alineación frase a frase: mismo número de oraciones rusas y españolas por párrafo.
- Nombres propios: decidir una forma por libro y mantenerla (ej. Briquet, *Golondrina*).

## Derechos de autor
- Solo obras de dominio público se reproducen. Para obras con copyright (Strugatsky, Benedetti) solo herramientas, análisis y citas breves.
- No subir material del DRAE ni de diccionarios con licencia restrictiva.

## Control de calidad antes de entregar
Zip íntegro; XML bien formado; 0 enlaces rotos; 0 bloques sin idioma; portada 1680×2140; mismo número de pares ru/es por capítulo; glosario sin referencias huérfanas.
