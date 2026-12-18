#!/usr/bin/env python3
"""Schriftmuster 11: der Lese-Schnitt „Text“ neben dem Schnitt Regular.

Aufruf (im Hauptordner):
    python3 scripts/grafiken/textschnitt.py          # specimens/11-text.webp
    python3 scripts/grafiken/textschnitt.py --en     # specimens/en/11-text.webp
Braucht playwright mit Chromium und Pillow.

English: Specimen 11, the reading style "Text" next to Regular. Run from the
repository root; --en writes the English version. Needs playwright (Chromium) and Pillow.
"""
import os, sys, io, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright
EN = '--en' in sys.argv
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
S = (lambda de, en: en if EN else de)
KURZ = 'Als Johannes Gutenberg um 1450 in Mainz begann, mit beweglichen Lettern aus Metall zu drucken, sollten seine Bücher aussehen wie die besten Handschriften.'
LANG = KURZ + ' Die Fraktur selbst entstand Anfang des 16. Jahrhunderts im Umkreis von Kaiser Maximilian. Xaver und Yvonne kauften in Zittau zwanzig Äxte, Katzen und ein Stück Zucker; Ilse und Jakob nahmen den Nachtzug nach Köln. Die Peitzer Festung, der Hammergraben und die Teiche liegen im Osten Brandenburgs, nördlich von Cottbus und südlich von Guben.'
def spalte(klasse, name):
    return ''.join(f'<div class="lab">{name} · {g} px</div><p class="{klasse}" style="font-size:{g}px">{t}</p>' for g, t in ((28, KURZ), (20, LANG), (16, LANG)))
ALPHA = 'ABCDEFGHIJKLM<br>NOPQRSTUVWXYZ<br>ÄÖÜ k x y z ck tz'
html = f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:R;src:url(file://{ROOT}/fonts/ttf/PeitzerFraktur-Regular.ttf)}}
@font-face{{font-family:T;src:url(file://{ROOT}/fonts/ttf/PeitzerFrakturText-Regular.ttf)}}
body{{margin:0;padding:36px 44px;width:1400px;background:#fbf8f1;color:#1d1a16;font-family:"DejaVu Sans",sans-serif}}
h1{{font:400 44px R;margin:0 0 4px}} .sub{{font-size:15px;color:#6b6257;margin-bottom:26px}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:20px 44px}}
.lab{{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#8a6a1f;margin:0 0 8px;border-top:2px solid #b8892b;padding-top:8px}}
.r{{font-family:R}}.t{{font-family:T}} p{{margin:0 0 18px;line-height:1.5}}
.big{{font-size:66px;line-height:1.15;margin:0 0 10px}}
</style>
<h1>Peitzer Fraktur Text</h1>
<div class="sub">{S('Der Lese-Schnitt für kleine Größen · links Regular, rechts Text · gleiche Schriftgröße', 'The reading style for small sizes · Regular on the left, Text on the right · same font size · sample text in German')}</div>
<div class="g">
<div><div class="lab">Regular · {S('die ersetzten Buchstaben', 'the replaced letters')}</div><div class="big r">{ALPHA}</div></div>
<div><div class="lab">Text</div><div class="big t">{ALPHA}</div></div>
<div>{spalte('r', 'Regular')}</div><div>{spalte('t', 'Text')}</div>
</div>'''
with sync_playwright() as p:
    b = p.chromium.launch(); seite = b.new_page(viewport={'width': 1488, 'height': 900}, device_scale_factor=1.5)
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf8') as t: t.write(html)   # Datei statt set_content, sonst laedt Chromium die Schriften nicht
    seite.goto('file://' + t.name); seite.wait_for_timeout(600); os.unlink(t.name)
    png = seite.screenshot(full_page=True); b.close()
ziel = os.path.join(ROOT, 'specimens', 'en' if EN else '', '11-text.webp')
Image.open(io.BytesIO(png)).convert('RGB').save(ziel, 'WEBP', quality=88)
print(ziel, os.path.getsize(ziel))
