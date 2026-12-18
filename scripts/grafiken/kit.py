"""Bausteine für Grafiken, Folien und Bericht der Peitzer Fraktur.

Die Schriften aus fonts/ttf, UnifrakturMaguntia, Crimson Text und Inter müssen
auf dem Rechner installiert sein, weil Chrome sie über ihren Namen findet.

Building blocks for the graphics, slides and report of Peitzer Fraktur.
The fonts from fonts/ttf, UnifrakturMaguntia, Crimson Text and Inter must be
installed, because Chrome finds them by name.  Set SPRACHE = 'en' for English
output; the English texts are in en.py.
"""
import re
import base64, io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image, ImageDraw, ImageFont

from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
FT = str(ROOT / 'fonts' / 'ttf') + '/'
BASE = str(ROOT / 'sources' / 'basisschrift' / 'UnifrakturMaguntia-Book.ttf')
FILES = {'regular': FT + 'PeitzerFraktur-Regular.ttf', 'bold': FT + 'PeitzerFraktur-Bold.ttf', 'light': FT + 'PeitzerFrakturLight-Regular.ttf',
         'kontur': FT + 'PeitzerFrakturKontur-Regular.ttf', 'base': BASE}
_cache = {}
def font(key):
    if key not in _cache: _cache[key] = TTFont(FILES[key])
    return _cache[key]

def glyph_d(key, ch, s, ox, oy):
    f = font(key); gs = f.getGlyphSet(); pen = SVGPathPen(gs)
    gs[f.getBestCmap()[ord(ch)]].draw(TransformPen(pen, (s, 0, 0, -s, ox, oy)))
    return pen.getCommands()
def glyph_pts(key, ch, s, ox, oy):
    f = font(key); g = f['glyf'][f.getBestCmap()[ord(ch)]]
    return [(ox + x * s, oy - y * s, bool(fl & 1)) for (x, y), fl in zip(g.coordinates, g.flags)]
def adv(key, ch):
    f = font(key); return f['hmtx'][f.getBestCmap()[ord(ch)]][0]

