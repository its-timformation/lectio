#!/usr/bin/env python3
# iPhone and iPad loading screens, made the same way as Church Hub's and Service Kit's (church-hub scripts/splash-screens.py):
# the app's colour with its white mark and name. Android draws its own from manifest.json (background_color and the icon).
# Run after the logo changes:  python3 scripts/splash-screens.py   then paste the links it prints into index.html
import re, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "splash"; OUT.mkdir(exist_ok=True)
COLOUR = "#95591F"
SIZES = [(375,667,2),(414,736,3),(375,812,3),(414,896,2),(414,896,3),(390,844,3),(428,926,3),(393,852,3),(430,932,3),(402,874,3),(440,956,3),
         (768,1024,2),(820,1180,2),(834,1194,2),(1024,1366,2)]
logo = (ROOT / "brand/bible-logo.svg").read_text()
W = float(re.search(r'viewBox="([^"]+)"', logo).group(1).split()[2])
paths = [re.sub(r'\sfill="[^"]*"', '', p) for p in re.findall(r'<path[^>]*/>', logo)]
mark = paths[0].replace("<path", '<path fill="#fff"') + paths[1].replace("<path", '<path fill="#fff" fill-opacity="0.62"')
name = "".join(p.replace("<path", '<path fill="#fff"') for p in paths[2:])
LEFT = 61; nameW = W - LEFT
for w, h, r in SIZES:
    m = min(w, h) * 0.2 / 48; n = m * 0.62; gap = 48 * m * 0.42
    top = (h - (48 * m + gap + 35 * n)) / 2
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*r}" height="{h*r}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{COLOUR}"/>'
           f'<g transform="translate({w/2-24*m:.2f} {top:.2f}) scale({m:.4f})">{mark}</g>'
           f'<g transform="translate({w/2-(LEFT+nameW/2)*n:.2f} {top+48*m+gap-9*n:.2f}) scale({n:.4f})">{name}</g></svg>')
    src = OUT / "tmp.svg"; src.write_text(svg); png = OUT / f"bible-{w}x{h}@{r}.png"
    subprocess.run(["rsvg-convert", str(src), "-o", str(png)], check=True); subprocess.run(["convert", str(png), "-colors", "64", f"PNG8:{png}"], check=True); src.unlink()
    print(f'<link rel="apple-touch-startup-image" href="/splash/{png.name}" media="(device-width:{w}px) and (device-height:{h}px) and (-webkit-device-pixel-ratio:{r}) and (orientation:portrait)">')
