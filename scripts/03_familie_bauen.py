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
from fontTools.ttLib.tables import otTables
from fontTools.ttLib.tables._g_l_y_f import Glyph
from pathops import Path, PathOp, op, LineCap, LineJoin
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
FAM = 'Peitzer Fraktur'
TRACED = {'G','u','t','s','c','h','e','i','n','udieresis'}
NOTE = ('Peitzer Fraktur 2.2. Abgeleitet von UnifrakturMaguntia (j. "mach" wust, Peter Wiegel), SIL Open Font License 1.1. '
        'Die Buchstaben c, e, G, h, i, n, s, t und u nach einem gerasterten Schriftzug neu gezeichnet, uebrige Zeichen in der Strichstaerke angeglichen. '
        'Seit 2.2 mit niedersorbischen Buchstaben, den Ligaturen ch, ck und tz und zwei Zierstuecken (Karpfen U+E000, Turm U+E001). '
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
    order = f.getGlyphOrder()
    for name, (adv, cp) in NEU.items():                    # Ergaenzungen 2.2 (siehe unten)
        if name not in order:
            order.append(name); glyf[name] = Glyph()
        hmtx[name] = (adv, 0)
        if cp:
            for table in f['cmap'].tables:
                if table.isUnicode(): table.cmap[cp] = name
    f.setGlyphOrder(order)
    if 'GSUB' in f:
        for index in (0, 1):                               # rlig und liga
            for teil in f['GSUB'].table.LookupList.Lookup[index].SubTable:
                t = getattr(teil, 'ExtSubTable', teil)
                if hasattr(t, 'ligatures'):
                    for erster, zweiter, lig in LIGATUREN:
                        l = otTables.Ligature(); l.Component = [zweiter]; l.LigGlyph = lig
                        t.ligatures.setdefault(erster, []).insert(0, l)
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
        for nid, s in ((1, family), (2, sub), (3, f'{ps} 2.2 2026-12-16'), (4, full), (5, 'Version 2.200'), (6, ps), (10, NOTE)):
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
    f['head'].fontRevision = 2.2
    path = os.path.join(OUT, ps + '.ttf'); f.save(path); print('saved', path)

BASE = TTFont(SRC)
RAW = glyph_paths(BASE)
R_MATCH = 6          # uebernommene Zeichen an die nachgezeichneten angleichen
PATHS = {n: ((grow(p, R_MATCH) if not tr else p), tr) for n, (p, tr) in RAW.items()}
RADV = {n: (0 if tr else R_MATCH) for n, (p, tr) in RAW.items()}
RL, RB = 20, 20      # Light / Bold: Aenderung je Seite

# ------------------------------------------------------------------ Ergaenzungen 2.2
# Niedersorbische Buchstaben, die Ligaturen ch, ck und tz und zwei Zierstuecke.
# Sie werden aus den fertigen Regular-Formen zusammengesetzt und danach wie die
# nachgezeichneten Buchstaben behandelt (keine weitere Angleichung).
# Additions in 2.2: Lower Sorbian letters, the ligatures ch, ck and tz and two
# ornaments, composed from the finished Regular shapes.
NEU = {}             # Name -> (Dickte, Unicode oder None)
def verschoben(p, dx=0, dy=0):
    q = Path(); p.draw(TransformPen(q.getPen(), (1, 0, 0, 1, dx, dy))); return q
def fertig(name):    # Form in den Koordinaten des Schnitts Regular
    return verschoben(PATHS[name][0], RADV[name]) if name not in NEU else Path(PATHS[name][0])
def dickte(name):
    return NEU[name][0] if name in NEU else BASE['hmtx'][name][0] + 2 * RADV[name]
def vereint(*ps):
    q = ps[0]
    for p in ps[1:]: q = op(q, p, PathOp.UNION, **CW)
    return q
def neu(name, p, adv, cp=None):
    PATHS[name] = (p, True); RADV[name] = 0; NEU[name] = (int(round(adv)), cp)
def akzent(mit):     # der Akzent ist die am hoechsten liegende Kontur des Spenders
    p = fertig(mit); c = max(p.contours, key=lambda c: c.bounds[1])
    q = Path(); c.draw(q.getPen()); return q
def mit_akzent(name, basis, spender, spender_basis, cp):
    b = fertig(basis); a = akzent(spender); sb = fertig(spender_basis).bounds; bb = b.bounds; ab = a.bounds
    dx = (bb[0] + bb[2]) / 2 - (sb[0] + sb[2]) / 2
    dy = bb[3] - sb[3] + (55 if basis.isupper() and 'acute' in spender else 0)   # Akut ueber Versalien etwas hoeher, sonst stoesst er an
    neu(name, vereint(b, verschoben(a, dx, dy)), dickte(basis), cp)
for name, basis, spender, sbasis, cp in [
        ('ccaron', 'c', 'zcaron', 'z', 0x10D), ('cacute', 'c', 'oacute', 'o', 0x107), ('ecaron', 'e', 'zcaron', 'z', 0x11B),
        ('nacute', 'n', 'oacute', 'o', 0x144), ('racute', 'r', 'oacute', 'o', 0x155), ('sacute', 's', 'oacute', 'o', 0x15B),
        ('zacute', 'z', 'oacute', 'o', 0x17A),
        ('Ccaron', 'C', 'Zcaron', 'Z', 0x10C), ('Cacute', 'C', 'Oacute', 'O', 0x106), ('Ecaron', 'E', 'Zcaron', 'Z', 0x11A),
        ('Nacute', 'N', 'Oacute', 'O', 0x143), ('Racute', 'R', 'Oacute', 'O', 0x154), ('Sacute', 'S', 'Oacute', 'O', 0x15A),
        ('Zacute', 'Z', 'Oacute', 'O', 0x179)]:
    mit_akzent(name, basis, spender, sbasis, cp)
def rechteck(x0, y0, x1, y1):
    q = Path(); pen = q.getPen(); pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y0)); pen.closePath(); return q
