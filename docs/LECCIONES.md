# Lecciones aprendidas

- **Reconstruir borra las etiquetas de idioma.** Tras cada reconstrucción, ejecutar el post-procesado que las vuelve a poner y copiar el resultado sobre el EPUB final.
- **Acentos (Silero).** Revisar siempre las formas con «ё» que añade el sistema contra el texto original. Dejar ciertas palabras fuera con una lista de excepciones (ej. «воронье», «наметанного»).
- **Monosílabos.** Para quitar la tilde de un monosílabo, contar las vocales de la palabra entera (no solo del fragmento).
- **Regex para notas.** Probar cada patrón contra el texto real. Evitar patrones demasiado amplios («студент» vs «студён»; «дёрнул» vs «дёру»).
- **Homógrafos** en detección de palabras antiguas: comprobar a mano los hallazgos.
- **Script de comprobación:** la función que busca el idioma efectivo debe subir al padre (`getparent()`) dentro del bucle, o se queda en un bucle infinito.
- **Nombres de archivo:** solo letras, dígitos, espacios y `. _ -`.
- **Portadas:** renderizar con Chromium desde HTML (con `<meta charset="utf-8">`) y convertir a JPG; revisar el resultado a ojo.
- **Entregas por capítulos:** cada entrega regenera el EPUB completo a partir de los archivos de trabajo; avisar siempre de qué se añadió.
