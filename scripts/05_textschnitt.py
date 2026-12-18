#!/usr/bin/env python3
"""Schritt 5: Den Lese-Schnitt „Peitzer Fraktur Text“ aus dem Schnitt Regular bauen.

Der Schnitt ist für kleine Größen am Bildschirm gedacht (Vorspann, Zitate, Bildunterschriften).

- Kontrast: Die Stämme werden um 22 Einheiten je Seite schmaler, Haarstriche behalten ihre Stärke.
- Laufweite: jedes Zeichen bekommt 22 Einheiten mehr Abstand.
- Großbuchstaben A bis Z und die Kleinbuchstaben k, x, y, z sind neu gezeichnet: Eine simulierte
  Breitfeder (35 Grad) fährt Linienzüge ab. Die Bögen sind geknickt statt rund.
- Akzentbuchstaben auf diesen Formen übernehmen den Akzent der alten Zeichnung.
- Unterschneidung: aus den Umrissen gemessen, nur für Paare mit sichtbar zu großem Abstand.

Aufruf:
    python3 05_textschnitt.py PeitzerFraktur-Regular.ttf ZIELORDNER

English: Step 5. Build the reading style "Peitzer Fraktur Text" from the Regular style.
Stems lose 22 units per side while hairlines keep their weight, every glyph gets 22 units
of extra spacing, the capitals A to Z and the lowercase k, x, y, z are redrawn with a
simulated broad-nib pen (35 degrees, broken curves), accented letters reuse the old accents,
and kerning is measured from the outlines.
Usage: python3 05_textschnitt.py PeitzerFraktur-Regular.ttf TARGET_DIR
"""
import sys, os, math, unicodedata
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from pathops import Path, PathOp, op, LineCap, LineJoin
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
VERSION = '2.3'
R1, R2 = 11, 11        # Abtrag in zwei Durchgaengen (zusammen 22 je Seite)
SP = 22                # zusaetzliche Laufweite
CW = dict(fix_winding=True, keep_starting_points=False, clockwise=True)

# ------------------------------------------------------------------ Umrisse versetzen
def stroke(p, w, join=LineJoin.MITER_JOIN):
    s = Path(p); s.stroke(w, LineCap.BUTT_CAP, join, 4.0); s.convertConicsToQuads(0.25); s.simplify(**CW); return s
def grow(p, r, join=LineJoin.MITER_JOIN):
    return op(p, stroke(p, 2*r, join), PathOp.UNION, **CW) if r > 0 else Path(p)
def shrink(p, r, join=LineJoin.MITER_JOIN):
    return op(p, stroke(p, 2*r, join), PathOp.DIFFERENCE, **CW) if r > 0 else Path(p)
def union(*ps):
    q = Path(ps[0])
    for p in ps[1:]: q = op(q, p, PathOp.UNION, **CW)
    return q
def big(p, a):
    o = Path(); pen = o.getPen()
    for c in p.contours:
        if abs(c.area) >= a: c.draw(pen)
    return o
def shift(p, dx, dy=0):
    q = Path(); p.draw(TransformPen(q.getPen(), (1, 0, 0, 1, dx, dy))); return q
def area(p): return sum(c.area for c in p.contours)
def bounds(p):
    bs = [c.bounds for c in p.contours]
    return min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)

def _kontrast(p, r, rho, join, min_area):
    """Alles, was duenner ist als 2*rho, gilt als Haarstrich und wird vor dem Abtragen um r verstaerkt."""
    offen = grow(shrink(p, rho, join), rho, join)
    duenn = big(op(p, offen, PathOp.DIFFERENCE, **CW), min_area)
    q = union(p, grow(duenn, r, join)) if list(duenn.contours) else p
    return shrink(q, r)
def kontrast(p, r, rho):
    for join, min_area in ((LineJoin.ROUND_JOIN, 600), (LineJoin.MITER_JOIN, 600), (LineJoin.ROUND_JOIN, 2500), (LineJoin.BEVEL_JOIN, 2500)):
        try: return _kontrast(p, r, rho, join, min_area)
        except Exception: pass
    raise ValueError
