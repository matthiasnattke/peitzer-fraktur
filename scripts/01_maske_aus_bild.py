#!/usr/bin/env python3
"""Schritt 1: Aus einem gerasterten Schriftzug eine saubere Schwarz-Weiß-Maske gewinnen.

Der Schriftzug, aus dem die neun Buchstaben der Peitzer Fraktur stammen, liegt in
einer privaten Vorlage und ist nicht Teil dieses Repositorys. Das Ergebnis dieses
Schritts liegt als sources/buchstaben-maske.png bei. Das Skript zeigt, wie die Maske
entstanden ist, und lässt sich für eigene Schriftzüge verwenden.

Der Schriftzug war zweifarbig: dunkle Kontur, helle Innenfläche. Für eine Schrift
braucht man eine geschlossene Fläche. Deshalb wird die Kontur per Schwellwert
gewonnen, und jede von ihr eingeschlossene Fläche wird gefüllt, wenn sie dunkler
ist als das Papier (Innenfläche des Buchstabens) und offen gelassen, wenn sie so
hell ist wie das Papier (echte Punze, etwa im e).

Aufruf:
    python3 01_maske_aus_bild.py bild.jpg x0 y0 x1 y1 maske.png

English: Step 1. Turn a rasterised piece of lettering into a clean black-and-white
mask. The lettering the nine letters of Peitzer Fraktur come from is in a private
template and not part of this repository; the result of this step is included as
sources/buchstaben-maske.png. The script documents how the mask was made and can
be used for your own lettering. The outline is found by thresholding, and every
area it encloses is filled if it is darker than the paper.
"""
import sys
import cv2
import numpy as np

FAKTOR = 6            # Vergrößerung vor dem Schwellwert
KONTUR_UNTER = 120    # Grauwert, unter dem ein Pixel zur dunklen Kontur zählt
PAPIER_AB = 222       # Median-Grauwert, ab dem eine eingeschlossene Fläche Papier ist


def maske(bild, x0, y0, x1, y1):
    aus = cv2.resize(bild[y0:y1, x0:x1], None, fx=FAKTOR, fy=FAKTOR, interpolation=cv2.INTER_CUBIC)
    grau = cv2.GaussianBlur(cv2.cvtColor(aus, cv2.COLOR_BGR2GRAY), (0, 0), 1.5)
    kontur = (grau < KONTUR_UNTER).astype(np.uint8)
    n, marken = cv2.connectedComponents(1 - kontur, connectivity=4)
    flaeche = kontur.copy()
    rand = set(np.unique(np.concatenate([marken[0], marken[-1], marken[:, 0], marken[:, -1]])))
    for i in range(1, n):
        if i in rand:
            continue
        teil = marken == i
        if np.median(grau[teil]) < PAPIER_AB:
            flaeche[teil] = 1
    flaeche = (cv2.GaussianBlur(flaeche.astype(np.float32), (0, 0), 2.2) > 0.5).astype(np.uint8)
    return 255 - flaeche * 255      # schwarz = Buchstabe


if __name__ == "__main__":
    pfad, x0, y0, x1, y1, ziel = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
    cv2.imwrite(ziel, maske(cv2.imread(pfad), x0, y0, x1, y1))