def pixel_g(px=30):
    """Ein grob gerastertes G als Stellvertreter für das Ausgangsbild (aus der fertigen Schrift erzeugt)."""
    fr = ImageFont.truetype(FILES['regular'], px); fk = ImageFont.truetype(FILES['kontur'], px)
    L, T, R, B = fr.getbbox('G'); im = Image.new('RGBA', (R - L + 4, B - T + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((2 - L, 2 - T), 'G', font=fr, fill=(195, 168, 125, 255)); d.text((2 - L, 2 - T), 'G', font=fk, fill=(44, 30, 3, 255))
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

CSS = '''
:root{--cream:#FBF3DF;--paper:#F3E6C8;--ink:#2C1E03;--gold:#C3A87D;--gold2:#9C7B3F;--red:#7B2D26;--dark:#21170B;--mute:#6B5A3E}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff}
body{font-family:'Crimson Text',serif;color:var(--ink);-webkit-font-smoothing:antialiased}
.fr{font-family:'Peitzer Fraktur';font-weight:400}.frb{font-family:'Peitzer Fraktur';font-weight:700}
.fri{font-family:'Peitzer Fraktur';font-style:italic}.frbi{font-family:'Peitzer Fraktur';font-weight:700;font-style:italic}
.frl{font-family:'Peitzer Fraktur Light'}.frk{font-family:'Peitzer Fraktur Kontur'}.frv{font-family:'Peitzer Fraktur Versal'}.frt{font-family:'Peitzer Fraktur Text'}
.mag{font-family:'UnifrakturMaguntia'}
.lab{font-family:'Inter',sans-serif;font-weight:600;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:var(--gold2)}
.cap{font-family:'Crimson Text',serif;font-size:22px;line-height:1.3;color:var(--mute)}
.duo{position:relative;display:inline-block;font-family:'Peitzer Fraktur';color:var(--gold);text-shadow:.025em .03em .02em rgba(125,95,45,.6);white-space:nowrap}
.duo::after{content:attr(data-t);position:absolute;left:0;top:0;font-family:'Peitzer Fraktur Kontur';color:var(--ink);text-shadow:none}
.g{position:relative;overflow:hidden;background:radial-gradient(120% 90% at 50% 40%,#FDF8EA 0%,var(--cream) 45%,var(--paper) 100%)}
.g.dark{background:radial-gradient(120% 90% at 50% 35%,#33240F 0%,var(--dark) 70%);color:var(--cream)}
.frame{position:absolute;inset:26px;border:2px solid var(--gold);pointer-events:none}
.frame::after{content:'';position:absolute;inset:7px;border:1px solid var(--gold)}
.ttl{font-family:'Peitzer Fraktur';font-size:64px;line-height:1.05}
.rule{height:2px;background:linear-gradient(90deg,transparent,var(--gold),transparent)}
.card{background:rgba(255,255,255,.55);border:1px solid rgba(156,123,63,.45);border-radius:6px}
.dark .card{background:rgba(255,255,255,.05);border-color:rgba(195,168,125,.35)}
.dark .cap{color:#CDBB96}.dark .lab{color:var(--gold)}
'''

SPRACHE = 'de'      # 'de' oder 'en' / 'de' or 'en'
_BLOCK = re.compile(r'<(p|li|td|th|h1|h2|h3|figcaption|title)\b([^>]*)>(.*?)</\1>|(<div\b[^>]*class="(?:lab|cap|box)"[^>]*>)(.*?)</div>', re.S)

def uebersetzen(html):
    """Deutsche Texte durch die englischen aus en.py ersetzen, wenn SPRACHE 'en' ist.
    Replace the German texts with the English ones from en.py when SPRACHE is 'en'."""
    if SPRACHE != 'en':
        return html
    import en
    def block(m):
        if m.group(1):
            t = m.group(3)
            return f'<{m.group(1)}{m.group(2)}>{en.SEG.get(t, t)}</{m.group(1)}>'
        t = m.group(5)
        return f'{m.group(4)}{en.SEG.get(t, t)}</div>'
    html = _BLOCK.sub(block, html)
    for de, e in sorted(en.ROH, key=lambda x: -len(x[0])):
        html = html.replace(de, e)
    return html

def page(inner, w, h, extra=''):
    return uebersetzen(_page(inner, w, h, extra))

def _page(inner, w, h, extra=''):
    return f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body><div id="g" class="g-wrap" style="width:{w}px;height:{h}px">{inner}</div></body></html>'

# ---------------------------------------------------------------- Grafiken
def g_titel():
    chips = ''.join(f'<span class="{c}" style="font-size:44px;margin:0 20px">{t}</span>' for c, t in
                    [('frl', 'Light'), ('fr', 'Regular'), ('frb', 'Bold'), ('fri', 'Italic'), ('frk', 'Kontur'), ('frv', 'Versal'), ('frt', 'Text')])
    return f'''<div class="g" style="width:1600px;height:900px"><div class="frame"></div>
<div style="position:absolute;top:96px;left:0;right:0;text-align:center" class="lab">Eine freie Frakturschrift in acht Schnitten</div>
<div style="position:absolute;top:190px;left:0;right:0;text-align:center"><span class="duo" data-t="Peitzer Fraktur" style="font-size:196px;line-height:1.1">Peitzer Fraktur</span></div>
<div style="position:absolute;top:486px;left:260px;right:260px" class="rule"></div>
<div style="position:absolute;top:528px;left:0;right:0;text-align:center;line-height:1">{chips}</div>
<div style="position:absolute;top:650px;left:0;right:0;text-align:center;font-size:34px;font-style:italic;color:var(--mute)">Neun Buchstaben nach einem Schriftzug gezeichnet, der Rest aus UnifrakturMaguntia</div>
<div style="position:absolute;bottom:84px;left:0;right:0;text-align:center" class="lab">288 Zeichen · SIL Open Font License 1.1 · Dezember 2026</div></div>'''

def g_familie():
    rows = [('Light', 'frl', 'Über den Teichen liegt Nebel'), ('Regular', 'fr', 'Zwölf Boxkämpfer jagen Viktor'), ('Bold', 'frb', 'Glockenschlag um Mitternacht'),
            ('Italic', 'fri', 'Ein Brief aus alter Zeit'), ('Bold Italic', 'frbi', 'Hört, ihr Leute, was geschah'), ('Kontur', 'frk', 'Festschrift und Urkunde'), ('Versal', 'frv', 'Anno 2026'), ('Text', 'frt', 'Karpfen, Xaver und Zander')]
    h = ''.join(f'<div style="display:flex;align-items:baseline;border-bottom:1px solid rgba(156,123,63,.35);padding:9px 0 6px"><div class="lab" style="width:230px;flex:none">{n}</div><div class="{c}" style="font-size:63px;line-height:1.12;white-space:nowrap">{t}</div></div>' for n, c, t in rows)
    return f'<div class="g" style="width:1600px;height:900px"><div class="frame"></div><div style="position:absolute;top:66px;left:110px;right:110px"><div class="lab" style="margin-bottom:8px">Die Familie</div>{h}</div></div>'

def g_weg(dark=False):
    s = 0.105; w = adv('regular', 'G') * s
    d = glyph_d('regular', 'G', s, 20, 178); pts = glyph_pts('regular', 'G', s, 20, 178)
    dots = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.6 if on else 2.1}" fill="{"#7B2D26" if on else "#fff"}" stroke="#7B2D26" stroke-width="1"/>' for x, y, on in pts)
    box = f'width="{w + 40:.0f}" height="240" viewBox="0 0 {w + 40:.0f} 240"'
    v1 = f'<img src="{pixel_g(30)}" style="height:206px;image-rendering:pixelated">'
    v2 = f'<svg {box}><path d="{d}" fill="{"#FBF3DF" if dark else "#2C1E03"}"/></svg>'
    v3 = f'<svg {box}><path d="{d}" fill="rgba(195,168,125,.28)" stroke="{"#FBF3DF" if dark else "#2C1E03"}" stroke-width="1.3"/>{dots}</svg>'
    v4 = '<div style="font-size:60px;line-height:1;white-space:nowrap" class="fr"><span style="color:var(--red)">G</span><span style="opacity:.45">a</span><span style="color:var(--red)">st</span><span style="opacity:.45">g</span><span style="color:var(--red)">e</span><span style="opacity:.45">b</span><span style="color:var(--red)">e</span><span style="opacity:.45">r</span></div>'
    v5 = '<div style="line-height:1;white-space:nowrap"><span class="frl" style="font-size:118px">a</span><span class="fr" style="font-size:118px">a</span><span class="frb" style="font-size:118px">a</span><span class="frk" style="font-size:118px">a</span></div>'
    steps = [('1', 'Rasterbild', v1, 'Ein Schriftzug, den es nur als Bild gab (hier nachgestellt)'), ('2', 'Maske', v2, 'Kontur per Schwellwert, goldene Innenflächen gefüllt'),
             ('3', 'Vektoren', v3, '333 Punkte beschreiben das G'), ('4', 'Einbau', v4, 'Neun neue Buchstaben in UnifrakturMaguntia'), ('5', 'Familie', v5, 'Light, Bold, Italic, Kontur und Versal berechnet')]
    cards = ''.join(f'''<div class="card" style="width:272px;height:520px;padding:22px 18px;text-align:center;position:relative">
<div class="fr" style="font-size:50px;color:var(--gold2);line-height:1">{n}</div><div class="lab" style="margin:6px 0 10px;color:{"var(--cream)" if dark else "var(--ink)"}">{t}</div>
<div style="height:250px;display:flex;align-items:center;justify-content:center">{v}</div><div class="cap" style="margin-top:14px">{c}</div></div>''' for n, t, v, c in steps)
    return f'''<div class="g{" dark" if dark else ""}" style="width:1600px;height:900px"><div class="frame"></div>
<div style="position:absolute;top:84px;left:0;right:0;text-align:center"><div class="lab">Der Weg</div><div class="ttl" style="margin-top:6px">Vom Bild zur Schriftfamilie</div></div>
<div style="position:absolute;top:262px;left:86px;right:86px;display:flex;justify-content:space-between">{cards}</div></div>'''

def g_vergleich():
    s = 0.092; cells = ''
    for ch in 'ceGhinstu':
        a = max(adv('base', ch), adv('regular', ch)) * s + 16
        cells += f'<svg width="{a:.0f}" height="190" viewBox="0 0 {a:.0f} 190"><path d="{glyph_d("base", ch, s, 8, 138)}" fill="rgba(195,168,125,.75)"/><path d="{glyph_d("regular", ch, s, 8, 138)}" fill="none" stroke="#7B2D26" stroke-width="1.6"/></svg>'
    return f'''<div class="g" style="width:1600px;height:900px"><div class="frame"></div>
<div style="position:absolute;top:74px;left:110px;right:110px">
<div class="lab">Grundlage: UnifrakturMaguntia</div><div class="mag" style="font-size:150px;line-height:1.15;color:var(--gold2)">Geschichten</div>
<div class="lab" style="margin-top:14px">Peitzer Fraktur: neun Buchstaben nachgezeichnet</div><div class="fr" style="font-size:150px;line-height:1.15">Geschichten</div>
<div class="rule" style="margin:20px 0 14px"></div>
<div style="display:flex;align-items:flex-end;justify-content:space-between">{cells}</div>
<div class="cap" style="margin-top:4px"><span style="color:var(--gold2)">■</span> UnifrakturMaguntia &nbsp;&nbsp; <span style="color:var(--red)">▢</span> Peitzer Fraktur, auf gleiche Höhe des n gebracht</div></div></div>'''

def g_gewichte():
    cols = [('Light', 'frl', '172', 'Umriss 20 Einheiten nach innen'), ('Regular', 'fr', '212', 'Ausgangspunkt'), ('Bold', 'frb', '254', 'Umriss 20 Einheiten nach außen')]
    h = ''.join(f'''<div style="width:420px;text-align:center"><div class="{c}" style="font-size:330px;line-height:1">n</div>
<div style="height:10px;width:{int(v) * 0.9:.0f}px;background:var(--red);margin:12px auto 10px"></div>
<div class="lab" style="color:var(--ink)">{n}</div><div style="font-family:Inter;font-weight:600;font-size:44px;margin-top:4px">{v}</div><div class="cap">{t}</div></div>''' for n, c, v, t in cols)
    return f'''<div class="g" style="width:1600px;height:900px"><div class="frame"></div>
<div style="position:absolute;top:84px;left:0;right:0;text-align:center"><div class="lab">Strichstärken</div><div class="ttl" style="margin-top:6px">Drei Gewichte aus einem Umriss</div></div>
<div style="position:absolute;top:250px;left:130px;right:130px;display:flex;justify-content:space-between">{h}</div>
<div style="position:absolute;bottom:74px;left:0;right:0;text-align:center" class="cap">Stammbreite des n in Schrifteinheiten (2048 je Geviert)</div></div>'''

def g_kontur():
    def panel(t, inner): return f'<div style="width:430px;text-align:center"><div style="height:250px;display:flex;align-items:center;justify-content:center">{inner}</div><div class="lab" style="margin-top:12px">{t}</div></div>'
    a = '<span class="fr" style="font-size:190px;color:var(--gold);text-shadow:.025em .03em .02em rgba(60,40,10,.7)">Peitz</span>'
    b = '<span class="frk" style="font-size:190px;color:var(--cream)">Peitz</span>'
    c = '<span class="duo" data-t="Peitz" style="font-size:190px;--ink:#120B02">Peitz</span>'
    op = '<div class="fr" style="font-size:110px;color:var(--gold);align-self:center;margin-top:-40px">{}</div>'
    return f'''<div class="g dark" style="width:1600px;height:900px"><div class="frame"></div>
<div style="position:absolute;top:92px;left:0;right:0;text-align:center"><div class="lab">Zweifarbig setzen</div><div class="ttl" style="margin-top:6px;color:var(--cream)">Gold dahinter, Kontur darüber</div></div>
<div style="position:absolute;top:300px;left:70px;right:70px;display:flex;justify-content:space-between">{panel("Regular in Gold", a)}{op.format("+")}{panel("Kontur", b)}{op.format("=")}{panel("Beide Lagen", c.replace("--ink:#120B02", "--ink:#FBF3DF"))}</div>
<div style="position:absolute;bottom:92px;left:200px;right:200px;text-align:center" class="cap">Kontur und Regular haben dieselben Buchstabenbreiten. Zwei gleiche Textfelder übereinander ergeben die zweifarbige Schrift. In einer Lage geht es mit Goldfüllung und Textkontur.</div></div>'''

def g_beispiele():
    einl = '''<div class="card" style="width:680px;height:420px;padding:36px;text-align:center;background:linear-gradient(#FDF8EA,#F3E6C8);display:flex;flex-direction:column;justify-content:center">
<div class="lab">Beispiel · Einladung</div><div style="margin-top:8px"><span class="duo" data-t="Einladung" style="font-size:118px;line-height:1.1">Einladung</span></div>
<div class="fr" style="font-size:44px;margin-top:6px">zum Wintermarkt am alten Turm</div><div class="rule" style="margin:18px 80px"></div>
<div style="font-size:28px;font-style:italic">Sonnabend vor dem vierten Advent, ab drei Uhr</div></div>'''
    karte = '''<div class="card" style="width:680px;height:420px;padding:34px 46px;background:#21170B;color:#FBF3DF;border-color:#C3A87D;display:flex;flex-direction:column;justify-content:center">
<div class="lab" style="color:#C3A87D;text-align:center">Beispiel · Speisekarte</div><div class="frb" style="font-size:76px;text-align:center;color:#C3A87D;line-height:1.15">Speisekarte</div>
<div style="margin-top:10px;font-size:40px;line-height:1.38" class="fr"><div style="display:flex;justify-content:space-between"><span>Karpfen blau</span><span class="frl">mit Meerrettich</span></div>
<div style="display:flex;justify-content:space-between"><span>Grünkohl</span><span class="frl">mit Kartoffeln</span></div><div style="display:flex;justify-content:space-between"><span>Bratapfel</span><span class="frl">mit Vanillesoße</span></div></div></div>'''
    urk = '''<div class="card" style="width:680px;height:420px;padding:34px;text-align:center;background:linear-gradient(#FDF8EA,#F3E6C8);display:flex;flex-direction:column;justify-content:center">
<div class="lab">Beispiel · Urkunde</div><div class="frv" style="font-size:96px;line-height:1.12;margin-top:6px;color:var(--red)">Urkunde</div>
<div class="fri" style="font-size:42px;margin-top:2px">für den schönsten Lebkuchen</div><div class="rule" style="margin:16px 90px"></div>
<div class="frl" style="font-size:36px">verliehen im Winter 2026</div></div>'''
    etik = '''<div class="card" style="width:680px;height:420px;display:flex;align-items:center;justify-content:center;background:#7B2D26;border-color:#C3A87D">
<div style="width:350px;height:350px;border-radius:50%;background:#FBF3DF;border:3px solid #C3A87D;outline:1px solid #C3A87D;outline-offset:-12px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
<div class="lab">Beispiel · Etikett</div><div class="frb" style="font-size:74px;line-height:1.1;margin-top:4px">Glühwein</div><div class="fri" style="font-size:34px">hausgemacht</div><div class="frk" style="font-size:44px;margin-top:2px">Winter 2026</div></div></div>'''
    return f'''<div class="g" style="width:1600px;height:1050px"><div class="frame"></div>
<div style="position:absolute;top:70px;left:0;right:0;text-align:center"><div class="lab">In Gebrauch</div></div>
<div style="position:absolute;top:112px;left:104px;right:104px;display:grid;grid-template-columns:680px 680px;gap:32px;justify-content:space-between">{einl}{karte}{urk}{etik}</div></div>'''

def g_zeichensatz():
    traced = set('ceGhinstuü')
    def cell(ch): return f'<div style="width:66px;height:92px;text-align:center;border-bottom:3px solid {"var(--red)" if ch in traced else "transparent"}"><span class="fr" style="font-size:56px;line-height:1.45;color:{"var(--red)" if ch in traced else "var(--ink)"}">{ch}</span></div>'
    rows = ['ABCDEFGHIJKLMNOPQRSTU', 'VWXYZÄÖÜabcdefghijklm', 'nopqrstuvwxyzäöüß0123', '456789&?!€§()„“–·:;,.']
    h = ''.join('<div style="display:flex;justify-content:space-between;margin-bottom:22px">' + ''.join(cell(c) for c in r) + '</div>' for r in rows)
    return f'''<div class="g" style="width:1600px;height:900px"><div class="frame"></div>
<div style="position:absolute;top:80px;left:0;right:0;text-align:center"><div class="lab">Zeichensatz (Auswahl)</div><div class="ttl" style="margin-top:6px">Neu gezeichnet und übernommen</div></div>
<div style="position:absolute;top:250px;left:100px;right:100px">{h}</div>
<div style="position:absolute;bottom:72px;left:0;right:0;text-align:center" class="cap"><span style="color:var(--red)">Rot:</span> nach dem Schriftzug gezeichnet (das ü aus dem neuen u). Schwarz: aus UnifrakturMaguntia, in der Strichstärke angeglichen.</div></div>'''

def g_anker():
    def panel(title, ok, shift):
        col = '#2E6B3A' if ok else 'var(--red)'
        top_box = 40; base = 210 + shift
        return f'''<div style="width:640px"><div class="lab" style="color:{col};margin-bottom:10px">{title}</div>
<div style="position:relative;height:330px;background:rgba(255,255,255,.6);border:1px solid rgba(156,123,63,.45);border-radius:6px;overflow:hidden">
<div style="position:absolute;left:24px;right:24px;top:{top_box}px;height:{214 if ok else 180}px;border:2px dashed {col}"></div>
<div style="position:absolute;left:0;right:0;top:{base - 132}px;text-align:center;line-height:1" class="fr"><span style="font-size:150px">Inschrift</span></div>
<div style="position:absolute;left:70px;right:70px;top:268px;height:26px;background:rgba(44,30,3,.16);border-radius:3px"></div>
<div style="position:absolute;left:70px;top:270px;font-family:Inter;font-size:14px;color:var(--mute);padding-left:8px;line-height:22px">nächste Zeile</div>
<div style="position:absolute;left:4px;top:{top_box - 6 if not ok else top_box + 214 - 18}px;font-family:Inter;font-weight:700;font-size:26px;color:{col}">{"▲" if not ok else "▼"}</div>
</div></div>'''
    return f'''<div class="g" style="width:1600px;height:900px"><div class="frame"></div>
<div style="position:absolute;top:84px;left:0;right:0;text-align:center"><div class="lab">Lehre aus PowerPoint</div><div class="ttl" style="margin-top:6px">An der Unterkante verankern</div></div>
<div style="position:absolute;top:262px;left:130px;right:130px;display:flex;justify-content:space-between">{panel("Oben verankert: Schrift rutscht in die nächste Zeile", False, 34)}{panel("Unten verankert: Vorschau nur 2 Punkt daneben", True, 0)}</div>
<div style="position:absolute;bottom:84px;left:190px;right:190px;text-align:center" class="cap">PowerPoint setzt die Zeile tiefer, als die Maße der Schriftdatei erwarten lassen. Hängt das Textfeld an seiner Unterkante, wirkt sich der zusätzliche Raum darüber kaum noch aus.</div></div>'''

def g_lokal():
    def spalte(titel, gross, klein, text):
        return f'''<div class="card" style="width:440px;height:520px;padding:26px 22px;text-align:center">
<div class="lab" style="color:var(--ink)">{titel}</div>
<div style="height:250px;display:flex;flex-direction:column;align-items:center;justify-content:center">{gross}</div>
<div class="fr" style="font-size:40px;line-height:1.2;white-space:nowrap">{klein}</div><div class="cap" style="margin-top:14px">{text}</div></div>'''
    a = spalte('Niedersorbisch', '<div class="fr" style="font-size:86px;line-height:1.15;color:var(--red)">č ć ě ł ń</div><div class="fr" style="font-size:86px;line-height:1.15;color:var(--red)">ŕ ś ź Ł Ź</div>',
               'Picnjo · Chóśebuz · Błota', 'Sechzehn Buchstaben für Ortsnamen und Texte der Region')
    b = spalte('Ligaturen', '<div class="fr" style="font-size:150px;line-height:1.1;color:var(--red)">ch ck tz</div>',
               'Buch · Glück · Platz', 'Aus den neuen Formen zusammengesetzt, ersetzen sich beim Schreiben von selbst')
    c = spalte('Zierstücke', '<div class="fr" style="font-size:150px;line-height:1.1;color:var(--red)">&#xE000; &#xE001;</div>',
               '&#xE001; Peitz &#xE000;', 'Karpfen und Peitzer Festungsturm, vereinfacht, auf U+E000 und U+E001')
    return f'''<div class="g" style="width:1600px;height:900px"><div class="frame"></div>
<div style="position:absolute;top:84px;left:0;right:0;text-align:center"><div class="lab">Neu in Version 2.2</div><div class="ttl" style="margin-top:6px">Drei Peitzer Eigenheiten</div></div>
<div style="position:absolute;top:262px;left:110px;right:110px;display:flex;justify-content:space-between">{a}{b}{c}</div></div>'''

GRAFIKEN = {'01-titelbild': (g_titel, 1600, 900), '02-familie': (g_familie, 1600, 900), '03-weg': (g_weg, 1600, 900), '04-vergleich': (g_vergleich, 1600, 900),
            '05-strichstaerken': (g_gewichte, 1600, 900), '06-zweifarbig': (g_kontur, 1600, 900), '07-beispiele': (g_beispiele, 1600, 1050),
            '08-zeichensatz': (g_zeichensatz, 1600, 900), '09-powerpoint': (g_anker, 1600, 900), '10-lokal': (g_lokal, 1600, 900)}
