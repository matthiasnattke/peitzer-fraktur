#!/usr/bin/env python3
"""Schritt 2: Die neun Buchstaben aus der Maske als Vektoren in die Basisschrift einbauen.

Eingabe:  sources/buchstaben-maske.png (schwarz = Buchstabe; neun Buchstaben in alphabetischer Folge)
          sources/basisschrift/UnifrakturMaguntia-Book.ttf
Ausgabe:  eine Zwischenschrift (TTF) mit den neun nachgezeichneten Buchstaben.

Aufruf:
    python3 02_buchstaben_nachzeichnen.py MASKE.png BASIS.ttf ZIEL.ttf

English: Step 2. Trace the nine letters of the mask as vectors and put them into
the base font. Input: the mask (black = letter, nine letters in alphabetical order)
and UnifrakturMaguntia-Book.ttf. Output: an intermediate font (TTF).
Usage: python3 02_buchstaben_nachzeichnen.py MASK.png BASE.ttf TARGET.ttf
"""
import os
import sys
import cv2
import numpy as np
import potrace                      # pip install potracer
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.recordingPen import RecordingPen, DecomposingRecordingPen
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

BUCHSTABEN = ["c", "e", "G", "h", "i", "n", "s", "t", "u"]   # Reihenfolge in der Maske, von links nach rechts
VORBREITE = 45          # Abstand links und rechts des Buchstabens, in Schrifteinheiten
MIN_FLAECHE = 400       # kleinere Flecken in der Maske sind Störungen
GROSS_AB = 10000        # ab dieser Fläche ist ein Fleck ein Buchstabe, darunter ein i-Punkt


def teile_der_maske(pfad):
    flaeche = (cv2.imread(pfad, cv2.IMREAD_GRAYSCALE) < 128).astype(np.uint8)
    n, marken, stat, _ = cv2.connectedComponentsWithStats(flaeche, connectivity=8)
    teile = [(int(stat[i, 0]), int(stat[i, 1]), int(stat[i, 2]), int(stat[i, 3]), int(stat[i, 4]), i)
             for i in range(1, n) if stat[i, 4] > MIN_FLAECHE]
    teile.sort()
    return marken, teile


def nachzeichnen(marken, teile, basis, ziel):
    gross = [t for t in teile if t[4] > GROSS_AB]
    klein = [t for t in teile if t[4] <= GROSS_AB]
    assert len(gross) == len(BUCHSTABEN), f"{len(gross)} Buchstaben gefunden, erwartet {len(BUCHSTABEN)}"
    gruppen = [[t] for t in gross]
    for k in klein:                                   # i-Punkt dem nächsten Stamm zuordnen
        mitte = k[0] + k[2] / 2
        i = min(range(len(gross)), key=lambda j: abs(gross[j][0] + gross[j][2] / 2 - mitte))
        gruppen[i].append(k)

    schrift = TTFont(basis)
    cmap = schrift.getBestCmap(); glyf = schrift["glyf"]; hmtx = schrift["hmtx"]
    n_bild = gross[BUCHSTABEN.index("n")]
    # Maßstab: das n der Maske soll so hoch sein wie das n der Basisschrift (-40 bis 1037 Einheiten)
    massstab = (1037 + 40) / n_bild[3]
    grundlinie = n_bild[1] + n_bild[3] - 40 / massstab

    for zeichen, gruppe in zip(BUCHSTABEN, gruppen):
        name = cmap[ord(zeichen)]
        x0 = min(t[0] for t in gruppe); x1 = max(t[0] + t[2] for t in gruppe)
        form = np.isin(marken, [t[5] for t in gruppe])
        kurven = potrace.Bitmap(~form).trace(turdsize=30, alphamax=1.0, opticurve=True, opttolerance=0.4)
        T = lambda p: ((p.x - x0) * massstab + VORBREITE, (grundlinie - p.y) * massstab)
        aufnahme = RecordingPen()
        for kurve in kurven:
            aufnahme.moveTo(T(kurve.start_point))
            for seg in kurve.segments:
                if seg.is_corner:
                    aufnahme.lineTo(T(seg.c)); aufnahme.lineTo(T(seg.end_point))
                else:
                    aufnahme.curveTo(T(seg.c1), T(seg.c2), T(seg.end_point))
            aufnahme.closePath()
        flaeche = AreaPen(); aufnahme.replay(flaeche)
        stift = TTGlyphPen(None)                       # TrueType: Außenkonturen im Uhrzeigersinn, Kurven quadratisch
        aufnahme.replay(Cu2QuPen(stift, max_err=2.0, reverse_direction=(flaeche.value > 0)))
        glyphe = stift.glyph(); glyf[name] = glyphe; glyphe.recalcBounds(glyf)
        hmtx[name] = (int(round((x1 - x0) * massstab + 2 * VORBREITE)), glyphe.xMin)

    # Ligaturen entfernen, die einen der ersetzten Buchstaben enthalten:
    # dort erschiene sonst wieder die alte Form (ch, ck, tz, fi ...).
    ersetzt = {cmap[ord(c)] for c in BUCHSTABEN}
    for lookup in schrift["GSUB"].table.LookupList.Lookup:
        for sub in lookup.SubTable:
            t = getattr(sub, "ExtSubTable", sub)
            if hasattr(t, "ligatures"):
                for erster in list(t.ligatures):
                    bleibt = [x for x in t.ligatures[erster] if erster not in ersetzt and not (set(x.Component) & ersetzt)]
                    if bleibt: t.ligatures[erster] = bleibt
                    else: del t.ligatures[erster]

    u_mit_punkten(schrift)
    if "DSIG" in schrift: del schrift["DSIG"]
    schrift.save(ziel)


def u_mit_punkten(schrift):
    """Das ü der Basisschrift ist eine eigene Zeichnung. Hier wird es aus dem neuen u
    und den beiden alten Punkten neu zusammengesetzt."""
    gs = schrift.getGlyphSet(); glyf = schrift["glyf"]

    def konturen(name):
        r = DecomposingRecordingPen(gs); gs[name].draw(r); aus, akt = [], []
        for op in r.value:
            akt.append(op)
            if op[0] in ("closePath", "endPath"): aus.append(akt); akt = []
        return aus

    def grenzen(ops):
        rp = RecordingPen(); rp.value = ops; bp = BoundsPen(None); rp.replay(bp); return bp.bounds

    punkte = [k for k in konturen("udieresis") if grenzen(k)[1] > 1100]
    assert len(punkte) == 2
    ub = grenzen([op for k in konturen("u") for op in k])
    links = min(grenzen(k)[0] for k in punkte); rechts = max(grenzen(k)[2] for k in punkte)
    schub = (ub[0] + ub[2]) / 2 - (links + rechts) / 2
    stift = TTGlyphPen(None)
    for k in konturen("u"):
        rp = RecordingPen(); rp.value = k; rp.replay(stift)
    for k in punkte:
        rp = RecordingPen(); rp.value = k; rp.replay(TransformPen(stift, (1, 0, 0, 1, schub, 0)))
    g = stift.glyph(); glyf["udieresis"] = g; g.recalcBounds(glyf)
    schrift["hmtx"]["udieresis"] = (schrift["hmtx"]["u"][0], g.xMin)


if __name__ == "__main__":
    maske, basis, ziel = sys.argv[1:4]
    os.makedirs(os.path.dirname(os.path.abspath(ziel)), exist_ok=True)
    marken, teile = teile_der_maske(maske)
    nachzeichnen(marken, teile, basis, ziel)
    print("gespeichert:", ziel)