def vieleck(*pts):
    q = Path(); pen = q.getPen(); pen.moveTo(pts[0])
    for pt in pts[1:]: pen.lineTo(pt)
    pen.closePath(); return q
def mit_strich(name, basis, hoehe, halb, cp):   # l und L mit Schraegstrich durch den Stamm
    b = fertig(basis)
    stamm = op(b, rechteck(-500, hoehe - 20, 3000, hoehe + 20), PathOp.INTERSECTION, **CW)
    teil = max(stamm.contours, key=lambda c: abs(c.area)).bounds        # breitester Schnitt = Stamm
    cx = (teil[0] + teil[2]) / 2; st = halb * 0.42
    strich = vieleck((cx - halb, hoehe - halb * 0.55 - st / 2), (cx - halb, hoehe - halb * 0.55 + st / 2),
                     (cx + halb, hoehe + halb * 0.55 + st / 2), (cx + halb, hoehe + halb * 0.55 - st / 2))
    neu(name, vereint(b, strich), dickte(basis), cp)
mit_strich('lslash', 'l', 760, 215, 0x142)
mit_strich('Lslash', 'L', 760, 330, 0x141)

def ligatur(name, a, b):
    # Der zweite Buchstabe rueckt heran, bis sich die Formen leicht ueberlappen.
    pa = fertig(a); pb = fertig(b); x = dickte(a)
    for schritt in range(0, 260, 6):
        q = verschoben(pb, x - schritt)
        gemeinsam = op(pa, q, PathOp.INTERSECTION, **CW)
        if sum(abs(c.area) for c in gemeinsam.contours) > 900: break
    neu(name, vereint(pa, q), x - schritt + dickte(b))
ligatur('c_h', 'c', 'h'); ligatur('c_k', 'c', 'k'); ligatur('t_z', 't', 'z')
neu('longs_c_h', vereint(fertig('longs'), verschoben(fertig('c_h'), dickte('longs'))), dickte('longs') + dickte('c_h'))
LIGATUREN = [('c', 'h', 'c_h'), ('c', 'k', 'c_k'), ('t', 'z', 't_z')]

def kurvenform(punkte):          # geschlossene Form aus Bezierstuecken: [(p0), (c1, c2, p), ...]
    q = Path(); pen = q.getPen(); pen.moveTo(punkte[0])
    for st in punkte[1:]:
        if len(st) == 3: pen.curveTo(*st)
        else: pen.lineTo(st)
    pen.closePath(); q.simplify(**CW); return q
