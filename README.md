# gwenywere.github.io

Portada con todas mis visualizaciones y apps: https://gwenywere.github.io/

## Añadir un proyecto

1. Haz la miniatura:
   `python tools/captura.py nombre https://gwenywere.github.io/repo/`
   (guarda `img/nombre.webp`).
2. En `index.html`, copia uno de los bloques `<li>…</li>` y cambia el enlace, la imagen, el título, el texto y las etiquetas. Lo más reciente va arriba.
3. Si quieres, actualiza la imagen que sale al compartir el enlace: `python tools/captura.py --og`.
4. Haz commit y push. GitHub Pages lo publica en uno o dos minutos.

`tools/captura.py` necesita playwright (con chromium) y Pillow.
