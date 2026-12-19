#!/usr/bin/env python3
"""Optional print build. Install the versions in requirements-fischer.txt."""
from io import BytesIO
from pathlib import Path

import reportlab
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from resvg_py import svg_to_bytes

from build_fischer import GUIDES, ROOT, SERIES, get_data, video

WIDTH, HEIGHT = A4
serif = Path('/System/Library/Fonts/Supplemental/Georgia Bold.ttf')
HEADING = 'Times-Bold'
if serif.is_file():
    HEADING = 'GeorgiaBold'
    pdfmetrics.registerFont(TTFont(HEADING, str(serif)))
INK, MUTED, RED, TEAL = '#202e33', '#385363', '#c03916', '#056757'
for font, filename in [('Normal', 'Vera.ttf'), ('Bold', 'VeraBd.ttf')]:
    pdfmetrics.registerFont(TTFont(font, str(Path(reportlab.__file__).parent / 'fonts' / filename)))


def sheet(slug):
    name, d, games = get_data(slug)
    items = [b for sec in d['sections'] for b in sec['boards']]
    out = ROOT / f'guides/{name}-cheat-sheet.pdf'
    page = canvas.Canvas(str(out), pagesize=A4, invariant=1, pageCompression=1)
    page.setTitle(d['title'] + ', as Bobby Fischer Played It')
    page.setAuthor('Chessbrah Speedrun Opening Guides')
    margin = 30
    right = WIDTH - margin
    width = right - margin

    def text(x, top, value, size, font='Normal', color=INK, limit=width, align=False, link=None):
        length = pdfmetrics.stringWidth(value, font, size)
        if length > limit:
            size *= limit / length
            length = limit
        assert size >= 7.4, (value, size)
        page.setFont(font, size)
        page.setFillColor(HexColor(color))
        x0 = x - length if align else x
        page.drawString(x0, HEIGHT-top, value)
        if link:
            page.linkURL(link, (x0-1, HEIGHT-top-3, x0+length+1, HEIGHT-top+size), relative=0)

    def line(top, strong=False):
        page.setStrokeColor(HexColor(INK if strong else '#91a9a8'))
        page.setLineWidth(1.5 if strong else .65)
        page.line(margin, HEIGHT-top, right, HEIGHT-top)

    def source(x, y, n):
        h = games[items[n-1]['game']].headers
        text(x, y, f"{h['GameNumber']}  /  {video(h)}", 8.4, 'Bold', TEAL, 64, True, h['Video'])

    text(margin, 30, 'BOBBY FISCHER    /    OPENING GUIDE', 9, 'Bold', RED)
    text(right, 30, f"MVP CHESS    /    {len(games)} GAMES    /    {d['side'].upper()}", 8.6,
         'Bold', MUTED, 275, True, SERIES)
    text(margin, 67, d['title'], 28, HEADING)
    text(margin, 92, d['start'], 13, 'Bold', TEAL)
    text(margin, 113, d['focus'], 10.3)
    line(128, True)
    for x, title in [(margin, 'POSITION'), (187, 'FISCHER’S DECISION')]:
        text(x, 145, title, 8.4, 'Bold', RED)
    text(right, 145, 'GAME  /  VIDEO', 8.4, 'Bold', RED, 90, True)
    for idx, (n, cue, action, tip) in enumerate(d['rows']):
        y = 154 + 40 * idx
        line(y)
        text(margin, y+13, cue, 9.5, 'Bold', limit=149)
        text(187, y+13, action, 10, 'Bold', limit=308)
        text(187, y+28, tip, 9.3, color=MUTED, limit=right-187)
        source(right, y+13, n)
    line(514, True)
    text(margin, 540, d['topic'], 17, HEADING)
    text(right, 539, 'GREEN SHOWS THE MOVE', 8, 'Bold', MUTED, 170, True)
    cell = (width - 24) / 3
    for j, n in enumerate(d['cards']):
        x = margin + j*(cell+12)
        path = ROOT / f'guides/assets/{name}/diagram-{n:02}.svg'
        data = svg_to_bytes(svg_path=str(path), width=720, height=720)
        page.drawImage(ImageReader(BytesIO(data)), x, HEIGHT-552-cell, cell, cell)
        text(x, 739, d['cardTitles'][j], 9.3, 'Bold', limit=cell-60)
        source(x+cell, 739, n)
        h = games[items[n-1]['game']].headers
        label = str(items[n-1]['move']) + ('.' if h['Orientation']=='white' else '...')
        ply = 2*(items[n-1]['move'] - 1) + int(h['Orientation'] == 'black')
        san = list(games[items[n-1]['game']].mainline())[ply].san()
        words = (label + san + ' · ' + d['cardNotes'][j]).split()
        lines = ['']
        for word in words:
            trial = (lines[-1] + ' ' + word).strip()
            if pdfmetrics.stringWidth(trial, 'Normal', 9) > cell:
                lines.append(word)
            else:
                lines[-1] = trial
        assert len(lines) <= 4, lines
        for k, value in enumerate(lines):
            text(x, 754+11*k, value, 9, color=MUTED, limit=cell)
    line(797)
    text(margin, 811, 'Green links open the MVP Chess video at the opening. Numbers follow the 60-game playlist.',
         8, color=TEAL, link=SERIES)
    text(margin, 825, 'Scores from PGN Mentor   ·   Boards by python-chess   ·   Cburnett pieces by Colin M. L. Burnett (GPL 2+)',
         7.8, color=MUTED)
    page.save()


if __name__ == '__main__':
    for key in GUIDES:
        sheet(key)
