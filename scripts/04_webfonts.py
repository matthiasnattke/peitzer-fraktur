#!/usr/bin/env python3
"""Schritt 4: TTF-Dateien als WOFF2 für Webseiten speichern.

Aufruf:
    python3 04_webfonts.py TTF-ORDNER WOFF2-ORDNER

English: Step 4. Save the TTF files as WOFF2 for web pages.
Usage: python3 04_webfonts.py TTF_DIR WOFF2_DIR
"""
import glob
import os
import sys
from fontTools.ttLib import TTFont      # pip install fonttools brotli

quelle, ziel = sys.argv[1:3]
os.makedirs(ziel, exist_ok=True)
for pfad in sorted(glob.glob(os.path.join(quelle, "*.ttf"))):
    schrift = TTFont(pfad)
    schrift.flavor = "woff2"
    aus = os.path.join(ziel, os.path.basename(pfad)[:-4] + ".woff2")
    schrift.save(aus)
    print(aus, os.path.getsize(aus))
