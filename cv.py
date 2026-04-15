#!/usr/bin/env python3
"""
Ali Yaşar Erdoğan — Modern Tech CV
Configurable photo style: 'circle' | 'hexagon' | 'ic_package'
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame,
                                 Paragraph, Spacer, Image,
                                 FrameBreak, HRFlowable)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import os
import math

from config import CONFIG, THEMES
from content import CONTENT

# Aktif dil içeriği
C  = CONTENT[CONFIG['language']]
L  = C['labels']

# ═══════════════════════════════════════════════════════════════════
#  COLORS  (aktif tema config.py'den gelir)
# ═══════════════════════════════════════════════════════════════════
_t      = THEMES[CONFIG['theme']]
C_NAVY  = HexColor(_t['sidebar_bg'])
C_NAVY2 = HexColor(_t['sidebar_mid'])
C_ACCENT= HexColor(_t['accent'])
C_BLUE  = HexColor(_t['accent_dark'])
C_LTXT  = HexColor(_t['light_text'])
C_MTXT  = HexColor(_t['mid_text'])
C_WHITE = colors.white
C_DTXT  = HexColor('#212121')
C_BTXT  = HexColor('#424242')

# ═══════════════════════════════════════════════════════════════════
#  PAGE GEOMETRY
# ═══════════════════════════════════════════════════════════════════
PW, PH  = A4
SW      = 178
DIAG    = 15 if CONFIG['diagonal_sidebar'] else 0
LM      = 11
RM      = 16

PHOTO_CX = SW / 2
PHOTO_CY = PH - 80
PHOTO_R  = 52           # used for circle / hexagon

# IC package constants (used in ic_package mode)
IC_BODY  = 110          # chip body side length (square)
IC_HALF  = IC_BODY / 2
IC_PIN_W = 5            # individual pin width
IC_PIN_L = 12           # pin protrusion length
IC_PIN_G = 4            # gap between pins
IC_N     = 10           # pins per side
IC_PHR   = 38           # photo circle radius inside chip
IC_CR    = 5            # body corner radius

# Left frame — starts just below the lowest photo element
LF_Y = 20
if CONFIG['photo_style'] == 'ic_package':
    _ic_bot = PHOTO_CY - IC_HALF - IC_PIN_L   # bottom of IC pins
    LF_H = int(_ic_bot - 20 - LF_Y)           # 20 pt gap below pins
else:
    LF_H = int(PHOTO_CY - PHOTO_R - 12 - LF_Y)

RF_X = SW + DIAG + RM
RF_W = PW - RF_X - RM
RF_Y = 20
RF_H = PH - 30

# ═══════════════════════════════════════════════════════════════════
#  FONTS
# ═══════════════════════════════════════════════════════════════════
WIN = 'C:/Windows/Fonts/'
try:
    pdfmetrics.registerFont(TTFont('CV',    WIN + 'arial.ttf'))
    pdfmetrics.registerFont(TTFont('CV-B',  WIN + 'arialbd.ttf'))
    pdfmetrics.registerFont(TTFont('CV-I',  WIN + 'ariali.ttf'))
    pdfmetrics.registerFont(TTFont('CV-BI', WIN + 'arialbi.ttf'))
    pdfmetrics.registerFontFamily('CV', normal='CV', bold='CV-B',
                                  italic='CV-I', boldItalic='CV-BI')
    F, FB, FI = 'CV', 'CV-B', 'CV-I'
except Exception as e:
    print(f'Font warning: {e}')
    F, FB, FI = 'Helvetica', 'Helvetica-Bold', 'Helvetica-Oblique'

# ═══════════════════════════════════════════════════════════════════
#  PARAGRAPH STYLES
# ═══════════════════════════════════════════════════════════════════
def ps(name, **kw):
    return ParagraphStyle(name=name, **kw)

SL_NAME   = ps('SLN', fontName=FB, fontSize=12,  textColor=C_WHITE,  alignment=TA_CENTER, leading=16, spaceAfter=1)
SL_TITLE  = ps('SLT', fontName=F,  fontSize=7.5, textColor=C_ACCENT, alignment=TA_CENTER, leading=11, spaceAfter=6)
SL_SEC    = ps('SLS', fontName=FB, fontSize=7.5, textColor=C_ACCENT, leading=12, spaceBefore=8, spaceAfter=3)
SL_ITEM   = ps('SLI', fontName=F,  fontSize=7.5, textColor=C_LTXT,   leading=13, leftIndent=4)
SL_CAT    = ps('SLC', fontName=FB, fontSize=7.5, textColor=C_ACCENT, leading=11, spaceBefore=4)
SL_VAL    = ps('SLV', fontName=F,  fontSize=7,   textColor=C_LTXT,   leading=11, leftIndent=4, spaceAfter=1)
SL_QR_LBL = ps('SLQ', fontName=F,  fontSize=7,   textColor=C_MTXT,   alignment=TA_CENTER, leading=10, spaceBefore=3)

RM_NAME   = ps('RMN', fontName=FB, fontSize=21,  textColor=C_DTXT,  leading=25, spaceAfter=2)
RM_TITLE  = ps('RMT', fontName=F,  fontSize=10,  textColor=C_BLUE,  leading=14, spaceAfter=6)
RM_SEC    = ps('RMS', fontName=FB, fontSize=9,   textColor=C_WHITE, leading=13, backColor=C_NAVY, borderPadding=4, spaceBefore=8, spaceAfter=5)
RM_ROLE   = ps('RMR', fontName=FB, fontSize=9.5, textColor=C_DTXT,  leading=13, spaceBefore=5, spaceAfter=1)
RM_CO     = ps('RMC', fontName=FI, fontSize=8.5, textColor=C_BLUE,  leading=12, spaceAfter=2)
RM_BULLET = ps('RMBL', fontName=F, fontSize=8.5, textColor=C_BTXT,  leading=13, leftIndent=12, firstLineIndent=-7, spaceAfter=1)
RM_SUMM   = ps('RMSM', fontName=F, fontSize=9,   textColor=C_BTXT,  leading=14)

# ═══════════════════════════════════════════════════════════════════
#  HELPERS — hexagon geometry
# ═══════════════════════════════════════════════════════════════════
def hex_pts(cx, cy, r):
    return [(cx + r * math.cos(math.radians(90 - 60 * i)),
             cy + r * math.sin(math.radians(90 - 60 * i))) for i in range(6)]

def hex_path(canvas, pts):
    p = canvas.beginPath()
    p.moveTo(pts[0][0], pts[0][1])
    for x, y in pts[1:]:
        p.lineTo(x, y)
    p.close()
    return p

# ═══════════════════════════════════════════════════════════════════
#  HELPERS — PCB trace drawing (hexagon mode)
# ═══════════════════════════════════════════════════════════════════
def draw_hex_traces(canvas, cx, cy):
    TC, PC, AC = HexColor('#0a3347'), HexColor('#1a6a8a'), C_ACCENT
    LW, PAD, VIA = 1.6, 2.5, 3.8
    canvas.setLineWidth(LW)
    canvas.setLineCap(0)
    groups = [
        [(0,56),(0,72),(-18,72)], [(-18,72),(-18,84)], [(0,56),(14,56),(14,72)],
        [(46,28),(60,28)], [(46,22),(60,22),(60,8)],
        [(47,6),(66,6)], [(47,-10),(64,-10),(64,-24)],
        [(46,-28),(60,-42)],
        [(10,-56),(10,-68),(26,-68)], [(-12,-56),(-12,-66)],
        [(-46,-28),(-60,-42)],
        [(-47,5),(-66,5)], [(-47,-12),(-64,-12),(-64,-26)],
        [(-46,28),(-62,28),(-62,42)],
    ]
    for group in groups:
        canvas.setStrokeColor(TC)
        for i in range(len(group) - 1):
            canvas.line(cx+group[i][0], cy+group[i][1],
                        cx+group[i+1][0], cy+group[i+1][1])
        for j, (dx, dy) in enumerate(group):
            ax, ay = cx + dx, cy + dy
            if j == len(group) - 1:
                canvas.setFillColor(PC); canvas.circle(ax, ay, VIA, fill=1, stroke=0)
                canvas.setFillColor(AC); canvas.circle(ax, ay, PAD-0.5, fill=1, stroke=0)
            else:
                canvas.setFillColor(PC); canvas.circle(ax, ay, PAD, fill=1, stroke=0)

# ═══════════════════════════════════════════════════════════════════
#  HELPERS — IC package (ic_package mode)
# ═══════════════════════════════════════════════════════════════════
def draw_ic_package(canvas, cx, cy, photo_path, initials='??'):
    BODY = IC_BODY
    HALF = IC_HALF
    PW_  = IC_PIN_W
    PL   = IC_PIN_L
    PG   = IC_PIN_G
    N    = IC_N
    PHR  = IC_PHR
    CR   = IC_CR

    total_span = N * PW_ + (N - 1) * PG   # total pin row length
    p0         = -total_span / 2           # start offset (relative to center)

    bx = cx - HALF   # chip body left edge
    by = cy - HALF   # chip body bottom edge

    # Helper: absolute pin face-center for a given side and pin index
    def pin_face(side, idx):
        off = p0 + idx * (PW_ + PG) + PW_ / 2
        if side == 'T': return (cx + off, by + BODY + PL)
        if side == 'B': return (cx + off, by - PL)
        if side == 'L': return (bx - PL,  cy + off)
        if side == 'R': return (bx + BODY + PL, cy + off)

    # PCB traces radiating from selected pins
    if CONFIG['pcb_traces']:
        TC, PC, AC = HexColor('#0a3347'), HexColor('#1a6a8a'), C_ACCENT
        canvas.setLineWidth(1.6)
        canvas.setLineCap(0)

        # (side, pin_index, [(dx, dy), ...]) relative to that pin's face center
        trace_specs = [
            ('B', 1,  [(0, -14), (14, -14)]),    # bottom → right
            ('B', 5,  [(0, -12)]),                # bottom → short down
            ('B', 8,  [(0, -14), (-14, -14)]),   # bottom → left
            ('R', 2,  [(14,  0)]),                # right → short
            ('R', 6,  [(12,  0), (12, -14)]),     # right → down
            ('L', 3,  [(-12, 0)]),                # left → short
            ('L', 7,  [(-10, 0), (-10, 14)]),     # left → up
            ('T', 2,  [(0,   6)]),                # top → very short (limited space)
            ('T', 7,  [(0,   6)]),
        ]

        for side, idx, rel_path in trace_specs:
            pcx, pcy = pin_face(side, idx)
            all_pts  = [(pcx, pcy)] + [(pcx+dx, pcy+dy) for dx, dy in rel_path]

            canvas.setStrokeColor(TC)
            for i in range(len(all_pts) - 1):
                canvas.line(all_pts[i][0], all_pts[i][1],
                            all_pts[i+1][0], all_pts[i+1][1])

            for j, (x, y) in enumerate(all_pts):
                if j == len(all_pts) - 1:
                    canvas.setFillColor(PC); canvas.circle(x, y, 3.8, fill=1, stroke=0)
                    canvas.setFillColor(AC); canvas.circle(x, y, 2.0, fill=1, stroke=0)
                else:
                    canvas.setFillColor(PC); canvas.circle(x, y, 2.5, fill=1, stroke=0)

    # ── Chip body ─────────────────────────────────────────────────
    canvas.setFillColor(HexColor('#0a1a10'))          # dark PCB green-black
    canvas.roundRect(bx, by, BODY, BODY, CR, fill=1, stroke=0)

    canvas.setStrokeColor(HexColor('#1e5a2a'))        # subtle green border
    canvas.setLineWidth(0.6)
    canvas.roundRect(bx, by, BODY, BODY, CR, fill=0, stroke=1)

    # Die window (inner area)
    canvas.setFillColor(HexColor('#0d2a1c'))
    canvas.roundRect(bx+10, by+10, BODY-20, BODY-20, 3, fill=1, stroke=0)

    # ── Pins (all 4 sides) ────────────────────────────────────────
    canvas.setFillColor(HexColor('#b8b8b8'))
    for i in range(N):
        off = p0 + i * (PW_ + PG)
        canvas.rect(cx+off,       by-PL,       PW_, PL,  fill=1, stroke=0)  # Bottom
        canvas.rect(cx+off,       by+BODY,     PW_, PL,  fill=1, stroke=0)  # Top
        canvas.rect(bx-PL,        cy+off,      PL,  PW_, fill=1, stroke=0)  # Left
        canvas.rect(bx+BODY,      cy+off,      PL,  PW_, fill=1, stroke=0)  # Right

    # Pin highlight (thin lighter strip on each pin face)
    canvas.setFillColor(HexColor('#d8d8d8'))
    for i in range(N):
        off = p0 + i * (PW_ + PG)
        canvas.rect(cx+off+0.5,   by-PL,         PW_-1, 2, fill=1, stroke=0)
        canvas.rect(cx+off+0.5,   by+BODY+PL-2,  PW_-1, 2, fill=1, stroke=0)
        canvas.rect(bx-PL,        cy+off+0.5,    2, PW_-1, fill=1, stroke=0)
        canvas.rect(bx+BODY+PL-2, cy+off+0.5,    2, PW_-1, fill=1, stroke=0)

    # ── Pin 1 marker — beveled corner + cyan dot ──────────────────
    canvas.setFillColor(HexColor('#1a5a2a'))
    p = canvas.beginPath()
    p.moveTo(bx,      by+BODY-14)
    p.lineTo(bx,      by+BODY)
    p.lineTo(bx+14,   by+BODY)
    p.close()
    canvas.drawPath(p, fill=1, stroke=0)

    canvas.setFillColor(C_ACCENT)
    canvas.circle(bx+9, by+BODY-9, 2.5, fill=1, stroke=0)

    # ── Silkscreen text ───────────────────────────────────────────
    canvas.setFillColor(HexColor('#2a9a4a'))          # silkscreen green
    canvas.setFont(FB, 6)
    canvas.drawCentredString(cx, cy + HALF - 14, 'AYE-128')
    canvas.setFont(F, 4.5)
    canvas.drawCentredString(cx, cy + HALF - 22, 'REV.2026')

    # Silkscreen reference box outline (top-right corner area)
    canvas.setStrokeColor(HexColor('#1a6a2a'))
    canvas.setLineWidth(0.4)
    canvas.rect(bx+BODY-26, by+BODY-28, 24, 16, fill=0, stroke=1)

    # ── Photo (circular clip inside die window) ───────────────────
    def _ic_clip(cv):
        p = cv.beginPath(); p.circle(cx, cy, PHR); cv.clipPath(p, stroke=0)
    draw_photo_or_placeholder(canvas, cx, cy, PHR, photo_path, initials, _ic_clip)

    # Photo ring (cyan)
    canvas.setStrokeColor(C_ACCENT)
    canvas.setLineWidth(1.5)
    canvas.circle(cx, cy, PHR+2, fill=0, stroke=1)

    # Thin outer ring
    canvas.setStrokeColor(HexColor('#1e5a2a'))
    canvas.setLineWidth(0.5)
    canvas.circle(cx, cy, PHR+6, fill=0, stroke=1)


# ═══════════════════════════════════════════════════════════════════
#  CANVAS BACKGROUND + PHOTO (called once per page)
# ═══════════════════════════════════════════════════════════════════
def draw_photo_or_placeholder(canvas, cx, cy, r, photo_path, initials, clip_fn):
    """clip_fn(canvas) uygular; foto varsa çizer, yoksa monogram placeholder."""
    canvas.saveState()
    clip_fn(canvas)
    if photo_path and os.path.exists(photo_path):
        canvas.drawImage(photo_path, cx - r, cy - r,
                         width=2*r, height=2*r,
                         mask='auto', preserveAspectRatio=True, anchor='c')
    else:
        canvas.setFillColor(HexColor('#2a4a6a'))
        canvas.rect(cx - r, cy - r, 2*r, 2*r, fill=1, stroke=0)
        canvas.setFillColor(C_WHITE)
        fs = r * 0.62
        canvas.setFont(FB, fs)
        canvas.drawCentredString(cx, cy - fs * 0.32, initials)
    canvas.restoreState()


def on_page(canvas, _doc):
    photo    = C['photo_path']
    initials = C['initials']

    # ── Sidebar background ────────────────────────────────────────
    canvas.saveState()
    canvas.setFillColor(C_NAVY)
    if CONFIG['diagonal_sidebar']:
        p = canvas.beginPath()
        p.moveTo(0, 0)
        p.lineTo(SW - DIAG, 0)
        p.lineTo(SW + DIAG, PH)
        p.lineTo(0, PH)
        p.close()
        canvas.drawPath(p, fill=1, stroke=0)
        top_bar_w = SW + DIAG
    else:
        canvas.rect(0, 0, SW, PH, fill=1, stroke=0)
        top_bar_w = SW

    # Top accent bar
    canvas.setFillColor(C_ACCENT)
    canvas.rect(0, PH - 4, top_bar_w, 4, fill=1, stroke=0)

    # Dot grid (respects diagonal boundary)
    canvas.setFillColor(C_NAVY2)
    for gy in range(30, int(PH), 26):
        edge_x = (SW - DIAG) + (2 * DIAG / PH) * gy if DIAG else SW
        for gx in range(14, int(SW + DIAG + 14), 26):
            if gx < edge_x - 2:
                canvas.circle(gx, gy, 1.1, fill=1, stroke=0)
    canvas.restoreState()

    # ── Photo element ─────────────────────────────────────────────
    style = CONFIG['photo_style']

    if style == 'ic_package':
        draw_ic_package(canvas, PHOTO_CX, PHOTO_CY, photo, initials)

    elif style == 'hexagon':
        pts = hex_pts(PHOTO_CX, PHOTO_CY, PHOTO_R)
        canvas.saveState()
        if CONFIG['pcb_traces']:
            draw_hex_traces(canvas, PHOTO_CX, PHOTO_CY)
        draw_photo_or_placeholder(
            canvas, PHOTO_CX, PHOTO_CY, PHOTO_R, photo, initials,
            lambda cv: cv.clipPath(hex_path(cv, pts), stroke=0))
        canvas.restoreState()
        if CONFIG['photo_rings']:
            canvas.saveState()
            canvas.setStrokeColor(C_NAVY2); canvas.setLineWidth(1)
            canvas.drawPath(hex_path(canvas, hex_pts(PHOTO_CX, PHOTO_CY, PHOTO_R+9)), fill=0, stroke=1)
            canvas.setStrokeColor(C_ACCENT); canvas.setLineWidth(2.5)
            canvas.drawPath(hex_path(canvas, hex_pts(PHOTO_CX, PHOTO_CY, PHOTO_R+3)), fill=0, stroke=1)
            canvas.restoreState()

    else:  # circle
        def _circle_clip(cv):
            p = cv.beginPath(); p.circle(PHOTO_CX, PHOTO_CY, PHOTO_R)
            cv.clipPath(p, stroke=0)
        draw_photo_or_placeholder(
            canvas, PHOTO_CX, PHOTO_CY, PHOTO_R, photo, initials, _circle_clip)
        if CONFIG['photo_rings']:
            canvas.saveState()
            canvas.setStrokeColor(C_NAVY2); canvas.setLineWidth(1)
            canvas.circle(PHOTO_CX, PHOTO_CY, PHOTO_R+9, fill=0, stroke=1)
            canvas.setStrokeColor(C_ACCENT); canvas.setLineWidth(2.5)
            canvas.circle(PHOTO_CX, PHOTO_CY, PHOTO_R+3, fill=0, stroke=1)
            canvas.restoreState()

    # ── Diagonal separator line ───────────────────────────────────
    if CONFIG['diagonal_sidebar']:
        canvas.saveState()
        canvas.setStrokeColor(C_ACCENT)
        canvas.setLineWidth(2)
        canvas.line(SW - DIAG, 0, SW + DIAG, PH)
        canvas.restoreState()


# ═══════════════════════════════════════════════════════════════════
#  DOCUMENT
# ═══════════════════════════════════════════════════════════════════
lang = CONFIG['language']
FILE = f'CV_{lang.upper()}.pdf'
doc  = BaseDocTemplate(FILE, pagesize=A4,
                        leftMargin=0, rightMargin=0,
                        topMargin=0,  bottomMargin=0)

left_frame  = Frame(LM, LF_Y, SW - 2*LM, LF_H,
                    leftPadding=0, rightPadding=0,
                    topPadding=0,  bottomPadding=0,
                    showBoundary=0, id='left')

right_frame = Frame(RF_X, RF_Y, RF_W, RF_H,
                    leftPadding=0, rightPadding=0,
                    topPadding=0,  bottomPadding=0,
                    showBoundary=0, id='right')

doc.addPageTemplates([
    PageTemplate(id='main', frames=[left_frame, right_frame], onPage=on_page)
])

# ═══════════════════════════════════════════════════════════════════
#  STORY
# ═══════════════════════════════════════════════════════════════════
story = []

# ── LEFT SIDEBAR ──────────────────────────────────────────────────
story.append(Spacer(1, 6))
story.append(Paragraph(C['name_sidebar'],  SL_NAME))
story.append(Paragraph(C['title_sidebar'], SL_TITLE))
story.append(HRFlowable(width='100%', thickness=0.5, color=C_ACCENT, spaceAfter=6))

story.append(Paragraph(L['contact'], SL_SEC))
for line in C['contact']:
    story.append(Paragraph(f'&#9679;  {line}', SL_ITEM))

story.append(HRFlowable(width='100%', thickness=0.5, color=C_NAVY2, spaceAfter=4, spaceBefore=6))

story.append(Paragraph(L['skills'], SL_SEC))
for cat, vals in C['skills']:
    story.append(Paragraph(cat, SL_CAT))
    story.append(Paragraph(vals, SL_VAL))

story.append(HRFlowable(width='100%', thickness=0.5, color=C_NAVY2, spaceAfter=4, spaceBefore=6))

story.append(Paragraph(L['languages'], SL_SEC))
for item in C['lang_items']:
    story.append(Paragraph(item, SL_ITEM))

story.append(HRFlowable(width='100%', thickness=0.5, color=C_NAVY2, spaceAfter=4, spaceBefore=6))

story.append(Paragraph(L['portfolio'], SL_SEC))
if C['qr_path'] and os.path.exists(C['qr_path']):
    qr_size = SW - 2 * LM - 18
    story.append(Image(C['qr_path'], width=qr_size, height=qr_size))
story.append(Paragraph(C['qr_label'], SL_QR_LBL))

story.append(FrameBreak())

# ── RIGHT MAIN CONTENT ────────────────────────────────────────────
story.append(Spacer(1, 12))
story.append(Paragraph(C['name_main'],  RM_NAME))
story.append(Paragraph(C['title_main'], RM_TITLE))
story.append(HRFlowable(width='100%', thickness=1.2, color=C_ACCENT, spaceAfter=8))

story.append(Paragraph(L['summary'], RM_SEC))
story.append(Paragraph(C['summary'], RM_SUMM))

story.append(Paragraph(L['experience'], RM_SEC))
for job in C['jobs']:
    story.append(Paragraph(job['role'], RM_ROLE))
    story.append(Paragraph(job['co'],   RM_CO))
    for pt in job['pts']:
        story.append(Paragraph(f'&#8226; {pt}', RM_BULLET))
    story.append(Spacer(1, 3))

story.append(Paragraph(L['projects'], RM_SEC))
for proj in C['projects']:
    date_str = f'  <font color="#0077b6"><i>| {proj["date"]}</i></font>' if proj['date'] else ''
    story.append(Paragraph(f'{proj["name"]}{date_str}', RM_ROLE))
    for pt in proj['pts']:
        story.append(Paragraph(f'&#8226; {pt}', RM_BULLET))
    story.append(Spacer(1, 3))

story.append(Paragraph(L['education'], RM_SEC))
story.append(Paragraph(C['education']['degree'],      RM_ROLE))
story.append(Paragraph(C['education']['institution'], RM_CO))

# ═══════════════════════════════════════════════════════════════════
#  BUILD
# ═══════════════════════════════════════════════════════════════════
doc.build(story)
print(f'PDF created: {FILE}')
print(f'Config: photo_style={CONFIG["photo_style"]} | '
      f'pcb_traces={CONFIG["pcb_traces"]} | '
      f'diagonal={CONFIG["diagonal_sidebar"]}')
