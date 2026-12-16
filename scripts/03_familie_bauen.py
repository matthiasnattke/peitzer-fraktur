#!/usr/bin/env python3
"""Schritt 3: Aus der Zwischenschrift die Familie bauen.

Schnitte: Regular, Bold, Italic, Bold Italic (eine Familie, mit Fett/Kursiv umschaltbar),
dazu Light, Kontur und Versal als eigene Menüeinträge.

- Angleichen: Alle aus der Basisschrift übernommenen Zeichen werden um 6 Einheiten
  je Seite kräftiger, damit sie zu den nachgezeichneten Buchstaben passen.
- Light:  Umriss 20 Einheiten je Seite nach innen. Würde ein Zeichen dabei aufbrechen oder
          ein Teil verlieren, wird für dieses Zeichen weniger abgetragen.
- Bold:   Umriss 20 Einheiten je Seite nach außen.
- Italic: 10 Grad Schrägstellung (Fraktur kennt keine echte Kursive).
- Kontur: Ring um den Umriss, 12 Einheiten nach außen und 26 nach innen,
          mit denselben Dickten wie Regular (deckungsgleich stapelbar).
- Versal: Kleinbuchstaben zeigen auf die Großbuchstaben.

Aufruf:
    python3 03_familie_bauen.py ZWISCHENSCHRIFT.ttf ZIELORDNER

English: Step 3. Build the family from the intermediate font: Regular, Bold,
Italic and Bold Italic (one family, switchable with bold/italic), plus Light,
Kontur (outline) and Versal (capitals) as separate menu entries. Inherited glyphs
are emboldened by 6 units per side; Light and Bold move the outline 20 units per
side inwards or outwards; Italic is a 10 degree slant.
Usage: python3 03_familie_bauen.py INTERMEDIATE.ttf TARGET_DIR
"""
import sys, os, math, copy
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from pathops import Path, PathOp, op, LineCap, LineJoin
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
FAM = 'Peitzer Fraktur'
TRACED = {'G','u','t','s','c','h','e','i','n','udieresis'}
NOTE = ('Peitzer Fraktur 2.1. Abgeleitet von UnifrakturMaguntia (j. "mach" wust, Peter Wiegel), SIL Open Font License 1.1. '
        'Die Buchstaben c, e, G, h, i, n, s, t und u nach einem gerasterten Schriftzug neu gezeichnet, uebrige Zeichen in der Strichstaerke angeglichen. '
        'Peitzer Fraktur: Matthias Nattke und Uwe Ackermann. '
        'https://github.com/matthiasnattke/peitzer-fraktur')
CW = dict(fix_winding=True, keep_starting_points=False, clockwise=True)

def stroke(p, w, join=LineJoin.MITER_JOIN):
    s = Path(p); s.stroke(w, LineCap.BUTT_CAP, join, 4.0); s.convertConicsToQuads(0.25); s.simplify(**CW); return s
def grow(p, r, join=LineJoin.MITER_JOIN):
    return op(p, stroke(p, 2*r, join), PathOp.UNION, **CW) if r > 0 else Path(p)
def shrink(p, r, join=LineJoin.MITER_JOIN):
    return op(p, stroke(p, 2*r, join), PathOp.DIFFERENCE, **CW) if r > 0 else Path(p)
def big_parts(p, min_area):
    out = Path()
    pen = out.getPen()
    for c in p.contours:
        if abs(c.area) >= min_area: c.draw(pen)
    return out
def parts(p):
    """Anzahl der Außenformen und der Punzen (winzige Splitter zählen nicht)."""
    areas = [c.area for c in p.contours if abs(c.area) > 200]
    if not areas: return (0, 0)
    sign = 1 if max(areas, key=abs) > 0 else -1
    return (sum(1 for a in areas if a * sign > 0), sum(1 for a in areas if a * sign < 0))
def lighten(p, r):
    """Umriss um r je Seite nach innen versetzen. Bricht dabei ein Zeichen auf oder verliert
    es ein Teil, wird für dieses Zeichen schrittweise weniger abgetragen."""
    want = parts(p)
    for f in (1.0, 0.75, 0.5, 0.25):
        q = shrink(p, r * f)
        if parts(q) == want: return q, r * f
    return Path(p), 0.0
def outline(p, wo, wi):
    return op(grow(p, wo), shrink(p, wi), PathOp.DIFFERENCE, **CW)

def glyph_paths(font):
    gs = font.getGlyphSet(); glyf = font['glyf']; res = {}
    for name in font.getGlyphOrder():
        p = Path(); gs[name].draw(p.getPen(glyphSet=gs)); p.simplify(**CW)
        g = glyf[name]
        comp_traced = g.isComposite() and any(c.glyphName in TRACED for c in g.components)
        res[name] = (p, name in TRACED or comp_traced)
    return res