ERSATZ = []            # Zeichen, bei denen die einfache Ersatzrechnung griff
def textform(p, name=''):
    if not list(p.contours): return p
    a0 = area(p)
    try:
        q = kontrast(kontrast(p, R1, 35), R2, 60)
        if a0 and 0.62 < area(q) / a0 < 1.0: return q
    except Exception: pass
    ERSATZ.append(name)
    for r in (R1 + R2, (R1 + R2) * .6, (R1 + R2) * .3):
        try:
            q = shrink(p, r)
            if 0.55 < area(q) / a0 < 1.0 and len(list(q.contours)) >= len(list(p.contours)): return q
        except Exception: pass
    return p

# ------------------------------------------------------------------ Breitfeder
TH = math.radians(35)
def huelle(pts):
    pts = sorted(set((round(x, 2), round(y, 2)) for x, y in pts))
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo = []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    up = []
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]
def vieleck(pts):
    p = Path(); pen = p.getPen(); pen.moveTo(pts[0])
    for q in pts[1:]: pen.lineTo(q)
    pen.closePath(); p.simplify(**CW); return p
def federstand(c, W, t):
    ux, uy = math.cos(TH), math.sin(TH); vx, vy = -uy, ux
    return [(c[0] + a*W/2*ux + b*t/2*vx, c[1] + a*W/2*uy + b*t/2*vy) for a in (-1, 1) for b in (-1, 1)]
def bogen(p0, p1, p2, p3, n=14):
    return [tuple((1-s)**3*a + 3*(1-s)**2*s*b + 3*(1-s)*s*s*c + s**3*d for a, b, c, d in zip(p0, p1, p2, p3)) for s in [i/n for i in range(n+1)]]
def feder(pts, W=209, t=44):
    """Breitfeder (Breite W, Staerke t, 35 Grad) entlang eines Linienzugs."""
    out = None
    for a, b in zip(pts, pts[1:]):
        h = vieleck(huelle(federstand(a, W, t) + federstand(b, W, t)))
        out = h if out is None else op(out, h, PathOp.UNION, **CW)
    return out

T, B = 1340, 75
def ansatz(x, y=1350, l=140): return feder([(x-l, y), (x, y)], W=130)
def fuss(x, y=60, l=130): return feder([(x-l, y), (x+l, y)], W=120)
def stamm(x, top=T, bot=B, W=209): return feder([(x, top), (x, bot)], W=W)
def haar(a, b): return feder([a, b], t=44, W=170)

