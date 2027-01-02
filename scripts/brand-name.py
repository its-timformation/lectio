#!/usr/bin/env python3
# The name "Bible" beside the mark, drawn as outlines in DM Sans semibold, like every Honest product (Tim, 1 Jan 2027).
# The same settings as church-hub's scripts/brand-names.py: weight 650, optical size 28, letter-spacing -0.025em, capitals
# from y 13.1 to the baseline at 34.9, starting at x 63 in the logo's 48-unit box.
#   pip install fonttools brotli uharfbuzz ; npm pack @fontsource-variable/dm-sans (and untar it)
#   python3 scripts/brand-name.py <dm-sans-latin-opsz-normal.woff2>   then python3 scripts/splash-screens.py
# It redraws brand/bible-logo.svg, brand/bible-logo-dark.svg and the two lockups in index.html.
import io, re, sys, pathlib
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.varLib import instancer
ROOT = pathlib.Path(__file__).resolve().parent.parent
font = TTFont(sys.argv[1]); font.flavor = None
inst = instancer.instantiateVariableFont(font, {"wght": 650, "opsz": 28}); buf = io.BytesIO(); inst.save(buf)
em = inst["head"].unitsPerEm; S = (34.9 - 13.1) / inst["OS/2"].sCapHeight; gs = inst.getGlyphSet(); order = inst.getGlyphOrder()
b = hb.Buffer(); b.add_str("Bible"); b.guess_segment_properties(); hb.shape(hb.Font(hb.Face(buf.getvalue())), b, {"kern": True, "liga": True})
placed, x = [], 0.0
for i, p in zip(b.glyph_infos, b.glyph_positions): placed.append((order[i.codepoint], x)); x += p.x_advance - 0.025 * em
def draw(pen, dx):
    for n, gx in placed: gs[n].draw(TransformPen(pen, (S, 0, 0, -S, gx * S + dx, 34.9)))
bp = BoundsPen(gs); draw(bp, 0); dx = 63 - bp.bounds[0]
pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip(".")); draw(pen, dx)
d = pen.getCommands(); W = round(bp.bounds[2] + dx + 0.8, 1)
for f in ("bible-logo.svg", "bible-logo-dark.svg"):
    q = ROOT / "brand" / f; s = q.read_text(); last = re.findall(r'<path [^>]*/>', s)[-1]
    s = s.replace(last, re.sub(r' d="[^"]*"', f' d="{d}"', last)); q.write_text(re.sub(r'viewBox="0 0 [\d.]+ 48"', f'viewBox="0 0 {W} 48"', s))
q = ROOT / "index.html"; s = q.read_text()
s, n = re.subn(r'(class="logo"[^>]*><svg aria-hidden="true" viewBox="0 0 )[\d.]+( 48"><path [^>]*/><path [^>]*/>)(<path [^>]*/>)?', lambda m: f'{m[1]}{W}{m[2]}<path d="{d}"/>', s)
assert n == 2, n; q.write_text(s); print("Bible", W)