def kreis(cx, cy, r):
    k = 0.5523 * r
    return kurvenform([(cx - r, cy), ((cx - r, cy + k), (cx - k, cy + r), (cx, cy + r)), ((cx + k, cy + r), (cx + r, cy + k), (cx + r, cy)),
                       ((cx + r, cy - k), (cx + k, cy - r), (cx, cy - r)), ((cx - k, cy - r), (cx - r, cy - k), (cx - r, cy))])
def karpfen():
    rumpf = kurvenform([(70, 560), ((150, 830), (520, 1000), (900, 960)), ((1180, 930), (1380, 760), (1500, 640)),
                        ((1380, 500), (1180, 330), (900, 250)), ((520, 150), (160, 320), (70, 560))])
    schwanz = kurvenform([(1430, 640), ((1560, 760), (1720, 940), (1930, 1010)), ((1830, 820), (1800, 720), (1810, 620)),
                          ((1800, 520), (1840, 400), (1950, 230)), ((1730, 300), (1560, 500), (1430, 640))])
    ruecken = kurvenform([(520, 930), ((640, 1150), (900, 1210), (1240, 1040)), ((1200, 1000), (1150, 940), (1130, 880)), ((900, 960), (700, 960), (520, 930))])
    brust = kurvenform([(470, 330), ((520, 180), (640, 90), (760, 80)), ((720, 180), (700, 260), (700, 330)), ((620, 300), (540, 310), (470, 330))])
    bauch = kurvenform([(900, 270), ((960, 140), (1060, 80), (1170, 90)), ((1130, 190), (1120, 270), (1130, 340)), ((1050, 300), (980, 280), (900, 270))])
    fisch = vereint(rumpf, schwanz, ruecken, brust, bauch)
    kieme = op(kreis(330, 590, 250), kreis(290, 590, 250), PathOp.DIFFERENCE, **CW)
    kieme = op(kieme, rechteck(0, 390, 2000, 800), PathOp.INTERSECTION, **CW)
    schuppen = Path()
    for i, (x, y) in enumerate([(760, 700), (940, 700), (1120, 680), (850, 560), (1030, 550), (1200, 560), (760, 430), (940, 420), (1110, 440)]):
        bogen = op(kreis(x, y, 80), kreis(x - 34, y, 80), PathOp.DIFFERENCE, **CW)
        schuppen = bogen if i == 0 else op(schuppen, bogen, PathOp.UNION, **CW)
    for loch in (kreis(250, 650, 46), kieme, schuppen):
        fisch = op(fisch, loch, PathOp.DIFFERENCE, **CW)
    return fisch
def turm():
    # Der Peitzer Festungsturm, vereinfacht: gedrungener Block, Walmdach, Laterne mit Haube und Wetterfahne.
    block = vieleck((300, 0), (300, 900), (1100, 900), (1100, 0))
    dach = vieleck((262, 900), (262, 935), (500, 1235), (900, 1235), (1138, 935), (1138, 900))
    sockel = rechteck(630, 1235, 770, 1290)
    laterne = rechteck(645, 1290, 755, 1420)
    gesims = rechteck(625, 1420, 775, 1445)
    haube = kurvenform([(630, 1445), ((640, 1530), (690, 1560), (700, 1620)), ((710, 1560), (760, 1530), (770, 1445))])
    spitze = vereint(kreis(700, 1635, 34), rechteck(680, 1635, 720, 1800), vieleck((720, 1800), (850, 1760), (720, 1715)))
    form = vereint(block, dach, sockel, laterne, gesims, haube, spitze)
    def bogen(x0, y0, x1, y1):       # Oeffnung mit Rundbogen
        r = (x1 - x0) / 2; return vereint(rechteck(x0, y0, x1, y1 - r), kreis((x0 + x1) / 2, y1 - r, r))
    for loch in (rechteck(262, 878, 1138, 900),                    # Traufe
                 bogen(673, 1310, 727, 1400),                       # Schalloeffnung der Laterne
                 bogen(800, -10, 990, 300),                         # Tor
                 rechteck(430, 600, 480, 700), rechteck(690, 640, 735, 730), bogen(880, 420, 940, 540), rechteck(470, 250, 515, 330)):
        form = op(form, loch, PathOp.DIFFERENCE, **CW)
    return form
neu('uniE000', verschoben(karpfen(), 60), 2090, 0xE000)
neu('uniE001', verschoben(turm(), -172), 1056, 0xE001)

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
