#!/usr/bin/env python3
"""Alle Grafiken als PNG rendern.  Aufruf: python3 grafiken.py ZIELORDNER [--en] [name ...]

Render all graphics as PNG.  Usage: python3 grafiken.py TARGET_DIR [--en] [name ...]
With --en the labels are English.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from playwright.sync_api import sync_playwright      # pip install playwright && playwright install chromium

ziel = sys.argv[1]; nur = [a for a in sys.argv[2:] if a != '--en']
if '--en' in sys.argv:
    kit.SPRACHE = 'en'
os.makedirs(ziel, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, (fn, w, h) in kit.GRAFIKEN.items():
        if nur and name not in nur:
            continue
        seite = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1.5)
        seite.set_content(kit.page(fn(), w, h)); seite.evaluate('document.fonts.ready'); seite.wait_for_timeout(250)
        seite.locator('#g').screenshot(path=f'{ziel}/{name}.png'); seite.close(); print(name)
    b.close()
