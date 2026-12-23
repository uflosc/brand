#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generates the uflosc brand kit: master SVGs, PNG exports, favicon.ico and the website's head icons.

The mark is a U made of one folded iron band. It holds two servers (steel blue) and, above them, virtual machines of
different sizes that glow like windows in a city at night. The wordmark is Tomorrow SemiBold (SIL OFL), turned into
outlines here (fontTools), so it needs no font where it is shown.

Needs rsvg-convert (Homebrew: librsvg) and fontTools (pip install fonttools). Run from anywhere:
    python3 generate.py
Edit this file, not the exports.
"""
import os

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from brandkit import export, svg

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "uflosc"
CLAIM = "One way to run every machine and every cloud."

NIGHT = "#0B0F1A"         # night – backgrounds
PAPER = "#E6EDF3"         # band and text on dark
INK = "#14202B"           # band and text on light
STEEL = "#465680"         # the servers, surfaces
WINDOW = "#FFD494"        # window light, the one accent – 13.8 : 1 on night
AMBER = "#E5A03A"         # the virtual machines on light backgrounds (shapes only)
AMBER_TEXT = "#A8650A"    # the accent as text or line on light – 4.6 : 1 on white
REED = "#8B949E"          # muted text
GRID = "#161C2B"          # faint grid on dark
MONO = "ui-monospace, 'SF Mono', Menlo, 'DejaVu Sans Mono', Consolas, monospace"

DARK = dict(face=PAPER, vm=WINDOW, hardware=STEEL, light=WINDOW)
LIGHT = dict(face=INK, vm=AMBER, hardware=STEEL, light=WINDOW)

# --- mark (drawn in a 100×100 box) -----------------------------------------------------------------------------------

MARK_BOX = "0 0 100 100"
BAND = "M6,10H23V66L30,73H70L77,66V10H94V73L77,90H23L6,73Z"
# The band's five parts between its four folds; the folds are gaps, so any background shows through them.
PARTS = [[(6, 10), (23, 10), (23, 66), (6, 73)], [(6, 73), (23, 66), (30, 73), (23, 90)],
         [(23, 90), (30, 73), (70, 73), (77, 90)], [(94, 73), (77, 66), (70, 73), (77, 90)],
         [(94, 10), (77, 10), (77, 66), (94, 73)]]
FOLDS = [((6, 73), (23, 66)), ((23, 90), (30, 73)), ((94, 73), (77, 66)), ((77, 90), (70, 73))]
FOLD = 1.6                # width of a fold


def cut(poly, line, d):
    """The polygon without the strip of width d along one of its edges (line)."""
    (ax, ay), (bx, by) = line
    n = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
    dist = lambda q: ((bx - ax) * (q[1] - ay) - (by - ay) * (q[0] - ax)) / n
    side = 1 if sum(map(dist, poly)) > 0 else -1
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        dp, dq = side * dist(p) - d, side * dist(q) - d
        if dp >= 0:
            out.append(p)
        if dp * dq < 0:
            t = dp / (dp - dq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def folded_band():
    d = ""
    for part in PARTS:
        poly = part
        for line in FOLDS:
            if line[0] in part and line[1] in part:
                poly = cut(poly, line, FOLD / 2)
        d += "M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in poly) + "Z"
    return d


def boxes(*rects):
    return "".join(f"M{x:g},{y:g}h{w:g}v{h:g}h-{w:g}Z" for x, y, w, h in rects)


VMS = boxes((28, 10, 20, 24), (53, 10, 19, 9.5), (53, 24.5, 19, 9.5))
SERVERS = boxes((28, 39, 44, 12)) + "M28,56H72V64L68,68H32L28,64Z"
LEDS = boxes((32, 43.5, 11, 3), (65, 43.5, 3, 3), (32, 60.5, 11, 3), (65, 60.5, 3, 3))


def path(d, color, extra=""):
    return f'<path d="{d}" fill="{color}"{extra}/>'


def mark(p=DARK):
    return (path(folded_band(), p["face"]) + path(VMS, p["vm"]) + path(SERVERS, p["hardware"])
            + path(LEDS, p["light"]))


def flat_mark(color):
    """One colour: the servers' lights are holes."""
    return path(folded_band() + VMS, color) + path(SERVERS + LEDS, color, ' fill-rule="evenodd"')


