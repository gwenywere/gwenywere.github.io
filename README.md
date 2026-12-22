# gwenywere.github.io

Portada con todas mis visualizaciones y apps, en dos idiomas:

- https://gwenywere.github.io/ — en inglés (la principal), enlaza a la versión inglesa de cada proyecto.
- https://gwenywere.github.io/es/ — en español, enlaza a la versión española cuando la hay.

Las dos tienen un enlace «Español» / «English» arriba para cambiar de una a otra.

## Añadir un proyecto

1. Haz la miniatura:
   `python tools/captura.py nombre https://gwenywere.github.io/repo/`
   (guarda `img/nombre.webp`). Si el proyecto tiene versión en inglés y en español, haz una
   de cada una: `nombre.webp` (inglés) y `nombre-es.webp` (español).
2. En `index.html` (inglés) y en `es/index.html` (español), copia uno de los bloques `<li>…</li>`
   y cambia el enlace (a la versión en ese idioma, si la hay), la imagen, el título, el texto y
   las etiquetas. En `es/` las imágenes van con `../img/`. Lo más reciente va arriba.
3. Si quieres, actualiza las imágenes que salen al compartir el enlace (`img/og.png` y
   `img/og-es.png`): `python tools/captura.py --og`.
4. Haz commit y push. GitHub Pages lo publica en uno o dos minutos.

`tools/captura.py` necesita playwright (con chromium) y Pillow.