def neue_buchstaben():
    G = {}
    # --- Kleinbuchstaben
    G['x'] = (union(feder([(170,1010),(640,90)]), feder([(110,70),(700,1030)], t=40), feder([(640,1075),(735,985)], W=150), feder([(70,115),(165,25)], W=150)), 820)
    G['z'] = (union(feder([(150,985),(600,985)]), feder([(610,1000),(150,110)], t=40), feder([(150,105),(560,105),(640,150)])), 770)
    G['y'] = (union(feder([(150,1015),(430,110)]), feder([(730,1040),(430,110),(300,-250)] + bogen((300,-250),(250,-360),(170,-380),(90,-330))[1:], t=40, W=180), feder([(60,1050),(150,1015)], W=150), feder([(660,1075),(750,1000)], W=150)), 830)
    G['k'] = (union(feder([(250,1490),(250,100)]), feder([(140,1450),(250,1490)], W=150), feder([(250,120),(335,45)], W=150), feder([(320,560),(640,930)], t=44, W=150), feder([(600,975),(700,880)], W=150), feder([(350,640),(640,130),(720,90)])), 800)
    # --- Grossbuchstaben
    G['A'] = (union(feder([(150,60),(600,1390)], W=170, t=40), feder([(600,1390),(1040,70)]), feder([(330,470),(860,470)], W=110), fuss(160,55), fuss(1040,55), feder([(440,1400),(600,1390)], W=150)), 1220)
    G['B'] = (union(stamm(260), ansatz(260), feder([(260,T),(620,T),(790,1180),(790,900),(640,740),(260,740)]), feder([(640,740),(860,570),(860,250),(680,B),(260,B)])), 1010)
    C = [(900,1130),(760,T),(480,T),(210,1050),(210,380),(470,B),(760,B),(920,240)]
    G['C'] = (union(feder(C), feder([(900,1130),(900,1000)], W=150)), 1020)
    G['D'] = (union(stamm(260), ansatz(260), feder([(260,T),(640,T),(940,1040),(940,380),(640,B),(260,B)])), 1110)
    G['E'] = (union(stamm(260), ansatz(260), feder([(260,T),(800,T)]), feder([(260,720),(680,720)], W=150), feder([(260,B),(820,B)])), 930)
    G['F'] = (union(stamm(260), ansatz(260), fuss(260), feder([(260,T),(800,T)]), feder([(260,720),(680,720)], W=150)), 880)
    G['G'] = (union(feder(C), feder([(900,1130),(900,1000)], W=150), feder([(920,240),(920,620)]), feder([(660,620),(1010,620)], W=140)), 1100)
    G['H'] = (union(stamm(260), stamm(900), ansatz(260), ansatz(900), fuss(260), fuss(900), feder([(260,720),(900,720)], W=150)), 1160)
    G['I'] = (union(feder([(330,1340),(330,90)]), feder([(170,1350),(490,1350)], W=130), feder([(170,60),(490,60)], W=130)), 680)
    G['J'] = (union(feder([(450,1340),(450,60)] + bogen((450,60),(450,-180),(330,-300),(120,-290))[1:]), feder([(250,1350),(600,1350)], W=130), feder([(60,-230),(140,-310)], W=150)), 760)
    G['K'] = (union(feder([(290,1340),(290,90)]), fuss(290,60), feder([(130,1350),(450,1350)], W=130), feder([(380,640),(900,1330)], t=44, W=160), feder([(850,1380),(960,1280)], W=160), feder([(430,720),(900,110),(1000,70)])), 1130)
    G['L'] = (union(stamm(260), ansatz(260), feder([(260,B),(800,B)])), 880)
    G['M'] = (union(stamm(240, W=150), ansatz(240), fuss(240), feder([(240,T),(640,400)]), haar((640,400),(1040,T)), stamm(1040), fuss(1040), feder([(1040,1350),(1170,1350)], W=130)), 1300)
    G['N'] = (union(feder([(260,1340),(260,90)], W=150), feder([(200,1370),(1000,70)]), feder([(1010,1340),(1010,70)], W=150), fuss(260,60), feder([(60,1350),(260,1350)], W=130), feder([(880,1350),(1140,1350)], W=130)), 1290)
    O = [(560,T),(270,1080),(210,700),(270,330),(560,B),(850,330),(910,700),(850,1080),(560,T)]
    G['O'] = (feder(O), 1120)
    G['P'] = (union(stamm(260), ansatz(260), fuss(260), feder([(260,T),(650,T),(830,1160),(830,820),(660,640),(260,640)])), 960)
    G['Q'] = (union(feder(O), feder([(600,280),(900,-110),(1010,-150)])), 1120)
    G['R'] = (union(stamm(260), ansatz(260), fuss(260), feder([(260,T),(650,T),(830,1160),(830,860),(660,690),(260,690)]), feder([(560,690),(880,110),(990,70)])), 1050)
    G['S'] = (union(feder([(840,1160),(700,T),(430,T),(240,1160),(240,940),(430,770),(680,640),(840,470),(840,260),(660,B),(380,B),(200,250)]), feder([(840,1160),(840,1040)], W=150), feder([(200,250),(200,370)], W=150)), 1030)
    G['T'] = (union(feder([(130,T),(950,T)]), stamm(540), fuss(540), feder([(130,T),(130,1200)], W=150), feder([(950,T),(950,1200)], W=150)), 1070)
    G['U'] = (union(feder([(260,T),(260,330),(480,B),(720,B),(920,290)]), stamm(920), ansatz(260), ansatz(920), feder([(920,B),(1010,40)], W=150)), 1190)
    G['V'] = (union(feder([(190,T),(600,70)]), haar((1010,1350),(600,70)), ansatz(190,1350,150), feder([(900,1350),(1110,1350)], W=130)), 1170)
    G['W'] = (union(feder([(160,T),(460,70)]), haar((770,T),(460,70)), feder([(770,T),(1070,70)]), haar((1380,1350),(1070,70)), ansatz(160,1350,140), feder([(1280,1350),(1470,1350)], W=130)), 1520)
    G['X'] = (union(feder([(200,1340),(940,80)]), feder([(140,70),(990,1350)], t=44), feder([(910,1395),(1030,1285)], W=170), feder([(90,125),(210,15)], W=170)), 1150)
    G['Y'] = (union(feder([(170,1340),(560,640)]), feder([(980,1350),(560,640)], t=44, W=170), feder([(560,640),(560,90)]), fuss(560,60), feder([(60,1380),(170,1340)], W=150), feder([(910,1395),(1030,1295)], W=160)), 1120)
    G['Z'] = (union(feder([(170,1300),(900,1300)]), feder([(915,1320),(170,130)], t=44), feder([(170,125),(860,125),(960,180)])), 1110)
    return G