def small_mark(p=DARK):
    """16–48 px: the band without folds, two virtual machines, no lights."""
    return (path(BAND, p["face"]) + path(boxes((28, 10, 26, 23), (60, 10, 12, 23)), p["vm"])
            + path(SERVERS, p["hardware"]))


def placed(body, cx, cy, width, box=100):
    k = width / box
    return f'<g transform="translate({cx} {cy}) scale({k:.4f}) translate({-box / 2} {-box / 2})">{body}</g>'


def icon(rounded=True, small=False):
    r = 160 if rounded else 0
    body = small_mark() if small else mark()
    return svg("0 0 1024 1024", f'<rect width="1024" height="1024" rx="{r}" fill="{NIGHT}"/>'
               + placed(body, 512, 512, 800 if small else 720))


# --- wordmark (Tomorrow SemiBold as outlines, 100 px, baseline at y = 80) --------------------------------------------

SIZE = 100
FONT = os.path.join(HERE, "fonts", "Tomorrow-SemiBold.ttf")


def wordmark_body(p=DARK):
    """The name as one path. Returns the body and its width; the ink starts at x = 0."""
    f = TTFont(FONT)
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    k, x = SIZE / f["head"].unitsPerEm, 0.0
    pen, bounds = SVGPathPen(gs, lambda v: f"{v:.2f}"), BoundsPen(gs)
    first = BoundsPen(gs)
    gs[cmap[ord(NAME[0])]].draw(first)
    x = -first.bounds[0] * k
    for ch in NAME:
        g = cmap[ord(ch)]
        for target in (pen, bounds):
            gs[g].draw(TransformPen(target, (k, 0, 0, -k, x, 80)))
        x += hmtx[g][0] * k
    return path(pen.getCommands(), p["face"]), bounds.bounds[2]


def wordmark(p=DARK):
    body, width = wordmark_body(p)
    return svg(f"-6 -4 {width + 12:.0f} 94", body)


def lockup(p=DARK):
    body, width = wordmark_body(p)
    return svg(f"0 0 {width + 126:.0f} 100", mark(p) + f'<g transform="translate(120 7)">{body}</g>')


def social():
    """1280×640: GitHub social preview, link previews – terminal style."""
    body, _ = wordmark_body(DARK)
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="640" stroke="{GRID}"/>' for x in range(0, 1281, 64)) + \
           "".join(f'<line x1="0" y1="{y}" x2="1280" y2="{y}" stroke="{GRID}"/>' for y in range(0, 641, 64))
    return svg("0 0 1280 640", f'<rect width="1280" height="640" fill="{NIGHT}"/>{grid}'
               + placed(mark(), 260, 320, 340) +
               f'<text x="480" y="182" font-family="{MONO}" font-size="26" fill="{REED}">$ {NAME} --about</text>'
               f'<g transform="translate(480 205) scale(1.7)">{body}</g>'
               f'<text x="480" y="424" font-family="{MONO}" font-size="24" fill="{PAPER}">{CLAIM}</text>'
               f'<text x="480" y="466" font-family="{MONO}" font-size="24" fill="{REED}">// free software · a falkOSS project</text>',
               (1280, 640))


def favicon():
    """The small mark, transparent: for dark tabs, and with the colours for light grounds on light ones."""
    style = (f'<style>.f{{fill:{PAPER}}}.v{{fill:{WINDOW}}}'
             f'@media (prefers-color-scheme: light){{.f{{fill:{INK}}}.v{{fill:{AMBER}}}}}</style>')
    body = small_mark().replace(f'fill="{PAPER}"', 'class="f"').replace(f'fill="{WINDOW}"', 'class="v"')
    return svg(MARK_BOX, style + body)


def main():
    kit = {
        "icon": icon(),
        "icon-square": icon(rounded=False),
        "icon-small": icon(small=True),
        "mark-on-dark": svg(MARK_BOX, mark(DARK)),
        "mark-on-light": svg(MARK_BOX, mark(LIGHT)),
        "mark-black": svg(MARK_BOX, flat_mark("#000000")),
        "mark-white": svg(MARK_BOX, flat_mark("#FFFFFF")),
        "wordmark-on-dark": wordmark(DARK),
        "wordmark-on-light": wordmark(LIGHT),
        "lockup-on-dark": lockup(DARK),
        "lockup-on-light": lockup(LIGHT),
        "social": social(),
        "favicon": favicon(),
    }
    export(HERE, NAME, kit, NIGHT)


if __name__ == "__main__":
    main()
