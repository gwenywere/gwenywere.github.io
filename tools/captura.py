"""Hace la miniatura de una página para la portada.

Uso:
    python tools/captura.py NOMBRE URL
    python tools/captura.py videoclips https://gwenywere.github.io/music-video-provinces/

Guarda img/NOMBRE.webp (800×500), una captura de la parte de arriba de la página.
Para la imagen de vista previa de la portada (img/og.png, la que sale al compartir
el enlace), usa:
    python tools/captura.py --og

Necesita playwright (con chromium instalado) y Pillow.
"""
import asyncio
import sys
from pathlib import Path

from PIL import Image
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "img"


async def shoot(url, out_png, width, height, wait_ms=3500):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        ctx = await browser.new_context(
            viewport={"width": width, "height": height},
            device_scale_factor=1,
            color_scheme="light",
        )
        page = await ctx.new_page()
        try:
            await page.goto(url, wait_until="networkidle", timeout=60000)
        except Exception as e:  # mapas y gráficos a veces no llegan a "networkidle"
            print("Aviso:", e)
        await page.wait_for_timeout(wait_ms)
        await page.screenshot(path=str(out_png))
        await browser.close()


def main():
    IMG.mkdir(exist_ok=True)
    if sys.argv[1:] == ["--og"]:
        out = IMG / "og.png"
        asyncio.run(shoot((ROOT / "index.html").as_uri(), out, 1200, 630, wait_ms=1500))
        print("Guardado", out)
        return
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    name, url = sys.argv[1], sys.argv[2]
    tmp = IMG / f"{name}.tmp.png"
    asyncio.run(shoot(url, tmp, 1280, 800))
    out = IMG / f"{name}.webp"
    Image.open(tmp).convert("RGB").resize((800, 500), Image.LANCZOS).save(
        out, "WEBP", quality=82, method=6
    )
    tmp.unlink()
    print("Guardado", out)


if __name__ == "__main__":
    main()
