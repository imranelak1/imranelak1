"""Build both sizes of the technology strip. Requires fonttools."""

from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ASSETS = Path(__file__).resolve().parents[1] / "assets"
FONT = instantiateVariableFont(TTFont(ASSETS / "fonts/SpaceGrotesk.ttf"), {"wght": 700})
GLYPHS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()
UNITS = FONT["head"].unitsPerEm


def lettering(text, center, baseline, size, color):
    glyphs = [GLYPHS[CMAP[ord(char)]] for char in text]
    scale = size / UNITS
    cursor = center - sum(g.width for g in glyphs) * scale / 2
    pen = SVGPathPen(GLYPHS, ntos=lambda v: str(round(v, 2)).removesuffix(".0"))
    for glyph in glyphs:
        glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, cursor, baseline)))
        cursor += glyph.width * scale
    return f'<path stroke="none" fill="{color}" d="{pen.getCommands()}"/>'


# Each symbol has its own 48 x 48 drawing area.
ICONS = {
    "Java": """
        <path d="M8 21h28v4c0 9-5 14-14 14S8 34 8 25zm28 1h3c8 0 5 11-5 11M5 44h34"/>
        <path d="M17 16c-8-7 8-7 3-14m6 14c-5-5 8-7 5-12"/>""",
    "Spring Boot": """
        <path d="M11 7Q12 5 15 5H33Q36 5 37 7L46 22Q47 24 46 26L37 41Q36 43 33 43H15Q12 43 11 41L2 26Q1 24 2 22Z"/>
        <path d="M24 13v10m-7-5a10 10 0 1 0 14 0" stroke-width="3.5"/>""",
    "TypeScript": """
        <rect x="3" y="3" width="42" height="42" rx="4" fill="currentColor" stroke="none"/>"""
        + lettering("TS", 26, 37, 24, "#171313"),
    "React": """
        <circle cx="24" cy="24" r="4" fill="currentColor" stroke="none"/>
        <ellipse cx="24" cy="24" rx="22" ry="8"/>
        <ellipse cx="24" cy="24" rx="22" ry="8" transform="rotate(60 24 24)"/>
        <ellipse cx="24" cy="24" rx="22" ry="8" transform="rotate(120 24 24)"/>""",
    "Next.js": """
        <circle cx="24" cy="24" r="21"/>
        <path d="M15 34V15l21.8 26.5M32 15v12" stroke-width="3.4"/>""",
    "MySQL": """
        <ellipse cx="24" cy="10" rx="17" ry="6"/>
        <path d="M7 10v28a17 6 0 0 0 34 0V10M7 19a17 6 0 0 0 34 0M7 28a17 6 0 0 0 34 0"/>""",
    "Docker": """
        <path fill="currentColor" stroke="none" d="M2 25h5v-5H2zm7 0h5v-5H9zm7 0h5v-5h-5zm7 0h5v-5h-5zm7 0h5v-5h-5zM9 18h5v-5H9zm7 0h5v-5h-5zm7 0h5v-5h-5zm0-7h5V6h-5z
        M1 27h31q4 0 6-2-3-5 0-10 4 2 5 7 3-1 5 1-1 5-7 5-6 14-23 14Q3 42 1 27Z"/>
        <circle cx="9" cy="32" r="1.45" fill="#171313" stroke="none"/>""",
    "Git": """
        <path d="M21 3q3-3 6 0l18 18q3 3 0 6L27 45q-3 3-6 0L3 27q-3-3 0-6Z"/>
        <path d="M14 10l18 18M22 18v15"/>
        <g fill="currentColor" stroke="none"><circle cx="22" cy="18" r="3.6"/>
        <circle cx="22" cy="33" r="3.6"/><circle cx="32" cy="28" r="3.6"/></g>""",
}


def build(columns, filename):
    width = 132 * columns
    height = 112 * (len(ICONS) // columns)
    cells = []
    for index, (label, icon) in enumerate(ICONS.items()):
        row, col = divmod(index, columns)
        x, y = 66 + col * 132, 112 * row
        cells.append(f'<g transform="translate({x - 24} {y + 17})">{icon}</g>')
        cells.append(lettering(label, x, y + 92, 20, "#fff1db"))
        if col:
            cells.append(f'<path stroke="#443132" stroke-width="1" d="M{x - 66} {y + 30}v52"/>')
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="title">
<title id="title">{', '.join(ICONS)}</title>
<rect width="100%" height="100%" fill="#171313"/>
<path stroke="#e62b24" stroke-width="6" d="M0 0V{height}M{width} 0V{height}"/>
<g color="#ff4c40" stroke="currentColor" stroke-width="2.75" stroke-linecap="round" stroke-linejoin="round" fill="none">
{''.join(cells)}
</g></svg>
"""
    (ASSETS / filename).write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    build(8, "stack.svg")
    build(4, "stack-mobile.svg")