# ------------------------------------------------------------------ Bau
f = TTFont(SRC)
for t in ('fpgm', 'prep', 'cvt ', 'gasp'):
    if t in f: del f[t]
gs = f.getGlyphSet(); glyf = f['glyf']; hmtx = f['hmtx']; cmap = f.getBestCmap()
ALT = {}
for n in f.getGlyphOrder():
    p = Path(); gs[n].draw(p.getPen(glyphSet=gs)); p.simplify(**CW); ALT[n] = p
NEU = neue_buchstaben()

# Akzentbuchstaben: Akzent = alte Zeichnung ohne den alten Grundbuchstaben
AKZENT_OFFEN = []
for cp, name in sorted(cmap.items()):
    d = unicodedata.decomposition(chr(cp)).split()
    if not d or d[0].startswith('<'): continue
    basis = cmap.get(int(d[0], 16))
    if basis not in NEU or name in NEU: continue
    try:
        rest = op(ALT[name], grow(ALT[basis], 25), PathOp.DIFFERENCE, **CW)
        akz = big(grow(shrink(rest, 12), 12), 1500)                 # duenne Reste des alten Buchstabens fallen weg
        if not list(akz.contours): raise ValueError
        ax0, ay0, ax1, ay1 = bounds(akz); ox0, oy0, ox1, oy1 = bounds(ALT[basis]); nx0, ny0, nx1, ny1 = bounds(NEU[basis][0])
        oben = ay0 > (oy0 + oy1) / 2
        # Mitte des neuen Buchstabens dort, wo der Akzent sitzt (oberes oder unteres Fuenftel)
        streifen = vieleck([(-500, ny1 - 280), (-500, ny1 + 10), (3000, ny1 + 10), (3000, ny1 - 280)]) if oben else vieleck([(-500, ny0 - 10), (-500, ny0 + 280), (3000, ny0 + 280), (3000, ny0 - 10)])
        mx0, _, mx1, _ = bounds(op(NEU[basis][0], streifen, PathOp.INTERSECTION, **CW))
        dx = (mx0 + mx1) / 2 - (ax0 + ax1) / 2
        dy = (ny1 + 70 - ay0) if oben else (ny0 - oy0)
        NEU[name] = (union(NEU[basis][0], shift(textform(akz), dx, dy)), NEU[basis][1])
    except Exception:
        AKZENT_OFFEN.append(name)
NEU['Lslash'] = (union(NEU['L'][0], vieleck([(90,560),(90,650),(560,900),(560,810)])), NEU['L'][1])
# Ligaturen mit ersetzten Buchstaben: nebeneinander statt verbunden
adv = lambda n: hmtx[n][0]
NEU['c_k'] = (union(textform(ALT['c']), shift(NEU['k'][0], adv('c') + SP)), adv('c') + SP + NEU['k'][1])
NEU['t_z'] = (union(textform(ALT['t']), shift(NEU['z'][0], adv('t') + SP)), adv('t') + SP + NEU['z'][1])

