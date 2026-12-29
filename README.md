# Maquetación de libros bilingües para estudiar ruso

Reglas, scripts y plantillas para hacer **EPUB bilingües** (ruso–español, ruso–chino, ruso–turco…) pensados para lectores e-ink como la Boox: cada oración rusa seguida de su traducción, con acentos, notas emergentes y portada.

Todo se ejecuta **en tu ordenador**. Nada se envía a Internet.

## Qué hay

| Carpeta | Contenido |
|---|---|
| `docs/MAQUETACION.md` | Reglas de formato y de contenido, y controles de calidad antes de entregar. |
| `docs/LECCIONES.md` | Errores que ya ocurrieron y cómo evitarlos. |
| `scripts/` | Herramientas para mejorar un EPUB que ya tienes. |
| `diseno/` | CSS, páginas iniciales de ejemplo y un script de portada. |

## Scripts

Requisitos generales: Python 3 y `pip install lxml`. El de acentos necesita además `pip install silero-stress`.

### Sirven para cualquier libro
| Script | Qué hace | Uso |
|---|---|---|
| `acentuar_epub.py` | Pone acentos de estrés al ruso. Solo toca los bloques en ruso. | `python3 scripts/acentuar_epub.py ENTRADA.epub SALIDA.epub` |
| `marcadores_epub.py` | Añade marcadores en el índice cada N pares ruso–traducción. | `python3 scripts/marcadores_epub.py ENTRADA.epub SALIDA.epub 25 OEBPS/c2.xhtml` |
| `mejorar_epub.py` | Añade portada 1680×2140, estilo para e-ink, portadilla, «Cómo usar» y glosario. | Copia al lado del script `diseno/*` y tu `portada.jpg`; luego `python3 scripts/mejorar_epub.py ENTRADA.epub SALIDA.epub` |
| `estilo_metel.py` | Cambia el estilo: ruso normal; traducción en cursiva, gris y con barra a la izquierda. | `python3 scripts/estilo_metel.py ENTRADA.epub SALIDA.epub` |

### Nacieron para un libro concreto (hay que adaptar las listas)
| Script | Qué hace | Qué cambiar |
|---|---|---|
| `notas_epub.py` | Inserta notas emergentes en la primera aparición de cada palabra. | La lista `E` al inicio: expresión regular, palabra y definición. Las que hay son de un libro concreto. |
| `partes_epub.py` | Inserta encabezados de «parte» y los pone en el índice. | Los títulos de las partes (`P`). |

Los scripts esperan que cada párrafo ruso lleve `class="ru"` y la traducción `class="es"` (o la clase de tu idioma). Ver `docs/MAQUETACION.md`.

## Plantillas de `diseno/`
`portadilla.html`, `como_usar.html` y `glosario.html` son **ejemplos**: cambia títulos y definiciones por los de tu libro. `cover_ejemplo_dowell.py` dibuja una portada original con Chromium (Playwright); sirve de ejemplo de cómo hacerla.

## Aviso sobre derechos de autor
Este repositorio **no contiene libros con derechos de autor** ni el texto de ninguno. Los ejemplos mencionan títulos solo como metadatos. Usa estas herramientas con textos de dominio público, tuyos o con permiso. Las definiciones de las notas de ejemplo son propias.

## Licencia
- Código (`scripts/`, `diseno/*.py`): **MIT**, ver `LICENSE`.
- Documentos (`docs/`) y plantillas: **CC BY 4.0** (https://creativecommons.org/licenses/by/4.0/).