def make(style_key, transform_path, dx_adv, family, sub, weight, italic=False, bold=False, caps=False, legacy_family=None, ul=(-170, 90)):
    f = TTFont(SRC)
    for t in ('fpgm','prep','cvt ','gasp','FFTM'):
        if t in f: del f[t]
    glyf = f['glyf']; hmtx = f['hmtx']
    tan = math.tan(math.radians(10)) if italic else 0.0
    for name, (p, traced) in PATHS.items():
        adv, _ = hmtx[name]
        q, shift, dadv = transform_path(p, traced)
        tp = TTGlyphPen(None)
        pen = Cu2QuPen(tp, 1.0)
        pen = TransformPen(pen, (1, 0, tan, 1, shift - (tan*480 if italic else 0), 0))
        q.draw(pen)
        g = tp.glyph(); glyf[name] = g; g.recalcBounds(glyf)
        hmtx[name] = (max(0, int(round(adv + dadv))) if adv > 0 else 0, int(getattr(g, 'xMin', 0)) if g.numberOfContours else 0)
    if caps:
        for table in f['cmap'].tables:
            for cp, gn in list(table.cmap.items()):
                up = chr(cp).upper()
                if len(up) == 1 and ord(up) != cp and ord(up) in table.cmap: table.cmap[cp] = table.cmap[ord(up)]
        for tag in ('GSUB',):
            if tag in f: del f[tag]            # Ligaturen wuerden Kleinbuchstaben zurueckholen
    # --- Namen und Stilverknuepfung
    full = f'{family} {sub}'.replace(' Regular','') if sub != 'Regular' else family
    ps = (family + '-' + sub).replace(' ','')
    nm = f['name']; keys = {(r.platformID, r.platEncID, r.langID) for r in nm.names}
    nm.names = [r for r in nm.names if r.nameID not in (1,2,3,4,5,6,10,16,17)]
    for k in keys:
        for nid, s in ((1, family), (2, sub), (3, f'{ps} 2.1 2026-12-15'), (4, full), (5, 'Version 2.100'), (6, ps), (10, NOTE)):
            nm.setName(s, nid, *k)
        if legacy_family:                      # z. B. Light: eigene Menue-Familie, typografisch Teil der Hauptfamilie
            nm.setName(legacy_family[0], 16, *k); nm.setName(legacy_family[1], 17, *k)
    os2 = f['OS/2']; os2.usWeightClass = weight
    fs = 0
    if italic: fs |= 1
    if bold: fs |= 32
    if not italic and not bold: fs |= 64
    os2.fsSelection = fs
    f['head'].macStyle = (1 if bold else 0) | (2 if italic else 0)
    f['post'].italicAngle = -10.0 if italic else 0.0
    f['post'].underlinePosition, f['post'].underlineThickness = ul
    if italic: f['hhea'].caretSlopeRise, f['hhea'].caretSlopeRun = 1000, 176
    f['head'].fontRevision = 2.1
    path = os.path.join(OUT, ps + '.ttf'); f.save(path); print('saved', path)

BASE = TTFont(SRC)
RAW = glyph_paths(BASE)
R_MATCH = 6          # uebernommene Zeichen an die nachgezeichneten angleichen
PATHS = {n: ((grow(p, R_MATCH) if not tr else p), tr) for n, (p, tr) in RAW.items()}
RADV = {n: (0 if tr else R_MATCH) for n, (p, tr) in RAW.items()}
RL, RB = 20, 20      # Light / Bold: Aenderung je Seite
def t_regular(p, tr): r = 0 if tr else R_MATCH; return p, r, 2*r
LIGHT_LOG = {}
def t_light(p, tr):
    r = 0 if tr else R_MATCH
    q, used = lighten(p, RL)
    LIGHT_LOG[used] = LIGHT_LOG.get(used, 0) + 1
    return q, r - used*0.6, 2*r - 2*used*0.6
def t_bold(p, tr):    r = 0 if tr else R_MATCH; return grow(p, RB), r + RB, 2*r + 2*RB
WO, WI = 12, 26
def t_kontur(p, tr):  r = 0 if tr else R_MATCH; return outline(p, WO, WI), r, 2*r      # gleiche Dickten wie Regular -> deckungsgleich stapelbar
make('regular', t_regular, 0, FAM, 'Regular', 400)
make('bold', t_bold, 0, FAM, 'Bold', 700, bold=True, ul=(-180, 115))
make('italic', t_regular, 0, FAM, 'Italic', 400, italic=True)
make('bolditalic', t_bold, 0, FAM, 'Bold Italic', 700, italic=True, bold=True, ul=(-180, 115))
make('light', t_light, 0, FAM + ' Light', 'Regular', 300, legacy_family=(FAM, 'Light'), ul=(-165, 70))
make('kontur', t_kontur, 0, FAM + ' Kontur', 'Regular', 400, legacy_family=(FAM, 'Kontur'))
make('versal', t_regular, 0, FAM + ' Versal', 'Regular', 400, caps=True, legacy_family=(FAM, 'Versal'))

print('Light: abgetragen je Seite -> Anzahl Zeichen', dict(sorted(LIGHT_LOG.items(), reverse=True)))