for name, p in ALT.items():
    a = adv(name)
    if name in NEU: q, a = NEU[name]
    else: q = textform(p, name)
    if a > 0: q = shift(q, SP // 2); a += SP
    tp = TTGlyphPen(None); q.draw(Cu2QuPen(tp, 1.0)); g = tp.glyph(); glyf[name] = g; g.recalcBounds(glyf)
    hmtx[name] = (a, int(getattr(g, 'xMin', 0)) if g.numberOfContours else 0)

# --- Namen
FAM = 'Peitzer Fraktur'
NOTE = ('Peitzer Fraktur Text ' + VERSION + '. Lese-Schnitt der Peitzer Fraktur: schmalere Staemme, mehr Laufweite, '
        'Grossbuchstaben und k, x, y, z mit simulierter Breitfeder neu gezeichnet. Uebrige Zeichen nach UnifrakturMaguntia '
        '(j. "mach" wust, Peter Wiegel), SIL Open Font License 1.1. Peitzer Fraktur: Matthias Nattke und Uwe Ackermann. '
        'https://github.com/matthiasnattke/peitzer-fraktur')
nm = f['name']; keys = {(r.platformID, r.platEncID, r.langID) for r in nm.names}
nm.names = [r for r in nm.names if r.nameID not in (1, 2, 3, 4, 5, 6, 10, 16, 17)]
ps = 'PeitzerFrakturText-Regular'
for k in keys:
    for nid, s in ((1, FAM + ' Text'), (2, 'Regular'), (3, f'{ps} {VERSION} 2026-12-18'), (4, FAM + ' Text'), (5, 'Version 2.300'), (6, ps), (10, NOTE)):       # bewusst ohne Namen 16/17: als eigene Familie, sonst verwechseln Programme Text mit Regular
        nm.setName(s, nid, *k)
f['head'].fontRevision = 2.3
ziel = os.path.join(OUT, ps + '.ttf'); f.save(ziel)

# ------------------------------------------------------------------ Unterschneidung
# Fuer jedes Paar wird der kleinste waagerechte Abstand der beiden Umrisse gemessen (in Baendern
# von 40 Einheiten). Ist er deutlich groesser als bei geraden Staemmen, rueckt das Paar zusammen.
PX = 512; K = 2048 / PX
font = ImageFont.truetype(ziel, PX)
def profil(ch):
    im = Image.new('L', (PX * 2, PX * 2), 0)
    ImageDraw.Draw(im).text((200, 1400 // int(K) + 300), ch, font=font, fill=255, anchor='ls')
    px = im.load(); li, re = {}, {}
    for y in range(0, PX * 2):
        xs = [x for x in range(0, PX * 2) if px[x, y] > 100]
        if xs: li[y] = (xs[0] - 200) * K; re[y] = (xs[-1] + 1 - 200) * K
    band = lambda d, fn: {b: fn(v for y, v in d.items() if y // 10 == b) for b in {y // 10 for y in d}}
    return band(li, min), band(re, max)
KLEIN = 'abcdefghijklmnopqrstuvwxyzäöüß'; GROSS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ'
LINKS = GROSS + 'frvwykx'; RECHTS = KLEIN + GROSS + '.,'
PROF = {c: profil(c) for c in set(LINKS + RECHTS + 'Hn')}
def abstand(a, b):
    la, ra = PROF[a]; lb, rb = PROF[b]
    aw = hmtx[cmap[ord(a)]][0]; gaps = []
    for band in ra:
        nah = [lb[x] for x in (band - 1, band, band + 1) if x in lb]      # Nachbarbaender zaehlen mit
        if nah: gaps.append(aw - ra[band] + min(nah))
    return min(gaps) if gaps else None
SOLL = (abstand('H', 'n') + abstand('n', 'n')) / 2
paare = []
for a in LINKS:
    for b in RECHTS:
        g = abstand(a, b)
        if g is None: continue
        k = -int(round(min(170, (g - SOLL) * 0.7) / 10) * 10)
        if k <= -40: paare.append((cmap[ord(a)], cmap[ord(b)], k))
fea = 'languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nfeature kern {\n' + ''.join(f'  pos {a} {b} {k};\n' for a, b, k in paare) + '} kern;\n'
f = TTFont(ziel)
addOpenTypeFeaturesFromString(f, fea, tables=['GPOS'])
f.save(ziel)
print('saved', ziel, '| Ersatzrechnung:', len(ERSATZ), '| Akzente offen:', AKZENT_OFFEN, '| Kernpaare:', len(paare), '| Sollabstand:', round(SOLL))
